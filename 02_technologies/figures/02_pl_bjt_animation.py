"""Polymer binder jetting animation (BJT, e.g. PMMA): an inkjet print head sweeps over a cold powder bed and
jets a liquid binder where the layer section is; the build piston steps down, the supply piston rises, a blade
spreads fresh powder. No heat source. At the end the loose powder is removed and the porous part is
infiltrated (wax or epoxy), shown by the part turning darker.
Reuses the wells, pistons and recoater of the LPBF animation (02_h08). Style and size of the SLA GIF."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from iso_anim import Scene, save_gif, TOP, LEFT, RIGHT, PART_TOP, PART_L, PART_R, INK
import math
import random

_h08 = Path(__file__).with_name("02_h08_lpbf_animation.py")
_ns = {"__file__": str(_h08)}
exec(compile(_h08.read_text().split('if __name__ == "__main__":')[0], "h08", "exec"), _ns)
B, SX0, SX1, D, T = _ns["B"], _ns["SX0"], _ns["SX1"], _ns["D"], _ns["T"]
FX0, FX1, FY = _ns["FX0"], _ns["FX1"], _ns["FY"]
POWDER, GLASS = _ns["POWDER"], _ns["GLASS"]
DOTS_B, DOTS_S = _ns["DOTS_B"], _ns["DOTS_S"]
body_back, well_back, well_front, piston = _ns["body_back"], _ns["well_back"], _ns["well_front"], _ns["piston"]
powder, dots, floor, ease = _ns["powder"], _ns["dots"], _ns["floor"], _ns["ease"]

N = 7
WET = (0.50, 0.50, 0.50)
PART = (PART_TOP, PART_L, PART_R)
INFIL = ((0.42, 0.42, 0.42), (0.33, 0.33, 0.33), (0.27, 0.27, 0.27))
HX0, HX1 = -B - 7, B + 5          # print-head travel (x of its leading edge)


def shape(k):
    """A ring: binder only where the section is, loose powder in the hole and around it."""
    return [(-8, -6, 8, -3), (-8, -3, -4, 3), (4, -3, 8, 3), (-8, 3, 8, 6)]


def mix(a, b, f):
    return tuple(a[i] + (b[i] - a[i]) * f for i in range(3))


def head(sc, xh, jet, ph):
    """Print-head carriage spanning the bed in y, with nozzle rows underneath and falling binder drops."""
    if jet:
        drops(sc, xh, ph)
    sc.box(xh - 4, -B - 3, 6.5, xh, B + 3, 10, (TOP, LEFT, RIGHT))
    sc.box(xh - 3.4, -B - 1, 5.6, xh - 0.6, B + 1, 6.5, ((0.55, 0.55, 0.55), (0.45, 0.45, 0.45), (0.40, 0.40, 0.40)))


def drops(sc, xh, ph):
    c = sc.c
    r = random.Random(int(ph * 31))
    x = xh - 2
    for (x0, y0, x1, y1) in shape(0):
        if not (x0 - 0.5 < x < x1 + 0.5):
            continue
        for _ in range(4):
            y = r.uniform(y0 + 0.3, y1 - 0.3)
            z = r.uniform(0.6, 5.2)
            u, v = sc.p(x, y, z)
            c.arc(u, v, 1.0, 0, 2 * math.pi)
            c.set_source_rgb(0.30, 0.30, 0.30); c.fill()


def draw(sc, zb, zs, k_done, xh=None, wet_to=None, blade=None, pa=1.0, infil=0.0, ph=0.0):
    body_back(sc)
    well_back(sc, SX0, SX1)
    well_back(sc, -B, B)
    piston(sc, SX0, SX1, zs)
    cols = tuple(mix(PART[i], INFIL[i], infil) for i in range(3))

    def build(below):
        items = [((-B + 0.4, -B + 0.4, zb - 1.6, B - 0.4, B - 0.4, zb), (TOP, LEFT, RIGHT))]
        for k in range(k_done):
            for (x0, y0, x1, y1) in shape(k):
                items.append(((x0, y0, zb + k * T, x1, y1, zb + (k + 1) * T), cols))
        items[1:] = sorted(items[1:], key=lambda it: (it[0][2], it[0][1], it[0][0]))
        if below:
            sc.box(-1, -1, -D - 2, 1, 1, zb - 1.6, (TOP, LEFT, RIGHT))
        for (x0, y0, z0, x1, y1, z1), cc in items:
            if below and z0 < 0:
                sc.box(x0, y0, z0, x1, y1, min(z1, 0), cc)
            if not below and z1 > 0:
                sc.box(x0, y0, max(z0, 0), x1, y1, z1, cc)
    build(True)
    powder(sc, SX0, SX1, zs)
    powder(sc, -B, B, zb, pa)
    dots(sc, DOTS_S, 0)
    if pa > 0:
        dots(sc, DOTS_B, 0, alpha=pa)
    if wet_to is not None:                            # binder soaked into the section, up to the head
        for (x0, y0, x1, y1) in shape(0):
            xe = min(x1, wet_to)
            if xe > x0:
                sc.poly([(x0, y0, 0), (xe, y0, 0), (xe, y1, 0), (x0, y1, 0)], WET, stroke=None)
    well_front(sc, SX0, SX1)
    well_front(sc, -B, B)
    floor(sc)
    sc.poly([(FX0, FY, -D - 4), (FX1, FY, -D - 4), (FX1, FY, 0), (FX0, FY, 0)], GLASS, alpha=0.10)
    sc.poly([(FX1, -FY, -D - 4), (FX1, FY, -D - 4), (FX1, FY, 0), (FX1, -FY, 0)], GLASS, alpha=0.10)
    build(False)
    if blade is not None:
        sc.poly([(blade + 0.8, -B + 1, 0), (blade + 3.2, -B + 1, 0), (blade + 0.8, -B + 1, 1.8)], POWDER, stroke=INK, lw=0.8)
        sc.poly([(blade + 0.8, B - 1, 0), (blade + 3.2, B - 1, 0), (blade + 0.8, B - 1, 1.8)], POWDER, stroke=INK, lw=0.8)
        sc.poly([(blade + 3.2, -B + 1, 0), (blade + 3.2, B - 1, 0), (blade + 0.8, B - 1, 1.8), (blade + 0.8, -B + 1, 1.8)], POWDER, stroke=INK, lw=0.8)
        sc.box(blade - 0.8, -B - 1, 0.2, blade + 0.8, B + 1, 4, (TOP, LEFT, RIGHT))
    head(sc, xh if xh is not None else HX0, wet_to is not None and xh is not None and wet_to < B + 1, ph)


frames = []
def frame(**kw):
    sc = Scene(ox=404, oy=232, s=4.4)
    draw(sc, **kw)
    frames.append(sc.image())

if __name__ == "__main__":
    ZS0 = -D + 3.0
    for i in range(8):
        frame(zb=-T, zs=ZS0, k_done=0)
    ph = 0.0
    for k in range(N):
        zb, zs = -(k + 1) * T, ZS0 + k * T
        nsw = 12
        for i in range(nsw):                                  # head sweeps and jets binder
            xh = HX0 + (HX1 - HX0) * (i + 1) / nsw
            ph += 1
            frame(zb=zb, zs=zs, k_done=k, xh=xh, wet_to=xh - 2, ph=ph)
        for i in range(3):                                    # head returns to its park position
            frame(zb=zb, zs=zs, k_done=k, xh=HX1 - (HX1 - HX0) * (i + 1) / 3, wet_to=B + 2)
        if k == N - 1:
            break
        for i in range(4):
            e = ease((i + 1) / 4)
            frame(zb=zb - T * e, zs=zs + T * e, k_done=k + 1)
        for i in range(7):
            frame(zb=zb - T, zs=zs + T, k_done=k + 1, blade=SX0 - 2 + (B + 2 - SX0 + 2) * (i + 1) / 7)
    zb_end, zs_end = -N * T, ZS0 + (N - 1) * T
    for i in range(8):
        frame(zb=zb_end, zs=zs_end, k_done=N)
    for i in range(14):                                       # loose powder removed (depowdering)
        frame(zb=zb_end, zs=zs_end, k_done=N, pa=1 - (i + 1) / 14)
    for i in range(18):
        frame(zb=zb_end + (2.0 - zb_end) * ease((i + 1) / 18), zs=zs_end, k_done=N, pa=0)
    for i in range(14):                                       # infiltration: the porous part darkens
        frame(zb=2.0, zs=zs_end, k_done=N, pa=0, infil=ease((i + 1) / 14))
    for i in range(22):
        frame(zb=2.0, zs=zs_end, k_done=N, pa=0, infil=1.0)
    save_gif(frames, str(Path(__file__).with_suffix(".gif")))
    for j in (14, 70, len(frames) - 45, len(frames) - 5):
        frames[j].save(f"/tmp/pl_bjt_{j}.png")
    print(len(frames), "frames")
