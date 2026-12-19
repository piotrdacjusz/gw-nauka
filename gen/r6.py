"""Rozdział 6: widoczność prostej l względem trójkąta ABC — punkty konkurencyjne."""
from lib import *

A, B, C = (40, 85, 35), (170, 25, 110), (250, 110, 55)
L1, L2 = (5, 95, 95), (300, 40, 30)

def main():
    tri = Wielokat([A, B, C])
    # punkt przebicia (rozdz. 3) — liczony dokładnie
    pl = tri.pl
    f = lambda t: pl.odl(lerp(L1, L2, t))
    lo, hi = 0.0, 1.0
    for _ in range(80):
        m = (lo+hi)/2
        if f(lo)*f(m) <= 0: hi = m
        else: lo = m
    tP = lo; P = lerp(L1, L2, tP)
    kontrola(f"r6: P={tuple(round(v,2) for v in P)}, w trójkącie (prim): {w_wielokacie(xy(P), [xy(q) for q in (A,B,C)])}")
    r = Rys(x0=8, ay=152, h=318, sk=1.13)
    for X, Y in ((A, B), (B, C), (C, A)): r.odc(X, Y)
    for q, n, ob, op in ((A, "A", (-24, 4), (-24, 4)), (B, "B", (-6, -10), (-6, -9)), (C, "C", (7, 6), (7, 16))):
        r.pkt(q, n, ob=ob, op=op)
    r.odc(L1, L2, do=1, rz="b"); r.odc(L1, L2, do=3, rz="p")
    r.nap3("b", L2, (-14, -10), "l″"); r.nap3("p", L2, (-12, 20), "l′")
    r.pkt(P, "P", rola="dane", ob=(-4, -12), op=(-6, 20), r=3.4); r.odn(P, 0, rola="dane")
    # krok 1: π₂ — przecięcie l″ z bokiem na lewo od P″
    best = None
    for (X, Y, nm) in ((A, B, "AB"), (B, C, "BC"), (C, A, "CA")):
        rr = przec2(xz(X), xz(Y), xz(L1), xz(L2))
        if rr and 0 < rr[0] < 1 and 0 < rr[1] < 1 and nm == "AB": best = (nm, lerp(X, Y, rr[0]), rr[1])
    nm, q1, t2 = best; q2 = lerp(L1, L2, t2)
    widoczny2 = "l" if q2[1] > q1[1] else nm
    kontrola(f"r6: π₂ konkurencyjne 1 (na {nm}) i 2 (na l): y1={q1[1]:.1f}, y2={q2[1]:.1f} → z przodu widać: {widoczny2}")
    r.pkt(q1, "1", krok=1, rola="kons", rz="pb", ob=(-26, 2), op=(-4, -10))
    r.pkt(q2, "2", krok=1, rola="kons", rz="pb", ob=(-4, -12), op=(-4, 24))
    r.nap3("b", q1, (-10, 34), "1″ ≡ 2″", krok=1, rola="kons", rozm=14, do=1)
    r.odn(q1, 1); r.odn(q2, 1)
    # krok 2: widoczność na π₂ z liczenia + zmiana w P″
    zas = lambda w, q: tri.zaslania(w, q)
    r.odc(L1, L2, krok=2, rola="wynik", rz="b", zasl=zas)
    # sprawdzenie zgodności z punktem konkurencyjnym
    assert zas("b", lerp(L1, L2, (t2 + tP)/2)) == (widoczny2 != "l")
    # krok 3: π₁ — przecięcie l′ z bokiem
    best = None
    for (X, Y, nm3) in ((A, B, "AB"), (B, C, "BC"), (C, A, "CA")):
        rr = przec2(xy(X), xy(Y), xy(L1), xy(L2))
        if rr and 0.15 < rr[0] < 0.85 and 0 < rr[1] < 1 and (best is None or abs(rr[1]-tP) > abs(best[2]-tP)): best = (nm3, lerp(X, Y, rr[0]), rr[1])
    nm3, q3, t4 = best; q4 = lerp(L1, L2, t4)
    widoczny1 = "l" if q4[2] > q3[2] else nm3
    kontrola(f"r6: π₁ konkurencyjne 3 (na {nm3}) i 4 (na l): z3={q3[2]:.1f}, z4={q4[2]:.1f} → z góry widać: {widoczny1}")
    lewo, prawo = (t4, tP) if t4 < tP else (tP, t4)
    assert zas("p", lerp(L1, L2, (t4 + tP)/2)) == (widoczny1 != "l")
    r.pkt(q3, "3", krok=3, rola="kons", rz="pb", ob=(8, -6), op=(8, -8))
    r.pkt(q4, "4", krok=3, rola="kons", rz="pb", ob=(8, 18), op=(-8, 22))
    r.odn(q3, 3); r.odn(q4, 3)
    r.odc(L1, L2, krok=4, rola="wynik", rz="p", zasl=zas)
    for k in range(5):
        r.render(k, f"r6-k{k}.svg")
    r.render(99, "r6-calosc.svg")
    return nm, widoczny2, nm3, widoczny1

if __name__ == "__main__":
    print(main()); zapisz_kontrole("kontrola-r6.txt")
