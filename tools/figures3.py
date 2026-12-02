"""Чертежи к темам, добавленным для подготовки к mid-term (измерения, свободное падение и дополнения)."""
import math

from figures import BLUE, GREEN, MUTED, ORANGE, RED, TEXT, YELLOW, S, fig
from figures2 import box, curve


def dim(s, x1, x2, y, label, c=MUTED):
    """Горизонтальная размерная линия с засечками."""
    s.line(x1, y, x2, y, c, 1.5).line(x1, y - 6, x1, y + 6, c, 1.5).line(x2, y - 6, x2, y + 6, c, 1.5)
    return s.text((x1 + x2) / 2, y - 9, label, c, 15)


def vdim(s, x, y1, y2, label, c=MUTED, anchor="start"):
    """Вертикальная размерная линия с засечками."""
    s.line(x, y1, x, y2, c, 1.5).line(x - 6, y1, x + 6, y1, c, 1.5).line(x - 6, y2, x + 6, y2, c, 1.5)
    return s.text(x + (10 if anchor == "start" else -10), (y1 + y2) / 2 + 5, label, c, 15, anchor)


# ================= 11. Измерения =================
@fig
def meas_ruler():
    s = S(640, 200, "Reading a ruler: two certain digits and one estimated digit, 4.36 centimetres")
    x0, k = 80, 100  # 100 px на сантиметр
    s.rect(60, 95, 540, 44, MUTED)
    for i in range(51):
        x = x0 + i * k / 10
        L = 22 if i % 10 == 0 else 14 if i % 5 == 0 else 8
        s.line(x, 95, x, 95 + L, TEXT if i % 10 == 0 else MUTED, 1.6 if i % 10 == 0 else 1)
        if i % 10 == 0:
            s.text(x, 134, str(i // 10), TEXT, 14)
    s.rect(x0, 52, 4.36 * k, 36, BLUE)
    s.line(x0 + 4.36 * k, 45, x0 + 4.36 * k, 95, YELLOW, 1.5, "4 4")
    s.text(x0 + 4.36 * k - 8, 40, "end of the object", YELLOW, 14, "end")
    s.text(320, 168, "reading: 4.36 cm   (4 and 3 are certain, 6 is estimated)", TEXT, 15)
    s.text(320, 190, "3 significant figures", GREEN, 15)
    return s.svg()


@fig
def meas_digits():
    s = S(700, 290, "Which digits are significant: leading zeros are not, trailing zeros in a whole number are ambiguous")
    x0, step = 250, 32
    row1 = [("0", MUTED), (".", MUTED), ("0", MUTED), ("3", GREEN), ("0", GREEN), ("7", GREEN), ("0", GREEN)]
    for i, (ch, c) in enumerate(row1):
        s.text(x0 + i * step, 82, ch, c, 34)
    X = lambda i: x0 + i * step
    s.line(X(0) - 12, 50, X(2) + 12, 50, MUTED, 2).text(X(1), 36, "leading zeros: only show where the point is", MUTED, 14)
    s.line(X(3) - 12, 96, X(6) + 12, 96, GREEN, 2).text(X(4.5), 120, "4 significant figures (the last zero was measured)", GREEN, 14)
    s.text(110, 82, "0.03070 =", TEXT, 16, "end")
    row2 = [("5", GREEN), ("0", GREEN), ("8", GREEN), ("0", ORANGE)]
    for i, (ch, c) in enumerate(row2):
        s.text(x0 + i * step, 212, ch, c, 34)
    s.text(X(3), 170, "?", ORANGE, 20)
    s.text(110, 212, "5080 =", TEXT, 16, "end")
    s.line(X(0) - 12, 226, X(2) + 12, 226, GREEN, 2)
    s.text(350, 256, "is the last zero measured or just a placeholder? Standard form decides:", ORANGE, 14)
    s.text(350, 278, "5.08·10³ has 3 significant figures, 5.080·10³ has 4", ORANGE, 14)
    return s.svg()


@fig
def meas_round():
    s = S(680, 210, "Rounding 7.2649 to three significant figures gives 7.26, because it lies below the midpoint 7.265")
    X = lambda v: 60 + (v - 7.255) * 28000
    s.line(40, 110, 640, 110, MUTED, 2)
    for v, lab in ((7.26, "7.26"), (7.27, "7.27")):
        s.line(X(v), 98, X(v), 122, TEXT, 2).text(X(v), 145, lab, TEXT, 17)
    s.line(X(7.265), 75, X(7.265), 130, MUTED, 1.5, "5 5").text(X(7.265), 150, "7.265", MUTED, 14)
    s.text(X(7.265), 166, "midpoint", MUTED, 13)
    s.dot(X(7.2649), 110, ORANGE, 6).text(X(7.2649) - 8, 90, "7.2649", ORANGE, 16, "end")
    s.arrow(X(7.2649) - 4, 60, X(7.26) + 4, 60, GREEN).text(X(7.2625), 48, "nearest: 7.26 ✓", GREEN, 15)
    s.text(340, 196, "rounding twice, 7.2649 → 7.265 → 7.27, is wrong ✗", RED, 15)
    return s.svg()


# ================= 12. Свободное падение =================
@fig
def ff_axis():
    s = S(520, 330, "A ball thrown vertically upwards: y axis up, initial velocity up, acceleration g down")
    s.ground(60, 470, 290)
    s.arrow(110, 290, 110, 30, MUTED, 2).text(98, 40, "y", MUTED, 17, "end", True)
    s.line(104, 278, 116, 278, MUTED, 2).text(96, 283, "0", MUTED, 15, "end")
    s.circle(230, 278, 11, BLUE)
    s.line(230, 255, 230, 82, MUTED, 1.4, "5 6")
    s.raw('<circle cx="230" cy="70" r="11" fill="none" stroke="#58c4dd" stroke-width="2" stroke-dasharray="4 4"/>')
    s.text(252, 75, "top: v = 0, a = g", TEXT, 15, "start")
    s.force(230, 265, 230, 185, "v_0", GREEN, 10, 10, size=17)
    s.force(330, 140, 330, 215, "g", RED, 10, 4, size=18)
    vdim(s, 420, 70, 278, "h_max")
    s.text(270, 318, "a = g downwards on the way up, at the top and on the way down", MUTED, 14)
    return s.svg()


@fig
def ff_graphs():
    s = S(760, 300, "Graphs for a vertical throw: y of t is a parabola, v_y of t is a straight line through zero at the top")
    s.text(190, 22, "position y(t)", MUTED, 15).text(570, 22, "velocity v_y(t)", MUTED, 15)
    s.axes(60, 160, 300, 125, "t", "y")
    X = lambda t: 60 + t * 65
    Y = lambda y: 160 - y * 5
    curve(s, X, Y, lambda t: 20 * t - 5 * t * t, 0, 4)
    s.line(X(2), Y(20), X(2), 160, MUTED, 1.4, "5 5").line(60, Y(20), X(2), Y(20), MUTED, 1.4, "5 5")
    s.text(X(2), 180, "t_up", TEXT, 15).text(X(4), 180, "2t_up", TEXT, 15).text(52, Y(20) + 5, "h_max", TEXT, 14, "end")
    s.dot(X(2), Y(20), GREEN, 5).dot(X(4), 160, ORANGE, 5)
    s.axes(450, 150, 290, 125, "t", "v_y", 125)
    X2 = lambda t: 450 + t * 65
    Y2 = lambda v: 150 - v * 5
    s.line(X2(0), Y2(20), X2(4), Y2(-20), BLUE, 3)
    s.dot(X2(2), 150, GREEN, 5).text(X2(2) - 8, 172, "top: v_y = 0", GREEN, 14, "end")
    s.text(442, Y2(20) + 5, "v_0", TEXT, 15, "end").text(442, Y2(-20) + 5, "−v_0", TEXT, 15, "end")
    s.line(450, Y2(-20), X2(4), Y2(-20), MUTED, 1.4, "5 5")
    s.text(X2(3.2), Y2(8), "slope = −g", BLUE, 15)
    s.text(X2(1), 290, "areas above and below the axis are equal: back to y = 0", MUTED, 13)
    return s.svg()


@fig
def ff_cliff():
    s = S(560, 340, "A stone thrown upwards from the edge of a fifteen metre cliff lands at y equal to minus fifteen metres")
    s.ground(40, 260, 110).line(260, 110, 260, 300, TEXT, 2).ground(260, 380, 300)
    k = 190 / 15
    s.circle(285, 104, 9, BLUE)
    s.force(285, 92, 285, 40, "v_0 = 10 m/s", GREEN, -10, 8, "end", 15)
    s.line(300, 40, 300, 288, MUTED, 1.4, "5 6").arrow(300, 250, 300, 288, MUTED, 1.4)
    s.circle(300, 291, 7, BLUE)
    s.arrow(450, 310, 450, 30, MUTED, 2).text(438, 40, "y", MUTED, 17, "end", True)
    for y, lab in ((0, "0"), (5, "5 m"), (-15, "−15 m")):
        s.line(444, 110 - y * k, 456, 110 - y * k, MUTED, 2).text(464, 115 - y * k, lab, MUTED, 15, "start")
    s.line(300, 110, 444, 110, MUTED, 1, "3 6")
    s.text(150, 140, "cliff, 15 m", MUTED, 15)
    s.text(340, 330, "lands at y = −15 m", ORANGE, 15)
    return s.svg()


# ================= дополнения к темам 2, 6, 9 =================
@fig
def kin_circle():
    s = S(460, 325, "On a roundabout the speed is constant but the direction of velocity keeps changing")
    cx, cy, r = 230, 145, 100
    s.circle(cx, cy, r, MUTED, "none")
    for deg in (90, 210, 330):
        a = math.radians(deg)
        px, py = cx + r * math.cos(a), cy - r * math.sin(a)
        dx, dy = -math.sin(a), -math.cos(a)
        s.dot(px, py, BLUE, 5).arrow(px, py, px + 75 * dx, py + 75 * dy, GREEN)
        s.text(px + 90 * dx, py + 90 * dy + 5, "v", GREEN, 17, it=True)
    s.text(cx, cy + 5, "|v| = 10 m/s", TEXT, 15)
    s.text(cx, 314, "same length of the arrows, different directions", MUTED, 14)
    return s.svg()


@fig
def pul_distance():
    s = S(640, 330, "A movable pulley: when the free end goes up by x, the load rises by x over 2")

    def panel(ox, end_y, pul_y, title):
        s.text(ox + 110, 22, title, MUTED, 15)
        s.ground(ox + 30, ox + 96, 50, True)
        s.line(ox + 76, 50, ox + 76, pul_y, TEXT).pulley(ox + 100, pul_y, 24)
        s.path(f"M{ox+76},{pul_y} A24,24 0 0 0 {ox+124},{pul_y}", TEXT, 2)
        s.line(ox + 124, pul_y, ox + 124, end_y, TEXT)
        s.arrow(ox + 124, end_y, ox + 124, end_y - 30, YELLOW)
        s.line(ox + 100, pul_y, ox + 100, pul_y + 40, TEXT)
        box(s, ox + 100, pul_y + 40, "m", BLUE)

    panel(20, 140, 220, "before")
    panel(330, 60, 180, "after")
    s.line(440, 140, 500, 140, MUTED, 1, "3 5").line(130, 140, 160, 140, MUTED, 1, "3 5")
    vdim(s, 490, 60, 140, "x", YELLOW)
    s.line(370, 256, 470, 256, MUTED, 1, "3 5").line(400, 296, 470, 296, MUTED, 1, "3 5")
    vdim(s, 480, 256, 296, "x/2", BLUE)
    s.line(40, 296, 160, 296, MUTED, 1, "3 5")
    return s.svg()


@fig
def st_hinge():
    s = S(640, 320, "A beam on a hinge held by a vertical rope, with a load hanging from it; all forces on the beam")
    s.wall(30, 290, 80, True)
    s.ground(520, 610, 40, True).line(560, 40, 560, 150, TEXT, 2)
    s.rect(80, 150, 480, 12, BLUE, r=2)
    s.circle(80, 156, 6, TEXT)
    s.line(240, 162, 240, 252, TEXT, 2)
    box(s, 240, 252, "30 kg", ORANGE, 64, 34)
    s.force(578, 150, 578, 70, "T", YELLOW, 8, 4, size=17)
    s.force(320, 162, 320, 240, "mg", RED, 8, 4, size=16)
    s.force(254, 162, 254, 236, "Mg", ORANGE, 8, 4, size=16)
    s.force(96, 150, 96, 70, "R = ?", GREEN, 8, 4, size=16)
    s.text(110, 182, "A", TEXT, 16).text(546, 182, "B", TEXT, 16).text(226, 182, "C", TEXT, 16)
    dim(s, 80, 240, 128, "1.0 m")
    dim(s, 80, 560, 310, "3.0 m")
    s.line(80, 296, 80, 300, MUTED, 1).line(560, 165, 560, 296, MUTED, 1, "3 5")
    return s.svg()
