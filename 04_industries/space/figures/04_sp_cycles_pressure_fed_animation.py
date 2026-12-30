"""Pressure-fed engine cycle, animated: helium from the bottle pushes oxidiser (hollow circles) and fuel (dark dots)
from the tanks into the chamber; no pumps. Style of the chapter 02 process GIFs.
Usage: python 04_sp_cycles_pressure_fed_animation.py  -> 04_sp_cycles_pressure_fed_animation.gif"""
import importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("eng", HERE / "04_sp_engine_anim.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
P = E.P

HE = [E.Line([P(-2.4, 32), P(-13, 32), P(-13, 28)], "he", lw=2.4), E.Line([P(2.4, 32), P(13, 32), P(13, 28)], "he", lw=2.4)]
OX = E.Line([P(-13, 18), P(-13, 14), P(-1.6, 14), P(-1.6, 10.9)], "ox")
FU = E.Line([P(13, 18), P(13, 14), P(1.6, 14), P(1.6, 10.9)], "fuel")


def draw(sc, flow, ang, burn, phase):
    OX.draw(sc, flow, phase); FU.draw(sc, flow, phase)
    E.tank(sc, *P(-13, 0)[:2], 18, 28, 5, "ox")
    E.tank(sc, *P(13, 0)[:2], 18, 28, 5, "fuel")
    for ln in HE:
        ln.draw(sc, flow, phase, spacing=2.2)
    E.sphere(sc, *P(0, 32), 2.6)
    ex, rex = E.chamber(sc, *P(0, 0)[:2], 10)
    E.plume(sc, ex, rex, burn, phase)


if __name__ == "__main__":
    n = E.run(draw, HERE / "04_sp_cycles_pressure_fed_animation.gif", oy=270, s=7.5, stills="/tmp/pf_last.png")
    print(n, "frames")
