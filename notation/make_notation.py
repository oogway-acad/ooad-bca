"""Draw every UML symbol used in the notation tables, and add a Symbol column to those tables.

python3 notation/make_notation.py          # writes notation/svg/*.svg, renders notation/*.png, patches the .md tables
Rendering uses puppeteer from mermaid-cli (render.js). Re-running is safe: tables that already have a Symbol column are skipped.
"""
import math, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
F = 'font-family="Arial, Helvetica, sans-serif"'


# ---------- primitives (SVG strings) ----------
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def T(x, y, s, size=11, anchor="middle", style="", deco=""):
    st = {"i": ' font-style="italic"', "b": ' font-weight="bold"', "bi": ' font-weight="bold" font-style="italic"'}.get(style, "")
    d = f' text-decoration="{deco}"' if deco else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" {F}{st}{d}>{esc(s)}</text>'


def U(x, y, s, size=11, anchor="middle"):
    return T(x, y, s, size, anchor, deco="underline")


def L(x1, y1, x2, y2, dash=False, w_=1.5):
    d = ' stroke-dasharray="5,3"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black" stroke-width="{w_}"{d}/>'


def R(x, y, w, h, rx=0, dash=False, fill="white", sw=1.5):
    d = ' stroke-dasharray="5,3"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="black" stroke-width="{sw}"{d}/>'


def C(x, y, r, fill="white", sw=1.5, dash=False):
    d = ' stroke-dasharray="4,3"' if dash else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="black" stroke-width="{sw}"{d}/>'


def E(x, y, rx, ry, dash=False):
    d = ' stroke-dasharray="5,3"' if dash else ""
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="white" stroke="black" stroke-width="1.5"{d}/>'


def P(pts, fill="white", dash=False, close=True, sw=1.5):
    d = ' stroke-dasharray="5,3"' if dash else ""
    tag = "polygon" if close else "polyline"
    f = fill if close else "none"
    return f'<{tag} points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{f}" stroke="black" stroke-width="{sw}" stroke-linejoin="round"{d}/>'


def PATH(d, dash=False, fill="none", sw=1.5):
    da = ' stroke-dasharray="5,3"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="black" stroke-width="{sw}"{da}/>'


def head(x, y, ang, kind):
    """Arrow decoration with its tip at (x, y), pointing in direction ang. Returns (svg, setback)."""
    c, s = math.cos(ang), math.sin(ang)
    def pt(back, side):
        return (round(x - back * c - side * s, 1), round(y - back * s + side * c, 1))
    if kind == "open":
        return P([pt(10, -5), (x, y), pt(10, 5)], close=False), 0
    if kind == "filled":
        return P([pt(10, -4.5), (x, y), pt(10, 4.5)], fill="black"), 9
    if kind == "tri":
        return P([pt(13, -7), (x, y), pt(13, 7)]), 13
    if kind == "ftri":
        return P([pt(13, -7), (x, y), pt(13, 7)], fill="black"), 13
    if kind in ("diamond", "fdiamond"):
        return P([(x, y), pt(9, -5), pt(18, 0), pt(9, 5)], fill="black" if kind == "fdiamond" else "white"), 18
    if kind == "circplus":
        cx, cy = pt(6, 0)
        return C(cx, cy, 6) + L(*pt(0, 0), *pt(12, 0), w_=1) + L(*pt(6, -6), *pt(6, 6), w_=1), 12
    return "", 0


def A(x1, y1, x2, y2, end="open", start=None, dash=False, label=None, lx=None, ly=None, size=10):
    ang = math.atan2(y2 - y1, x2 - x1)
    h2, b2 = head(x2, y2, ang, end) if end else ("", 0)
    h1, b1 = head(x1, y1, ang + math.pi, start) if start else ("", 0)
    c, s = math.cos(ang), math.sin(ang)
    out = L(x1 + b1 * c, y1 + b1 * s, x2 - b2 * c, y2 - b2 * s, dash) + h1 + h2
    if label:
        out += T(lx if lx is not None else (x1 + x2) / 2, ly if ly is not None else (y1 + y2) / 2 - 5, label, size)
    return out


def box(x, y, w, h, name, size=11, style="", under=False, stereo=None):
    out, cx, cy = R(x, y, w, h), x + w / 2, y + h / 2
    if stereo:
        out += T(cx, cy - 3, stereo, 9)
    ny = cy + (10 if stereo else 4)
    return out + (U(cx, ny, name, size) if under else T(cx, ny, name, size, style=style))


def classbox(x, y, w, name, attrs=(), ops=(), style="b", stereo=None, under=False, lh=13, size=10):
    top = 20 if not stereo else 30
    h = top + (len(attrs) * lh + 6 if attrs else 8) + (len(ops) * lh + 6 if ops else 8)
    out = R(x, y, w, h)
    if stereo:
        out += T(x + w / 2, y + 12, stereo, 9)
    ny = y + top - 6
    out += U(x + w / 2, ny, name, size + 1) if under else T(x + w / 2, ny, name, size + 1, style=style)
    yy = y + top
    out += L(x, yy, x + w, yy, w_=1)
    for i, a in enumerate(attrs):
        out += a if a.startswith("<") else T(x + 5, yy + 12 + i * lh, a, size, "start")
    yy += len(attrs) * lh + 6 if attrs else 8
    out += L(x, yy, x + w, yy, w_=1)
    for i, o in enumerate(ops):
        out += o if o.startswith("<") else T(x + 5, yy + 12 + i * lh, o, size, "start")
    return out


def folder(x, y, w, h, name, stereo=None, tabname=None, size=11):
    out = R(x, y, w * 0.4, 10) + R(x, y + 10, w, h - 10)
    if tabname:
        out += T(x + w * 0.2, y + 8, tabname, 8)
    if stereo:
        out += T(x + w / 2, y + 10 + (h - 10) / 2 - 2, stereo, 9) + T(x + w / 2, y + 10 + (h - 10) / 2 + 11, name, size, style="b")
    elif name:
        out += T(x + w / 2, y + 10 + (h - 10) / 2 + 4, name, size, style="b")
    return out


def cube(x, y, w, h, name=None, stereo=None, d=8):
    out = P([(x, y + d), (x + d, y), (x + w + d, y), (x + w + d, y + h), (x + w, y + h + d), (x, y + h + d)])
    out += R(x, y + d, w, h) + L(x + w, y + d, x + w + d, y, w_=1.2)
    if stereo:
        out += T(x + w / 2, y + d + 14, stereo, 9)
    if name:
        out += T(x + w / 2, y + d + (28 if stereo else h / 2 + 4), name, 10, style="b")
    return out


def comp_icon(x, y):  # small component icon, top-left at x,y
    return R(x + 3, y, 12, 14, sw=1) + R(x, y + 3, 6, 3, sw=1) + R(x, y + 8, 6, 3, sw=1)


def component(x, y, w, h, name, icon=True):
    cx = x + (w - 16) / 2 if icon else x + w / 2
    out = R(x, y, w, h) + T(cx, y + h / 2 - 2, "«component»", 9) + T(cx, y + h / 2 + 11, name, 11, style="b")
    if icon:
        out += comp_icon(x + w - 18, y + 4)
    return out


