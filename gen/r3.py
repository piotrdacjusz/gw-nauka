"""Rozdział 3: przebicie prostej l z wielokątem ABCD — W1 zad. 1 z kolokwium (współrzędne z arkusza)."""
from lib import *

AX = 643   # oś x12 na skanie 110 dpi
def T(xpx, ybpx, yppx):   # (x, y_bis_px, y_prim_px) ze skanu → (x, y, z) w jednostkach rysunku
    return ((xpx - 262) * 0.88, (yppx - AX - 112) * 0.88, (AX - ybpx - 48) * 0.88)

A = T(344.5, 511, 797); B = T(486, 570, 792); C = T(548, 435, 868); D = T(441, 411, 893)
def l_w(xpx):
    zb = 491 + (xpx - 273) * (391 - 491) / (630 - 273)
    yp = 822 + (xpx - 302) * (847 - 822) / (620 - 302)
    return T(xpx, zb, yp)
L1, L2 = l_w(268), l_w(632)

def main():
    r = Rys(x0=8, ay=200, h=370)
    for X, Y in ((A, B), (B, C), (C, D), (D, A)):
        r.odc(X, Y)
    r.odc(L1, L2, do=4)
    for q, n, ob, op in ((A, "A", (-24, 4), (-22, -6)), (B, "B", (6, 16), (6, -6)), (C, "C", (7, 6), (7, 16)), (D, "D", (-6, -10), (-4, 18))):
        r.pkt(q, n, ob=ob, op=op)
    r.nap3("b", L2, (-20, -8), "l″"); r.nap3("p", L2, (-16, 18), "l′")
    # krok 1: α″ = l″
    r.odc(L1, L2, krok=1, rola="kons", rz="b", do=1, gr=4)
    r.nap3("b", lerp(L1, L2, 0.3), (-4, -14), "α″ = l″", krok=1, rola="kons", anchor="end")
    # krok 2: 1″ na A″D″, 2″ na D″C″
    pts = []
    for (P1, P2, nm) in ((A, D, "AD"), (D, C, "DC"), (A, B, "AB"), (B, C, "BC")):
        rr = przec2(xz(P1), xz(P2), xz(L1), xz(L2))
        if rr and 0 <= rr[0] <= 1: pts.append((nm, lerp(P1, P2, rr[0]), rr[1]))
    assert [p[0] for p in pts] == ["AD", "DC"], pts
    p1, p2 = pts[0][1], pts[1][1]
    kontrola(f"r3: α″=l″ tnie boki {[p[0] for p in pts]}; 1={tuple(round(v,1) for v in p1)} 2={tuple(round(v,1) for v in p2)}")
    r.pkt(p1, "1", krok=2, rola="kons", rz="b", ob=(6, 20))
    r.pkt(p2, "2", krok=2, rola="kons", rz="b", ob=(-4, 20))
    # krok 3: odnoszące w dół, 1′ 2′, m′
    r.odn(p1, 3); r.odn(p2, 3)
    r.pkt(p1, "1", krok=3, rola="kons", rz="p", op=(-24, 14))
    r.pkt(p2, "2", krok=3, rola="kons", rz="p", op=(6, 16))
    # punkt m′ ∩ l′
    rr = przec2(xy(p1), xy(p2), xy(L1), xy(L2))
    Pm = lerp(p1, p2, rr[0]); Pl = lerp(L1, L2, rr[1])
    m_a, m_b = lerp(p1, p2, min(-0.15, rr[0] - 0.15)), lerp(p1, p2, 1.08)
    r.odc(m_a, m_b, krok=3, rola="kons", rz="p")
    r.nap3("p", lerp(p1, p2, -0.5), (0, 20), "m′", krok=3, rola="kons")
    kontrola(f"r3: m′∩l′: t na 1-2 = {rr[0]:.3f} (poza [0,1] → poza wielokątem), P′={tuple(round(v,1) for v in xy(Pl))}; "
             f"P′ w czworokącie A′B′C′D′: {w_wielokacie(xy(Pl), [xy(q) for q in (A,B,C,D)])}; P′ z konstrukcji == P′ na l: {abs(Pm[0]-Pl[0])<1e-6 and abs(Pm[1]-Pl[1])<1e-6}")
    # krok 4: P′, P″ — poza wielokątem
    r.pkt(Pl, "P", krok=4, rola="wynik", rz="pb", ob=(-6, -12), op=(-6, 22), r=3.4)
    r.odn(Pl, 4)
    r.nap((W/2+20, 352), "P′ leży poza A′B′C′D′ ⇒ brak przebicia", krok=4, rola="wynik", anchor="middle", rozm=15, bold=True)
    # krok 5: widoczność na π₂ — punkty konkurencyjne 1 (na AD) i 3 (na l)
    q3 = lerp(L1, L2, pts[0][2])
    kontrola(f"r3: π₂ konkurencyjne 1 i 3: y(1)={p1[1]:.1f} y(3)={q3[1]:.1f} → bliżej (widoczny): {'l' if q3[1] > p1[1] else 'AD'}")
    assert abs(q3[0]-p1[0]) < 1e-6 and abs(q3[2]-p1[2]) < 1e-6
    r.pkt(q3, "3", krok=5, rola="kons", rz="b", ob=(2, -12))
    r.odn(q3, 5)
    r.pkt(q3, "3", krok=5, rola="kons", rz="p", op=(4, -9))
    # π₁ — konkurencyjne 4 (na AD) i 5 (na l)
    rr = przec2(xy(A), xy(D), xy(L1), xy(L2))
    q4, q5 = lerp(A, D, rr[0]), lerp(L1, L2, rr[1])
    rr2 = przec2(xy(B), xy(C), xy(L1), xy(L2))
    q4b, q5b = lerp(B, C, rr2[0]), lerp(L1, L2, rr2[1])
    kontrola(f"r3: π₁ konkurencyjne 4 (AD) i 5 (l): z(4)={q4[2]:.1f} z(5)={q5[2]:.1f} → wyżej (widoczny): {'l' if q5[2] > q4[2] else 'AD'}; "
             f"kontrola na B′C′: z(BC)={q4b[2]:.1f} z(l)={q5b[2]:.1f} → {'l' if q5b[2] > q4b[2] else 'BC'}")
    assert q3[1] < p1[1] and q5[2] > q4[2] and q5b[2] > q4b[2]
    r.pkt(q4b, "4", krok=6, rola="kons", rz="pb", ob=(8, 10), op=(-24, 18))
    r.pkt(q5b, "5", krok=6, rola="kons", rz="b", ob=(-6, -12))
    r.odn(q4b, 6); r.odn(q5b, 6)
    # wynik: l z widocznością
    t1, t2 = pts[0][2], pts[1][2]
    r.odc(L1, lerp(L1, L2, t1), krok=5, rola="wynik", rz="b")
    r.odc(lerp(L1, L2, t1), lerp(L1, L2, t2), krok=5, rola="wynik", rz="b", przer=True)
    r.odc(lerp(L1, L2, t2), L2, krok=5, rola="wynik", rz="b")
    r.odc(L1, L2, krok=5, rola="dane", rz="p", do=5)
    r.odc(L1, L2, krok=6, rola="wynik", rz="p")
    for k in range(7):
        r.render(k, f"r3-k{k}.svg")
    r.render(99, "r3-calosc.svg")

if __name__ == "__main__":
    main(); zapisz_kontrole("kontrola-r3.txt")
