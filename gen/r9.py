"""Rozdział 9: kolokwium 20.12, wariant 2 — cztery zadania z arkusza + zadania analogiczne.
Współrzędne wzięte wprost z wektorów PDF (jednostka 0,12 pt; 23,62 jednostki = 1 mm), liczone w mm."""
import math
from lib import *

MM = 25.4 / 72 * 0.12          # mm na jednostkę PDF


def T(ax, x0):
    """(x, y_bis, y_prim) w jednostkach PDF → (x, y, z) w mm; ax = y osi x₁₂ na stronie, x0 = początek x"""
    return lambda xu, zb, yp: ((xu - x0) * MM, (ax - yp) * MM, (zb - ax) * MM)


def obrot(c, p, kat):
    """obrót punktu p (2D) wokół c o kąt (rad, przeciwnie do wskazówek w układzie x, y)"""
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(kat) - dy * math.sin(kat), c[1] + dx * math.sin(kat) + dy * math.cos(kat))


def luk(srodek3, a3, b3, w):
    """łuk obrotu na rzucie w ('p' albo 'b') od a do b, o środku srodek (krótszą drogą)"""
    def fn(rys, kol):
        f = rys.f(w)
        c, p0, p1 = f(srodek3), f(a3), f(b3)
        R = math.dist(c, p0)
        a0 = math.atan2(p0[1] - c[1], p0[0] - c[0]); a1 = math.atan2(p1[1] - c[1], p1[0] - c[0])
        sweep = 1 if (a1 - a0) % (2 * math.pi) < math.pi else 0
        return (f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{R:.1f},{R:.1f} 0 0 {sweep} {p1[0]:.1f},{p1[1]:.1f}" '
                f'fill="none" stroke="{kol}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    return fn


# ---------------- Zadanie 3: długość odcinka AB (oś ⊥ π₂ przez B, jak na zajęciach 6.12) ----------------
def dlugosc(A, B, nazwa, sk, x0, ay, h, lab=None, kroki=True, sufiks=""):
    lab = lab or {}
    r = Rys(x0=x0, ay=ay, h=h, sk=sk)
    rb = math.hypot(A[0] - B[0], A[2] - B[2])
    strona = -1 if A[0] < B[0] else 1
    A1 = (B[0] + strona * rb, A[1], B[2])
    L, L1 = math.dist(A, B), math.dist(A1, B)
    kontrola(f"{nazwa}: |AB| 3D = {L:.2f} mm; |A₁′B′| = {L1:.2f} mm; |A″B″| = {rb:.2f}; "
             f"trójkąt różnicowy √(|A″B″|² + Δy²) = {math.hypot(rb, A[1]-B[1]):.2f}; Δy = {abs(A[1]-B[1]):.2f}, Δz = {abs(A[2]-B[2]):.2f}")
    assert abs(L - L1) < 1e-9
    r.odc(A, B)
    r.pkt(A, "A", ob=lab.get("Ab", (-22, 4)), op=lab.get("Ap", (-22, 4)))
    r.pkt(B, "B", ob=lab.get("Bb", (6, -8)), op=lab.get("Bp", (8, 16)))
    r.odn(A, 0, rola="dane"); r.odn(B, 0, rola="dane")
    # krok 1: oś l ⊥ π₂ przez B
    r.odc((B[0], 0, B[2]), (B[0], max(A[1], B[1]) + 6, B[2]), krok=1, rola="kons", rz="p", gr=1.6)
    r.nap3("b", B, (8, 20), "l″ ≡ B″", krok=1, rola="kons", rozm=14)
    r.nap3("p", (B[0], 4, 0), (6, 12), "l′", krok=1, rola="kons")
    # krok 2: łuk A″ → A₁″ (A₁″B″ ∥ x₁₂)
    r.raw(luk(B, A, A1, "b"), krok=2)
    r.odc(A1, B, krok=2, rola="kons", rz="b")
    r.pkt(A1, "A₁", krok=2, rola="kons", rz="b", ob=lab.get("A1b", (-8, -10)))
    r.nap3("b", lerp(A, A1, 0.5), (-22, 2), "ω", krok=2, rola="kons", rozm=18)
    # krok 3: A₁′ — głębokość bez zmian (ε ∥ π₂, ślad ε′ ∥ x₁₂)
    e0, e1 = (min(A[0], A1[0]) - 10, A[1], 0), (max(A[0], A1[0]) + 10, A[1], 0)
    r.odc(e0, e1, krok=3, rola="kons", rz="p", przer=True, gr=1.2)
    r.nap3("p", e0, (-4, -8), "ε′", krok=3, rola="kons", rozm=14)
    r.odn(A1, 3)
    r.pkt(A1, "A₁", krok=3, rola="kons", rz="p", op=lab.get("A1p", (-10, 20)))
    # krok 4: prawdziwa długość na π₁
    r.odc(A1, B, krok=4, rola="wynik", rz="p", gr=4)
    r.nap3("p", lerp(A1, B, 0.55), lab.get("wyn", (6, 26)), f"|AB| = {L:.1f} mm", krok=4, rola="wynik", bold=True)
    if kroki:
        for k in range(5): r.render(k, f"{nazwa}-k{k}.svg")
    r.render(99, f"{nazwa}-calosc{sufiks}.svg")
    return L


def z3():
    t = T(3507, 1900)
    A, B = t(1900, 4613, 2679), t(3254, 5065, 2178)
    return dlugosc(A, B, "r9-z3", sk=4.2, x0=70, ay=300, h=580, lab=dict(Ab=(-24, 6), Ap=(8, -8), A1p=(-14, 22), wyn=(-30, 44)))


def z3_analog():
    A, B = (0, 14, 22), (48, 40, 52)
    return dlugosc(A, B, "r9-z3a", sk=4.4, x0=80, ay=260, h=500, kroki=False, lab=dict(wyn=(-30, 40)))


# ---------------- Zadanie 4: wielkość trójkąta w płaszczyźnie ⊥ π₁ ----------------
def trojkat(A, B, C, nazwa, sk, x0, ay, h, lab=None, kroki=True):
    lab = lab or {}
    r = Rys(x0=x0, ay=ay, h=h, sk=sk)
    # kontrola współliniowości primów
    cr = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
    kontrola(f"{nazwa}: A′B′C′ współliniowe? iloczyn wektorowy / (|AB′|·|AC′|) = {cr / (math.dist(xy(A), xy(B)) * math.dist(xy(A), xy(C))):.4f}")
    kat = -math.atan2(C[1] - A[1], C[0] - A[0])      # obrót wokół osi pionowej przez A: A′C′ → ∥ x₁₂
    B1 = (*obrot(xy(A), xy(B), kat), B[2]); C1 = (*obrot(xy(A), xy(C), kat), C[2])
    boki3 = [math.dist(A, B), math.dist(B, C), math.dist(C, A)]
    boki2 = [math.dist(xz(A), xz(B1)), math.dist(xz(B1), xz(C1)), math.dist(xz(C1), xz(A))]
    pole = 0.5 * math.sqrt(sum(v*v for v in cross(sub(B, A), sub(C, A))))
    kontrola(f"{nazwa}: kąt obrotu ω = {math.degrees(kat):.1f}°; B₁′, C₁′ na poziomej przez A′: y = {B1[1]:.3f}, {C1[1]:.3f} (A: {A[1]:.3f})")
    kontrola(f"{nazwa}: boki 3D AB, BC, CA = {', '.join(f'{v:.2f}' for v in boki3)} mm; na A″B₁″C₁″ = {', '.join(f'{v:.2f}' for v in boki2)} mm; pole = {pole:.1f} mm²")
    assert all(abs(p - q) < 0.05 for p, q in zip(boki3, boki2)), (boki3, boki2)
    for X, Y in ((A, B), (B, C), (C, A)):
        r.odc(X, Y)
    for q, n in ((A, "A"), (B, "B"), (C, "C")):
        ob, op = lab.get(n, ((-20, -6), (-6, -10)))
        r.pkt(q, n, ob=ob, op=op)
        r.odn(q, 0, rola="dane")
    # krok 1: α′ = kreska A′C′
    r.odc(lerp(A, C, -0.12), lerp(A, C, 1.12), krok=1, rola="kons", rz="p", do=1, gr=4)
    r.nap3("p", lerp(A, C, 1.12), (4, 14), "α′", krok=1, rola="kons", do=1)
    # krok 2: oś pionowa przez A
    r.odc((A[0], A[1], 0), (A[0], A[1], max(A[2], B[2], C[2]) + 12), krok=2, rola="kons", rz="b", gr=1.6)
    r.nap3("b", (A[0], A[1], max(A[2], B[2], C[2]) + 12), (6, 4), "l″", krok=2, rola="kons")
    r.nap3("p", A, lab.get("l", (-46, 26)), "l′ ≡ A′", krok=2, rola="kons", rozm=14)
    # krok 3: obrót na π₁
    r.raw(luk(A, C, C1, "p"), krok=3); r.raw(luk(A, B, B1, "p"), krok=3)
    r.odc(A, C1, krok=3, rola="kons", rz="p")
    r.pkt(B1, "B₁", krok=3, rola="kons", rz="p", op=lab.get("B1p", (-6, 20)))
    r.pkt(C1, "C₁", krok=3, rola="kons", rz="p", op=lab.get("C1p", (4, 20)))
    r.nap3("p", lerp(C, C1, 0.5), (8, 4), "ω", krok=3, rola="kons", rozm=18)
    # krok 4: wysokości bez zmian
    for P, P1, n in ((B, B1, "B₁"), (C, C1, "C₁")):
        r.odc(P, P1, krok=4, rola="kons", rz="b", przer=True, gr=1.2)
        r.odn(P1, 4)
        r.pkt(P1, n, krok=4, rola="kons", rz="b", ob=lab.get(n + "b", (6, -8)))
    # krok 5: trójkąt w prawdziwej wielkości
    for X, Y in ((A, B1), (B1, C1), (C1, A)):
        r.odc(X, Y, krok=5, rola="wynik", rz="b", gr=3.4)
    if kroki:
        for k in range(6): r.render(k, f"{nazwa}-k{k}.svg")
    r.render(99, f"{nazwa}-calosc.svg")
    return boki3, pole


def z4():
    t = T(3507, 2095)
    A, B, C = t(2095, 4196, 3093), t(2711, 4597, 2749), t(3238, 3926, 2454)
    return trojkat(A, B, C, "r9-z4", sk=5.0, x0=40, ay=310, h=570,
                   lab=dict(A=((-22, 4), (-24, 0)), B=((-4, -12), (6, -8)), C=((8, 14), (8, 4)), C1b=(6, 18)))


def z4_analog():
    A, C = (0, 10, 18), (50, 40, 30)
    B = (*xy(lerp(A, C, 0.6)), 48)
    return trojkat(A, B, C, "r9-z4a", sk=5.2, x0=40, ay=330, h=560, kroki=False,
                   lab=dict(A=((-22, 4), (-24, 0)), B=((-4, -12), (6, -8)), C=((8, 14), (8, 4))))


# ---------------- Zadanie 2: przebicie graniastosłupa ABCD prostą l ----------------
def przebicie(A, B, C, D, H, L1, L2, nazwa, sk, x0, ay, h, lab=None, kroki=True):
    lab = lab or {}
    P4 = (A, B, C, D); G4 = [(p[0], p[1], H) for p in P4]
    sr = (sum(p[0] for p in P4) / 4, sum(p[1] for p in P4) / 4, H / 2)
    gr = Bryla([(P4[i], P4[(i+1) % 4], G4[i]) for i in range(4)] + [(A, B, C), G4[:3]], sr)
    nz = "ABCD"
    hits = []
    for i in range(4):
        rr = przec2(xy(P4[i]), xy(P4[(i+1) % 4]), xy(L1), xy(L2))
        if rr and 0 <= rr[0] <= 1:
            q = lerp(L1, L2, rr[1]); ok = 0 < q[2] < H
            kontrola(f"{nazwa}: l′ × bok {nz[i]}{nz[(i+1)%4]}: t na l = {rr[1]:.3f}, z = {q[2]:.1f} mm (H = {H:.1f}) {'→ punkt przebicia' if ok else '→ POZA wysokością'}")
            if ok: hits.append((nz[i] + nz[(i+1) % 4], rr[1], q))
    hits.sort(key=lambda p: p[1])
    assert len(hits) == 2, hits
    (sP, tP, P), (sQ, tQ, Q) = hits
    for nm, q in (("P", P), ("Q", Q)):
        kontrola(f"{nazwa}: {nm} na ścianie bocznej: odległość od płaszczyzny ściany = "
                 f"{min(abs(Plaszczyzna(P4[i], P4[(i+1)%4], G4[i]).odl(q)) for i in range(4)):.2e}; w środku bryły tuż za {nm}: {gr.wewnatrz(lerp(P, Q, 0.5))}")
    r = Rys(x0=x0, ay=ay, h=h, sk=sk)
    KV = 3
    kr = [(P4[i], P4[(i+1) % 4]) for i in range(4)] + [(G4[i], G4[(i+1) % 4]) for i in range(4)] + [(P4[i], G4[i]) for i in range(4)]
    for X, Y in kr:
        r.odc(X, Y, do=KV-1, rz="b"); r.odc(X, Y, krok=KV, zasl=gr.zaslania, rz="b")
    for i in range(4): r.odc(P4[i], P4[(i+1) % 4], rz="p")
    r.odc(L1, L2, do=KV-1)
    for i, n in enumerate(nz):
        ob, op = lab.get(n, ((-6, 18), (-20, 6)))
        r.pkt(P4[i], n, ob=ob, op=op, r=2.2)
    r.nap3("b", L2, (-14, -10), "l″"); r.nap3("p", L2, (-2, 18), "l′")
    # krok 1: β′ = l′, P′ i Q′ na bokach
    r.odc(L1, L2, krok=1, rola="kons", rz="p", do=1, gr=4)
    r.nap3("p", lerp(L1, L2, 0.08), (8, -2), "β′ = l′", krok=1, rola="kons", do=1, rozm=14)
    for nm, q in (("P", P), ("Q", Q)):
        r.pkt(q, nm, krok=1, rola="wynik", rz="p", op=lab.get(nm + "p", (6, -8)), r=3.2)
        r.odn(q, 2)
        r.pkt(q, nm, krok=2, rola="wynik", rz="b", ob=lab.get(nm + "b", (4, -10)), r=3.2)
    # krok 3: widoczność
    r.odc(L1, L2, krok=KV, rola="wynik", zasl=gr.zaslania)
    if kroki:
        for k in range(KV + 1): r.render(k, f"{nazwa}-k{k}.svg")
    r.render(99, f"{nazwa}-calosc.svg")
    return sP, sQ, P, Q


def z2():
    t = T(3507, 1241)
    A, B, C, D = t(1536, 3507, 2675), t(2759, 3507, 3044), t(3415, 3507, 2313), t(1988, 3507, 1754)
    H = (5338 - 3507) * MM
    zb = lambda xu: 4756 + (xu - 1215) * (4523 - 4756) / (4042 - 1215)
    yp = lambda xu: 1753 + (xu - 3626) * (3316 - 1753) / (1241 - 3626)
    L1, L2 = t(1241, zb(1241), yp(1241)), t(3626, zb(3626), yp(3626))
    return przebicie(A, B, C, D, H, L1, L2, "r9-z2", sk=3.2, x0=16, ay=270, h=530,
                     lab=dict(A=((-18, 18), (-20, 6)), D=((-4, 18), (-6, 20)), B=((4, 18), (6, -6)), C=((4, 18), (8, 12))))


def z2_analog():
    A, B, C, D = (20, 20, 0), (62, 8, 0), (80, 40, 0), (36, 58, 0)
    L1, L2 = (0, 16, 62), (100, 60, 20)
    return przebicie(A, B, C, D, 70, L1, L2, "r9-z2a", sk=3.3, x0=10, ay=260, h=500, kroki=False,
                     lab=dict(A=((-18, 18), (-6, -8)), B=((4, 18), (6, -6)), C=((4, 18), (8, 6)), D=((-4, 18), (-24, 6)), Qp=(-24, -8)))


if __name__ == "__main__":
    import sys
    co = sys.argv[1:] or ["z3", "z4", "z2"]
    for f in co: globals()[f](); globals()[f + "_analog"]()
    zapisz_kontrole("kontrola-r9.txt")