def doc_icon(x, y):
    return P([(x, y), (x + 8, y), (x + 12, y + 4), (x + 12, y + 15), (x, y + 15)], sw=1) + P([(x + 8, y), (x + 8, y + 4), (x + 12, y + 4)], close=False, sw=1)


def artifact(x, y, w, h, name):
    return R(x, y, w, h) + T(x + w / 2, y + h / 2 - 2, "«artifact»", 9) + T(x + w / 2, y + h / 2 + 11, name, 10) + doc_icon(x + w - 16, y + 4)


def stick(x, y, name=None, s=1.0):  # top of head at y
    out = C(x, y + 6 * s, 6 * s) + L(x, y + 12 * s, x, y + 28 * s) + L(x - 10 * s, y + 18 * s, x + 10 * s, y + 18 * s)
    out += L(x, y + 28 * s, x - 8 * s, y + 40 * s) + L(x, y + 28 * s, x + 8 * s, y + 40 * s)
    if name:
        out += T(x, y + 40 * s + 12, name, 10)
    return out


def note(x, y, w, h, text, size=10):
    k = 8
    return P([(x, y), (x + w - k, y), (x + w, y + k), (x + w, y + h), (x, y + h)]) + P([(x + w - k, y), (x + w - k, y + k), (x + w, y + k)], close=False, sw=1) + T(x + (w - k) / 2, y + h / 2 + 4, text, size)


def frame(x, y, w, h, tag, dash_at=(), guards=()):
    tw = max(28, len(tag) * 6.5 + 12)
    out = R(x, y, w, h, fill="none") + P([(x, y), (x + tw, y), (x + tw, y + 10), (x + tw - 6, y + 16), (x, y + 16)]) + T(x + 4, y + 12, tag, 10, "start", style="b")
    for yy in dash_at:
        out += L(x, yy, x + w, yy, dash=True, w_=1.2)
    for gx, gy, g in guards:
        out += T(gx, gy, g, 9, "start")
    return out


def rrect(x, y, w, h, text=None, size=10, r=10, dash=False):
    return R(x, y, w, h, rx=r, dash=dash) + (T(x + w / 2, y + h / 2 + 4, text, size) if text else "")


def bull(x, y):
    return C(x, y, 9) + C(x, y, 5, fill="black", sw=0)


def lifeline(x, y, name, h=60, w=56, dash=True):
    return L(x, y + 18, x, y + h, dash=dash, w_=1.2) + box(x - w / 2, y, w, 18, name, 10)


def zigzag(x1, y1, x2, y2):  # lightning-bolt arrow
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return P([(x1, y1), (mx + 6, my - 4), (mx - 6, my + 4), (x2, y2)], close=False) + head(x2, y2, math.atan2(y2 - my - 4, x2 - mx + 6), "open")[0]


# ---------- symbols ----------
S = {}   # id -> (width, height, body)


def sym(id_, w=160, h=70):
    def deco(fn):
        S[id_] = (w, h, fn())
        return fn
    return deco


def two(left="A", right="B", y=22, w=46, h=24, W=160):
    return box(4, y, w, h, left, 10) + box(W - 4 - w, y, w, h, right, 10)


# A.1 class
S["cls_class"] = (160, 72, classbox(25, 4, 110, "Sale", ["- date : DateTime"], ["+ GetTotal() : Money"]))
S["cls_abstract"] = (160, 56, classbox(4, 10, 70, "Payment", [], [], style="bi") + T(80, 30, "or", 9) + R(88, 10, 70, 36) + T(123, 25, "Payment", 10, style="b") + T(123, 38, "{abstract}", 9))
S["cls_interface"] = (160, 64, classbox(10, 4, 140, "ITaxCalculator", [], ["+ GetTaxes(s : Sale)"], stereo="«interface»"))
S["cls_attribute"] = (160, 44, R(15, 6, 130, 26) + T(80, 23, "- quantity : Integer", 11))
S["cls_operation"] = (160, 44, R(10, 6, 140, 26) + T(80, 23, "+ GetTotal() : Money", 11))
S["cls_visibility"] = (160, 70, R(30, 4, 100, 62) + T(38, 18, "+ public", 10, "start") + T(38, 32, "- private", 10, "start") + T(38, 46, "# protected", 10, "start") + T(38, 60, "~ package", 10, "start"))
S["cls_static"] = (160, 44, R(15, 6, 130, 26) + U(80, 23, "+ count : Integer", 11))
S["cls_derived"] = (160, 44, R(15, 6, 130, 26) + T(80, 23, "/ total : Money", 11))
S["cls_assoc"] = (160, 56, two("Register", "Sale", w=50) + L(54, 34, 106, 34) + T(76, 26, "Captures", 9) + P([(98, 20), (104, 23), (98, 26)], fill="black", sw=0.5))
S["cls_mult"] = (160, 56, two("Store", "Register", w=50) + L(54, 34, 106, 34) + T(60, 28, "1", 10) + T(96, 28, "1..*", 10))
S["cls_role"] = (160, 56, two("Register", "Sale", w=50) + L(54, 34, 106, 34) + T(104, 48, "currentSale", 9, "end"))
S["cls_nav"] = (160, 56, two("Register", "Sale", w=58) + A(62, 34, 98, 34, "open"))
S["cls_agg"] = (160, 56, two("Promo", "Product", w=58) + A(98, 34, 62, 34, "diamond"))
S["cls_comp"] = (160, 56, two("Sale", "LineItem", w=58) + A(98, 34, 62, 34, "fdiamond"))
S["cls_gen"] = (160, 80, box(45, 4, 70, 22, "Payment", 10, style="i") + box(45, 54, 70, 22, "CashPayment", 9) + A(80, 54, 80, 26, "tri"))
S["cls_real"] = (160, 80, box(25, 4, 110, 22, "«interface» ITax", 9) + box(40, 54, 80, 22, "VatAdapter", 9) + A(80, 54, 80, 26, "tri", dash=True))
S["cls_dep"] = (160, 56, two("Sale", "ITax", w=58) + A(62, 34, 98, 34, "open", dash=True))
S["cls_assocclass"] = (160, 80, two("Sale", "Product", y=4, w=56, h=22) + L(60, 15, 100, 15) + L(80, 15, 80, 46, dash=True, w_=1.2) + box(45, 46, 70, 26, "LineItem", 10))
S["cls_note"] = (160, 56, box(4, 18, 54, 22, "LineItem", 9) + L(58, 29, 74, 29, dash=True, w_=1.2) + note(74, 12, 82, 34, "{quantity >= 1}", 9))

