"""Raptor full-flow staged combustion, animated: two turbopumps. An oxidiser-rich preburner drives the oxygen
turbopump (left), a fuel-rich preburner the methane turbopump (right); the methane first cools the nozzle and chamber
wall, and both turbine gases flow into the main chamber. Simplified; style of the chapter 02 process GIFs.
Usage: python 04_sp_raptor_animation.py  -> 04_sp_raptor_animation.gif"""
import importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("eng", HERE / "04_sp_engine_anim.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
P, A = E.P, E.add

OX = [E.Line([P(-20, 20), P(-20, 15.5)], "ox"),
      E.Line([P(-20, 12.5), P(-20, 11.2), P(-12, 11.2), P(-12, 22.8), P(-10.4, 22.8)], "ox"),          # O2 to the ox-rich preburner
      E.Line([P(-12, 22.8), P(-12, 26.6), P(8.0, 26.6), P(8.0, 24.6)], "ox", lw=2.4)]               # a little O2 to the fuel-rich one
FU = [E.Line([P(20, 20), P(20, 15.5)], "fuel"),
      E.Line([P(20, 12.5), P(20, -4.6), P(4.6, -4.6)], "fuel"),                                       # to the nozzle exit manifold
      E.Line([P(2.4, 7.6), P(12, 7.6), P(12, 22.8), P(10.4, 22.8)], "fuel"),                         # out of the jacket to the fuel-rich preburner
      E.Line([P(12, 22.8), P(12, 27.8), P(-8.0, 27.8), P(-8.0, 24.6)], "fuel", lw=2.4)]             # a little CH4 to the ox-rich one
JACKET = [E.Line([P(k * 3.9, -4.4), P(k * 2.4, -0.6), P(k * 1.3, 1.6), P(k * 2.3, 3.6), P(k * 2.3, 7.4)], "fuel", pipe=False)
          for k in (-0.55, 0.55)]
GAS = [E.Line([P(-9, 21.2), P(-9, 15.4), P(-1.6, 15.4), P(-1.6, 9.9)], "gas", lw=3.6),
       E.Line([P(9, 21.2), P(9, 15.4), P(1.6, 15.4), P(1.6, 9.9)], "gas", lw=3.6)]


def draw(sc, flow, ang, burn, phase):
    for ln in OX + FU + GAS:
        ln.draw(sc, flow, phase, spacing=2.4)
    sc.line(P(-20, 14), P(-9, 14), lw=3.0); sc.line(P(9, 14), P(20, 14), lw=3.0)     # two shafts
    E.tank(sc, *P(-20, 0)[:2], 20, 29, 4.2, "ox")
    E.tank(sc, *P(20, 0)[:2], 20, 29, 4.2, "fuel")
    E.rotor(sc, *P(-20, 14), 2.3, 3.0, "z", ang)
    E.rotor(sc, *P(20, 14), 2.3, 3.0, "z", -ang)
    E.rotor(sc, *P(-9, 14), 1.9, 1.8, "z", ang, body=E.RIGHT, blades=8)
    E.rotor(sc, *P(9, 14), 1.9, 1.8, "z", -ang, body=E.RIGHT, blades=8)
    E.solid(sc, [E.ring(P(-9, 21.4), 1.3), E.ring(P(-9, 24.2), 1.3)])               # ox-rich preburner
    E.solid(sc, [E.ring(P(9, 21.4), 1.3), E.ring(P(9, 24.2), 1.3)])                 # fuel-rich preburner
    ex, rex = E.chamber(sc, *P(0, 0)[:2], 9)
    import math
    front = [A(ex, (rex * math.cos(t), rex * math.sin(t), 0.3)) for t in [math.pi * (-0.25 + i / 24) for i in range(25)]]
    E.Line(front, "fuel", lw=3.0).draw(sc, 0, 0)                                    # exit manifold (front half)
    for ln in JACKET:
        ln.draw(sc, flow, -phase, spacing=1.8)
    E.plume(sc, ex, rex, burn, phase)

if __name__ == "__main__":
    n = E.run(draw, HERE / "04_sp_raptor_animation.gif", oy=262, s=7.5, crop=(150, 550), stills="/tmp/raptor_a.png")
    print(n, "frames")
