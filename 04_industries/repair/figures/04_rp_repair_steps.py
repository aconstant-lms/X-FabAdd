"""Five-step additive repair of a turbine blade tip (course drawing, Ashby style: plain side view,
pale flat fills, thin dark outlines, no text in the picture).

Writes 04_rp_repair_steps_1.png ... _5.png next to this file:
1 remove damage, 2 rebuild by AM (powder DED), 3 machine to shape, 4 heat-treat and inspect,
5 back in service.  Run:  python 04_rp_repair_steps.py
"""
import math
from pathlib import Path
import cairo

HERE = Path(__file__).parent
W, H, S = 390, 430, 2          # logical size (px) and supersampling for the PNG

INK = (0.106, 0.141, 0.200)
METAL = (0.80, 0.82, 0.86)
METAL_DARK = (0.68, 0.71, 0.76)
REMOVED = (0.95, 0.77, 0.72)
DEPOSIT = (0.91, 0.64, 0.48)
NEW = (0.93, 0.76, 0.62)
GLOW = (1.0, 0.62, 0.20)
HEAT = (0.85, 0.40, 0.12)
SCAN = (0.18, 0.37, 0.62)
GREEN = (0.12, 0.48, 0.36)
BG = (0.984, 0.980, 0.969)

# blade geometry (logical px): root at the bottom, tip at y = TIP
ROOT_Y, PLAT_Y, TIP = 395, 330, 70
CUT = 150          # machined face before deposition
XL0, XR0 = 120, 270  # airfoil edges at the platform
XL1, XR1 = 145, 255  # airfoil edges at the tip (tapered)


def edge(y):
    """x of leading / trailing edge at height y (straight taper)."""
    t = (PLAT_Y - y) / (PLAT_Y - TIP)
    return XL0 + (XL1 - XL0) * t, XR0 + (XR1 - XR0) * t


def surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * S, H * S)
    c = cairo.Context(s)
    c.scale(S, S)
    c.set_source_rgb(*BG); c.paint()
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    return s, c


def fill_stroke(c, fill, lw=2.0, colour=INK):
    c.set_source_rgb(*fill); c.fill_preserve()
    c.set_source_rgb(*colour); c.set_line_width(lw); c.stroke()


def root(c):
    # fir-tree root and platform
    c.move_to(150, PLAT_Y + 18)
    for i in range(3):
        y = PLAT_Y + 26 + i * 16
        c.line_to(140 + i * 4, y); c.line_to(156 + i * 4, y + 8)
    c.line_to(170, ROOT_Y); c.line_to(220, ROOT_Y)
    for i in reversed(range(3)):
        y = PLAT_Y + 26 + i * 16
        c.line_to(234 - i * 4, y + 8); c.line_to(250 - i * 4, y)
    c.line_to(240, PLAT_Y + 18); c.close_path()
    fill_stroke(c, METAL_DARK)
    c.rectangle(95, PLAT_Y, 200, 18)
    fill_stroke(c, METAL_DARK)


def airfoil(c, top, fill=METAL, jagged=False):
    xl, xr = edge(PLAT_Y)
    tl, tr = edge(top)
    c.move_to(xl, PLAT_Y); c.line_to(tl, top)
    if jagged:   # worn, eroded tip
        pts = [(tl + 12, top + 10), (tl + 25, top + 2), (tl + 40, top + 16), (tl + 58, top + 6),
               (tl + 72, top + 20), (tl + 88, top + 9), (tr - 6, top + 14)]
        for p in pts: c.line_to(*p)
    c.line_to(tr, top); c.line_to(xr, PLAT_Y); c.close_path()
    fill_stroke(c, fill)
    # a few cooling-hole marks to read as a blade
    c.set_source_rgb(*INK)
    for k in range(4):
        y = PLAT_Y - 40 - k * 45
        if y > top + 15:
            x = edge(y)[0] + 14
            c.arc(x, y, 2.2, 0, 2 * math.pi); c.fill()


def airfoil_path(c, top, jagged=False):
    xl, xr = edge(PLAT_Y); tl, tr = edge(top)
    c.move_to(xl, PLAT_Y); c.line_to(tl, top)
    if jagged:
        pts = [(tl + 12, top + 10), (tl + 25, top + 2), (tl + 40, top + 16), (tl + 58, top + 6),
               (tl + 72, top + 20), (tl + 88, top + 9), (tr - 6, top + 14)]
        for p in pts: c.line_to(*p)
    c.line_to(tr, top); c.line_to(xr, PLAT_Y); c.close_path()


