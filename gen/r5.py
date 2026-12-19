"""Rozdział 5: przenikanie trójkątów ABC i KLM (zadanie z zajęć 7.11)."""
from lib import *
S = 0.76
A, B, C, K, L, M = (tuple(v * S for v in p) for p in ((0, 115, 218), (163, 208, 38), (360, 27, 174), (40, 82, 87), (200, 204, 238), (326, 93, 40)))

def przez_bok(X, Y):
    pts = []
    for (P1, P2, nm) in ((A, B, "AB"), (B, C, "BC"), (C, A, "CA")):
        rr = przec2(xz(P1), xz(P2), xz(X), xz(Y))
        if rr and 0 <= rr[0] <= 1: pts.append((nm, lerp(P1, P2, rr[0])))
    assert len(pts) == 2, pts
    q1, q2 = pts[0][1], pts[1][1]
    rr = przec2(xy(q1), xy(q2), xy(X), xy(Y))
    return pts, lerp(X, Y, rr[1]), rr[1]

def przedzial(poly, P, Q):
    """parametry t prostej P+t(Q-P) (na prim), dla których punkt jest w wielokącie (wypukłym)"""
    ts = []
    for i in range(len(poly)):
        rr = przec2(xy(poly[i]), xy(poly[(i+1) % len(poly)]), xy(P), xy(Q))
        if rr and -1e-9 <= rr[0] <= 1 + 1e-9: ts.append(rr[1])
    return min(ts), max(ts)

def main():
    abc, klm = Wielokat([A, B, C]), Wielokat([K, L, M])
    al, P, tP = przez_bok(K, L)
    be, Q, tQ = przez_bok(L, M)
    be.sort(key=lambda p: 0 if p[0] == "CA" else 1)
    kontrola(f"r5: α″=K″L″ tnie {[p[0] for p in al]}, β″=L″M″ tnie {[p[0] for p in be]}")
    kontrola(f"r5: P na płaszczyźnie ABC: odl={abc.pl.odl(P):.4f}; Q: odl={abc.pl.odl(Q):.4f}; P na KL t={tP:.3f}, Q na LM t={tQ:.3f} (w [0,1] → na boku)")
    a1, a2 = przedzial([A, B, C], P, Q); b1, b2 = przedzial([K, L, M], P, Q)
    lo, hi = max(a1, b1), min(a2, b2)
    E1, E2 = lerp(P, Q, lo), lerp(P, Q, hi)
    kontrola(f"r5: k w ABC t∈[{a1:.3f},{a2:.3f}], w KLM t∈[{b1:.3f},{b2:.3f}] → wspólny odcinek t∈[{lo:.3f},{hi:.3f}] (P: t=0, Q: t=1)")
    R = E2 if abs(lo) < 1e-6 else E1
    rrR = przec2(xy(B), xy(C), xy(P), xy(Q))
    kontrola(f"r5: koniec R leży na BC: {abs(lerp(B, C, rrR[0])[0]-R[0])<1e-6}, odpowiedź = odcinek PR")
    r = Rys(x0=22, ay=222, h=412)
    KV = 5
    zA = lambda w, q: klm.zaslania(w, q)
    zK = lambda w, q: abc.zaslania(w, q)
    for X, Y in ((A, B), (B, C), (C, A)):
        r.odc(X, Y, do=KV-1); r.odc(X, Y, krok=KV, zasl=zA)
    for X, Y in ((K, L), (L, M), (M, K)):
        r.odc(X, Y, do=KV-1); r.odc(X, Y, krok=KV, zasl=zK)
    lab = dict(A=((4, -6), (-14, 20)), B=((4, 18), (4, 18)), C=((4, -6), (4, -8)), K=((-20, -6), (-20, 4)), L=((4, -8), (4, 18)), M=((4, 18), (4, 18)))
    for q, n in ((A, "A"), (B, "B"), (C, "C"), (K, "K"), (L, "L"), (M, "M")):
        r.pkt(q, n, ob=lab[n][0], op=lab[n][1])
    # krok 1: α″ = K″L″, 1″ 2″
    r.odc(lerp(K, L, -0.15), lerp(K, L, 1.0), krok=1, rola="kons", rz="b", do=1, gr=4)
    r.nap3("b", lerp(K, L, 0.92), (-34, 2), "α″", krok=1, rola="kons")
    for (nm, q), n in zip(al, "12"):
        r.pkt(q, n, krok=1, rola="kons", rz="b", ob=(4, -8), r=2.4)
        r.odn(q, 2); r.pkt(q, n, krok=2, rola="kons", rz="p", op=(4, 16), r=2.4)
    q1, q2 = al[0][1], al[1][1]
    r.odc(lerp(q1, q2, -0.15), lerp(q1, q2, 1.2), krok=2, rola="kons", rz="p")
    r.nap3("p", lerp(q1, q2, 1.2), (2, 4), "m′", krok=2, rola="kons")
    r.pkt(P, "P", krok=2, rola="wynik", ob=(-18, -8), op=(-18, 16), r=3.2); r.odn(P, 2)
    # krok 3: β″ = L″M″, 3″ 4″, n′, Q
    r.odc(L, lerp(L, M, 1.06), krok=3, rola="kons", rz="b", do=3, gr=4)
    r.nap3("b", lerp(L, M, 0.12), (-34, 6), "β″", krok=3, rola="kons")
    for (nm, q), n in zip(be, "34"):
        r.pkt(q, n, krok=3, rola="kons", rz="pb", ob=(4, -8), op=(4, 16), r=2.4); r.odn(q, 3)
    q3, q4 = be[0][1], be[1][1]
    r.odc(lerp(q3, q4, -0.2), lerp(q3, q4, 1.2), krok=3, rola="kons", rz="p")
    r.nap3("p", lerp(q3, q4, -0.2), (-6, -8), "n′", krok=3, rola="kons")
    r.pkt(Q, "Q", krok=3, rola="kons", ob=(4, -8), op=(6, 16), r=3.0); r.odn(Q, 3)
    # krok 4: k = PQ, R
    r.odc(lerp(P, Q, -0.2), lerp(P, Q, 1.25), krok=4, rola="kons", do=4)
    r.nap3("p", lerp(P, Q, 1.25), (2, 4), "k′", krok=4, rola="kons", do=4)
    r.nap3("b", lerp(P, Q, 1.25), (2, 4), "k″", krok=4, rola="kons", do=4)
    r.pkt(R, "R", krok=4, rola="wynik", ob=(6, 14), op=(6, 16), r=3.2); r.odn(R, 4)
    r.odc(P, R, krok=4, rola="wynik", gr=4)
    for k in range(KV+1): r.render(k, f"r5-k{k}.svg")
    r.render(99, "r5-calosc.svg")

if __name__ == "__main__":
    main(); zapisz_kontrole("kontrola-r5.txt")
