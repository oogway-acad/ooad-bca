"""Verify every C# block, its quoted output and every number in Unit 5.

Usage: unit-05.verify.py [path/to/unit-05.md]   (default: the notes next to this script)

Each ```csharp block is taken from the notes and classified:
- followed by "Output:" and a ```text block: built as a console program
  (net10.0, `dotnet new console` defaults, warnings as errors), run, and its
  real output must equal the text block. "// paste the classes of Program 5.4
  here" is replaced by those classes;
- "// Variant of Program 5.8": its classes replace those of Program 5.8 (and
  Program 5.8's top-level code is used if it has none); run with stdout and
  stderr merged, it must crash exactly when the expected text shows an
  unhandled exception, and its output, with the " in <file>:line N" part of
  each stack-trace line removed, must equal the next ```text block;
- no class in it (a method read off a diagram): every code line must appear
  in Program 5.4;
- anything else (model-answer sketches): must compile as a library, with any
  POS class it uses taken from Program 5.4 or an earlier sketch (Program 5.4's
  classes are never replaced by a sketch's).
Then Figure 5.10 must be exactly Program 5.6's output, the implementation-order
table must match the dependencies in Program 5.4's code, and the numbers in
the prose are recomputed. Needs `dotnet` (SDK 10) on PATH.
"""
import re
import subprocess
import sys
import tempfile
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

MDPATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "unit-05.md"
MD = MDPATH.read_text(encoding="utf-8")
CSPROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup>
<OutputType>{out}</OutputType><TargetFramework>net10.0</TargetFramework>
<ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable>
<TreatWarningsAsErrors>true</TreatWarningsAsErrors>
</PropertyGroup></Project>"""
PASTE = "// paste the classes of Program 5.4 here"
CLASS_START = re.compile(r"^public (?:abstract |sealed )?(?:class|record|interface) (\w+)", re.M)
TRACE_LOC = re.compile(r" in \S.*:line \d+$", re.M)

FENCE = re.compile(r"^```(\w+)\n(.*?)^```\n", re.S | re.M)
blocks = [(m.group(1), m.group(2), m.start(), m.end()) for m in FENCE.finditer(MD)]


def classes(code):
    """Split code into {class name: source} at each top-level public type."""
    starts = list(CLASS_START.finditer(code))
    return {m.group(1): code[m.start():(starts[i + 1].start() if i + 1 < len(starts) else len(code))]
            for i, m in enumerate(starts)}


def strip_comment(line):
    return re.sub(r"\s*//.*$", "", line).strip()


programs, variants, fragments, sketches = {}, [], [], []
for i, (lang, body, start, end) in enumerate(blocks):
    if lang != "csharp":
        continue
    nxt = blocks[i + 1] if i + 1 < len(blocks) else None
    first = body.splitlines()[0]
    if first.startswith("// Variant of Program 5.8"):
        assert nxt and nxt[0] == "text", "variant without an output block"
        variants.append((body, nxt[1]))
    elif nxt and nxt[0] == "text" and MD[end:nxt[2]].strip() == "Output:":
        m = re.match(r"// (Program 5\.\d+|Answer Q\d+)", first)
        assert m, f"block with output has no '// Program 5.N' or '// Answer QN' first line: {first}"
        programs[m.group(1)] = (body, nxt[1])
    elif not CLASS_START.search(body):
        fragments.append(body)
    else:
        sketches.append(body)
want = [f"Program 5.{n}" for n in range(1, 11)] + ["Answer Q10"]
assert sorted(programs) == sorted(want), sorted(programs)
assert len(variants) == 2, len(variants)

p54 = programs["Program 5.4"][0]
P54_CLASSES = p54[CLASS_START.search(p54).start():]
for k, (code, out) in programs.items():
    if PASTE in code:
        programs[k] = (code.replace(PASTE, P54_CLASSES), out)

# a method read off a diagram must be exactly what Program 5.4 contains
p54_lines = {strip_comment(l) for l in p54.splitlines()}
for frag in fragments:
    for line in frag.splitlines():
        s = strip_comment(line)
        if s and s not in "{}":
            assert s in p54_lines, f"fragment line not in Program 5.4: {s}"

projects = {}  # name -> (code, kind, expected output or None, merged stderr?)
for k, (code, out) in programs.items():
    projects[re.sub(r"\W", "_", k)] = (code, "Exe", out, False)
p58 = programs["Program 5.8"][0]
p58_top, p58_classes = p58[:CLASS_START.search(p58).start()], classes(p58)
for n, (vbody, vout) in enumerate(variants, 1):
    own = classes(vbody)
    head = vbody[:CLASS_START.search(vbody).start()] if own else vbody
    has_top = any(l.strip() and not l.lstrip().startswith("//") for l in head.splitlines())
    rest = "".join(src for name, src in p58_classes.items() if name not in own)
    projects[f"Variant{n}"] = (("" if has_top else p58_top) + vbody + "\n" + rest, "Exe", vout, True)

pool = classes(P54_CLASSES)
P54_NAMES = set(pool)
for n, sk in enumerate(sketches, 1):
    own = classes(sk)
    need, todo = set(), [sk]
    while todo:  # POS classes the sketch uses, and what those use in turn
        text = todo.pop()
        for name, src in pool.items():
            if name not in own and name not in need and re.search(rf"\b{name}\b", text):
                need.add(name)
                todo.append(src)
    projects[f"Sketch{n}"] = (sk + "\n" + "".join(pool[c] for c in sorted(need)), "Library", None, False)
    pool.update({k: v for k, v in own.items() if k not in P54_NAMES})

with tempfile.TemporaryDirectory(prefix="ooad-u5-") as tmp:
    root = Path(tmp)
    for name, (code, kind, _, _) in projects.items():
        d = root / name
        d.mkdir()
        (d / f"{name}.csproj").write_text(CSPROJ.format(out=kind))
        (d / "Program.cs").write_text(code)
    projs = ";".join(str(p) for p in sorted(root.glob("*/*.csproj")))
    (root / "all.proj").write_text(
        f'<Project DefaultTargets="Build"><ItemGroup><P Include="{projs}" /></ItemGroup>'
        '<Target Name="Restore"><MSBuild Projects="@(P)" Targets="Restore" /></Target>'
        '<Target Name="Build"><MSBuild Projects="@(P)" Targets="Build" BuildInParallel="true" /></Target></Project>')
    b = subprocess.run(["dotnet", "build", "all.proj", "-restore", "-nologo"], cwd=root,
                       capture_output=True, text=True, timeout=110)
    assert b.returncode == 0, "build failed:\n" + b.stdout[-3000:]
    for name, (_, kind, want_out, merged) in projects.items():
        if kind != "Exe":
            continue
        dll = next((root / name / "bin").rglob(f"{name}.dll"))
        r = subprocess.run(["dotnet", str(dll)], stdout=subprocess.PIPE, text=True, timeout=30,
                           stderr=subprocess.STDOUT if merged else subprocess.PIPE)
        if merged:
            crash = "Unhandled exception." in want_out
            assert (r.returncode != 0) == crash, f"{name}: exit code {r.returncode}, expected crash={crash}"
            got = TRACE_LOC.sub("", r.stdout)
        else:
            assert r.returncode == 0, f"{name} crashed: {r.stderr}"
            got = r.stdout
        assert got.rstrip("\n") == want_out.rstrip("\n"), f"{name} output differs:\n{got}\n--- notes say ---\n{want_out}"

# Figure 5.10 is the diagram Program 5.6 printed
fig = re.search(r"```mermaid\n%% caption: Figure 5\.10[^\n]*\n(.*?)```", MD, re.S)
assert fig and fig.group(1).rstrip() == programs["Program 5.6"][1].rstrip(), "Figure 5.10 is not Program 5.6's output"

# --- implementation order: recompute from the code of Program 5.4 -----------
pos = classes(P54_CLASSES)
uses = {c: sorted(o for o in pos if o != c and re.search(rf"\b{o}\b", src)) for c, src in pos.items()}
level = {}
while len(level) < len(pos):
    for c, u in uses.items():
        if c not in level and all(o in level for o in u):
            level[c] = 1 + max((level[o] for o in u), default=0)
rows = re.findall(r"^\| `(\w+)` \| (.*?) \| (\d+) \|$", MD, re.M)
assert sorted(r[0] for r in rows) == sorted(pos), rows
for c, used, lv in rows:
    named = sorted(re.findall(r"`(\w+)`", used))
    assert named == uses[c], f"order table: {c} uses {uses[c]}, notes say {named}"
    assert int(lv) == level[c], f"order table: {c} level {level[c]}, notes say {lv}"
order_fig = re.search(r"%% caption: Figure 5\.8.*?```", MD, re.S).group(0)
for c, lv in level.items():
    assert re.search(rf'{lv}\. [^"\]]*\b{c}\b', order_fig), f"Figure 5.8 does not put {c} at step {lv}"

# --- numbers in the prose -------------------------------------------------
D = Decimal
vat = lambda x: (x * D("0.13")).quantize(D("0.01"), ROUND_HALF_EVEN)  # C# Math.Round(decimal, 2)


def claim(pattern, value, what):
    m = re.search(pattern, MD)
    assert m, f"{what}: text not found ({pattern})"
    got = D(m.group(1))
    assert got == value, f"{what}: notes say {got}, computed {value}"


NUM = r"(\d+(?:\.\d+)?)"
sale = 4 * D(25) + 3 * D(60) + 2 * D(45)  # noodles, soap, biscuits
total = sale + vat(sale)
# 5.1, after Program 5.1
claim(rf"4 × 25 \+ 3 × 60 \+ 2 × 45 = NPR {NUM}", sale, "5.1 subtotal")
claim(rf"plus 13% VAT of NPR {NUM}, gives", vat(sale), "5.1 VAT")
claim(rf"gives NPR {NUM}, and the change", total, "5.1 total")
claim(rf"the change from NPR 500 is NPR {NUM}", D(500) - total, "5.1 change")
# 5.1, after Program 5.2: one bottle of cooking oil
claim(rf"290 \+ 13% VAT \(NPR {NUM}\)", vat(D(290)), "5.2 oil VAT")
claim(rf"290 \+ 13% VAT \(NPR [\d.]+\) = NPR {NUM}", D(290) + vat(D(290)), "5.2 oil total")
# Worked example "Writing SalesLineItem from its class box"
claim(rf"Four packets of noodles: 4 × 25 = NPR {NUM}", 4 * D(25), "5.3 subtotal")
# Worked example "Writing Sale.GetBalance from the design"
claim(rf"Subtotal = 100 \+ 180 \+ 90 = NPR {NUM}", sale, "GetBalance subtotal")
claim(rf"VAT = 13% of 370 = NPR {NUM}", vat(sale), "GetBalance VAT")
claim(rf"Total = NPR {NUM}\. Cash tendered", total, "GetBalance total")
claim(rf"balance = 500 − 418\.10 = NPR {NUM}", D(500) - total, "GetBalance change")
# Program 5.5 prose: the hand-worked expected values
noodles = 4 * D(25)
claim(rf"4 × 25 = NPR {NUM}, plus 13% VAT", noodles, "5.5 subtotal")
claim(rf"plus 13% VAT of NPR {NUM} gives", vat(noodles), "5.5 VAT")
claim(rf"of NPR 13 gives NPR {NUM}", noodles + vat(noodles), "5.5 total")
claim(rf"200 − 113 = NPR {NUM}", D(200) - (noodles + vat(noodles)), "5.5 change")
assert f"GetTotal() == {noodles + vat(noodles):.2f}m" in MD and f"GetBalance() == {D(200) - noodles - vat(noodles):.2f}m" in MD
# Program 5.10 prose
claim(rf"418\.10 × 100 = {NUM} paisa", total * 100, "5.10 paisa")
# Try "Add Sale.LineCount" answer
claim(rf"its output line `Lines: {NUM}`", D(3), "try line count")

print(f"unit-05 verify: {len(programs)} programs and {len(variants)} variants of Program 5.8 ran with the quoted output, "
      f"{len(sketches)} sketches compiled, {len(fragments)} fragments match Program 5.4, "
      "implementation order and all numbers match")