def nominal_tip(c):
    """dashed outline of the original (drawing) tip"""
    tl, tr = edge(TIP); cl, cr = edge(CUT)
    c.save(); c.set_dash([6, 5]); c.set_line_width(1.6); c.set_source_rgb(*INK)
    c.move_to(cl, CUT); c.line_to(tl, TIP); c.line_to(tr, TIP); c.line_to(cr, CUT); c.stroke(); c.restore()


def beads(c, top, extra=6, fill=DEPOSIT):
    """layered deposit from CUT up to top, slightly oversize"""
    n = 7; h = (CUT - top) / n
    for i in range(n):
        y0 = CUT - i * h; y1 = y0 - h
        l0 = edge(y0)[0] - extra; r0 = edge(y0)[1] + extra
        c.save()
        c.move_to(l0, y0)
        c.curve_to(l0 - 4, y0 - h * 0.3, l0 - 4, y1 + h * 0.3, l0 + 2, y1)
        c.line_to(r0 - 2, y1)
        c.curve_to(r0 + 4, y1 + h * 0.3, r0 + 4, y0 - h * 0.3, r0, y0)
        c.close_path()
        fill_stroke(c, fill, 1.4)
        c.restore()


def hatch(c, x0, y0, x1, y1, colour=INK, step=8):
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_source_rgb(*colour); c.set_line_width(1.0)
    for k in range(-50, 60):
        x = x0 + k * step
        c.move_to(x, y1); c.line_to(x + (y1 - y0), y0)
    c.stroke(); c.restore()


def save(s, n):
    out = HERE / f'04_rp_repair_steps_{n}.png'
    s.write_to_png(str(out)); print(out.name)


# 1 remove damage -----------------------------------------------------------
s, c = surface()
root(c)
# worn blade up to a jagged tip; zone above CUT removed (hatched)
airfoil(c, TIP + 12, METAL, jagged=True)
cl, cr = edge(CUT)
c.save(); airfoil_path(c, TIP + 12, jagged=True); c.clip()
c.rectangle(0, 0, W, CUT); c.clip()
c.set_source_rgb(*REMOVED); c.paint(); hatch(c, 100, TIP, 300, CUT, (0.75, 0.30, 0.22)); c.restore()
airfoil_path(c, TIP + 12, jagged=True); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
c.save(); c.set_dash([6, 5]); c.set_source_rgb(*INK); c.set_line_width(1.8)
c.move_to(cl - 30, CUT); c.line_to(cr + 30, CUT); c.stroke(); c.restore()
# cutting wheel at the cut line
c.arc(cr + 62, CUT, 26, 0, 2 * math.pi); fill_stroke(c, METAL_DARK)
for k in range(12):
    a = k * math.pi / 6
    c.move_to(cr + 62 + 26 * math.cos(a), CUT + 26 * math.sin(a)); c.line_to(cr + 62 + 32 * math.cos(a + 0.2), CUT + 32 * math.sin(a + 0.2))
c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
c.arc(cr + 62, CUT, 5, 0, 2 * math.pi); c.fill()
save(s, 1)

# 2 rebuild by AM (powder DED) ---------------------------------------------
s, c = surface()
root(c)
airfoil(c, CUT)
beads(c, TIP + 34)
# nozzle, powder cone and laser
nx, ny = 200, 20
c.move_to(nx - 26, ny - 12); c.line_to(nx + 26, ny - 12); c.line_to(nx + 10, ny + 28); c.line_to(nx - 10, ny + 28); c.close_path()
fill_stroke(c, METAL_DARK)
c.save(); c.set_source_rgba(*GLOW, 0.35)
c.move_to(nx - 8, ny + 28); c.line_to(nx + 8, ny + 28); c.line_to(nx + 3, TIP + 34); c.line_to(nx - 3, TIP + 34); c.close_path(); c.fill(); c.restore()
c.set_source_rgb(*GLOW); c.set_line_width(2.4); c.move_to(nx, ny + 28); c.line_to(nx, TIP + 34); c.stroke()
c.set_source_rgb(*INK)
for k in range(14):
    t = k / 13; y = ny + 34 + t * (TIP + 28 - ny - 34)
    for side in (-1, 1):
        c.arc(nx + side * (10 - 7 * t) + side * ((k * 7) % 3), y, 1.3, 0, 2 * math.pi); c.fill()
