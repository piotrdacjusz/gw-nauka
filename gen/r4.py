"""Rozdział 4: przebicie prostej l z ostrosłupem ABCW (płaszczyzna pionowo rzutująca)."""
from lib import *
A, B, C, Wt = (40, 55, 0), (150, 180, 0), (230, 40, 0), (140, 100, 140)
L1, L2 = (5, 165, 120), (300, 30, 37)

def main():
    os_ = Bryla([(A, B, Wt), (B, C, Wt), (C, A, Wt), (A, B, C)], (140, 92, 35))
    r = Rys(x0=14, ay=166, h=388, sk=1.0)
    G = [(A, B), (B, C), (C, A), (A, Wt), (B, Wt), (C, Wt)]
    KV = 5
    zas = lambda w, q: os_.zaslania(w, q)
    for X, Y in G:
        r.odc(X, Y, do=KV-1); r.odc(X, Y, krok=KV, zasl=zas)
    for q, n, ob, op in ((A, "A", (-8, 18), (-22, 4)), (B, "B", (-4, 18), (6, 16)), (C, "C", (4, 18), (6, 14)), (Wt, "W", (6, -8), (8, -6))):
        r.pkt(q, n, ob=ob, op=op)
    r.odc(L1, L2, do=KV-1)
    r.nap3("b", L1, (0, -10), "l″"); r.nap3("p", L1, (0, 20), "l′")
    r.odc(L1, L2, krok=1, rola="kons", rz="b", do=1, gr=4)
    r.nap3("b", lerp(L1, L2, 0.9), (0, -14), "α″ = l″", krok=1, rola="kons", anchor="middle")
    sec = []
    for X in (A, B, C):
        rr = przec2(xz(X), xz(Wt), xz(L1), xz(L2))
        assert rr and 0 < rr[0] < 1
        sec.append(lerp(X, Wt, rr[0]))
    nz = ["1", "2", "3"]
    offb = [(-20, 16), (-4, -10), (6, 16)]; offp = [(-20, 4), (6, 16), (6, -8)]
    for i, q in enumerate(sec):
        r.pkt(q, nz[i], krok=2, rola="kons", rz="b", ob=offb[i], r=2.4)
        r.odn(q, 3); r.pkt(q, nz[i], krok=3, rola="kons", rz="p", op=offp[i], r=2.4)
    for i in range(3):
        r.odc(sec[i], sec[(i+1) % 3], krok=3, rola="kons", rz="p")
    PQ = []
    for i in range(3):
        q1, q2 = sec[i], sec[(i+1) % 3]
        rr = przec2(xy(q1), xy(q2), xy(L1), xy(L2))
        if rr and 0 <= rr[0] <= 1: PQ.append((rr[1], lerp(q1, q2, rr[0])))
    assert len(PQ) == 2
    PQ.sort(); (tP, P), (tQ, Q) = PQ
    for nm, X, tt in (("P", P, tP), ("Q", Q, tQ)):
        lp = lerp(L1, L2, tt)
        kontrola(f"r4: {nm} z przekroju vs na l: odchyłka {max(abs(u-v) for u, v in zip(X, lp)):.4f}; na powierzchni bryły: min |odl. od ściany| = {min(abs(dot(n, X) - c) for n, c in os_.hs):.4f}")
    r.pkt(P, "P", krok=4, rola="wynik", ob=(-6, -12), op=(-18, 18), r=3.4); r.odn(P, 4)
    r.pkt(Q, "Q", krok=4, rola="wynik", ob=(4, -12), op=(4, 20), r=3.4); r.odn(Q, 4)
    # widoczność: l poza PQ wg zasłaniania, PQ w środku — przerywany
    r.odc(L1, lerp(L1, L2, tP), krok=KV, rola="wynik", zasl=zas)
    r.odc(lerp(L1, L2, tQ), L2, krok=KV, rola="wynik", zasl=zas)
    r.odc(P, Q, krok=KV, rola="wynik", przer=True)
    for k in range(KV+1): r.render(k, f"r4-k{k}.svg")
    r.render(99, "r4-calosc.svg")

if __name__ == "__main__":
    main(); zapisz_kontrole("kontrola-r4.txt")
