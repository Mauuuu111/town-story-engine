"""hospital: the big white room behind the hospital's front doors (saved set; metadata in hospital.json).

Back wall (y -11) with a 10-wide opening in the middle (x -5 .. 5, z 0 .. 8): put two "hospital_door" props at
[-2.5, -11, 0] and [2.5, -11, 0]. Outside is a paved yard under the real sky: actors may stand at y < -12.5.
Free corners for props: cage at [11, -5, 0] (screen-left), wall photo at [-11.5, -10.95, 3.2] (screen-right).
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, occluder, concrete_mat


def lamps(C, H, spots, lt):
    on = emit_mat("ward_panel", "#e9fbff", 2.6 if lt > 0.5 else 0.25)
    for (x, y, sx, sy) in spots:
        C.box((x, y, H - 0.1), (sx, sy, 0.2), on)


def build(rng, lk):
    X0, X1, Y0, Y1, H = -18.0, 18.0, -11.0, 15.0, 11.5
    lt = lk.get("lights", 1.0)
    floor = K.checker_mat("ward_floor", "#c9d6da", "#b3c4ca", 3.0, rough=0.25)
    plane("ward_floor", X0, Y0 - 0.5, X1, Y1 + 30, 0.0, floor)
    wall, low, trim = mat("ward_wall", "#dfe9ea", 0.8), mat("ward_low", "#6fa3a5", 0.6), mat("ward_trim", "#8b9aa3", 0.4)

    B = Batch("ward_back")
    for (xa, xb, za, zb) in ((X0, -5.0, 0, H), (5.0, X1, 0, H), (-5.0, 5.0, 8.05, H)):
        B.box(((xa + xb) / 2, Y0 - 0.25, (za + zb) / 2), (xb - xa, 0.5, zb - za), wall)
        if za == 0:
            B.box(((xa + xb) / 2, Y0 + 0.04, 1.5), (xb - xa, 0.1, 3.0), low)
            B.box(((xa + xb) / 2, Y0 + 0.07, 3.05), (xb - xa, 0.16, 0.18), trim)
    for x in (-5.15, 5.15):
        B.box((x, Y0, 4.1), (0.4, 0.9, 8.2), trim)
    B.box((0, Y0, 8.25), (10.7, 0.9, 0.45), trim)
    red = emit_mat("ward_cross", "#ff3b3b", 1.5)
    B.box((0, Y0 + 0.1, 9.9), (1.9, 0.12, 0.6), red)
    B.box((0, Y0 + 0.12, 9.9), (0.6, 0.12, 1.9), red)
    cutaway(B.build(), (0, Y0, 0), (0, 1, 0))

    def side(name, c, s, p, n):
        W = Batch(name)
        W.box((c[0], c[1], H / 2), (s[0], s[1], H), wall)
        W.box((c[0] + n[0] * 0.3, c[1] + n[1] * 0.3, 1.5), (s[0] if n[1] else 0.1, s[1] if n[0] else 0.1, 3.0), low)
        cutaway(W.build(), p, n)
    side("ward_left", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    side("ward_right", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0))
    side("ward_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))

    D = Batch("ward_bench")                    # steel bench with monitors and green bottles along the right wall
    steel, dark = mat("ward_steel", "#aab6bd", 0.3, spec=0.7), mat("ward_dark", "#20262d", 0.4)
    D.box((X0 + 1.6, 0.0, 3.0), (2.8, 13.0, 0.25), steel)
    for y in (-6.0, 0.0, 6.0):
        D.box((X0 + 1.6, y, 1.45), (2.4, 0.3, 2.9), steel)
    for k, y in enumerate((-4.5, 0.5)):
        D.box((X0 + 1.2, y, 4.5), (0.35, 3.0, 2.1), dark)
        D.box((X0 + 1.4, y, 4.5), (0.06, 2.7, 1.8), emit_mat("ward_screen%d" % k, ("#2fd38a", "#36a4d8")[k], 1.1))
        for j, h in enumerate((0.3, 0.9, 0.5, 1.2, 0.4)):
            D.box((X0 + 1.45, y - 1.0 + j * 0.5, 3.8 + h / 2), (0.05, 0.18, h), emit_mat("ward_bar", "#eafff4", 1.4))
    for k in range(5):
        D.cone((X0 + 1.7, 3.2 + k * 0.8, 3.1), 0.28, 0.28, 0.8, emit_mat("ward_bottle", "#6cf0a2", 1.3), sides=12)
    occluder(D.build())

    C = Batch("ward_ceiling")
    C.box((0, 2, H + 0.2), (X1 - X0 + 1, Y1 - Y0 + 1, 0.4), mat("ward_ceil", "#cfd9dc", 0.8))
    lamps(C, H, ((-8, -3, 7, 1.6), (8, -3, 7, 1.6), (-8, 6, 7, 1.6), (8, 6, 7, 1.6)), lt)
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 2.0, H - 0.5), (16.0, 16.0), 1100.0 * lt, "#dff4ff", shadow=True, square=True)

    # ---- outside the doors: paved yard, low wall, dark houses far away
    plane("ward_yard", -300, -400, 300, Y0 - 0.5, -0.02, concrete_mat("ward_paving", "#a99fa8"))
    O = Batch("ward_out")
    dark_h, roof = mat("far_house", "#7a6a7c", 0.9), mat("far_roof", "#4a4458", 0.9)
    for k, x in enumerate((-62, -34, -6, 24, 54)):
        O.box((x, -90.0, 6.0), (20.0, 12.0, 12.0), dark_h)
        O.box((x, -90.0, 13.0), (22.0, 14.0, 2.0), roof)
    O.build()
    S.point((-2.0, -14.5, 9.0), "#ffd0b0", 900.0, 1.5)          # dawn light on whoever is outside the glass
