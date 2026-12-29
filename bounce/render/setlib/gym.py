"""gym: a small weights gym (saved set; metadata in gym.json). Rubber floor, dumbbell racks and a big GYM sign on the
back wall (y -12). Walls are cutaways. Add the "barbell" prop."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway


def build(rng, lk):
    X0, X1, Y0, Y1, H = -18.0, 18.0, -12.0, 14.0, 12.0
    plane("gy_floor", X0 - 40, Y0 - 40, X1 + 40, Y1 + 40, 0.0, K.checker_mat("gy_floor", "#3b3f47", "#33373e", 4.0, rough=0.8))
    wall, band = mat("gy_wall", "#dfe3e8", 0.8), mat("gy_band", "#e8590c", 0.6)
    dark, steel = mat("gy_dark", "#23262b", 0.5), mat("steel", "#c9ccd2", 0.25, spec=0.8)

    def wg(name, c, size, p, n, extra=None):
        B = Batch(name)
        B.box((c[0], c[1], H / 2), (size[0], size[1], H), wall)
        B.box((c[0], c[1], 5.2), (size[0] + .06, size[1] + .06, .9), band)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    wg("gy_back", (0, Y0 - .25), (X1 - X0, .5), (0, Y0, 0), (0, 1, 0))
    wg("gy_front", (0, Y1 + .25), (X1 - X0, .5), (0, Y1, 0), (0, -1, 0))
    wg("gy_right", (X0 - .25, 1), (.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0))
    wg("gy_left", (X1 + .25, 1), (.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    B = Batch("gy_racks")
    for s in (-1, 1):
        for z in (1.2, 2.9, 4.5):
            B.box((s * 10.6, Y0 + 1.6, z), (11.0, 1.6, 0.2), dark)
            for k in range(6):
                x, c = s * 10.6 - 4.6 + k * 1.84, ("#c92a2a", "#1c7ed6", "#2b8a3e", "#f59f00")[(k + int(z)) % 4]
                q = mat("db" + c, c, 0.5)
                for dx in (-0.45, 0.45):
                    B.box((x + dx, Y0 + 1.7, z + 0.5), (0.45, 0.9, 0.8), q)
                B.box((x, Y0 + 1.7, z + 0.5), (0.7, 0.24, 0.24), steel)
        for x in (5.3, 15.9):
            B.box((s * x, Y0 + 1.6, 2.5), (0.3, 1.6, 5.0), dark)
    for s in (-1, 1):                                            # benches
        B.box((s * 10.0, -4.0, 1.5), (2.0, 6.0, 0.6), mat("gy_bench", "#c92a2a", 0.6))
        for y in (-6.2, -1.8):
            B.box((s * 10.0, y, 0.6), (1.4, 0.4, 1.2), dark)
    B.build()
    K.text("GYM", (0, Y0 + .35, 8.3), 4.4, "#e8590c", emit=1.2, extrude=0.2)
    C = Batch("gy_ceiling")
    C.box((0, 0, H + .2), (X1 - X0 + 60, Y1 - Y0 + 60, .4), mat("gy_ceil", "#8f969f", .8))
    for x in (-9.0, 0.0, 9.0):
        C.box((x, 0, H - .05), (1.0, 18.0, .1), emit_mat("gy_tube", "#f4fbff", 3.0))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 0, H - .4), (12.0, 12.0), 1700.0, "#f4f8ff", shadow=True, square=True)
    K.area_light((0, 9.0, 7.0), (24.0, 5.0), 420.0, "#ffffff", shadow=False, rot=(math.radians(-70), 0, 0))
