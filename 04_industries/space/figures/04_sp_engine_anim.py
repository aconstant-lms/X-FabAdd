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


def hx(s):
    return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))


# colour code of the cycle slide (course convention): oxidiser pale cyan, fuel orange (feedstock), hot gas heat orange,
# pump white, turbine light grey, battery / current blue, chamber and nozzle slate (part)
OX, OX_D, OX_T = hx("BFE3EF"), hx("3F8FAE"), hx("DDF0F6")
FU, FU_D, FU_T = hx("F2A65A"), hx("B5651D"), hx("F7C899")
HOT, HOT_D, HOT_P = hx("E76F2E"), hx("B4501C"), hx("FBE0CF")
WHITE = (0.995, 0.995, 0.995)              # pure white is transparent in the GIF
TURB, TOOL_D = hx("D5D9DD"), hx("4A5259")
ELEC, ELEC_P = hx("1E78D6"), hx("E8F1FB")
SLATE, SLATE_L, SLATE_D = hx("A9B7C6"), hx("7F93A8"), hx("36475A")
HE, HE_T = hx("D9DDE1"), hx("EEF0F2")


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


def solid(sc, rings, body=LEFT, cap=TOP, cap_ring=-1, edge=INK):
    """Convex solid through the given 3D rings; the cap ring (default: last) is drawn as a face."""
    pts = [sc.p(*q) for rg in rings for q in rg]
    fill2d(sc, hull(pts), body, edge)
    if cap is not None:
        fill2d(sc, [sc.p(*q) for q in rings[cap_ring]], cap, edge)


def burner(sc, c, r, h):
    """gas generator or preburner: small vertical can in the hot-gas colour"""
    x, y, z = c
    solid(sc, [ring((x, y, z - h / 2), r), ring((x, y, z + h / 2), r)], body=HOT, cap=hx("F19A6A"), edge=HOT_D)


def spokes(sc, c, r, axis, ang, k=4, lw=1.3):
    for i in range(k):
        t = ang + 2 * math.pi * i / k
        a, b = r * math.cos(t), r * math.sin(t)
        x, y, z = c
        q = (x + a, y + b, z) if axis == "z" else (x, y + a, z + b) if axis == "x" else (x + a, y, z + b)
        sc.line(c, q, col=INK, lw=lw)


# ------------------------------------------------------------------ parts
def tank(sc, x, y, z0, z1, r, label_mark=None):
    """vertical propellant tank (cylinder + cap), coloured by its propellant"""
    body, cap, edge = (OX, OX_T, OX_D) if label_mark == "ox" else (FU, FU_T, FU_D) if label_mark == "fuel" else (LEFT, TOP, INK)
    pts = [sc.p(*q) for rg in (ring((x, y, z0), r), ring((x, y, z1), r)) for q in rg]
    fill2d(sc, hull(pts), body, edge)
    fill2d(sc, [sc.p(*q) for q in ring((x, y, z1), r)], cap, edge)
    return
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
    c.set_source_rgb(*HE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.1); c.stroke()
    c.arc(u - 0.35 * r * sc.s, v - 0.35 * r * sc.s, 0.18 * r * sc.s, 0, 2 * math.pi)
    c.set_source_rgb(*WHITE); c.fill()


def rotor(sc, x, y, z, r, length, axis, ang, body=None, blades=4):
    """pump or turbine: short cylinder on an axis, spokes turning on the visible face"""
    if axis == "x":
        a, b = (x - length / 2, y, z), (x + length / 2, y, z)
    elif axis == "z":
        a, b = (x, y, z - length / 2), (x, y, z + length / 2)
    else:
        a, b = (x, y - length / 2, z), (x, y + length / 2, z)
    turbine = body is not None
    solid(sc, [ring(a, r, axis), ring(b, r, axis)], body=TURB if turbine else WHITE, cap=hx("E6E9EC") if turbine else WHITE,
          edge=TOOL_D)
    spokes(sc, b, 0.8 * r, axis, ang, blades)


def add(a, b):
    return tuple(p + q for p, q in zip(a, b))


def box(sc, x, y, z, dx, dy, dz, cols=(ELEC_P, hx("C9DDF5"), hx("A9C8EE"))):
    sc.box(x - dx, y - dy, z - dz, x + dx, y + dy, z + dz, cols)


def revolved(sc, x, y, prof, body=SLATE_L, cap=SLATE):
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
    fill2d(sc, left + front_b + right + front_t, body, SLATE_D)
    if cap is not None:
        fill2d(sc, top, cap, SLATE_D)