# A.2 object
S["obj_object"] = (160, 56, R(20, 4, 120, 46) + U(80, 18, "sale1043 : Sale", 11) + L(20, 24, 140, 24, w_=1) + T(28, 40, "total = 450", 10, "start"))
S["obj_anon"] = (160, 44, R(45, 8, 70, 26) + U(80, 25, ": Sale", 11))
S["obj_slot"] = (160, 56, R(25, 4, 110, 46) + U(80, 18, "li1 : LineItem", 10) + L(25, 24, 135, 24, w_=1) + T(33, 40, "quantity = 4", 10, "start"))
S["obj_link"] = (160, 48, R(2, 12, 62, 24) + U(33, 28, "s1 : Sale", 9) + R(96, 12, 62, 24) + U(127, 28, "p1 : Pay", 9) + L(64, 24, 96, 24))
S["obj_linkname"] = (160, 52, R(2, 18, 62, 24) + U(33, 34, "r1 : Reg", 9) + R(96, 18, 62, 24) + U(127, 34, "s1 : Sale", 9) + L(64, 30, 96, 30) + T(80, 14, "Captures", 9))
S["obj_nomult"] = (160, 44, R(2, 10, 62, 24) + U(33, 26, "s1 : Sale", 9) + R(96, 10, 62, 24) + U(127, 26, "p1 : Pay", 9) + L(64, 22, 96, 22))

# A.3 package
S["pkg_package"] = (160, 56, folder(40, 4, 80, 46, "Sales"))
S["pkg_contents"] = (160, 72, folder(20, 4, 120, 64, None, tabname="Sales") + box(30, 30, 46, 22, "Sale", 9) + box(84, 30, 46, 22, "Payment", 9))
S["pkg_nesting"] = (160, 60, folder(2, 10, 64, 40, "Domain") + C(72, 34, 6) + L(66, 34, 78, 34, w_=1) + L(72, 28, 72, 40, w_=1) + L(78, 34, 94, 34) + folder(94, 10, 64, 40, "Sales"))
S["pkg_qualified"] = (160, 44, box(30, 8, 100, 28, "Sales::Sale", 11))
S["pkg_dep"] = (160, 56, folder(2, 8, 52, 40, "Sales") + folder(106, 8, 52, 40, "Catalog") + A(54, 32, 106, 32, "open", dash=True))
S["pkg_import"] = (160, 56, folder(2, 8, 52, 40, "Sales") + folder(106, 8, 52, 40, "Catalog") + A(54, 32, 106, 32, "open", dash=True, label="«import»", ly=26, size=8))
S["pkg_access"] = (160, 56, folder(2, 8, 52, 40, "Sales") + folder(106, 8, 52, 40, "Catalog") + A(54, 32, 106, 32, "open", dash=True, label="«access»", ly=26, size=8))
S["pkg_vis"] = (160, 64, folder(30, 4, 100, 56, None, tabname="Sales") + T(42, 34, "+ Sale", 10, "start") + T(42, 50, "- SaleHelper", 10, "start"))

# A.4 component
S["cmp_component"] = (160, 52, component(25, 4, 110, 42, "Sales"))
S["cmp_provided"] = (160, 52, component(4, 6, 90, 40, "Sales") + L(94, 26, 124, 26) + C(130, 26, 6) + T(130, 48, "ISale", 9))
S["cmp_required"] = (160, 52, component(4, 6, 90, 40, "Sales") + L(94, 26, 124, 26) + PATH("M 132 18 A 8 8 0 0 0 132 34") + T(134, 48, "ITax", 9))
S["cmp_assembly"] = (160, 52, R(2, 10, 58, 32) + T(28, 30, "Sales", 10, style="b") + comp_icon(44, 12) + L(60, 26, 80, 26) + PATH("M 88 17 A 9 9 0 0 0 88 35") + C(89, 26, 5) + L(94, 26, 100, 26) + R(100, 10, 58, 32) + T(124, 30, "Tax", 10, style="b") + comp_icon(142, 12))
S["cmp_port"] = (160, 52, component(35, 6, 100, 40, "Sales") + R(29, 20, 12, 12) + T(20, 22, "p", 9))
S["cmp_deleg"] = (160, 70, R(20, 4, 130, 62) + T(78, 16, "«component» Sales", 9) + comp_icon(130, 6) + R(14, 30, 12, 12) + box(80, 26, 60, 22, ": Sale", 9) + A(26, 36, 80, 36, "open"))
S["cmp_dep"] = (160, 52, R(2, 8, 62, 36) + T(28, 34, "Sales", 10, style="b") + comp_icon(46, 10) + R(96, 8, 62, 36) + T(120, 34, "Logging", 9, style="b") + comp_icon(140, 10) + A(64, 26, 96, 26, "open", dash=True))
S["cmp_real"] = (160, 72, R(15, 4, 130, 64) + T(80, 18, "«component» Sales", 9) + comp_icon(125, 7) + box(24, 30, 52, 22, "Sale", 9) + box(84, 30, 52, 22, "Payment", 9))
S["cmp_manifest"] = (160, 52, R(2, 8, 54, 36) + T(29, 24, "«artifact»", 8) + T(29, 37, "Sales.dll", 9) + R(104, 8, 54, 36) + T(123, 34, "Sales", 10, style="b") + comp_icon(140, 10) + A(56, 26, 104, 26, "open", dash=True, label="«manifest»", ly=20, size=8))

# A.5 deployment
S["dep_node"] = (160, 60, cube(40, 4, 80, 44, "Server"))
S["dep_device"] = (160, 60, cube(30, 4, 100, 44, "Counter PC", "«device»"))
S["dep_execenv"] = (160, 96, cube(8, 4, 136, 84) + T(76, 22, "«device» Server", 9) + cube(22, 30, 104, 44, None, d=6) + T(74, 54, "«executionEnvironment»", 8) + T(74, 68, ".NET runtime", 9, style="b"))
S["dep_artifact"] = (160, 52, artifact(30, 6, 100, 40, "Sales.dll"))
S["dep_deploy"] = (160, 86, cube(10, 4, 130, 72) + T(75, 24, "Counter PC", 10, style="b") + R(28, 32, 94, 36) + T(75, 47, "«artifact»", 8) + T(75, 60, "SagarmathaPos.exe", 8))
S["dep_manifest"] = S["cmp_manifest"]
S["dep_path"] = (160, 62, cube(2, 10, 42, 36, "PC") + cube(108, 10, 42, 36, "DB") + L(44, 36, 108, 36) + T(80, 30, "«TCP/IP»", 9))
S["dep_mult"] = (160, 62, cube(2, 10, 42, 36, "PC") + cube(96, 10, 54, 36, "Server") + L(44, 36, 96, 36) + T(58, 30, "5", 10) + T(88, 30, "1", 10))
S["dep_spec"] = (160, 50, R(20, 6, 120, 38) + T(80, 22, "«deployment spec»", 9) + T(80, 36, "appsettings.json", 10))

