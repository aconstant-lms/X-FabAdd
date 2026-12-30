"""Electric pump-fed cycle, animated: battery-driven motors spin the pumps that push oxidiser (hollow circles)
and fuel (dark dots) into the chamber. Style of the chapter 02 process GIFs.
Usage: python 04_sp_cycles_electric_pump_animation.py  -> 04_sp_cycles_electric_pump_animation.gif"""
import importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("eng", HERE / "04_sp_engine_anim.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
P, A = E.P, E.add

OX = [E.Line([P(-13, 18), P(-13, 15.5)], "ox"), E.Line([P(-13, 12.5), P(-13, 11.5), P(-1.6, 11.5), P(-1.6, 9.9)], "ox")]
FU = [E.Line([P(13, 18), P(13, 15.5)], "fuel"), E.Line([P(13, 12.5), P(13, 11.5), P(1.6, 11.5), P(1.6, 9.9)], "fuel")]
EL = [E.Line([P(-3.5, 14), P(-10.4, 14)], "elec", lw=2.0), E.Line([P(3.5, 14), P(10.4, 14)], "elec", lw=2.0)]


def draw(sc, flow, ang, burn, phase):
    for ln in OX + FU + EL:
        ln.draw(sc, flow, phase, spacing=2.6)
    E.tank(sc, *P(-13, 0)[:2], 18, 28, 5, "ox")
    E.tank(sc, *P(13, 0)[:2], 18, 28, 5, "fuel")
    E.rotor(sc, *P(-13, 14), 2.4, 3.0, "z", ang)
    E.rotor(sc, *P(13, 14), 2.4, 3.0, "z", -ang)
    E.box(sc, *P(0, 14), 2.4, 2.4, 1.6)                 # battery pack
    for k in (-1, 1):                                    # battery terminals
        E.box(sc, *A(P(0, 15.9), (k * 1.1, 0, 0)), 0.45, 0.45, 0.3)
    ex, rex = E.chamber(sc, *P(0, 0)[:2], 9)
    E.plume(sc, ex, rex, burn, phase)


if __name__ == "__main__":
    n = E.run(draw, HERE / "04_sp_cycles_electric_pump_animation.gif", oy=262, s=7.5, stills="/tmp/ep_last.png")
    print(n, "frames")
