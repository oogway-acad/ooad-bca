"""Verify every C# program, its quoted output and every number in Unit 1.

Usage: python3 unit-01.verify.py [path/to/unit-01.md]   (default: next to this script)

Each ```csharp block is taken from the notes:
- "// Program 1.N" blocks are built as console programs (net10.0, the
  `dotnet new console` defaults, warnings as errors), run, and their output must
  equal the ```text block after "Output:";
- "// Question N" blocks are run the same way and must print the ```text block
  in that question's answer;
- "// Add to Program 1.N" fragments (Your turn answers) are appended to that
  program together with the usage line the answer gives, run, and must print
  the line the answer quotes;
- any other block (model-answer sketches) must compile as a library.
Programs that say "paste ... from Program 1.1" get ProductDescription and
SalesLineItem from Program 1.1 appended. The interactive page's direct-access
statement is compiled against Program 1.3 with lineItems made public.
Numbers in the prose are read from the notes and recomputed below.
Needs `dotnet` (SDK 10) on PATH.
"""
import re
import subprocess
import sys
import tempfile
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

NOTES = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "unit-01.md"
MD = NOTES.read_text(encoding="utf-8")
CSPROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup>
<OutputType>{out}</OutputType><TargetFramework>net10.0</TargetFramework>
<ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable>
<TreatWarningsAsErrors>true</TreatWarningsAsErrors>
</PropertyGroup></Project>"""


def quoted(pattern, what):
    m = re.search(pattern, MD)
    assert m, f"{what}: text not found ({pattern})"
    return m.group(1)


# fenced blocks in order, with what follows each one
FENCE = re.compile(r"^```(\w+)\n(.*?)^```\n", re.S | re.M)
blocks = [(m.group(1), m.group(2), m.end()) for m in FENCE.finditer(MD)]
programs, questions, fragments, sketches = {}, {}, {}, []
for i, (lang, body, end) in enumerate(blocks):
    if lang != "csharp":
        continue
    if m := re.match(r"// Program (1\.\d)", body):
        nxt = blocks[i + 1] if i + 1 < len(blocks) else None
        assert nxt and nxt[0] == "text" and MD[end:].lstrip().startswith("Output:"), f"Program {m.group(1)} has no output block"
        programs[m.group(1)] = (body, nxt[1])
    elif m := re.match(r"// Question (\d+)", body):
        n = m.group(1)
        ans = re.search(rf"^\*\*Q{n}\.\*\* It prints:\n+```text\n(.*?)^```", MD, re.S | re.M)
        assert ans, f"Question {n}: no ```text answer"
        questions[n] = (body, ans.group(1))
    elif m := re.match(r"// Add to Program (1\.\d)", body):
        fragments[m.group(1)] = body
    else:
        sketches.append(body)
assert sorted(programs) == ["1.1", "1.2", "1.3", "1.4", "1.5", "1.6"], sorted(programs)
assert sorted(questions) == ["7"] and sorted(fragments) == ["1.1", "1.4"] and len(sketches) == 3, \
    (sorted(questions), sorted(fragments), len(sketches))

# ProductDescription and SalesLineItem are printed once, in Program 1.1
p11 = programs["1.1"][0]
SUPPORT = p11[p11.index("public class ProductDescription"):p11.index("public class Sale\n")]
paste = lambda code: code + "\n" + SUPPORT if "from Program 1.1" in code else code
programs = {k: (paste(c), o) for k, (c, o) in programs.items()}
questions = {k: (paste(c), o) for k, (c, o) in questions.items()}

# Your turn answers: insert the usage line the answer gives, expect the line it quotes
use11 = quoted(r"Adding `(Console\.WriteLine\(.*?\);)` after the `Total` line", "1.1 try usage line")
want11 = quoted(r"Program 1\.1 prints `(.*?)`", "1.1 try printed line")
lines = programs["1.1"][0].split("\n")
k = next(i for i, l in enumerate(lines) if l.startswith('Console.WriteLine($"Total'))
code11 = "\n".join(lines[:k + 1] + [use11] + lines[k + 1:]) + "\n" + fragments["1.1"]
use14 = quoted(r"add `(new GiftVoucherPayment\(.*?\),)`", "1.2 try usage line")
want14 = quoted(r"The new line printed is `(.*?)`", "1.2 try printed line")
code14 = programs["1.4"][0].replace("\n];", f"\n    {use14}\n];", 1) + "\n" + fragments["1.4"]
assert use14 in code14

# the interactive page's direct-access statement must compile once lineItems is public
page = (NOTES.parent.parent / "interactive" / "pos-sale-objects.html").read_text(encoding="utf-8")
m = re.search(r"direct: \[[^\n]*\n\s*'(sale\.lineItems[^']*;)", page)
assert m, "page: no direct-access statement in CODE.direct"
stmt = m.group(1)
p13 = programs["1.3"][0]
direct = p13.replace("private readonly List<SalesLineItem> lineItems", "public readonly List<SalesLineItem> lineItems", 1)
direct = direct.replace("\nsale.Complete();", "\nint n = 1, q = -4; var product = soap;\n" + stmt + "\nsale.Complete();", 1)
assert stmt in direct and "public readonly List" in direct

# check 1.2 Q4: Program 1.4 with the first payment changed; first line quoted in the answer
swap = quoted(r"change the first payment to `(new CashPayment\(.*?\))`", "1.2 check 4 change")
want_swap = quoted(r"\n4\. `(Cash: .*?)`\. The object is a `CashPayment`", "1.2 check 4 answer")
code_swap = programs["1.4"][0].replace("new CashPayment(500m, 418.10m)", swap, 1)
assert swap in code_swap

runs = {"P" + k.replace(".", "_"): (c, o) for k, (c, o) in programs.items()}
runs["C1_2_4"] = (code_swap, None)
runs |= {f"Q{k}": (c, o) for k, (c, o) in questions.items()}
runs |= {"T1_1": (code11, None), "T1_4": (code14, None)}
projects = {name: (code, "Exe") for name, (code, _) in runs.items()}
projects["Page"] = (direct, "Exe")
for n, sk in enumerate(sketches, 1):
    projects[f"S{n}"] = (sk + ("\n" + SUPPORT if "SalesLineItem" in sk else ""), "Library")

with tempfile.TemporaryDirectory(prefix="ooad-u1-") as tmp:
    root = Path(tmp)
    for name, (code, kind) in projects.items():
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

    def run(name):
        dll = next((root / name / "bin").rglob(f"{name}.dll"))
        r = subprocess.run(["dotnet", str(dll)], capture_output=True, text=True, timeout=30)
        assert r.returncode == 0, f"{name} crashed: {r.stderr}"
        return r.stdout.rstrip("\n")

    for name, (_, want) in runs.items():
        if want is not None:
            got = run(name)
            assert got == want.rstrip("\n"), f"{name} output differs:\n{got}\n---\n{want}"
    got = run("C1_2_4").split("\n")[0]
    assert got == want_swap, f"1.2 check 4: answer says {want_swap!r}, program prints {got!r}"
    for name, want in (("T1_1", want11), ("T1_4", want14)):
        got = run(name)
        assert want in got.split("\n"), f"{name}: answer says it prints {want!r}, but it prints:\n{got}"

# --- numbers in the prose -------------------------------------------------
D = Decimal
vat = lambda x: (x * D("0.13")).quantize(D("0.01"), ROUND_HALF_EVEN)  # C# Math.Round(decimal, 2)


def claim(pattern, value, what):
    m = re.search(pattern, MD)
    assert m, f"{what}: text not found ({pattern})"
    got = D(m.group(1))
    assert got == value, f"{what}: notes say {got}, computed {value}"


# Worked example "From one requirement to code"
sub = 4 * D(25) + 1 * D(290)
claim(r"Subtotal = 4 × 25 \+ 1 × 290 = NPR (\d+(?:\.\d+)?)", sub, "1.1 subtotal")
claim(r"VAT = 13% of 390 = NPR (\d+(?:\.\d+)?)", vat(sub), "1.1 VAT")
claim(r"Total = 390 \+ 50\.70 = NPR (\d+(?:\.\d+)?)", sub + vat(sub), "1.1 total")
# Try "Add cash payment to the design" (answer)
claim(r"change = 500 − 440\.70 = NPR (\d+(?:\.\d+)?)", D(500) - (sub + vat(sub)), "1.1 try change")
claim(r"prints `Change:   NPR (\d+(?:\.\d+)?)`", D(500) - (sub + vat(sub)), "1.1 try printed change")
# Program 1.3 prose
claim(r"only the 3 soaps \(3 × 60 = NPR (\d+(?:\.\d+)?)\)", 3 * D(60), "1.3 soaps")
# Program 1.5 prose
s5 = 2 * D(150)
claim(r"Two toothpastes cost 2 × 150 = NPR (\d+)", s5, "1.5 subtotal")
claim(r"tax is 13% of 300 = NPR (\d+)", vat(s5), "1.5 tax")
claim(r"so the total is NPR (\d+(?:\.\d+)?)", s5 + vat(s5), "1.5 total")
# Worked example "Tracing Process Sale through the objects"
lines = [4 * D(25), 3 * D(60), 2 * D(45)]
claim(r"Line subtotal 4 × 25 = NPR (\d+(?:\.\d+)?)", lines[0], "1.6 noodles")
claim(r"soap \(3 × 60 = NPR (\d+(?:\.\d+)?)\)", lines[1], "1.6 soap")
claim(r"biscuits \(2 × 45 = NPR (\d+(?:\.\d+)?)\)", lines[2], "1.6 biscuits")
s6 = sum(lines)
claim(r"Subtotal = 100 \+ 180 \+ 90 = NPR (\d+(?:\.\d+)?)", s6, "1.6 subtotal")
claim(r"VAT = 13% of 370 = NPR (\d+(?:\.\d+)?)", vat(s6), "1.6 VAT")
claim(r"total = NPR (\d+(?:\.\d+)?)\. The sale's list", s6 + vat(s6), "1.6 total")
claim(r"change = 500 − 418\.10 = NPR (\d+(?:\.\d+)?)", D(500) - (s6 + vat(s6)), "1.6 change")
# Program 1.4 and the voucher try use the Program 1.6 total
assert (s6 + vat(s6)) == D("418.10") and "new CashPayment(500m, 418.10m)" in MD
claim(r"pays the whole NPR (\d+(?:\.\d+)?) with gift voucher", s6 + vat(s6), "1.2 try amount")

print("unit-01 verify: 6 programs and Q7 ran with the quoted output, both Your turn answers print what they claim, the page statement and 3 sketches compiled, all numbers match")
