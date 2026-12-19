"""Rozdział 8: rzeczywista długość odcinka AB — obrót wokół osi pionowej przez B."""
import math
from lib import *
A, B = (150, 150, 30), (260, 30, 130)

def main():
    rr = math.hypot(A[0]-B[0], A[1]-B[1])
    A1 = (B[0] - rr, B[1], A[2])
    kontrola(f"r8: |AB| = {math.dist(A, B):.3f}, |A1B| = {math.dist(A1, B):.3f}, |A′B′| = {rr:.3f} = |A1′B′|; A1″ na wysokości A″: {A1[2] == A[2]}")
    kontrola(f"r8: trójkąt różnicowy: sqrt(|A′B′|² + Δz²) = {math.hypot(rr, B[2]-A[2]):.3f}")
    r = Rys(x0=14, ay=160, h=345)
    r.odc(A, B)
    r.pkt(A, "A", ob=(6, 20), op=(8, 16)); r.pkt(B, "B", ob=(6, -8), op=(8, 16))
    r.odn(A, 0, rola="dane"); r.odn(B, 0, rola="dane")
    # krok 1: oś l pionowa przez B (l′ = punkt B′, l″ pionowa)
    r.odc((B[0], B[1], 0), (B[0], B[1], 150), krok=1, rola="kons", rz="b", gr=1.6)
    r.nap3("b", (B[0], B[1], 0), (6, -8), "l″ (oś)", krok=1, rola="kons")
    r.nap3("p", B, (8, 34), "l′ ≡ B′", krok=1, rola="kons")
    # krok 2: łuk A′ → A1′ (A1′B′ ∥ x12)
    def luk(rys, kol):
        a0 = math.atan2(A[1]-B[1], A[0]-B[0]); a1 = math.atan2(A1[1]-B[1], A1[0]-B[0])
        c = rys.p(B); R = rr * rys.sk
        p0 = (c[0]+R*math.cos(a0), c[1]+R*math.sin(a0)); p1 = (c[0]+R*math.cos(a1), c[1]+R*math.sin(a1))
        sweep = 1 if (a1 - a0) % (2*math.pi) < math.pi else 0
        return f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{R:.1f},{R:.1f} 0 0 {sweep} {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{kol}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    r.raw(luk, krok=2)
    r.odc(A1, B, krok=2, rola="kons", rz="p")
    r.pkt(A1, "A₁", krok=2, rola="kons", rz="p", op=(-8, 20))
    r.nap3("p", lerp(A, A1, 0.5), (-14, 30), "ω", krok=2, rola="kons", rozm=18)
    # krok 3: A1″ na poziomej przez A″
    r.odc(A, A1, krok=3, rola="kons", rz="b", przer=True, gr=1.2)
    r.odn(A1, 3)
    r.pkt(A1, "A₁", krok=3, rola="kons", rz="b", ob=(-6, 20))
    # krok 4: prawdziwa długość
    r.odc(A1, B, krok=4, rola="wynik", rz="b", gr=4)
    r.nap3("b", lerp(A1, B, 0.5), (-14, -12), "|AB|", krok=4, rola="wynik", anchor="end", bold=True)
    for k in range(5): r.render(k, f"r8-k{k}.svg")
    r.render(99, "r8-calosc.svg")

if __name__ == "__main__":
    main(); zapisz_kontrole("kontrola-r8.txt")
