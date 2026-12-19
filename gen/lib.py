"""Biblioteka rysunków krokowych GW: rzuty Monge'a liczone z geometrii 3D.
Punkt 3D = (x, y, z): x wzdłuż osi, y = głębokość (prim POD osią, większe y = bliżej obserwatora),
z = wysokość (bis NAD osią). π₁ widzi większe z, π₂ widzi większe y.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "rys")
os.makedirs(OUT, exist_ok=True)
KONTROLA = []

CZ = "#111"          # oś, rozwiązanie końcowe
DS = "#9a9a9a"       # dane zadania (szare, cienkie)
SZ = "#8c8c8c"       # wcześniejsze kroki (szare, trochę grubsze)
AK = "#1e8a4c"       # bieżący krok (zielony)
WY = "#111"          # wynik na rysunku końcowym
KONIEC = 99
ODN = "#a8a8a8"
FONT = 16
W = 360


def sub(a, b): return tuple(p - q for p, q in zip(a, b))
def add(a, b): return tuple(p + q for p, q in zip(a, b))
def mul(a, k): return tuple(p * k for p in a)
def lerp(a, b, t): return add(a, mul(sub(b, a), t))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(p*q for p, q in zip(a, b))


def przec2(p1, p2, p3, p4):
    """przecięcie prostej p1p2 z prostą p3p4 w 2D → (t na p1p2, u na p3p4) albo None"""
    d = (p2[0]-p1[0])*(p4[1]-p3[1]) - (p2[1]-p1[1])*(p4[0]-p3[0])
    if abs(d) < 1e-12: return None
    t = ((p3[0]-p1[0])*(p4[1]-p3[1]) - (p3[1]-p1[1])*(p4[0]-p3[0])) / d
    u = ((p3[0]-p1[0])*(p2[1]-p1[1]) - (p3[1]-p1[1])*(p2[0]-p1[0])) / d
    return t, u


def xy(p): return (p[0], p[1])
def xz(p): return (p[0], p[2])


def w_wielokacie(p, poly):
    c, n = False, len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i+1) % n]
        if (a[1] > p[1]) != (b[1] > p[1]):
            x = a[0] + (p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1])
            if p[0] < x: c = not c
    return c


class Plaszczyzna:
    def __init__(s, a, b, c):
        s.n = cross(sub(b, a), sub(c, a)); s.d = dot(s.n, a)
    def z_w(s, x, y): return (s.d - s.n[0]*x - s.n[1]*y) / s.n[2]
    def y_w(s, x, z): return (s.d - s.n[0]*x - s.n[2]*z) / s.n[1]
    def odl(s, p): return (dot(s.n, p) - s.d) / dot(s.n, s.n) ** 0.5


# ---------- zasłanianie ----------
KIER = {"p": (0, 0, 1), "b": (0, 1, 0)}   # promień od punktu do obserwatora


class Wielokat:
    """płaska figura zasłaniająca (wypukła lub nie), wierzchołki 3D"""
    def __init__(s, pts):
        s.pts = pts; s.pl = Plaszczyzna(*pts[:3])
    def zaslania(s, w, q, eps=0.05):
        if w == "p":
            if not w_wielokacie(xy(q), [xy(p) for p in s.pts]): return False
            return s.pl.z_w(q[0], q[1]) > q[2] + eps
        if not w_wielokacie(xz(q), [xz(p) for p in s.pts]): return False
        return s.pl.y_w(q[0], q[2]) > q[1] + eps
    def wewnatrz(s, q): return False


class Bryla:
    """bryła wypukła jako półprzestrzenie n·x <= c (z punktu wewnętrznego)"""
    def __init__(s, sciany, srodek):
        s.hs = []
        for a, b, c in sciany:
            n = cross(sub(b, a), sub(c, a)); d = dot(n, a)
            if dot(n, srodek) > d: n, d = mul(n, -1), -d
            L = dot(n, n) ** 0.5
            s.hs.append((mul(n, 1/L), d/L))
    def wewnatrz(s, q, eps=0.3):
        return all(dot(n, q) < c - eps for n, c in s.hs)
    def zaslania(s, w, q, eps=0.3):
        d = KIER[w]; lo, hi = 1e-6, 1e9
        for n, c in s.hs:
            nd, nq = dot(n, d), dot(n, q)
            cc = c - eps
            if abs(nd) < 1e-12:
                if nq >= cc: return False
            elif nd > 0: hi = min(hi, (cc - nq) / nd)
            else: lo = max(lo, (cc - nq) / nd)
        return hi - lo > 1e-3


# ---------- rysunek krokowy ----------
class Rys:
    def __init__(s, x0, ay, h, sk=1.0, tytul=None):
        s.x0, s.ay, s.h, s.sk, s.el = x0, ay, h, sk, []
        s.tytul = tytul
    def b(s, p): return (s.x0 + s.sk*p[0], s.ay - s.sk*p[2])
    def p(s, p): return (s.x0 + s.sk*p[0], s.ay + s.sk*p[1])
    def f(s, w): return s.p if w == "p" else s.b

    # elementy: krok (od), do (włącznie albo None), rola: dane / kons / wynik
    def odc(s, a, b, krok=0, rola="dane", rz="pb", do=None, zasl=None, przer=False, gr=None, pomin=None):
        s.el.append(dict(t="odc", a=a, b=b, krok=krok, do=do, rola=rola, rz=rz, zasl=zasl, przer=przer, gr=gr, pomin=pomin))
    def odn(s, q, krok, do=None, rola="kons"):
        s.el.append(dict(t="odn", q=q, krok=krok, do=do, rola=rola))
    def pkt(s, q, nap, krok=0, rola="dane", rz="pb", ob=(5, -6), op=(5, 16), do=None, r=2.8):
        s.el.append(dict(t="pkt", q=q, nap=nap, krok=krok, do=do, rola=rola, rz=rz, ob=ob, op=op, r=r))
    def nap(s, xy_, txt, krok=0, rola="dane", do=None, anchor="start", rozm=FONT, bold=False):
        s.el.append(dict(t="nap", xy=xy_, txt=txt, krok=krok, do=do, rola=rola, anchor=anchor, rozm=rozm, bold=bold))
    def nap3(s, w, q, d, txt, krok=0, rola="dane", do=None, anchor="start", rozm=FONT, bold=False):
        x, y = s.f(w)(q)
        s.nap((x + d[0], y + d[1]), txt, krok, rola, do, anchor, rozm, bold)

    def raw(s, fn, krok=0, rola="kons", do=None):
        """fn(rys, kolor) -> str svg"""
        s.el.append(dict(t="raw", fn=fn, krok=krok, do=do, rola=rola))

    def kolor(s, e, k):
        if k == KONIEC:   # rozwiązanie: dane i wynik czarne, konstrukcja cienka szara
            return CZ if e["rola"] in ("dane", "wynik") else DS
        if e["rola"] == "dane": return DS
        return AK if e["krok"] == k else SZ

    def _line(s, out, a, b, kol, gr, przer):
        da = ' stroke-dasharray="7 5"' if przer else ''
        out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{kol}" stroke-width="{gr}"{da} stroke-linecap="round"/>')

    def _odc(s, out, e, k):
        kol = s.kolor(e, k)
        biez = e["krok"] == k
        if k == KONIEC:
            gr = e["gr"] or {"dane": 1.8, "wynik": 3.0}.get(e["rola"], 1.0)
        elif e["rola"] == "dane": gr = 1.4
        else: gr = e["gr"] or (2.6 if biez else 2.0)
        for w in e["rz"]:
            f = s.f(w)
            if e["zasl"] is None and e["pomin"] is None:
                s._line(out, f(e["a"]), f(e["b"]), kol, gr if not e["przer"] else min(gr, 1.6), e["przer"]); continue
            n = 300; stany = []
            for i in range(n):
                q = lerp(e["a"], e["b"], (i + .5) / n)
                if e["pomin"] and e["pomin"](q): st = "x"
                elif e["zasl"] and e["zasl"](w, q): st = "h"
                else: st = "v"
                stany.append(st)
            i = 0
            while i < n:
                j = i
                while j < n and stany[j] == stany[i]: j += 1
                if stany[i] != "x":
                    hid = stany[i] == "h"
                    s._line(out, f(lerp(e["a"], e["b"], i/n)), f(lerp(e["a"], e["b"], j/n)), kol, min(gr, 1.6) if hid else gr, hid)
                i = j

    def render(s, k, nazwa, opis_x12=True):
        out = []
        out.append(f'<rect width="{W}" height="{s.h}" fill="#fff"/>')
        out.append(f'<line x1="2" y1="{s.ay}" x2="{W-2}" y2="{s.ay}" stroke="{CZ}" stroke-width="1.4"/>')
        out.append(f'<text x="4" y="{s.ay-6}" font-size="{FONT}" fill="{CZ}">x₁₂</text>')
        out.append(f'<text x="4" y="16" font-size="14" fill="#888">π₂</text>')
        out.append(f'<text x="4" y="{s.h-6}" font-size="14" fill="#888">π₁</text>')
        akt = [e for e in s.el if e["krok"] <= k and (e["do"] is None or k <= e["do"])]
        # kolejność: odnoszące, linie (szare, czarne, akcent, wynik), punkty, napisy
        def waga(e):
            base = {"odn": 0, "odc": 1, "raw": 2, "pkt": 3, "nap": 4}[e["t"]]
            kol = s.kolor(e, k)
            return (base, {DS: 0, SZ: 1, CZ: 2, AK: 3}.get(kol, 1))
        for e in sorted(akt, key=waga):
            kol = s.kolor(e, k)
            if e["t"] == "odn":
                a, b = s.b(e["q"]), s.p(e["q"])
                c = AK if (e["krok"] == k and e["rola"] != "dane") else ODN
                out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{1.0 if c == AK else 0.7}" stroke-dasharray="{"" if e["krok"]==k else ""}"/>')
            elif e["t"] == "odc":
                s._odc(out, e, k)
            elif e["t"] == "raw":
                out.append(e["fn"](s, kol))
            elif e["t"] == "pkt":
                bold = ' font-weight="bold"' if (e["krok"] == k and e["rola"] != "dane") or (k == KONIEC and e["rola"] == "wynik") else ''
                for w in e["rz"]:
                    q = s.f(w)(e["q"]); o = e["ob"] if w == "b" else e["op"]
                    sym = "″" if w == "b" else "′"
                    out.append(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{e["r"]}" fill="{kol}"/>')
                    out.append(f'<text x="{q[0]+o[0]:.1f}" y="{q[1]+o[1]:.1f}" font-size="{FONT}" fill="{kol}"{bold} paint-order="stroke" stroke="#fff" stroke-width="3">{etyk(e["nap"], sym)}</text>')
            elif e["t"] == "nap":
                fw = ' font-weight="bold"' if e["bold"] or e["krok"] == k and e["rola"] != "dane" else ''
                out.append(f'<text x="{e["xy"][0]:.1f}" y="{e["xy"][1]:.1f}" font-size="{e["rozm"]}" fill="{kol}" text-anchor="{e["anchor"]}"{fw} paint-order="stroke" stroke="#fff" stroke-width="3">{e["txt"]}</text>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {s.h}" font-family="Helvetica, Arial, sans-serif">'
               + "".join(out) + "</svg>")
        open(os.path.join(OUT, nazwa), "w").write(svg)
        return nazwa


def etyk(nap, sym):
    if "₁" in nap:
        return nap.replace("₁", "") + f'<tspan font-size="12" dy="4">1</tspan><tspan dy="-4">{sym}</tspan>'
    return nap + sym


def kontrola(txt):
    KONTROLA.append(txt); print(txt)


def zapisz_kontrole(nazwa="kontrola.txt"):
    open(os.path.join(OUT, nazwa), "w").write("\n".join(KONTROLA) + "\n")
