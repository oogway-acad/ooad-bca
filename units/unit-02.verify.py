"""Verify every C# program, its quoted output and every number in Unit 2.

Usage: python3 unit-02.verify.py [path/to/unit-02.md]   (default: next to this script)

Each ```csharp block "// Program 2.N" is built as a net10.0 console program
(warnings as errors) and run; its real output must equal the ```text block after
"Output:". Program 2.1 says "paste ... from Program 1.1", so ProductDescription
and SalesLineItem are taken from Program 1.1 in unit-01.md (next to this script).
Numbers in the prose are read from the notes and recomputed below.
Needs `dotnet` (SDK 10) on PATH.
"""
import re
import subprocess
import sys
import tempfile
from decimal import Decimal as D, ROUND_HALF_EVEN
from pathlib import Path

HERE = Path(__file__).resolve().parent
MD = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "unit-02.md").read_text(encoding="utf-8")
U1 = (HERE / "unit-01.md").read_text(encoding="utf-8")
CSPROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup>
<OutputType>Exe</OutputType><TargetFramework>net10.0</TargetFramework>
<ImplicitUsings>enable</ImplicitUsings><Nullable>enable</Nullable>
<TreatWarningsAsErrors>true</TreatWarningsAsErrors>
</PropertyGroup></Project>"""
FENCE = re.compile(r"^```(\w+)\n(.*?)^```\n", re.S | re.M)

# --- programs and their quoted output --------------------------------------
blocks = [(m.group(1), m.group(2), m.end()) for m in FENCE.finditer(MD)]
programs = {}
for i, (lang, body, end) in enumerate(blocks):
    if lang != "csharp":
        continue
    m = re.match(r"// Program (2\.\d)", body)
    assert m, "unexpected C# block without '// Program 2.N': " + body[:60]
    nxt = blocks[i + 1] if i + 1 < len(blocks) else None
    assert nxt and nxt[0] == "text" and MD[end:].lstrip().startswith("Output:"), f"Program {m.group(1)} has no output block"
    programs[m.group(1)] = (body, nxt[1])
assert sorted(programs) == ["2.1", "2.2"], sorted(programs)

p11 = next(m.group(2) for m in FENCE.finditer(U1) if m.group(2).startswith("// Program 1.1"))
SUPPORT = p11[p11.index("public class ProductDescription"):p11.index("public class Sale\n")]
for k, (code, out) in programs.items():
    if "from Program 1.1" in code:
        programs[k] = (code + "\n" + SUPPORT, out)

with tempfile.TemporaryDirectory(prefix="ooad-u2-") as tmp:
    root = Path(tmp)
    for k, (code, _) in programs.items():
        d = root / ("P" + k.replace(".", "_"))
        d.mkdir()
        (d / f"{d.name}.csproj").write_text(CSPROJ)
        (d / "Program.cs").write_text(code)
    for k, (_, want) in programs.items():
        d = root / ("P" + k.replace(".", "_"))
        r = subprocess.run(["dotnet", "run", "--nologo"], cwd=d, capture_output=True, text=True, timeout=180)
        assert r.returncode == 0, f"Program {k} failed:\n{r.stdout[-2000:]}{r.stderr[-1000:]}"
        assert r.stdout.rstrip("\n") == want.rstrip("\n"), f"Program {k} output differs:\n{r.stdout}\n---\n{want}"


# --- numbers in the prose ----------------------------------------------------
def claim(pattern, value, what):
    m = re.search(pattern, MD)
    assert m, f"{what}: text not found ({pattern})"
    got = D(m.group(1).replace(",", ""))
    assert got == value, f"{what}: notes say {got}, computed {value}"


vat = lambda x: (x * D("0.13")).quantize(D("0.01"), ROUND_HALF_EVEN)  # C# Math.Round(decimal, 2)

# Program 2.1 prose
noodles, biscuits = 4 * D(25), 2 * D(45)
sub = noodles + biscuits
claim(r"4 noodles \(4 × 25 = NPR (\d+)\)", noodles, "2.1 noodles")
claim(r"2 biscuits \(2 × 45 = NPR (\d+)\)", biscuits, "2.1 biscuits")
claim(r"so the subtotal is NPR (\d+)\.", sub, "2.1 subtotal")
claim(r"VAT is 13% of 190 = NPR (\d+\.\d+)", vat(sub), "2.1 VAT")
claim(r"and the total is NPR (\d+\.\d+)\.", sub + vat(sub), "2.1 total")
claim(r"From NPR 500 the change is NPR (\d+\.\d+)\.", D(500) - sub - vat(sub), "2.1 change")
assert "dashain.Add(catalog.GetProductDescription(1003))" in MD and "register.EnterItem(1001, 4)" in MD and "register.EnterItem(1003, 2)" in MD

# Program 2.2 prose
claim(r"its price is 80% of 110 = NPR (\d+\.\d+)", (D(110) * D("0.80")).quantize(D("0.01")), "2.2 milk")
claim(r"keeps its full NPR (\d+\.\d+)", D(60), "2.2 bread")


# Worked example "Planning the iterations of the Sagarmatha Mart POS"
def plan(inception, length, e=2, c=3, t=1):
    lca = inception + e * length
    ioc = lca + c * length
    return {"LCO": inception, "E1 end": inception + length, "LCA": lca, "IOC": ioc, "release": ioc + t * length}


p3 = plan(1, 3)
claim(r"one week for inception and chooses timeboxed iterations of (\d+) weeks", D(3), "iteration length")
claim(r"E1 \(weeks 2–(\d+)\)", D(p3["E1 end"]), "E1 end")
claim(r"E2 \(weeks 5–(\d+)\)", D(p3["LCA"]), "E2 end")
claim(r"Elaboration ends at 1 \+ 2 × 3 = week (\d+)", D(p3["LCA"]), "LCA week")
claim(r"Construction ends at 7 \+ 3 × 3 = week (\d+)", D(p3["IOC"]), "IOC week")
claim(r"The project ends at 16 \+ 3 = week (\d+)", D(p3["release"]), "release week")
claim(r"working cash sale at the end of week (\d+) \(end of E1\)", D(p3["E1 end"]), "first working sale")
# Try "Shorter iterations" (answer)
p2 = plan(1, 2)
claim(r"Lifecycle Architecture: 1 \+ 2 × 2 = week (\d+)", D(p2["LCA"]), "try LCA")
claim(r"Product Release: 1 \+ 2 × 2 \+ 3 × 2 \+ 1 × 2 = week (\d+)", D(p2["release"]), "try release")
claim(r"The plan is 19 − 13 = (\d+) weeks shorter", D(p3["release"] - p2["release"]), "try difference")

print("unit-02 verify: 2 programs ran with the quoted output; all numbers match")
