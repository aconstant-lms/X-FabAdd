"""Material extrusion animation (MEX, fused filament fabrication): an extruder pulls filament from a spool and
pushes it through a heated nozzle; the nozzle lays roads, first the outline of the layer, then the infill
(crossed from layer to layer), rises by one layer height and starts again on the heated bed.
Reuses the frustum helper of the powder DED animation (02_h09). Style and size of the SLA GIF."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from iso_anim import Scene, save_gif, TOP, LEFT, RIGHT, PART_TOP, PART_L, PART_R, INK
import math

_h09 = Path(__file__).with_name("02_h09_ded_powder_animation.py")
_ns = {"__file__": str(_h09)}
exec(compile(_h09.read_text().split('if __name__ == "__main__":')[0], "h09", "exec"), _ns)
solid_of_revolution = _ns["solid_of_revolution"]

X0, X1, Y0, Y1 = -9.0, 9.0, -6.0, 6.0       # part outline
W = 1.5                                      # road width
H = 1.3                                      # layer height (drawn)
N = 6
PART = (PART_TOP, PART_L, PART_R)
FIL = (0.35, 0.35, 0.35)


def roads(k):
    """Roads of layer k as (start, end, box) in path order: outline, then infill along x (even k) or y (odd k)."""
    out = []
    o = [((X0, Y0), (X1, Y0), (X0, Y0, X1, Y0 + W)),
         ((X1, Y0 + W), (X1, Y1), (X1 - W, Y0 + W, X1, Y1)),
         ((X1 - W, Y1), (X0, Y1), (X0, Y1 - W, X1 - W, Y1)),
         ((X0, Y1 - W), (X0, Y0 + W), (X0, Y0 + W, X0 + W, Y1 - W))]
    out += o
    ix0, ix1, iy0, iy1 = X0 + W, X1 - W, Y0 + W, Y1 - W
    if k % 2 == 0:
        n = round((iy1 - iy0) / W)
        for i in range(n):
            ya, yb = iy0 + i * (iy1 - iy0) / n, iy0 + (i + 1) * (iy1 - iy0) / n
            ym = (ya + yb) / 2
            s, e = ((ix0, ym), (ix1, ym)) if i % 2 == 0 else ((ix1, ym), (ix0, ym))
            out.append((s, e, (ix0, ya, ix1, yb)))
    else:
        n = round((ix1 - ix0) / W)
        for i in range(n):
            xa, xb = ix0 + i * (ix1 - ix0) / n, ix0 + (i + 1) * (ix1 - ix0) / n
            xm = (xa + xb) / 2
            s, e = ((xm, iy0), (xm, iy1)) if i % 2 == 0 else ((xm, iy1), (xm, iy0))
            out.append((s, e, (xa, iy0, xb, iy1)))
    return out


def length(r):
    (xa, ya), (xb, yb), _ = r
    return math.hypot(xb - xa, yb - ya)


def partial(r, f):
    """Box of road r laid up to fraction f, and the nozzle position (x, y)."""
    (xa, ya), (xb, yb), (bx0, by0, bx1, by1) = r
    x, y = xa + (xb - xa) * f, ya + (yb - ya) * f
    if xa != xb:
        lo, hi = (min(xa, x), max(xa, x))
        lo, hi = (bx0, x + W / 2) if xb > xa else (x - W / 2, bx1)
        box = (max(lo, bx0), by0, min(hi, bx1), by1)
    else:
        lo, hi = (by0, y + W / 2) if yb > ya else (y - W / 2, by1)
        box = (bx0, max(lo, by0), bx1, min(hi, by1))
    return box, (x, y)


def iso_order(boxes):
    """Back-to-front order for boxes of one layer that do not overlap: a box goes before every box it hides."""
    rest, out = list(boxes), []
    def behind(a, b):
        return a[2] <= b[0] + 1e-6 or a[3] <= b[1] + 1e-6
    while rest:
        for a in rest:
            if not any(behind(b, a) and not behind(a, b) for b in rest if b is not a):
                out.append(a); rest.remove(a); break
        else:
            out.append(rest.pop(0))
    return out


def spool(sc):
    """Filament spool on a holder behind the bed."""
    sc.box(-4, -31, -3, 6, -23, 5, (TOP, LEFT, RIGHT))
    sc.cylinder(1, -27, 5, 9.5, 5.5, col=(0.80, 0.80, 0.80))
    c = sc.c
    u, v = sc.p(1, -27, 9.5)
    c.save(); c.translate(u, v); c.scale(1.0, 0.58)
    for r in (8, 12, 16, 20, 24):
        c.arc(0, 0, r, 0, 2 * math.pi)
        c.set_source_rgb(*FIL); c.set_line_width(0.7); c.stroke()
    c.restore()


def hotend(sc, x, y, zt, on):
    """Nozzle tip at (x, y, zt): nozzle cone, heater block, heat sink, extruder drive, and the filament."""
    c = sc.c
    solid_of_revolution(sc, x, y, zt, zt + 2.2, 0.45, 1.8, LEFT)                          # nozzle
    sc.box(x - 2.8, y - 2.2, zt + 2.2, x + 2.8, y + 2.2, zt + 5.4, ((0.55, 0.55, 0.55), (0.45, 0.45, 0.45), (0.40, 0.40, 0.40)))
    for i in range(4):                                                                     # heat-sink fins
        solid_of_revolution(sc, x, y, zt + 5.8 + 1.1 * i, zt + 6.4 + 1.1 * i, 2.2, 2.2, LEFT, top=TOP)
    sc.box(x - 3.2, y - 3.2, zt + 10.2, x + 3.2, y + 3.2, zt + 15.5, (TOP, LEFT, RIGHT))  # extruder (gears, motor)
    if on:
        u, v = sc.p(x, y, zt)
        for r in (3.5, 6.0):                                                                # heat shimmer at the tip
            c.save(); c.translate(u, v); c.scale(1.0, 0.58); c.arc(0, 0, r, math.pi * 0.1, math.pi * 0.9); c.restore()
            c.set_source_rgba(0.4, 0.4, 0.4, 0.5); c.set_line_width(0.8); c.stroke()
    a = sc.p(x, y, zt + 15.5)
    b = sc.p(1 - 4.5, -27, 9.5)
    m1 = sc.p(x, y, zt + 26)
    m2 = sc.p(-3, -27, 22)
    c.move_to(*a); c.curve_to(*m1, *m2, *b)
    c.set_source_rgb(*FIL); c.set_line_width(1.8); c.stroke()


def draw(sc, k_done, cur=None, nozzle=None, on=False):
    spool(sc)
    sc.box(-15, -11, -3, 15, 11, 0, (TOP, LEFT, RIGHT))      # heated bed
    for k in range(k_done):
        for b in iso_order([r[2] for r in roads(k)]):
            sc.box(b[0], b[1], k * H, b[2], b[3], (k + 1) * H, PART)
    if cur is not None:
        k, boxes = cur
        for b in iso_order(boxes):
            sc.box(b[0], b[1], k * H, b[2], b[3], (k + 1) * H, PART)
    if nozzle is not None:
        hotend(sc, *nozzle, on)


def ease(t):
    return 0.5 - 0.5 * math.cos(math.pi * min(max(t, 0), 1))


frames = []
def frame(**kw):
    sc = Scene(ox=360, oy=300, s=6.4)
    draw(sc, **kw)
    frames.append(sc.image())

if __name__ == "__main__":
    for i in range(8):
        frame(k_done=0, nozzle=(X0, Y0 + W / 2, H + 3))
    for i in range(6):
        frame(k_done=0, nozzle=(X0, Y0 + W / 2, H + 3 - 3 * ease((i + 1) / 6)))
    for k in range(N):
        rs = roads(k)
        total = sum(length(r) for r in rs)
        nf = 28
        for i in range(nf):
            d = total * (i + 1) / nf
            boxes, pos = [], None
            for r in rs:
                L = length(r)
                if d >= L - 1e-9:
                    boxes.append(r[2]); d -= L; pos = r[1]
                else:
                    b, pos = partial(r, d / L)
                    boxes.append(b)
                    break
            frame(k_done=k, cur=(k, boxes), nozzle=(pos[0], pos[1], (k + 1) * H), on=True)
        end = rs[-1][1]
        nxt = roads(k + 1)[0][0] if k < N - 1 else end
        for i in range(4):                                    # nozzle rises one layer and moves to the next start
            e = ease((i + 1) / 4)
            frame(k_done=k + 1, nozzle=(end[0] + (nxt[0] - end[0]) * e, end[1] + (nxt[1] - end[1]) * e, (k + 1) * H + H * e))
    top = (N + 1) * H
    for i in range(12):
        frame(k_done=N, nozzle=(X0, Y0 + W / 2, top + 6 * ease((i + 1) / 12)))
    for i in range(24):
        frame(k_done=N, nozzle=(X0, Y0 + W / 2, top + 6))
    save_gif(frames, str(Path(__file__).with_suffix(".gif")))
    for j in (20, 60, len(frames) - 70, len(frames) - 5):
        frames[j].save(f"/tmp/pl_mex_{j}.png")
    print(len(frames), "frames")