def chamber(sc, x, y, ztop, scale=1.0):
    """thrust chamber: injector head, cylindrical chamber, throat, bell nozzle (vertical, nozzle down).
    Returns the exit centre and radius."""
    s = scale
    prof = [(ztop, 2.6 * s), (ztop - 4.6 * s, 2.6 * s), (ztop - 6.2 * s, 1.6 * s), (ztop - 7.2 * s, 1.3 * s),
            (ztop - 8.4 * s, 1.8 * s), (ztop - 10.5 * s, 2.8 * s), (ztop - 13 * s, 3.8 * s), (ztop - 15 * s, 4.4 * s)]
    revolved(sc, x, y, prof)
    solid(sc, [ring((x, y, ztop), 3.0 * s), ring((x, y, ztop + 0.9 * s), 3.0 * s)], body=SLATE, cap=hx("CBD4DE"), edge=SLATE_D)  # injector head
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
    c.set_source_rgb(*HOT_P); c.fill_preserve()
    c.set_source_rgb(*HOT); c.set_line_width(1.3); c.stroke()
    # shock diamonds
    n = 3
    for i in range(n):
        y0 = v + (0.12 + 0.24 * i) * L
        h = 0.11 * L
        ww = w * (0.55 - 0.1 * i)
        c.move_to(u, y0); c.line_to(u - ww, y0 + h); c.line_to(u, y0 + 2 * h); c.line_to(u + ww, y0 + h); c.close_path()
        c.set_source_rgb(*HOT); c.set_line_width(1.0); c.stroke()
    # a few flicker strokes at the edges
    for i in range(5):
        t = (phase * 0.35 + i / 5) % 1
        yy = v + (0.2 + 0.7 * t) * L
        side = -1 if i % 2 else 1
        xx = u + side * w * (1.05 - 0.9 * t)
        c.move_to(xx, yy); c.line_to(xx + side * 6, yy + 7)
        c.set_source_rgb(*HOT); c.set_line_width(1.0); c.stroke()


# ------------------------------------------------------------------ lines with moving markers
class Line:
    def __init__(self, pts, kind, lw=4.6, pipe=True):
        self.pts, self.kind, self.lw, self.pipe = pts, kind, lw, pipe

    def draw(self, sc, flow, phase, spacing=3.2):
        c = sc.c
        P = [sc.p(*q) for q in self.pts]
        outer, inner = {"ox": (OX_D, OX), "fuel": (FU_D, FU), "gas": (HOT_D, hx("F5B48E")), "he": (hx("8C949C"), HE_T),
                        "elec": (ELEC, ELEC_P)}[self.kind]
        for col, w in ((outer, self.lw + 2.2), (inner, self.lw)) if self.pipe else ():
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
            c.arc(u, v, 2.0, 0, 2 * math.pi); c.set_source_rgb(*WHITE); c.fill_preserve()
            c.set_source_rgb(*OX_D); c.set_line_width(1.2); c.stroke()
        elif k == "fuel":
            c.arc(u, v, 2.1, 0, 2 * math.pi); c.set_source_rgb(*FU_D); c.fill()
        elif k == "he":
            c.arc(u, v, 1.1, 0, 2 * math.pi); c.set_source_rgb(0.55, 0.55, 0.55); c.fill()
        elif k == "elec":
            c.arc(u, v, 1.3, 0, 2 * math.pi); c.set_source_rgb(*ELEC); c.fill()
        else:  # gas: short dash along the line
            L = math.dist(a, b) or 1
            dx, dy = (b[0] - a[0]) / L * 2.6, (b[1] - a[1]) / L * 2.6
            c.move_to(u - dx, v - dy); c.line_to(u + dx, v + dy)
            c.set_source_rgb(*HOT_D); c.set_line_width(1.6); c.stroke()


# ------------------------------------------------------------------ colour GIF
def save_colour_gif(frames, path, ms=40):
    """one adaptive palette for all frames; pure white becomes transparent"""
    from PIL import Image
    w, h = frames[0].size
    pick = frames[:: max(1, len(frames) // 8)]
    sheet = Image.new("RGB", (w, h * len(pick)), (255, 255, 255))
    for i, im in enumerate(pick):
        sheet.paste(im.convert("RGB"), (0, i * h))
    pal_img = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    pal = pal_img.getpalette()[: 255 * 3] + [255, 255, 255]
    ref = Image.new("P", (1, 1)); ref.putpalette(pal)
    out = []
    for im in frames:
        rgb = im.convert("RGB")
        q = rgb.quantize(palette=ref, dither=Image.Dither.NONE)
        mask = Image.eval(rgb.convert("L"), lambda v: 255 if v == 255 else 0)   # exact white only (approx.)
        white = [(r, g, b) == (255, 255, 255) for r, g, b in rgb.getdata()]
        data = [255 if wt else min(p, 254) for p, wt in zip(q.getdata(), white)]
        q.putdata(data)
        out.append(q)
    out[0].save(path, save_all=True, append_images=out[1:], duration=ms, loop=0, transparency=255, disposal=2, optimize=False)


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
    save_colour_gif(frames, str(out), ms=ms)
    if stills:
        frames[0].save(stills)
    return len(frames)
