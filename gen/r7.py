"""Rozdział 7: przenikanie ostrosłupa KLMW z graniastosłupem prostym ABCD stojącym na π₁ (analogiczne do W1 zad. 2)."""
from lib import *

S = 3.1
def sc(p): return tuple(v * S for v in p)
K, L, M, Wt = sc((2, 30, 36)), sc((10, 10, 5)), sc((22, 46, 14)), sc((104, 26, 24))
H = 38 * S
A, B, C, D = (sc((x, y, 0)) for x, y in ((36, 54), (60, 74), (84, 40), (56, 8)))
A1, B1, C1, D1 = ((X[0], X[1], H) for X in (A, B, C, D))
PODST = (A, B, C, D)
SCIANY_G = (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"))
V = dict(A=A, B=B, C=C, D=D, K=K, L=L, M=M, W=Wt)

def oblicz():
    gr = Bryla([(A, B, A1), (B, C, B1), (C, D, C1), (D, A, D1), (A, B, C), (A1, B1, C1)], (sum(p[0] for p in PODST)/4, sum(p[1] for p in PODST)/4, H/2))
    sr = tuple(sum(V[k][i] for k in "KLMW")/4 for i in range(3))
    os_ = Bryla([(K, L, Wt), (L, M, Wt), (M, K, Wt), (K, L, M)], sr)
    pkt = []   # (nazwa krawędzi ostrosłupa, ściana graniastosłupa, punkt3d)
    for e in ("KW", "LW", "MW", "KL", "LM", "MK"):
        X, Y = V[e[0]], V[e[1]]
        for u, v in SCIANY_G:
            rr = przec2(xy(X), xy(Y), xy(V[u]), xy(V[v]))
            if rr and 0 <= rr[0] <= 1 and 0 <= rr[1] <= 1:
                q = lerp(X, Y, rr[0])
                ok = 0 < q[2] < H
                kontrola(f"r7: krawędź {e} × ściana {u}{v}: z={q[2]:.1f} {'(w zakresie 0..H)' if ok else '(POZA wysokością)'}")
                if ok: pkt.append((e, u + v, q))
    # krawędzie pionowe graniastosłupa × ściany ostrosłupa
    for nm in "ABCD":
        P0 = V[nm]
        for f in ("KLW", "LMW", "MKW"):
            tri = [xy(V[c]) for c in f]
            if w_wielokacie(xy(P0), tri):
                z = Plaszczyzna(*[V[c] for c in f]).z_w(P0[0], P0[1])
                kontrola(f"r7: krawędź pionowa {nm} nad ścianą {f}: z={z:.1f}")
                if 0 < z < H: pkt.append((nm + nm + "₁", f, (P0[0], P0[1], z)))
    # górna podstawa przecinana?
    for e in ("KW", "LW", "MW"):
        X, Y = V[e[0]], V[e[1]]
        if (X[2] - H) * (Y[2] - H) < 0:
            q = lerp(X, Y, (H - X[2]) / (Y[2] - X[2]))
            assert not w_wielokacie(xy(q), [xy(p) for p in PODST]), "krawędź przebija górną podstawę"
    return gr, os_, pkt

def sciany_ostr(e):
    return {f for f in ("KLW", "LMW", "MKW", "KLM") if set(e) <= set(f)}

def main():
    gr, os_, pkt = oblicz()
    # grupy wg ściany graniastosłupa
    sc_ = sorted({p[1] for p in pkt})
    kontrola(f"r7: ściany graniastosłupa z punktami: {sc_}; punktów: {len(pkt)}")
    # numeracja: najpierw ściana wejścia (bliżej W? — kolejność: KW, LW, MW)
    sr_w = {}
    for p in pkt: sr_w.setdefault(p[1], []).append(p[2])
    WEJ = max(sr_w, key=lambda k: sum(((q[0]-Wt[0])**2+(q[1]-Wt[1])**2)**.5 for q in sr_w[k]) / len(sr_w[k]))
    global WEJSCIE; WEJSCIE = WEJ
    kontrola(f"r7: ściana wejścia (dalej od W): {WEJ}")
    wejscie = [p for p in pkt if p[1] == WEJ]; wyjscie = [p for p in pkt if p[1] != WEJ]
    order = {"KW": 0, "LW": 1, "MW": 2}
    wejscie.sort(key=lambda p: order.get(p[0], 9)); wyjscie.sort(key=lambda p: order.get(p[0], 9))
    num = wejscie + wyjscie
    lacz = []
    for i in range(len(num)):
        for j in range(i+1, len(num)):
            if num[i][1] == num[j][1] and (sciany_ostr(num[i][0]) & sciany_ostr(num[j][0])):
                lacz.append((i, j))
    kontrola(f"r7: odcinki przenikania: {[(i+1, j+1) for i, j in lacz]}")
    rysuj(gr, os_, num, lacz)
    return gr, os_, num, lacz

OB = {"D": ((-26, -6), (8, 10)), "B": ((4, 18), (6, 16)), "A": ((-22, 18), (6, 16)), "C": ((4, 18), (8, 12)), "W": ((-10, -12), (-8, -12)), "L": ((-24, -4), (8, 6)), "K": ((6, -8), (-6, 22))}   # ręczne przesunięcia etykiet: nazwa -> (ob, op)

def rysuj(gr, os_, num, lacz):
    r = Rys(x0=12, ay=150, h=405)
    zas = lambda w, q: gr.zaslania(w, q) or os_.zaslania(w, q)
    G = [(A, B), (B, C), (C, D), (D, A), (A1, B1), (B1, C1), (C1, D1), (D1, A1), (A, A1), (B, B1), (C, C1), (D, D1)]
    O = [(K, L), (L, M), (M, K), (K, Wt), (L, Wt), (M, Wt)]
    KV = 5
    for X, Y in G:
        r.odc(X, Y, do=KV-1)
        r.odc(X, Y, krok=KV, zasl=zas, pomin=os_.wewnatrz)
    for X, Y in O:
        r.odc(X, Y, do=KV-1)
        r.odc(X, Y, krok=KV, zasl=zas, pomin=gr.wewnatrz)
    for nm, q in (("A", A), ("B", B), ("C", C), ("D", D)):
        ob, op = OB.get(nm, ((2, 18), (6, 16)))
        r.pkt(q, nm, ob=ob, op=op, r=2.2)
    for nm, q in (("K", K), ("L", L), ("M", M), ("W", Wt)):
        ob, op = OB.get(nm, ((6, -8), (6, 16)))
        r.pkt(q, nm, ob=ob, op=op)
    # krok 1-2: ściana DA, krok 3: ściana CD
    for i, (e, s_, q) in enumerate(num):
        k1 = 1 if s_ == WEJSCIE else 3
        ob, op = OB.get(str(i+1), ((6, -8), (6, 16)))
        r.pkt(q, str(i+1), krok=k1, rola="kons", rz="p", op=op, r=2.4)
        r.odn(q, k1 + 1 if k1 == 1 else 3)
        r.pkt(q, str(i+1), krok=k1 + 1 if k1 == 1 else 3, rola="kons", rz="b", ob=ob, r=2.4)
    U, V_ = D, A
    r.odc(D, A, krok=1, rola="kons", rz="p", do=1, gr=4)
    r.nap3("p", lerp(D, A, 0.5), (8, 4), "ściana AD = kreska", krok=1, rola="kons", do=1, rozm=14)
    r.odc(C, D, krok=3, rola="kons", rz="p", do=3, gr=4)
    # krok 4: łączenie
    for i, j in lacz:
        r.odc(num[i][2], num[j][2], krok=4, rola="kons", rz="b", do=4)
    # krok 5: wynik z widocznością
    for i, j in lacz:
        r.odc(num[i][2], num[j][2], krok=5, rola="wynik", rz="pb", zasl=zas)
    for k in range(6):
        r.render(k, f"r7-k{k}.svg")
    r.render(99, "r7-calosc.svg")

if __name__ == "__main__":
    gr, os_, num, lacz = main(); zapisz_kontrole("kontrola-r7.txt")
    for i, (e, s_, q) in enumerate(num): print(i+1, e, s_, tuple(round(v, 1) for v in q))