rg = cairo.RadialGradient(nx, TIP + 34, 1, nx, TIP + 34, 18)
rg.add_color_stop_rgba(0, 1, 0.95, 0.7, 1); rg.add_color_stop_rgba(1, *GLOW, 0)
c.set_source(rg); c.arc(nx, TIP + 34, 18, 0, 2 * math.pi); c.fill()
save(s, 2)

# 3 machine to shape --------------------------------------------------------
s, c = surface()
root(c)
airfoil(c, CUT)
beads(c, TIP - 6, extra=9, fill=(0.95, 0.80, 0.70))
# machined part of the deposit (left of the cutter) at final shape
tl, tr = edge(TIP); cl, cr = edge(CUT)
c.move_to(cl, CUT); c.line_to(tl, TIP); c.line_to(tr, TIP); c.line_to(cr, CUT); c.close_path()
fill_stroke(c, NEW, 1.6)
nominal_tip(c)
# end mill on the trailing edge
mx = cr + 22
c.rectangle(mx - 12, TIP - 40, 24, 110); fill_stroke(c, METAL_DARK)
c.set_source_rgb(*INK); c.set_line_width(1.3)
for k in range(6):
    y = TIP + 10 + k * 10
    c.move_to(mx - 12, y); c.line_to(mx + 12, y - 8)
c.stroke()
c.rectangle(mx - 18, TIP - 70, 36, 30); fill_stroke(c, METAL)
# chips
for (dx, dy) in ((32, 50), (40, 70), (28, 85), (46, 40)):
    c.move_to(mx + dx, TIP + dy); c.curve_to(mx + dx + 5, TIP + dy - 6, mx + dx + 9, TIP + dy + 2, mx + dx + 4, TIP + dy + 6)
c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
save(s, 3)

# 4 heat-treat and inspect --------------------------------------------------
s, c = surface()
# furnace frame
c.rectangle(55, 40, 280, 372); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
root(c)
tl, tr = edge(TIP); cl, cr = edge(CUT)
airfoil(c, CUT)
c.move_to(cl, CUT); c.line_to(tl, TIP); c.line_to(tr, TIP); c.line_to(cr, CUT); c.close_path()
fill_stroke(c, NEW, 1.6)
# heat waves on the left
c.set_source_rgb(*HEAT); c.set_line_width(2.4)
for k in range(3):
    x = 75 + k * 14
    c.move_to(x, 330)
    for j in range(10):
        c.curve_to(x + 7, 310 - j * 26, x - 7, 300 - j * 26, x, 290 - j * 26)
    c.stroke()
# inspection probe and scan lines on the right
c.rectangle(300, 92, 26, 52); fill_stroke(c, (0.75, 0.82, 0.92), 1.8)
c.save(); c.set_source_rgb(*SCAN); c.set_line_width(1.6); c.set_dash([5, 4])
for k in range(5):
    c.move_to(300, 100 + k * 9); c.line_to(tr + 2, TIP + 8 + k * 11)
c.stroke(); c.restore()
save(s, 4)

# 5 back in service ---------------------------------------------------------
s, c = surface()
root(c)
tl, tr = edge(TIP); cl, cr = edge(CUT)
airfoil(c, CUT)
c.move_to(cl, CUT); c.line_to(tl, TIP); c.line_to(tr, TIP); c.line_to(cr, CUT); c.close_path()
fill_stroke(c, NEW, 1.6)
# rotation arrow around the blade
c.set_source_rgb(*INK); c.set_line_width(2.4)
R, CX, CY = 250, 195, 300
c.arc(CX, CY, R, math.radians(236), math.radians(300)); c.stroke()
a = math.radians(300); ax, ay = CX + R * math.cos(a), CY + R * math.sin(a)
c.move_to(ax + 14, ay + 6); c.line_to(ax - 6, ay - 12); c.line_to(ax - 8, ay + 12); c.close_path(); c.fill()
# check mark
c.set_source_rgb(*GREEN); c.set_line_width(7)
c.move_to(300, 330); c.line_to(318, 350); c.line_to(352, 300); c.stroke()
save(s, 5)
