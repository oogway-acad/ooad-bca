"""Verify every number and every cross-checked fact in Unit 3.

Usage: python3 unit-03.verify.py [path/to/unit-03.md]   (default: next to this script)

Unit 3 has no C# programs. What it checks, reading every value from the notes:
- every "a × b = c", "a + b = c", "a − b = c" and "13% of a = b" in the text;
- the instance SSD (Figure 3.13): replies recomputed from the item IDs and
  quantities in its EnterItem messages, the catalog, VAT 13% and the cash;
- the generic SSD (Figure 3.11) has exactly the four system events the text names;
- the Handle Returns instance SSD and the EndSale value in the Answers;
- the noun-phrase table of 3.2 agrees with the key of interactive/noun-phrase-finder.html;
- the catalog of interactive/ssd-builder.html agrees with Unit 1's ProductCatalog
  (Program 1.6), and the page's callout sale gives the totals recomputed here.
"""
import re
import sys
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

HERE = Path(__file__).resolve().parent
MD_PATH = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "unit-03.md"
MD = MD_PATH.read_text(encoding="utf-8")
COURSE = HERE.parent
VAT = Decimal("0.13")
D = Decimal
fails = []


def check(ok, what):
    if not ok:
        fails.append(what)


def vat(x):
    return (x * VAT).quantize(D("0.01"), rounding=ROUND_HALF_EVEN)


def section(start, end):
    i = MD.index(start)
    return MD[i:MD.index(end, i)]


# ---- 1. arithmetic written in the prose ---------------------------------
NUM = r"(\d+(?:\.\d+)?)"
n_arith = 0
for a, b, c in re.findall(NUM + r" × " + NUM + r" = (?:NPR )?" + NUM, MD):
    n_arith += 1
    check(D(a) * D(b) == D(c), f"{a} × {b} = {c}")
for a, b, c in re.findall(NUM + r" \+ " + NUM + r" = (?:NPR )?" + NUM, MD):
    n_arith += 1
    check(D(a) + D(b) == D(c), f"{a} + {b} = {c}")
for a, b, c in re.findall(NUM + r" − " + NUM + r" = (?:NPR )?" + NUM, MD):
    n_arith += 1
    check(D(a) - D(b) == D(c), f"{a} − {b} = {c}")
for a, b in re.findall(r"13% of (?:NPR )?" + NUM + r" = (?:NPR )?" + NUM, MD):
    n_arith += 1
    check(vat(D(a)) == D(b), f"13% of {a} = {b}")
check(n_arith >= 8, f"expected at least 8 arithmetic statements, found {n_arith}")

# ---- 2. catalog: Unit 1 Program 1.6 vs the SSD builder page --------------
u1 = (COURSE / "units" / "unit-01.md").read_text(encoding="utf-8")
CAT = {int(i): (d, D(p)) for i, d, p in re.findall(r'\[(\d{4})\] = new\(\1, "([^"]+)", (\d+)m\)', u1)}
check(len(CAT) == 5, f"Unit 1 catalog has {len(CAT)} products, expected 5")
page = (COURSE / "interactive" / "ssd-builder.html").read_text(encoding="utf-8")
PCAT = {int(i): (d, D(p)) for i, d, p in re.findall(r"(\d{4}): \['([^']+)', (\d+)\]", page)}
check(PCAT == CAT, f"ssd-builder catalog {PCAT} differs from Unit 1 {CAT}")


def run_sale(items, cash):
    """Replies the black box gives, as in Figure 3.13 and the SSD builder."""
    out, sub = [], D(0)
    for i, q in items:
        d, p = CAT[i]
        sub += p * q
        out.append(f"{d}, NPR {p:.2f}, total {sub:.2f}")
    total = sub + vat(sub)
    out.append(f"total with taxes {total:.2f}")
    out.append(f"change due {cash - total:.2f}, receipt")
    return sub, total, out


# ---- 3. instance SSD, Figure 3.13 -----------------------------------------
fig = section("%% caption: Figure 3.13", "```")
items = [(int(i), int(q)) for i, q in re.findall(r"EnterItem\((\d+), (\d+)\)", fig)]
cash = D(re.search(r"MakePayment\((\d+(?:\.\d+)?)\)", fig).group(1))
replies = re.findall(r"S-->>Cashier: (.*)", fig)
_, total, want = run_sale(items, cash)
check(replies == want, f"Figure 3.13 replies {replies} != recomputed {want}")
check(items == [(1001, 4), (1002, 3), (1003, 2)] and cash == 500, "Figure 3.13 is not the Unit 1 Program 1.6 sale")
ex = section('title="An instance SSD with real values"', ":::\n")
for line in want:                                   # the example's steps quote each reply too
    check(line in ex, f"example text lacks reply '{line}'")

