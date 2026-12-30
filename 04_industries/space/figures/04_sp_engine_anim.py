"""Isometric line-art parts for the engine-cycle animations of the space deck (04_sp_*_animation.py).

Same look as the process GIFs of chapter 02 (tools/iso_anim.py): grey line art on white, white becomes transparent.
Propellants are told apart by the markers that move along the lines:
  oxidiser = hollow circles, fuel = dark dots, hot gas = light dashes, helium = small grey dots.
Each script builds a list of parts once and calls frame(t) for every frame.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from iso_anim import Scene, save_gif, TOP, LEFT, RIGHT, PART_TOP, PART_L, PART_R, INK  # noqa: E402

DARK = (0.30, 0.30, 0.30)
GAS = (0.62, 0.62, 0.62)


# ------------------------------------------------------------------ geometry helpers
def P(h, z, d=0.0):
    """scene point from screen-horizontal position h, height z and depth d (into the picture)"""
    return (h / 2 + d, -h / 2 + d, z)


def ring(c, r, axis="z", n=48):
    x, y, z = c
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        a, b = r * math.cos(t), r * math.sin(t)
        out.append((x + a, y + b, z) if axis == "z" else (x, y + a, z + b) if axis == "x" else (x + a, y, z + b))
    return out


def hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def fill2d(sc, pts, fill, stroke=INK, lw=1.1):
    c = sc.c
    c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path()
    c.set_source_rgb(*fill)
    c.fill_preserve()
    c.set_source_rgb(*stroke)
    c.set_line_width(lw)
    c.stroke()


def solid(sc, rings, body=LEFT, cap=TOP, cap_ring=-1):
    """Convex solid through the given 3D rings; the cap ring (default: last) is drawn as a face."""
    pts = [sc.p(*q) for rg in rings for q in rg]
    fill2d(sc, hull(pts), body)
    if cap is not None:
        fill2d(sc, [sc.p(*q) for q in rings[cap_ring]], cap)


def spokes(sc, c, r, axis, ang, k=4, lw=1.3):
    for i in range(k):
        t = ang + 2 * math.pi * i / k
        a, b = r * math.cos(t), r * math.sin(t)
        x, y, z = c
        q = (x + a, y + b, z) if axis == "z" else (x, y + a, z + b) if axis == "x" else (x + a, y, z + b)
        sc.line(c, q, col=INK, lw=lw)


# ------------------------------------------------------------------ parts
def tank(sc, x, y, z0, z1, r, label_mark=None):
    """vertical propellant tank with domed look (cylinder + cap)"""
    solid(sc, [ring((x, y, z0), r), ring((x, y, z1), r)])
    if label_mark == "ox":       # small marker on the cap, as on the lines
        u, v = sc.p(x + 0.45 * r, y + 0.45 * r, z1)
        sc.c.arc(u, v, 4, 0, 2 * math.pi); sc.c.set_source_rgb(1, 1, 1); sc.c.fill_preserve()
        sc.c.set_source_rgb(*INK); sc.c.set_line_width(1.2); sc.c.stroke()
    elif label_mark == "fuel":
        u, v = sc.p(x + 0.45 * r, y + 0.45 * r, z1)
        sc.c.arc(u, v, 4, 0, 2 * math.pi); sc.c.set_source_rgb(*DARK); sc.c.fill()


def sphere(sc, x, y, z, r):
    u, v = sc.p(x, y, z)
    c = sc.c
    c.arc(u, v, r * sc.s, 0, 2 * math.pi)
    c.set_source_rgb(*TOP); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.1); c.stroke()
    c.arc(u - 0.35 * r * sc.s, v - 0.35 * r * sc.s, 0.18 * r * sc.s, 0, 2 * math.pi)
    c.set_source_rgb(1, 1, 1); c.fill()


def rotor(sc, x, y, z, r, length, axis, ang, body=LEFT, blades=4):
    """pump or turbine: short cylinder on an axis, spokes turning on the visible face"""
    if axis == "x":
        a, b = (x - length / 2, y, z), (x + length / 2, y, z)
    elif axis == "z":
        a, b = (x, y, z - length / 2), (x, y, z + length / 2)
    else:
        a, b = (x, y - length / 2, z), (x, y + length / 2, z)
    solid(sc, [ring(a, r, axis), ring(b, r, axis)], body=body)
    spokes(sc, b, 0.8 * r, axis, ang, blades)


def add(a, b):
    return tuple(p + q for p, q in zip(a, b))


def box(sc, x, y, z, dx, dy, dz, cols=(TOP, LEFT, RIGHT)):
    sc.box(x - dx, y - dy, z - dz, x + dx, y + dy, z + dz, cols)


def revolved(sc, x, y, prof, body=PART_L, cap=PART_TOP):
    """vertical solid of revolution from a profile [(z, r), ...] listed top to bottom; outline from the silhouette"""
    k = 1.2247 * sc.s                       # screen half width per unit radius
    cu, _ = sc.p(x, y, 0)
    left = [(cu - k * r, sc.p(x, y, z)[1]) for z, r in prof]
    right = [(cu + k * r, sc.p(x, y, z)[1]) for z, r in prof][::-1]
    zb, rb = prof[-1]
    zt, rt = prof[0]
    bot = [sc.p(*q) for q in ring((x, y, zb), rb, n=64)]
    front_b = [q for q in bot if q[1] >= sc.p(x, y, zb)[1]]
    front_b.sort(key=lambda q: q[0])
    top = [sc.p(*q) for q in ring((x, y, zt), rt, n=64)]
    front_t = sorted([q for q in top if q[1] >= sc.p(x, y, zt)[1]], key=lambda q: -q[0])
    fill2d(sc, left + front_b + right + front_t, body)
    if cap is not None:
        fill2d(sc, top, cap)


def chamber(sc, x, y, ztop, scale=1.0):
    """thrust chamber: injector head, cylindrical chamber, throat, bell nozzle (vertical, nozzle down).
    Returns the exit centre and radius."""
    s = scale
    prof = [(ztop, 2.6 * s), (ztop - 4.6 * s, 2.6 * s), (ztop - 6.2 * s, 1.6 * s), (ztop - 7.2 * s, 1.3 * s),
            (ztop - 8.4 * s, 1.8 * s), (ztop - 10.5 * s, 2.8 * s), (ztop - 13 * s, 3.8 * s), (ztop - 15 * s, 4.4 * s)]
    revolved(sc, x, y, prof)
    solid(sc, [ring((x, y, ztop), 3.0 * s), ring((x, y, ztop + 0.9 * s), 3.0 * s)], body=LEFT, cap=TOP)  # injector head
    return (x, y, ztop - 15 * s), 4.4 * s


def plume(sc, exit_c, r_exit, strength, phase, length=12.0):
    """flickering exhaust below the nozzle exit; strength 0..1 (ignition ramp)"""
    if strength <= 0:
        return
    c = sc.c
    u, v = sc.p(*exit_c)
    a = 1.2247 * r_exit * sc.s                     # half width of the exit ellipse on screen
    L = strength * length * sc.s * (1 + 0.06 * math.sin(3.1 * phase) + 0.04 * math.sin(7.3 * phase))
    w = a * (0.95 + 0.05 * math.sin(5 * phase))
    c.move_to(u - w, v)
    c.curve_to(u - 1.15 * w, v + 0.35 * L, u - 0.6 * w, v + 0.8 * L, u, v + L)
    c.curve_to(u + 0.6 * w, v + 0.8 * L, u + 1.15 * w, v + 0.35 * L, u + w, v)
    c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.set_source_rgb(*GAS); c.set_line_width(1.3); c.stroke()
    # shock diamonds
    n = 3
    for i in range(n):
        y0 = v + (0.12 + 0.24 * i) * L
        h = 0.11 * L
        ww = w * (0.55 - 0.1 * i)
        c.move_to(u, y0); c.line_to(u - ww, y0 + h); c.line_to(u, y0 + 2 * h); c.line_to(u + ww, y0 + h); c.close_path()
        c.set_source_rgb(*GAS); c.set_line_width(1.0); c.stroke()
    # a few flicker strokes at the edges
    for i in range(5):
        t = (phase * 0.35 + i / 5) % 1
        yy = v + (0.2 + 0.7 * t) * L
        side = -1 if i % 2 else 1
        xx = u + side * w * (1.05 - 0.9 * t)
        c.move_to(xx, yy); c.line_to(xx + side * 6, yy + 7)
        c.set_source_rgb(*GAS); c.set_line_width(1.0); c.stroke()


# ------------------------------------------------------------------ lines with moving markers
class Line:
    def __init__(self, pts, kind, lw=4.6, pipe=True):
        self.pts, self.kind, self.lw, self.pipe = pts, kind, lw, pipe

    def draw(self, sc, flow, phase, spacing=3.2):
        c = sc.c
        P = [sc.p(*q) for q in self.pts]
        for col, w in ((INK, self.lw + 2.2), ((1, 1, 1) if self.kind != "gas" else (0.93, 0.93, 0.93), self.lw)) if self.pipe else ():
            c.move_to(*P[0])
            for q in P[1:]:
                c.line_to(*q)
            c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1); c.stroke()
        if flow <= 0:
            return
        # markers by arc length (in screen px)
        seg = [math.dist(a, b) for a, b in zip(P, P[1:])]
        total = sum(seg)
        step = spacing * sc.s
        off = (phase * 0.45 * step) % step
        d = off
        while d < total:
            acc = 0
            for (a, b), L in zip(zip(P, P[1:]), seg):
                if d <= acc + L:
                    f = (d - acc) / L if L else 0
                    u, v = a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])
                    self.marker(c, u, v, a, b)
                    break
                acc += L
            d += step

    def marker(self, c, u, v, a, b):
        k = self.kind
        if k == "ox":
            c.arc(u, v, 2.0, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve()
            c.set_source_rgb(*INK); c.set_line_width(1.0); c.stroke()
        elif k == "fuel":
            c.arc(u, v, 2.1, 0, 2 * math.pi); c.set_source_rgb(*DARK); c.fill()
        elif k == "he":
            c.arc(u, v, 1.1, 0, 2 * math.pi); c.set_source_rgb(0.55, 0.55, 0.55); c.fill()
        elif k == "elec":
            c.arc(u, v, 1.2, 0, 2 * math.pi); c.set_source_rgb(0.15, 0.15, 0.15); c.fill()
        else:  # gas: short dash along the line
            L = math.dist(a, b) or 1
            dx, dy = (b[0] - a[0]) / L * 2.6, (b[1] - a[1]) / L * 2.6
            c.move_to(u - dx, v - dy); c.line_to(u + dx, v + dy)
            c.set_source_rgb(0.45, 0.45, 0.45); c.set_line_width(1.6); c.stroke()


# ------------------------------------------------------------------ timeline
def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 0.5 - 0.5 * math.cos(math.pi * t)


def run(draw, out, n_idle=8, n_start=22, n_steady=60, ms=40, ox=350, oy=150, s=6.0, stills=None, crop=(170, 530)):
    """draw(sc, flow, spin, burn, phase): flow 0..1 propellant flow, spin rotor speed 0..1, burn plume 0..1"""
    frames = []
    phase = ang = 0.0
    total = n_idle + n_start + n_steady
    for i in range(total):
        if i < n_idle:
            k = 0.0
        else:
            k = ease((i - n_idle) / n_start)
        burn = ease((i - n_idle - 0.45 * n_start) / (0.4 * n_start))
        phase += 0.25 + 0.75 * k
        ang += 0.45 * k
        sc = Scene(ox=ox, oy=oy, s=s)
        draw(sc, k, ang, burn, phase)
        frames.append(sc.image().crop((crop[0], 0, crop[1], 438)))
    start = n_idle + n_start
    frames = frames[start:] + frames[:start]      # open on the running engine (first frame = still in PDF exports)
    save_gif(frames, str(out), ms=ms)
    if stills:
        frames[0].save(stills)
    return len(frames)
