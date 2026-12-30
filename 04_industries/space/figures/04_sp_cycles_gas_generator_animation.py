"""Gas-generator (open) cycle, animated: a small burner fed with both propellants drives the turbine, which spins
the oxidiser and fuel pumps (drawn under the tanks, linked by the shaft); the turbine exhaust is dumped overboard.
Style of the chapter 02 process GIFs.
Usage: python 04_sp_cycles_gas_generator_animation.py  -> 04_sp_cycles_gas_generator_animation.gif"""
import importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("eng", HERE / "04_sp_engine_anim.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
P, A = E.P, E.add

OX = [E.Line([P(-13, 18), P(-13, 15.5)], "ox"), E.Line([P(-13, 12.5), P(-13, 11.5), P(-1.6, 11.5), P(-1.6, 9.9)], "ox"),
      E.Line([P(-9, 11.5), P(-9, 19.5), P(-2.2, 19.5)], "ox", lw=2.6)]
FU = [E.Line([P(13, 18), P(13, 15.5)], "fuel"), E.Line([P(13, 12.5), P(13, 11.5), P(1.6, 11.5), P(1.6, 9.9)], "fuel"),
      E.Line([P(9, 11.5), P(9, 19.5), P(2.2, 19.5)], "fuel", lw=2.6)]
GGT = E.Line([P(0, 18.5), P(0, 15.5)], "gas", lw=3.2)
EXH = E.Line([P(0, 13.2), P(4.5, 13.2), P(5.5, 13.2), P(5.5, 2)], "gas", lw=3.4)


def draw(sc, flow, ang, burn, phase):
    for ln in OX + FU + [GGT, EXH]:
        ln.draw(sc, flow, phase, spacing=2.4)
    sc.line(P(-10.5, 14), P(10.5, 14), lw=3.0)                       # shaft
    E.tank(sc, *P(-13, 0)[:2], 18, 28, 5, "ox")
    E.tank(sc, *P(13, 0)[:2], 18, 28, 5, "fuel")
    E.rotor(sc, *P(-13, 14), 2.4, 3.0, "z", ang)
    E.rotor(sc, *P(13, 14), 2.4, 3.0, "z", ang)
    E.rotor(sc, *P(0, 14), 2.0, 1.8, "z", ang, body=E.RIGHT, blades=8)     # turbine
    E.solid(sc, [E.ring(P(0, 18.6), 1.2), E.ring(P(0, 21.0), 1.2)])          # gas generator
    ex, rex = E.chamber(sc, *P(0, 0)[:2], 9)
    E.plume(sc, ex, rex, burn, phase)
    E.plume(sc, P(5.5, 2), 0.7, burn, phase, length=5)

if __name__ == "__main__":
    n = E.run(draw, HERE / "04_sp_cycles_gas_generator_animation.gif", oy=262, s=7.5, stills="/tmp/cycles_g.png")
    print(n, "frames")
