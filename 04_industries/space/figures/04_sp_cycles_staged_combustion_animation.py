"""Oxidiser-rich staged-combustion (closed) cycle, animated: all the oxidiser and a little fuel burn in the preburner;
its gas drives the turbine and then flows into the main chamber, where it burns again with the rest of the fuel.
Style of the chapter 02 process GIFs.
Usage: python 04_sp_cycles_staged_combustion_animation.py  -> 04_sp_cycles_staged_combustion_animation.gif"""
import importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("eng", HERE / "04_sp_engine_anim.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
P, A = E.P, E.add

OX = [E.Line([P(-13, 18), P(-13, 15.5)], "ox"), E.Line([P(-13, 12.5), P(-13, 11.2), P(-8.5, 11.2), P(-8.5, 20.5), P(-2.2, 20.5)], "ox")]
FU = [E.Line([P(13, 18), P(13, 15.5)], "fuel"), E.Line([P(13, 12.5), P(13, 11.5), P(1.6, 11.5), P(1.6, 9.9)], "fuel"),
      E.Line([P(8.5, 11.5), P(8.5, 20.5), P(2.2, 20.5)], "fuel", lw=2.6)]
GGT = E.Line([P(0, 19.5), P(0, 15.5)], "gas", lw=3.2)
HOT = E.Line([P(0, 13.2), P(0, 9.9)], "gas", lw=4.0)


def draw(sc, flow, ang, burn, phase):
    for ln in OX + FU + [GGT, HOT]:
        ln.draw(sc, flow, phase, spacing=2.4)
    sc.line(P(-10.5, 14.4), P(10.5, 14.4), lw=3.0)                   # shaft
    E.tank(sc, *P(-13, 0)[:2], 18, 28, 5, "ox")
    E.tank(sc, *P(13, 0)[:2], 18, 28, 5, "fuel")
    E.rotor(sc, *P(-13, 14), 2.4, 3.0, "z", ang)
    E.rotor(sc, *P(13, 14), 2.4, 3.0, "z", ang)
    ex, rex = E.chamber(sc, *P(0, 0)[:2], 9)
    HOT.draw(sc, flow, phase, spacing=2.4)
    E.rotor(sc, *P(0, 14.4), 2.0, 1.8, "z", ang, body=E.RIGHT, blades=8)   # turbine
    E.solid(sc, [E.ring(P(0, 19.4), 1.4), E.ring(P(0, 22.0), 1.4)])          # preburner
    E.plume(sc, ex, rex, burn, phase)

if __name__ == "__main__":
    n = E.run(draw, HERE / "04_sp_cycles_staged_combustion_animation.gif", oy=262, s=7.5, stills="/tmp/cycles_s.png")
    print(n, "frames")