# A.6 composite structure
S["cs_structured"] = (160, 70, R(10, 4, 140, 62) + T(80, 18, "Register", 11, style="b") + R(30, 28, 100, 28) + T(80, 46, "c : Catalog", 10))
S["cs_part"] = (160, 70, R(10, 4, 140, 62, sw=1) + T(80, 16, "Store", 9) + R(20, 24, 120, 30) + T(80, 43, "regs : Register [1..*]", 9))
S["cs_property"] = (160, 70, R(10, 4, 140, 62, sw=1) + T(80, 16, "Register", 9) + R(20, 24, 120, 30, dash=True) + T(80, 43, "cat : Catalog", 10))
S["cs_port"] = (160, 56, R(20, 6, 110, 44) + T(75, 32, "Register", 11, style="b") + R(124, 22, 12, 12) + T(150, 20, "scan", 9))
S["cs_connector"] = (160, 70, R(4, 4, 152, 62, sw=1) + T(80, 16, "Register", 9) + box(12, 28, 56, 26, "s : Sale", 9) + box(92, 28, 56, 26, "c : Cat", 9) + L(68, 41, 92, 41))
S["cs_ifports"] = (160, 56, R(10, 6, 96, 44) + T(58, 32, "Register", 11, style="b") + R(100, 22, 12, 12) + L(112, 28, 134, 28) + C(140, 28, 6) + T(140, 48, "IScan", 9))
S["cs_collab"] = (160, 64, E(80, 32, 74, 28, dash=True) + T(80, 20, "Process Sale", 10, style="b") + L(16, 26, 144, 26, dash=True, w_=1) + box(28, 34, 50, 16, "r : Register", 8) + box(84, 34, 48, 16, "s : Sale", 8))

# A.7 profile
S["pr_profile"] = (160, 56, folder(30, 4, 100, 48, "POSProfile", stereo="«profile»"))
S["pr_metaclass"] = (160, 50, box(35, 6, 90, 38, "Class", 11, stereo="«metaclass»"))
S["pr_stereotype"] = (160, 70, classbox(30, 4, 100, "Entity", ["table : String"], [], stereo="«stereotype»"))
S["pr_extension"] = (160, 56, box(2, 12, 66, 36, "Entity", 10, stereo="«stereotype»") + box(98, 12, 60, 36, "Class", 10, stereo="«metaclass»") + A(68, 30, 98, 30, "ftri"))
S["pr_tagged"] = (160, 56, R(30, 4, 100, 48) + T(80, 16, "«Entity»", 9) + T(80, 30, "Sale", 11, style="b") + T(80, 45, "{table = Sales}", 9))
S["pr_apply"] = (160, 56, folder(2, 8, 56, 40, "POSModel", size=9) + folder(102, 8, 56, 40, "POSProfile", size=9) + A(58, 32, 102, 32, "open", dash=True, label="«apply»", ly=26, size=8))

# A.8 use case
S["uc_actor"] = (160, 62, stick(80, 2, "Cashier"))
S["uc_usecase"] = (160, 44, E(80, 22, 60, 18) + T(80, 26, "Process Sale", 11))
S["uc_boundary"] = (160, 72, R(20, 4, 120, 64) + T(80, 18, "Sagarmatha POS", 9, style="b") + E(80, 46, 48, 14) + T(80, 50, "Process Sale", 9))
S["uc_assoc"] = (160, 62, stick(20, 2, "Cashier") + L(34, 24, 90, 24) + E(116, 24, 42, 15) + T(116, 28, "Process Sale", 9))
S["uc_include"] = (160, 62, E(38, 18, 36, 14) + T(38, 22, "Process Sale", 8) + E(122, 46, 36, 14) + T(122, 50, "Look Up Item", 8) + A(66, 26, 92, 39, "open", dash=True) + T(104, 24, "«include»", 8))
S["uc_extend"] = (160, 62, E(38, 46, 36, 14) + T(38, 50, "Process Sale", 8) + E(122, 18, 36, 14) + T(122, 22, "Apply Coupon", 8) + A(94, 26, 66, 39, "open", dash=True) + T(98, 50, "«extend»", 8))
S["uc_extpoint"] = (160, 56, E(80, 28, 74, 24) + T(80, 18, "Process Sale", 10, style="b") + L(10, 24, 150, 24, w_=1) + T(80, 37, "extension points", 8, style="i") + T(80, 48, "before payment", 8))
S["uc_gen"] = (160, 62, stick(30, 2, "Supervisor") + stick(130, 2, "Cashier") + A(44, 22, 116, 22, "tri"))

# A.9 activity
S["act_initial"] = (160, 30, C(80, 15, 8, fill="black"))
S["act_final"] = (160, 30, bull(80, 15))
S["act_flowfinal"] = (160, 30, C(80, 15, 9) + L(74, 9, 86, 21) + L(86, 9, 74, 21))
S["act_action"] = (160, 40, rrect(35, 6, 90, 28, "Enter item", 11))
S["act_flow"] = (160, 40, rrect(2, 8, 60, 24, "Enter item", 9) + A(62, 20, 98, 20, "open") + rrect(98, 8, 60, 24, "Pay", 9))
S["act_decision"] = (160, 64, A(10, 32, 62, 32, "open") + P([(80, 18), (94, 32), (80, 46), (66, 32)]) + A(94, 32, 150, 32, "open") + A(80, 46, 80, 62, "open") + T(122, 26, "[found]", 9) + T(104, 58, "[else]", 9))
S["act_merge"] = (160, 64, A(10, 16, 70, 26, "open") + A(10, 48, 70, 38, "open") + P([(80, 18), (94, 32), (80, 46), (66, 32)]) + A(94, 32, 150, 32, "open"))
S["act_fork"] = (160, 64, A(80, 2, 80, 20, "open") + R(30, 21, 100, 5, fill="black", sw=0) + A(45, 26, 45, 60, "open") + A(80, 26, 80, 60, "open") + A(115, 26, 115, 60, "open"))
S["act_join"] = (160, 64, A(45, 2, 45, 36, "open") + A(80, 2, 80, 36, "open") + A(115, 2, 115, 36, "open") + R(30, 37, 100, 5, fill="black", sw=0) + A(80, 42, 80, 62, "open"))
S["act_partition"] = (160, 72, R(4, 4, 152, 64, fill="none") + L(80, 4, 80, 68) + L(4, 20, 156, 20) + T(42, 16, "Cashier", 10, style="b") + T(118, 16, "System", 10, style="b") + rrect(14, 36, 56, 22, "Scan", 9) + A(70, 47, 90, 47, "open") + rrect(90, 36, 56, 22, "Record", 9))
S["act_object"] = (160, 40, rrect(2, 8, 44, 24, "Pay", 9) + A(46, 20, 58, 20) + R(58, 8, 46, 24) + T(81, 24, "Receipt", 9) + A(104, 20, 116, 20) + rrect(116, 8, 42, 24, "Give", 9))
S["act_send"] = (160, 40, P([(20, 6), (120, 6), (138, 20), (120, 34), (20, 34)]) + T(76, 24, "Request approval", 10))
S["act_accept"] = (160, 40, P([(20, 6), (140, 6), (140, 34), (20, 34), (36, 20)]) + T(88, 24, "Approval reply", 10))
S["act_time"] = (160, 56, P([(68, 4), (92, 4), (68, 36), (92, 36)]) + T(80, 50, "every night 10 pm", 9))
S["act_call"] = (160, 40, R(25, 6, 110, 28, rx=10) + T(72, 24, "Process Payment", 10) + L(124, 16, 124, 28, w_=1.2) + L(118, 22, 130, 22, w_=1.2) + L(118, 22, 118, 28, w_=1.2) + L(130, 22, 130, 28, w_=1.2))
S["act_interrupt"] = (160, 64, rrect(4, 4, 100, 56, r=12, dash=True) + rrect(16, 20, 76, 24, "Scan items", 9) + zigzag(104, 20, 150, 50) + T(130, 18, "Cancel", 8))
S["act_exception"] = (160, 56, rrect(2, 6, 64, 24, "Pay", 10) + zigzag(66, 18, 96, 44) + rrect(96, 30, 62, 24, "Show error", 9))