# Unit 1 Program 1.6 output must agree with the same sale
for label, value in [("Total", total), ("Change", cash - total)]:
    m = re.search(rf"^{label}\s+(\d+\.\d\d)$", u1, re.M)
    check(m and D(m.group(1)) == value, f"Unit 1 Program 1.6 {label} is not {value}")

# ---- 4. generic SSD, Figure 3.11: four system events ----------------------
g = section("%% caption: Figure 3.11", "```")
events = re.findall(r"Cashier->>S: (\w+)\(", g)
check(events == ["MakeNewSale", "EnterItem", "EndSale", "MakePayment"], f"Figure 3.11 events {events}")
check("Figure 3.11 has four system events" in MD, "text no longer says Figure 3.11 has four system events")

# ---- 5. Handle Returns (3.5 try answer) and EndSale (3.6 try answer) ------
ans = MD[MD.index("## Answers"):]
m = re.search(r"EnterReturnItem\((\d+), (\d+)\)` → `Biscuits, NPR ([\d.]+), refund ([\d.]+)`", ans)
check(m is not None, "Handle Returns instance reply not found")
if m:
    i, q, price, refund = int(m.group(1)), int(m.group(2)), D(m.group(3)), D(m.group(4))
    check(CAT[i][1] == price and price * q == refund, "Handle Returns refund line")
    m2 = re.search(r"total refund with VAT ([\d.]+)` \(VAT 13% of ([\d.]+) = ([\d.]+)\)", ans)
    check(m2 is not None and D(m2.group(2)) == refund and D(m2.group(3)) == vat(refund)
          and D(m2.group(1)) == refund + vat(refund), "Handle Returns total refund")
    check(f"MakeRefund({refund + vat(refund):.2f})" in ans, "MakeRefund amount")
m = re.search(r"NPR ([\d.]+): subtotal ([\d.]+) plus VAT ([\d.]+)\.", ans)
check(m is not None and D(m.group(1)) == total and D(m.group(2)) + vat(D(m.group(2))) == D(m.group(1))
      and D(m.group(3)) == vat(D(m.group(2))), "EndSale try answer")

# ---- 6. SSD builder callout sale ------------------------------------------
call = section('{.interactive file="ssd-builder.html"}', ":::")
m = re.search(r"items `([^`]+)` paid with NPR (\d+)", call)
check(m is not None, "callout sale not found")
if m:
    items = [(int(a), int(b)) for a, b in re.findall(r"(\d+) x (\d+)", m.group(1))]
    sub, tot, out = run_sale(items, D(m.group(2)))
    check(f"'total with taxes {tot:.2f}'" in page and f"'change due {D(m.group(2)) - tot:.2f}, receipt'" in page,
          f"ssd-builder selfTest does not test the callout's sale (total {tot}, change {D(m.group(2)) - tot})")
    short = D(re.search(r"Then try paying NPR (\d+)", call).group(1))
    check(short < tot and f"refused: {short:.2f} is less than {tot:.2f}" in page, "callout's short payment")

# ---- 7. noun-phrase table (3.2) vs the noun-phrase finder key -------------
tbl = section("| Noun phrase | Decision | Reason |", "\n\n")
notes_key = {}
for row in tbl.splitlines()[2:]:
    cells = [c.strip() for c in row.strip("|").split("|")]
    dec = cells[1]
    kind = "class" if dec.startswith("Conceptual class") else "attribute" if dec.startswith("Attribute") else "out"
    notes_key[cells[0]] = kind
np = (COURSE / "interactive" / "noun-phrase-finder.html").read_text(encoding="utf-8")
page_key = dict(re.findall(r"^  '([^']+)': \['(class|attribute|out)'", np, re.M))
check(notes_key == page_key, f"noun table {notes_key} != page key {page_key}")
bold = re.findall(r"\*\*([^*]+)\*\*", section("1. **Customer** arrives", "\n\nNow decide"))
check(set(bold) == set(notes_key), f"bold phrases {bold} != table rows {list(notes_key)}")

if fails:
    print("FAILED:\n- " + "\n- ".join(fails))
    sys.exit(1)
print(f"unit-03 verify: all checks passed ({n_arith} arithmetic statements, {len(notes_key)} noun phrases)")
