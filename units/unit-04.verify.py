"""Verify every C# program, its quoted output and every number in Unit 4.

Usage: python3 unit-04.verify.py [path/to/unit-04.md]   (default: next to this script)

Each ```csharp block is taken from the notes themselves:
- "// Program 4.N" followed by "Output:" and a ```text block is built as a
  console program (net10.0, `dotnet new console` defaults, warnings as errors),
  run, and its real output must equal the text block. A line
  "// paste A, B and C here from Program 4.M" is replaced by those classes,
  cut from Program 4.M;
- "// Add to Program 4.N" is appended to that program and must compile;
- any other block (model-answer sketches) must compile as a library.
Extra checks: the CS0122 claim for Program 4.3, the TaxSathi output line and
the Q6 answer are produced by building variants of the programs. Numbers in
the prose are read from the notes and recomputed below. Needs `dotnet` (SDK 10).
"""
import re
import subprocess
import sys
import tempfile
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

MD_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "unit-04.md"
MD = MD_PATH.read_text(encoding="utf-8")
CSPROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup>
<OutputType>{out}</OutputType><TargetFramework>net10.0</TargetFramework>
<ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable>
<TreatWarningsAsErrors>true</TreatWarningsAsErrors>
</PropertyGroup></Project>"""

FENCE = re.compile(r"^```(\w+)\n(.*?)^```\n", re.S | re.M)
blocks = [(m.group(1), m.group(2), m.end()) for m in FENCE.finditer(MD)]
programs, fragments, sketches = {}, [], []
for i, (lang, body, end) in enumerate(blocks):
    if lang != "csharp":
        continue
    m = re.match(r"// Program (4\.\d)", body)
    if m:
        nxt = blocks[i + 1] if i + 1 < len(blocks) else None
        assert nxt and nxt[0] == "text" and MD[end:].lstrip().startswith("Output:"), f"Program {m.group(1)} has no output block"
        programs[m.group(1)] = (body, nxt[1])
        continue
    m = re.match(r"// Add to Program (4\.\d)", body)
    (fragments.append((m.group(1), body)) if m else sketches.append(body))
assert sorted(programs) == [f"4.{n}" for n in range(1, 8)], sorted(programs)
assert len(fragments) == 1 and len(sketches) == 2, (len(fragments), len(sketches))


def cut(src, name):
    """Return the full text of `public ... class|interface name { ... }` in src."""
    m = re.search(rf"^public (?:sealed |abstract |static )?(?:class|interface|enum) {name}\b", src, re.M)
    assert m, f"type {name} not found"
    depth, k = 0, src.index("{", m.start())
    while True:
        depth += {"{": 1, "}": -1}.get(src[k], 0)
        if depth == 0:
            return src[m.start():k + 1]
        k += 1


def expand(code):
    def repl(m):
        names = re.split(r",\s*|\s+and\s+", m.group(1))
        return "\n\n".join(cut(programs[m.group(2)][0], n.strip()) for n in names)
    return re.sub(r"^// paste (.+?) here from Program (4\.\d)$", repl, code, flags=re.M)


for k in programs:
    code, out = programs[k]
    programs[k] = (expand(code), out)
    assert "// paste" not in programs[k][0], f"Program {k}: unexpanded paste line"

p41 = programs["4.1"][0]
SUPPORT = cut(p41, "ProductDescription") + "\n\n" + cut(p41, "SalesLineItem")

projects = {}  # name -> (code, kind)
for k, (code, _) in programs.items():
    projects["P" + k.replace(".", "_")] = (code, "Exe")
for k, frag in fragments:
    projects["F" + k.replace(".", "_")] = (programs[k][0] + "\n" + frag, "Exe")
for n, sk in enumerate(sketches, 1):
    projects[f"S{n}"] = (sk + ("\n" + SUPPORT if "SalesLineItem" in sk else ""), "Library")

# Variant: TaxSathi adapter added to the list of Program 4.2 (answer to the 4.2 try)
p42 = programs["4.2"][0]
assert p42.count("\n];") == 1
projects["V_TAX"] = (p42.replace("\n];", "\n    new TaxSathiAdapter(new TaxSathi()),\n];", 1) + "\n" + fragments[0][1], "Exe")
# Variant: Q6, the pole display unsubscribes before the first item
p45 = programs["4.5"][0]
rm = re.search(r"^sale\.RemovePropertyListener\(pole\);.*\n", p45, re.M).group(0)
p45q6 = p45.replace(rm, "")
first = p45q6.index("sale.MakeLineItem(")
projects["V_Q6"] = (p45q6[:first] + "sale.RemovePropertyListener(pole);\n" + p45q6[first:], "Exe")


def write(root, name, code, kind):
    d = root / name
    d.mkdir()
    (d / f"{name}.csproj").write_text(CSPROJ.format(out=kind))
    (d / "Program.cs").write_text(code)


outputs = {}
with tempfile.TemporaryDirectory(prefix="ooad-u4-") as tmp:
    root = Path(tmp)
    for name, (code, kind) in projects.items():
        write(root, name, code, kind)
    projs = ";".join(str(p) for p in sorted(root.glob("*/*.csproj")))
    (root / "all.proj").write_text(
        f'<Project DefaultTargets="Build"><ItemGroup><P Include="{projs}" /></ItemGroup>'
        '<Target Name="Restore"><MSBuild Projects="@(P)" Targets="Restore" /></Target>'
        '<Target Name="Build"><MSBuild Projects="@(P)" Targets="Build" BuildInParallel="true" /></Target></Project>')
    b = subprocess.run(["dotnet", "build", "all.proj", "-restore", "-nologo", "-m"], cwd=root,
                       capture_output=True, text=True, timeout=110)
    assert b.returncode == 0, "build failed:\n" + b.stdout[-3000:]
    for name, (_, kind) in projects.items():
        if kind != "Exe":
            continue
        dll = next((root / name / "bin").rglob(f"{name}.dll"))
        r = subprocess.run(["dotnet", str(dll)], capture_output=True, text=True, timeout=30)
        assert r.returncode == 0, f"{name} crashed: {r.stderr}"
        outputs[name] = r.stdout.rstrip("\n")
    for k, (_, want) in programs.items():
        got = outputs["P" + k.replace(".", "_")]
        assert got == want.rstrip("\n"), f"Program {k} output differs:\n{got}\n---\n{want}"

    # Program 4.3: uncommenting `var f3 = new ServicesFactory();` must give CS0122
    p43 = programs["4.3"][0]
    line = re.search(r"^// (var f3 = new ServicesFactory\(\);)\s*// compile error (CS\d+)", p43, re.M)
    assert line, "Program 4.3: commented-out constructor call not found"
    (root / "x").mkdir()
    write(root / "x", "X43", p43.replace(line.group(0), line.group(0)[3:]), "Exe")
    x = subprocess.run(["dotnet", "build", "-nologo"], cwd=root / "x" / "X43", capture_output=True, text=True, timeout=110)
    assert x.returncode != 0 and line.group(2) in x.stdout, f"Program 4.3: expected {line.group(2)}:\n{x.stdout[-1500:]}"

# TaxSathi answer: the printed line in the notes is the variant's real 3rd line
m = re.search(r"to the list prints `(TaxSathi adapter[^`]*)`", MD)
assert m, "TaxSathi output claim not found"
assert outputs["V_TAX"].splitlines()[2] == m.group(1), f"TaxSathi line: notes {m.group(1)!r}, run {outputs['V_TAX'].splitlines()[2]!r}"
# Q6 answer
m = re.search(r"\*\*Q6\.\*\*.*?: (\d+) lines\. The last line is `([^`]*)`", MD)
assert m, "Q6 answer not found"
q6 = outputs["V_Q6"].splitlines()
assert len(q6) == int(m.group(1)) and q6[-1] == m.group(2), f"Q6: notes {m.groups()}, run {q6}"

# --- numbers in the prose -------------------------------------------------
D = Decimal
vat = lambda x: (x * D("0.13")).quantize(D("0.01"), ROUND_HALF_EVEN)  # C# Math.Round(decimal, 2)
NUM = r"(\d[\d ]*(?:\.\d+)?)"


def claim(pattern, value, what):
    m = re.search(pattern, MD)
    assert m, f"{what}: text not found ({pattern})"
    got = D(m.group(1).replace(" ", ""))
    assert got == value, f"{what}: notes say {got}, computed {value}"


# Worked example "Giving the seven jobs of enterItem an owner" (Program 4.1's sale)
lines = [3 * D(45), 2 * D(150), 1 * D(290)]
claim(r"Biscuits: 3 × 45 = NPR " + NUM, lines[0], "4.2 biscuits")
claim(r"toothpaste: 2 × 150 = NPR " + NUM, lines[1], "4.2 toothpaste")
claim(r"oil: 1 × 290 = NPR " + NUM, lines[2], "4.2 oil")
sub = sum(lines)
claim(r"Subtotal = 135 \+ 300 \+ 290 = NPR " + NUM, sub, "4.2 subtotal")
claim(r"VAT = 13% of 725 = NPR " + NUM, vat(sub), "4.2 VAT")
claim(r"total = NPR " + NUM + r"\.\n7\.", sub + vat(sub), "4.2 total")
claim(r"change = 1000 − 819\.25 = NPR " + NUM, D(1000) - (sub + vat(sub)), "4.2 change")
# 4.1 worked example
claim(r"line's subtotal \(3 × 45 = NPR " + NUM, 3 * D(45), "4.1 line subtotal")
# Try "Who knows the number of items?" (answer)
claim(r"For Program 4\.1: 3 \+ 2 \+ 1 = " + NUM + " items", D(3 + 2 + 1), "4.2 try items")
# Adapter prose (Program 4.2)
claim(r"13% of 725 is " + NUM, vat(D(725)), "adapter 13% of 725")
claim(r"\(725\.00 × 100 = " + NUM + " paisa", D(725) * 100, "adapter paisa")
claim(r"the answer \(" + NUM + r" paisa\)", (72500 * 13 + 50) // 100, "adapter HimalTaxPro paisa")
claim(r"price \*with\* VAT \(725 × 1\.13 = " + NUM + r"\)", D(725) * D("1.13"), "adapter SajiloVat price")
m = re.search(r"725 × 1\.13 comes out as ([\d.]+), so without `Math\.Round` the tax would be ([\d.]+)\.", MD)
assert m and m.group(1) == repr(725 * 1.13) and m.group(2) == repr(725 * 1.13 - 725), f"double claim: {m and m.groups()}"
# TaxSathi answer arithmetic
claim(r"since 725 × 13 / 100 = " + NUM, D(725) * 13 / 100, "TaxSathi tax")
# Observer trace (Program 4.5)
claim(r"subtotal is 3 × 45 = NPR " + NUM, 3 * D(45), "observer biscuits")
claim(r"plus 13% VAT \(NPR " + NUM, vat(D(135)), "observer VAT 1")
claim(r"both displays show NPR " + NUM, D(135) + vat(D(135)), "observer total 1")
claim(r"subtotal is 135 \+ 300 = NPR " + NUM, D(435), "observer subtotal 2")
claim(r"435, VAT NPR " + NUM, vat(D(435)), "observer VAT 2")
claim(r"56\.55, total NPR " + NUM, D(435) + vat(D(435)), "observer total 2")
claim(r"hears the new total, NPR " + NUM, sub + vat(sub), "observer total 3")
# Visibility prose (Program 4.6)
claim(r"2 bathing soaps \(2 × 60 = NPR " + NUM, 2 * D(60), "4.6 soap")
claim(r"5 instant noodles \(5 × 25 = NPR " + NUM, 5 * D(25), "4.6 noodles")
claim(r"so the subtotal is NPR " + NUM + " in 2 lines", 2 * D(60) + 5 * D(25), "4.6 subtotal")
# State machine prose (Program 4.7)
t47 = D(135) + vat(D(135))
claim(r"3 biscuits is 135 \+ 17\.55 = NPR " + NUM, t47, "4.7 total")
m = re.search(r"\(100 < ([\d.]+)\)", MD)
assert m and D(m.group(1)) == t47 and D(100) < t47 <= D(200), "4.7 guard numbers"

print(f"ok: {len(programs)} programs, {len(fragments)} fragment, {len(sketches)} sketches, 2 variants and CS0122 checked; prose numbers match")