# A.10 state machine
S["st_initial"] = (160, 34, C(40, 17, 7, fill="black") + A(47, 17, 86, 17) + rrect(86, 5, 66, 24, "Idle", 10))
S["st_final"] = (160, 30, bull(80, 15))
S["st_state"] = (160, 40, rrect(25, 6, 110, 28, "AwaitingPayment", 10))
S["st_transition"] = (160, 52, rrect(2, 22, 50, 24, "Open", 9) + A(52, 34, 106, 34, "open") + rrect(106, 22, 52, 24, "Paid", 9) + T(79, 16, "pay [ok] / print", 9))
S["st_self"] = (160, 56, rrect(40, 26, 80, 26, "Open", 10) + PATH("M 66 26 C 60 2, 100 2, 94 26") + head(94, 26, math.atan2(10, -1), "open")[0] + T(130, 14, "enterItem", 9))
S["st_internal"] = (160, 74, R(25, 4, 110, 66, rx=10) + T(80, 18, "Paying", 10, style="b") + L(25, 24, 135, 24, w_=1) + T(32, 38, "entry / show total", 9, "start") + T(32, 51, "do / wait for card", 9, "start") + T(32, 64, "exit / clear screen", 9, "start"))
S["st_composite"] = (160, 72, R(4, 4, 152, 64, rx=10) + T(80, 17, "Active", 10, style="b") + L(4, 22, 156, 22, w_=1) + rrect(14, 34, 50, 22, "Scanning", 8) + A(64, 45, 96, 45) + rrect(96, 34, 50, 22, "Paying", 8))
S["st_orthogonal"] = (160, 80, R(4, 4, 152, 72, rx=10) + T(80, 17, "Printing", 10, style="b") + L(4, 22, 156, 22, w_=1) + rrect(40, 26, 80, 18, "Receipt", 8) + L(4, 50, 156, 50, dash=True, w_=1.2) + rrect(40, 54, 80, 18, "Drawer open", 8))
S["st_choice"] = (160, 64, A(10, 32, 64, 32) + P([(78, 18), (92, 32), (78, 46), (64, 32)]) + A(92, 32, 148, 18) + A(92, 32, 148, 50) + T(126, 14, "[cash]", 8) + T(126, 60, "[card]", 8))
S["st_junction"] = (160, 56, A(10, 12, 73, 27) + A(10, 44, 73, 29) + C(78, 28, 5, fill="black", sw=0) + A(83, 28, 148, 28))
S["st_history"] = (160, 40, C(55, 20, 13) + T(55, 25, "H", 13, style="b") + C(105, 20, 13) + T(105, 25, "H*", 12, style="b"))
S["st_terminate"] = (160, 40, L(66, 6, 94, 34, w_=2.5) + L(94, 6, 66, 34, w_=2.5))
S["st_completion"] = (160, 40, rrect(2, 8, 66, 24, "Printing", 9) + A(68, 20, 98, 20) + rrect(98, 8, 58, 24, "Idle", 9))

# A.11 sequence
S["sq_sd"] = (160, 64, frame(6, 4, 148, 56, "sd Process Sale") + T(80, 44, "(the interaction)", 9))
S["sq_head"] = (160, 66, box(14, 20, 66, 22, ": Sale", 10) + stick(126, 2, "Cashier", 0.9))
S["sq_lifeline"] = (160, 70, lifeline(80, 4, ": Sale", h=66, w=70))
S["sq_activation"] = (160, 70, lifeline(80, 4, ": Sale", h=66, w=70) + R(75, 28, 10, 32))
S["sq_sync"] = (160, 40, A(10, 26, 150, 26, "filled", label="MakePayment(amt)", ly=20))
S["sq_async"] = (160, 40, A(10, 26, 150, 26, "open", label="payment request", ly=20))
S["sq_reply"] = (160, 40, A(150, 26, 10, 26, "open", dash=True, label="balance", ly=20))
S["sq_self"] = (160, 64, L(40, 2, 40, 62, dash=True, w_=1.2) + R(35, 10, 10, 48) + R(40, 26, 10, 22) + P([(45, 16), (70, 16), (70, 30)], close=False) + A(70, 30, 50, 30, "filled") + T(74, 26, "GetBalance()", 9, "start"))
S["sq_create"] = (160, 64, L(20, 2, 20, 62, dash=True, w_=1.2) + A(20, 38, 92, 38, "open", dash=True, label="create(amt)", ly=32, lx=56, size=9) + box(92, 28, 64, 20, ": CashPay", 9) + L(124, 48, 124, 62, dash=True, w_=1.2))
S["sq_destroy"] = (160, 64, lifeline(80, 4, ": Payment", h=50, w=70) + L(72, 46, 88, 62, w_=2.2) + L(88, 46, 72, 62, w_=2.2))
S["sq_found"] = (160, 40, C(14, 24, 5, fill="black", sw=0) + A(19, 24, 110, 24, "filled", label="EnterItem()", ly=18) + L(118, 4, 118, 38, dash=True, w_=1.2))
S["sq_lost"] = (160, 40, L(18, 4, 18, 38, dash=True, w_=1.2) + A(18, 24, 140, 24, "open", label="log(msg)", ly=18) + C(145, 24, 5, fill="black", sw=0))
S["sq_retval"] = (160, 40, A(10, 26, 150, 26, "filled", label="total = GetTotal()", ly=20))
S["sq_collection"] = (160, 40, box(4, 8, 152, 24, "lineItems[i] : SalesLineItem", 10))
S["sq_alt"] = (160, 72, frame(4, 4, 152, 64, "alt", dash_at=[38], guards=[(10, 30, "[cash]"), (10, 52, "[else]")]))
S["sq_opt"] = (160, 52, frame(4, 4, 152, 44, "opt", guards=[(10, 32, "[item found]")]))
S["sq_loop"] = (160, 52, frame(4, 4, 152, 44, "loop", guards=[(10, 32, "[more items]")]))
S["sq_break"] = (160, 52, frame(4, 4, 152, 44, "break", guards=[(10, 32, "[card declined]")]))
S["sq_par"] = (160, 72, frame(4, 4, 152, 64, "par", dash_at=[38], guards=[(10, 32, "print receipt"), (10, 56, "open drawer")]))
S["sq_critical"] = (160, 52, frame(4, 4, 152, 44, "critical", guards=[(10, 34, "update stock")]))
S["sq_ref"] = (160, 52, frame(4, 4, 152, 44, "ref") + T(80, 36, "Process Payment", 11))

# A.12 communication
def cobj(x, y, name, w=56):
    return box(x, y, w, 22, name, 9)
S["cm_object"] = (160, 40, box(40, 8, 80, 24, ": Register", 11))
S["cm_link"] = (160, 40, cobj(2, 10, ": Register", 62) + L(64, 21, 98, 21) + cobj(98, 10, ": Sale", 60))
def cmsg(lbl, size=9):
    return cobj(2, 26, ": Register", 62) + L(64, 37, 98, 37) + cobj(98, 26, ": Sale", 60) + A(68, 28, 94, 28, "filled") + T(80, 18, lbl, size)
