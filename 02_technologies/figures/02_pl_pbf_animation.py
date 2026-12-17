"""Polymer powder bed fusion animation (SLS / PBF-LB/P): the powder bed is kept just below the melting point
(heaters not drawn); a CO2 laser, steered by a galvanometer mirror, sinters each layer; the build piston steps down, the
supply piston rises, a blade spreads fresh powder. The part needs no supports: its overhang rests on the
loose powder. At the end the powder cake is removed and the part drops onto the plate.
Reuses the wells, pistons and recoater of the LPBF animation (02_h08). Style and size of the SLA GIF."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from iso_anim import Scene, save_gif, TOP, LEFT, RIGHT, PART_TOP, PART_L, PART_R, INK
import math

_h08 = Path(__file__).with_name("02_h08_lpbf_animation.py")
_ns = {"__file__": str(_h08)}
exec(compile(_h08.read_text().split('if __name__ == "__main__":')[0], "h08", "exec"), _ns)
B, SX0, SX1, D, T = _ns["B"], _ns["SX0"], _ns["SX1"], _ns["D"], _ns["T"]
FX0, FX1, FY = _ns["FX0"], _ns["FX1"], _ns["FY"]
POWDER, BEAM, MELT, GLASS = _ns["POWDER"], _ns["BEAM"], _ns["MELT"], _ns["GLASS"]
DOTS_B, DOTS_S = _ns["DOTS_B"], _ns["DOTS_S"]
body_back, well_back, well_front, piston = _ns["body_back"], _ns["well_back"], _ns["well_front"], _ns["piston"]
powder, dots, floor, ease = _ns["powder"], _ns["dots"], _ns["floor"], _ns["ease"]

N = 7
PART = (PART_TOP, PART_L, PART_R)


def shape(k):
    """Layer 0 is powder only (the part floats); layers 1-3 a narrow stem, layers 4-6 a wide top that
    overhangs the loose powder on both sides (no supports)."""
    if k == 0:
        return []
    return [(-3, -6, 3, 6)] if k < 4 else [(-10, -6, 10, 6)]


def path(k):
    contours, hatch = [], []
    for (x0, y0, x1, y1) in shape(k):
        contours.append([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
        for i in range(int((x1 - x0) / 2)):
            x = x0 + 1 + 2 * i
            a, b = (y0 + 0.6, y1 - 0.6) if i % 2 == 0 else (y1 - 0.6, y0 + 0.6)
            hatch.append(((x, a), (x, b)))
    segs = []
    for c in contours:
        segs += [(c[i], c[i + 1]) for i in range(4)]
    return segs, hatch


def spot_at(k, u):
    segs, hatch = path(k)
    n_c, n_h = len(segs), len(hatch)
    d = u * (n_c + n_h)
    if d < n_c:
        i = int(d); f = d - i
        (xa, ya), (xb, yb) = segs[i]
        return (xa + (xb - xa) * f, ya + (yb - ya) * f)
    i = min(int(d - n_c), n_h - 1); f = min(d - n_c - i, 1.0)
    (x, a), (_, b) = hatch[i]
    return (x, a + (b - a) * f)



def draw(sc, zb, zs, k_done, scan=None, blade=None, spot=None, pa=1.0, drop=0.0, glow=0.0):
    body_back(sc)
    well_back(sc, SX0, SX1)
    well_back(sc, -B, B)
    piston(sc, SX0, SX1, zs)

    def build(below):
        items = [((-B + 0.4, -B + 0.4, zb - 1.6, B - 0.4, B - 0.4, zb), (TOP, LEFT, RIGHT))]
        for k in range(k_done):
            for (x0, y0, x1, y1) in shape(k):
                items.append(((x0, y0, zb + k * T - drop, x1, y1, zb + (k + 1) * T - drop), PART))
        if below:
            sc.box(-1, -1, -D - 2, 1, 1, zb - 1.6, (TOP, LEFT, RIGHT))
        for (x0, y0, z0, x1, y1, z1), cols in items:
            if below and z0 < 0:
                sc.box(x0, y0, z0, x1, y1, min(z1, 0), cols)
            if not below and z1 > 0:
                sc.box(x0, y0, max(z0, 0), x1, y1, z1, cols)
    build(True)
    powder(sc, SX0, SX1, zs)
    powder(sc, -B, B, zb, pa)
    dots(sc, DOTS_S, 0)
    if pa > 0:
        dots(sc, DOTS_B, 0, alpha=pa)
    if scan is not None:                              # sintered tracks of the current layer
        k, u = scan
        segs, hatch = path(k)
        n_c, n_h = len(segs), len(hatch)
        done = u * (n_c + n_h)
        for i in range(n_h):
            f = min(max(done - n_c - i, 0), 1)
            if f <= 0:
                break
            (x, a), (_, b) = hatch[i]
            yb = a + (b - a) * f
            ylo, yhi = min(a, yb), max(a, yb)
            sc.poly([(x - 1, ylo, 0), (x + 1, ylo, 0), (x + 1, yhi, 0), (x - 1, yhi, 0)], MELT, stroke=None)
        for i in range(n_c):
            f = min(max(done - i, 0), 1)
            if f <= 0:
                break
            (xa, ya), (xb, yb) = segs[i]
            sc.line((xa, ya, 0), (xa + (xb - xa) * f, ya + (yb - ya) * f, 0), col=INK, lw=1.6)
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
    # CO2 laser source, galvo mirror, beam (no spatter: the polymer sinters, it does not boil)
    mirror = (-4.0, -4.0, 28.0)
    sc.box(-30, -6, 26, -16, -2, 30, (TOP, LEFT, RIGHT))
    sc.poly([(-16, -4.6, 27.4), (-16, -3.4, 27.4), (-16, -3.4, 28.6), (-16, -4.6, 28.6)], (0.3, 0.3, 0.3))
    c = sc.c
    if spot is not None:
        for a, b in [((-16, -4, 28), mirror), (mirror, (spot[0], spot[1], 0))]:
            sc.line(a, b, col=(0.45, 0.45, 0.45), lw=5.0)
            sc.line(a, b, col=BEAM, lw=3.0)
        x, y = sc.p(spot[0], spot[1], 0)
        c.arc(x, y, 3.4, 0, 2 * math.pi)
        c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1); c.stroke()
    mx, my = sc.p(*mirror)
    c.save(); c.translate(mx, my); c.rotate(math.radians(-25))
    c.rectangle(-9, -2.2, 18, 4.4)
    c.set_source_rgb(0.45, 0.45, 0.45); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1); c.stroke()
    c.restore()


frames = []
def frame(**kw):
    sc = Scene(ox=404, oy=232, s=4.4)
    draw(sc, **kw)
    frames.append(sc.image())

if __name__ == "__main__":
    ZS0 = -D + 3.0
    g = 0
    for i in range(10):
        g += 1; frame(zb=-T, zs=ZS0, k_done=0, glow=0.5 + 0.5 * math.sin(g / 3))
    for k in range(N):
        zb, zs = -(k + 1) * T, ZS0 + k * T
        if shape(k):
            nscan = 14
            for i in range(nscan):
                u = (i + 1) / nscan
                g += 1; frame(zb=zb, zs=zs, k_done=k, scan=(k, u), spot=spot_at(k, u), glow=0.5 + 0.5 * math.sin(g / 3))
        else:
            for i in range(4):                                # first layer: powder only, heaters on
                g += 1; frame(zb=zb, zs=zs, k_done=k, glow=0.5 + 0.5 * math.sin(g / 3))
        if k == N - 1:
            break
        for i in range(4):
            e = ease((i + 1) / 4)
            g += 1; frame(zb=zb - T * e, zs=zs + T * e, k_done=k + 1, glow=0.5 + 0.5 * math.sin(g / 3))
        for i in range(7):
            g += 1; frame(zb=zb - T, zs=zs + T, k_done=k + 1, blade=SX0 - 2 + (B + 2 - SX0 + 2) * (i + 1) / 7,
                          glow=0.5 + 0.5 * math.sin(g / 3))
    zb_end, zs_end = -N * T, ZS0 + (N - 1) * T
    for i in range(10):
        frame(zb=zb_end, zs=zs_end, k_done=N)
    for i in range(16):                                       # the cake is broken out: powder removed
        frame(zb=zb_end, zs=zs_end, k_done=N, pa=1 - (i + 1) / 16)
    for i in range(6):                                        # the part, never attached, drops onto the plate
        frame(zb=zb_end, zs=zs_end, k_done=N, pa=0, drop=T * ease((i + 1) / 6))
    for i in range(20):
        frame(zb=zb_end + (2.0 - zb_end) * ease((i + 1) / 20), zs=zs_end, k_done=N, pa=0, drop=T)
    for i in range(25):
        frame(zb=2.0, zs=zs_end, k_done=N, pa=0, drop=T)
    save_gif(frames, str(Path(__file__).with_suffix(".gif")))
    for j in (40, 110, len(frames) - 70, len(frames) - 5):
        frames[j].save(f"/tmp/pl_pbf_{j}.png")
    print(len(frames), "frames")