S["cm_message"] = (160, 52, cmsg("1: MakeLineItem(d, q)"))
S["cm_first"] = (160, 52, A(4, 37, 80, 37, "filled", label="EnterItem()", ly=28, lx=36, size=9) + cobj(80, 26, ": Register", 76))
S["cm_seq"] = (160, 52, cmsg("1: EndSale()   2: Pay()"))
S["cm_nested"] = (160, 52, cmsg("1.1: GetSubtotal()"))
S["cm_cond"] = (160, 52, cmsg("1 [found]: MakeLineItem()", 8))
S["cm_alt"] = (160, 76, cobj(2, 27, ": Sale", 50) + L(52, 33, 98, 13) + L(52, 43, 98, 63) + cobj(98, 2, ": Cash", 58) + cobj(98, 52, ": Wallet", 58) + A(64, 20, 80, 13, "filled") + A(64, 56, 80, 63, "filled") + T(4, 12, "1a [cash]: Pay()", 8, "start") + T(4, 74, "1b [wallet]: Pay()", 8, "start"))
S["cm_iter"] = (160, 52, cmsg("1 *[i = 1..n]: GetSubtotal()", 8))
S["cm_pariter"] = (160, 52, cmsg("1 *||: Print()"))
S["cm_self"] = (160, 52, cobj(40, 26, ": Sale", 70) + PATH("M 60 26 C 55 4, 95 4, 90 26") + A(98, 18, 112, 18, "filled") + T(128, 12, "1: Recalc()", 9))
S["cm_create"] = (160, 52, cobj(2, 26, ": Sale", 56) + L(58, 37, 92, 37) + box(92, 26, 66, 22, ":Pay {new}", 9) + A(62, 28, 88, 28, "filled") + T(78, 18, "1: create(amt)", 9))

# A.13 interaction overview
S["io_controls"] = (160, 40, C(10, 20, 6, fill="black") + bull(32, 20) + P([(56, 10), (66, 20), (56, 30), (46, 20)]) + P([(84, 10), (94, 20), (84, 30), (74, 20)]) + R(104, 6, 4, 28, fill="black", sw=0) + R(126, 6, 4, 28, fill="black", sw=0) + T(56, 39, "dec/merge", 7) + T(117, 39, "fork / join", 7))
S["io_ref"] = S["sq_ref"]
S["io_inline"] = (160, 72, frame(4, 4, 152, 64, "sd Pay Cash") + L(50, 34, 50, 64, dash=True, w_=1) + box(26, 24, 48, 14, ":Reg", 8) + L(116, 34, 116, 64, dash=True, w_=1) + box(92, 24, 48, 14, ":Sale", 8) + A(50, 50, 116, 50, "filled"))
S["io_flow"] = (160, 44, frame(2, 6, 60, 32, "ref") + T(32, 32, "Scan", 9) + A(62, 22, 98, 22) + frame(98, 6, 60, 32, "ref") + T(128, 32, "Pay", 9))
S["io_guards"] = S["st_choice"]

# A.14 timing
S["tm_lifeline"] = (160, 44, R(2, 6, 156, 32, fill="none") + L(30, 6, 30, 38, w_=1) + T(16, 26, "Sale", 9) + L(36, 26, 150, 26, w_=1.5))
def tm_band(h=60):
    return R(2, 4, 156, h - 8, fill="none") + L(16, 4, 16, h - 4, w_=1) + f'<text x="11" y="{h/2}" font-size="9" {F} text-anchor="middle" transform="rotate(-90 11 {h/2})">Sale</text>'
S["tm_states"] = (160, 64, tm_band(64) + T(22, 18, "Paid", 8, "start") + T(22, 34, "Paying", 8, "start") + T(22, 50, "Open", 8, "start") + L(60, 4, 60, 56, dash=True, w_=0.6))
S["tm_timeline"] = (160, 64, tm_band(64) + T(22, 18, "Paid", 8, "start") + T(22, 34, "Paying", 8, "start") + T(22, 50, "Open", 8, "start") + P([(62, 47), (95, 47), (95, 31), (125, 31), (125, 15), (154, 15)], close=False))
S["tm_value"] = (160, 44, R(2, 6, 156, 32, fill="none") + T(16, 26, "Sale", 8) + P([(34, 22), (40, 14), (80, 14), (86, 22), (80, 30), (40, 30)]) + P([(86, 22), (92, 14), (148, 14), (154, 22), (148, 30), (92, 30)]) + T(62, 25, "Open", 8) + T(120, 25, "Paid", 8))
S["tm_axis"] = (160, 36, L(10, 12, 150, 12) + "".join(L(20 + i * 40, 8, 20 + i * 40, 16, w_=1) + T(20 + i * 40, 30, f"{i*10}", 9) for i in range(4)) + T(150, 30, "s", 9))
S["tm_duration"] = (160, 44, L(30, 28, 30, 40, w_=1) + L(130, 28, 130, 40, w_=1) + A(30, 34, 130, 34, "open", start="open") + T(80, 22, "{0..30 s}", 10))
S["tm_observation"] = (160, 44, L(10, 30, 150, 30, w_=1) + L(80, 22, 80, 38, w_=1.5) + T(80, 16, "t = now", 10))
S["tm_constraint"] = (160, 44, L(10, 30, 150, 30, w_=1) + L(40, 22, 40, 38, w_=1.5) + L(120, 22, 120, 38, w_=1.5) + T(40, 16, "t", 9) + T(80, 16, "{t .. t + 30 s}", 9))
S["tm_message"] = (160, 70, R(2, 4, 156, 28, fill="none") + T(16, 22, "Reg", 8) + R(2, 38, 156, 28, fill="none") + T(16, 56, "Sale", 8) + P([(32, 24), (70, 24), (70, 12), (150, 12)], close=False, sw=1.2) + P([(32, 58), (100, 58), (100, 46), (150, 46)], close=False, sw=1.2) + A(70, 24, 100, 46, "open"))

# Unit 2 things not drawn above
S["u2_activeclass"] = (160, 44, R(30, 8, 100, 28) + L(38, 8, 38, 36, w_=1.2) + L(122, 8, 122, 36, w_=1.2) + T(80, 26, "PrintQueue", 10, style="b"))
S["u2_collab"] = (160, 44, E(80, 22, 66, 18, dash=True) + T(80, 26, "Process Sale", 10))
S["u2_interface"] = (160, 52, box(10, 8, 82, 36, "ITaxCalculator", 9, stereo="«interface»") + T(110, 30, "or", 9) + C(136, 18, 8) + L(136, 26, 136, 38) + T(136, 50, "ITax", 8))


# SSD (Unit 3)
S["ssd_lifelines"] = (160, 74, stick(30, 2, "Cashier", 0.8) + L(30, 50, 30, 72, dash=True, w_=1.2) + box(90, 10, 60, 22, ":System", 10) + L(120, 32, 120, 72, dash=True, w_=1.2))
S["ssd_event"] = (160, 40, A(10, 26, 150, 26, "filled", label="EnterItem(id, qty)", ly=20))
S["ssd_return"] = (160, 40, A(150, 26, 10, 26, "open", dash=True, label="description, total", ly=20))
S["ssd_external"] = (160, 64, box(20, 4, 120, 22, ":AccountingSystem", 10) + L(80, 26, 80, 62, dash=True, w_=1.2))

# ---------- tables: element name -> symbol id ----------
APPENDIX = {
    "A.1": {"Class": "cls_class", "Abstract class": "cls_abstract", "Interface": "cls_interface", "Attribute": "cls_attribute", "Operation": "cls_operation", "Visibility": "cls_visibility", "Static member": "cls_static", "Derived attribute": "cls_derived", "Association": "cls_assoc", "Multiplicity": "cls_mult", "Role name": "cls_role", "Navigability": "cls_nav", "Aggregation": "cls_agg", "Composition": "cls_comp", "Generalization": "cls_gen", "Realization": "cls_real", "Dependency": "cls_dep", "Association class": "cls_assocclass", "Constraint / note": "cls_note"},
    "A.2": {"Object": "obj_object", "Anonymous object": "obj_anon", "Slot (attribute value)": "obj_slot", "Link": "obj_link", "Link name / role": "obj_linkname", "Multiplicity": "obj_nomult"},
    "A.3": {"Package": "pkg_package", "Contents": "pkg_contents", "Nesting": "pkg_nesting", "Qualified name": "pkg_qualified", "Dependency": "pkg_dep", "«import»": "pkg_import", "«access»": "pkg_access", "Element visibility": "pkg_vis"},
    "A.4": {"Component": "cmp_component", "Provided interface": "cmp_provided", "Required interface": "cmp_required", "Assembly connector": "cmp_assembly", "Port": "cmp_port", "Delegation connector": "cmp_deleg", "Dependency": "cmp_dep", "Realization": "cmp_real", "Artifact manifestation": "cmp_manifest"},
    "A.5": {"Node": "dep_node", "Device": "dep_device", "Execution environment": "dep_execenv", "Artifact": "dep_artifact", "Deployment": "dep_deploy", "Manifestation": "dep_manifest", "Communication path": "dep_path", "Multiplicity": "dep_mult", "Deployment specification": "dep_spec"},
    "A.6": {"Structured class": "cs_structured", "Part": "cs_part", "Property (not owned)": "cs_property", "Port": "cs_port", "Connector": "cs_connector", "Interfaces on ports": "cs_ifports", "Collaboration": "cs_collab"},
    "A.7": {"Profile": "pr_profile", "Metaclass": "pr_metaclass", "Stereotype": "pr_stereotype", "Extension": "pr_extension", "Tagged value": "pr_tagged", "Profile application": "pr_apply"},
    "A.8": {"Actor": "uc_actor", "Use case": "uc_usecase", "System boundary (subject)": "uc_boundary", "Association": "uc_assoc", "«include»": "uc_include", "«extend»": "uc_extend", "Extension point": "uc_extpoint", "Generalization": "uc_gen"},
    "A.9": {"Initial node": "act_initial", "Activity final": "act_final", "Flow final": "act_flowfinal", "Action": "act_action", "Control flow": "act_flow", "Decision": "act_decision", "Merge": "act_merge", "Fork": "act_fork", "Join": "act_join", "Partition (swimlane)": "act_partition", "Object node": "act_object", "Send signal": "act_send", "Accept event": "act_accept", "Time event": "act_time", "Call activity": "act_call", "Interruptible region": "act_interrupt", "Exception handler": "act_exception"},
    "A.10": {"Initial pseudostate": "st_initial", "Final state": "st_final", "State": "st_state", "Transition": "st_transition", "Self-transition": "st_self", "Internal activities": "st_internal", "Composite state": "st_composite", "Orthogonal regions": "st_orthogonal", "Choice": "st_choice", "Junction": "st_junction", "History": "st_history", "Terminate": "st_terminate", "Completion transition": "st_completion"},
    "A.11": {"Frame `sd`": "sq_sd", "Lifeline head": "sq_head", "Lifeline": "sq_lifeline", "Activation (execution specification)": "sq_activation", "Synchronous message": "sq_sync", "Asynchronous message": "sq_async", "Reply": "sq_reply", "Self message": "sq_self", "Create message": "sq_create", "Destroy": "sq_destroy", "Found message": "sq_found", "Lost message": "sq_lost", "Return value": "sq_retval", "Collection element": "sq_collection", "`alt`": "sq_alt", "`opt`": "sq_opt", "`loop`": "sq_loop", "`break`": "sq_break", "`par`": "sq_par", "`critical`": "sq_critical", "`ref`": "sq_ref"},
    "A.12": {"Object": "cm_object", "Link": "cm_link", "Message": "cm_message", "First message": "cm_first", "Sequence number": "cm_seq", "Nested (decimal) number": "cm_nested", "Condition": "cm_cond", "Alternative paths": "cm_alt", "Iteration": "cm_iter", "Parallel iteration": "cm_pariter", "Self link": "cm_self", "Create": "cm_create"},
    "A.13": {"Initial, final, decision, merge, fork, join": "io_controls", "Interaction use": "io_ref", "Inline interaction": "io_inline", "Control flow": "io_flow", "Guards": "io_guards"},
    "A.14": {"Lifeline": "tm_lifeline", "State or condition list": "tm_states", "State timeline": "tm_timeline", "Value lifeline (compact form)": "tm_value", "Time axis": "tm_axis", "Duration constraint": "tm_duration", "Time observation": "tm_observation", "Time constraint": "tm_constraint", "Message": "tm_message"},
}
U2_THINGS = {"Class": "cls_class", "Interface": "u2_interface", "Use case": "uc_usecase", "Collaboration": "u2_collab", "Active class": "u2_activeclass", "Component": "cmp_component", "Artifact": "dep_artifact", "Node": "dep_node"}
U2_RELS = {"Association": "cls_assoc", "Aggregation": "cls_agg", "Composition": "cls_comp", "Generalization": "cls_gen", "Realization": "cls_real", "Dependency": "cls_dep"}
U4_SEQ = {"Lifeline box": "sq_head", "Lifeline": "sq_lifeline", "Activation bar (execution specification)": "sq_activation", "Synchronous message": "sq_sync", "Reply (return)": "sq_reply", "Asynchronous message": "sq_async", "Self message": "sq_self", "Create message": "sq_create", "Found message": "sq_found", "Frame (combined fragment)": "sq_alt"}

U3_ACT = {"Initial node": "act_initial", "Action": "act_action", "Control flow": "act_flow", "Decision node": "act_decision", "Merge node": "act_merge", "Fork": "act_fork", "Join": "act_join", "Activity final": "act_final", "Flow final": "act_flowfinal", "Object node": "act_object", "Partition (swimlane)": "act_partition", "Time event": "act_time", "Call activity (rake)": "act_call"}
U4_STATE = {"Initial pseudostate": "st_initial", "State": "st_state", "Final state": "st_final", "Transition": "st_transition", "Self-transition": "st_self", "Internal activities": "st_internal", "Composite state": "st_composite"}

# notations written as prose or bullets: (file, start of the paragraph or list item, [(name, symbol)]); a symbol grid goes after that block
STRIPS = [
    ("unit-02.md", "**Annotational things** explain.", [("Interaction", "sq_sync"), ("State machine", "st_transition"), ("Activity", "act_flow"), ("Package", "pkg_package"), ("Note", "cls_note")]),
    ("unit-02.md", "- An **object** is drawn as", [("Visibility", "cls_visibility"), ("Attribute", "cls_attribute"), ("Operation", "cls_operation"), ("Static member", "cls_static"), ("Abstract class", "cls_abstract"), ("Object", "obj_object")]),
    ("unit-02.md", "- **Specialization**: the same relationship", [("Include", "uc_include"), ("Extend", "uc_extend"), ("Extension point", "uc_extpoint"), ("Generalization (actors)", "uc_gen")]),
    ("unit-03.md", "In a domain model an association is **not**", [("Name and reading direction", "cls_assoc"), ("Multiplicity", "cls_mult"), ("Role name", "cls_role")]),
    ("unit-03.md", "- An **external system** (a bank", [("Actor and system lifelines", "ssd_lifelines"), ("System event", "ssd_event"), ("Return", "ssd_return"), ("Loop frame", "sq_loop"), ("External system", "ssd_external")]),
    ("unit-04.md", "- **Iteration** is shown with an asterisk", [("Object", "cm_object"), ("Link", "cm_link"), ("Message", "cm_message"), ("Nested number", "cm_nested"), ("Condition", "cm_cond"), ("Alternative branches", "cm_alt"), ("Iteration", "cm_iter")]),
    ("unit-04.md", "In UML 2 a component is a rectangle", [("Component", "cmp_component"), ("Provided interface", "cmp_provided"), ("Required interface", "cmp_required"), ("Assembly connector", "cmp_assembly"), ("Port", "cmp_port")]),
    ("unit-04.md", "In a deployment diagram a node is a 3-D box", [("Node", "dep_node"), ("Device", "dep_device"), ("Execution environment", "dep_execenv"), ("Artifact", "dep_artifact"), ("Communication path", "dep_path")]),
]
STRIP_HEAD = "| Notation | Symbol | Notation | Symbol |"


def strip(md, anchor, rows):
    """Add a two-pair symbol grid after the block (paragraph, list or ::: div) that holds `anchor`."""
    lines = md.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(anchor)]
    if len(hits) != 1:
        sys.exit(f"anchor found {len(hits)} times: {anchor!r}")
    i = hits[0]
    in_div = any(lines[j].startswith(":::") and lines[j].strip() != ":::" for j in range(max(0, i - 8), i)) and \
        not any(lines[j].strip() == ":::" for j in range(max(0, i - 8), i))
    while i + 1 < len(lines) and lines[i + 1].strip() and not (in_div and lines[i + 1].strip() == ":::"):
        i += 1
    if in_div:
        i += 1  # past the closing :::
    rest = [l for l in lines[i + 1:i + 4] if l.strip()]
    if rest and rest[0] == STRIP_HEAD:
        return md
    cells = [c for name, sid in rows for c in (name, img(sid, name))]
    cells += [" ", " "] * (len(rows) % 2)
    table = ["", STRIP_HEAD, "|" + "|".join("-" * n for n in [20, 30, 20, 30]) + "|"]
    table += ["| " + " | ".join(cells[k:k + 4]) + " |" for k in range(0, len(cells), 4)]
    return "\n".join(lines[:i + 1] + table + lines[i + 1:])

WIDTH_IN = 1.55  # printed width of every symbol


def img(sid, alt, width=None):
    alt = re.sub(r"[`*\[\]]", "", alt)
    return f"![{alt}](notation/{sid}.png){{width={width or WIDTH_IN}in}}"


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def patch(md, header, mapping, insert_at, seps, width=None):
    """Insert a Symbol column at index insert_at in every table whose header row equals `header`."""
    lines, out, i, used = md.split("\n"), [], 0, set()
    while i < len(lines):
        if lines[i].strip() == header:
            h = cells(lines[i]); h.insert(insert_at, "Symbol")
            out += ["| " + " | ".join(h) + " |", "|" + "|".join("-" * n for n in seps) + "|"]
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                c = cells(lines[i])
                sid = mapping.get(c[0])
                if sid is None:
                    sys.exit(f"no symbol for row {c[0]!r} under {header!r}")
                used.add(c[0])
                c.insert(insert_at, img(sid, c[0], width))
                out.append("| " + " | ".join(c) + " |")
                i += 1
            continue
        out.append(lines[i]); i += 1
    return "\n".join(out), used


def patch_appendix(md):
    parts = re.split(r"(?m)^(?=## A\.\d+ )", md)
    for k, p in enumerate(parts):
        m = re.match(r"## (A\.\d+) ", p)
        if m and "| Element | Drawn as | Meaning |" in p:
            parts[k], used = patch(p, "| Element | Drawn as | Meaning |", APPENDIX[m.group(1)], 1, [19, 27, 27, 27])
            missing = set(APPENDIX[m.group(1)]) - used
            if missing:
                sys.exit(f"{m.group(1)}: mapped but not in table: {missing}")
    return "".join(parts)


def main():
    svgdir = HERE / "svg"; svgdir.mkdir(exist_ok=True)
    for sid, (w, h, body) in S.items():
        (svgdir / f"{sid}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="white"/>{body}</svg>')
    subprocess.run(["node", str(HERE / "render.js"), str(svgdir), str(HERE)], check=True)

    f = ROOT / "appendix" / "appendix-a.md"; md = f.read_text()
    if "| Element | Symbol |" not in md:
        f.write_text(patch_appendix(md))
    f = ROOT / "units" / "unit-02.md"; md = f.read_text()
    if "| Thing | Meaning | Symbol | POS example |" in md:
        md = md.replace("| Thing | Meaning | Symbol | POS example |", "| Thing | Meaning | Drawn as | POS example |")
        md, _ = patch(md, "| Thing | Meaning | Drawn as | POS example |", U2_THINGS, 2, [14, 24, 26, 18, 18])
        md, _ = patch(md, "| Relationship | Meaning | Notation | POS example | Usual C# form |", U2_RELS, 2, [17, 14, 20, 17, 17, 15], width=1.2)
        f.write_text(md)
    f = ROOT / "units" / "unit-04.md"; md = f.read_text()
    if "| Element | Symbol | Drawn as | Meaning |" not in md:
        md, _ = patch(md, "| Element | Drawn as | Meaning |", U4_SEQ, 1, [19, 27, 27, 27])
        f.write_text(md)

    for name, (mapping, seps) in {"unit-03.md": (U3_ACT, [19, 27, 27, 27]), "unit-04.md": (U4_STATE, [19, 27, 27, 27])}.items():
        f = ROOT / "units" / name; md = f.read_text()
        if "| Element | UML symbol | Meaning |" in md:
            md = md.replace("| Element | UML symbol | Meaning |", "| Element | Drawn as | Meaning |")
            md, _ = patch(md, "| Element | Drawn as | Meaning |", mapping, 1, seps)
            f.write_text(md)
    for name, anchor, rows in STRIPS:
        f = ROOT / "units" / name
        f.write_text(strip(f.read_text(), anchor, rows))


if __name__ == "__main__":
    main()
