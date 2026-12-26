"""hospital_booth: the small sealed room behind the glass (put a "glass_wall" prop at [0, 3, 0]; saved set)."""
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway


def build(rng, lk):
    X0, X1, Y0, Y1, H = -7.0, 7.0, -5.0, 3.0, 9.4
    lt = lk.get("lights", 1.0)
    plane("booth_floor", -40, -40, 40, 60, 0.0, K.checker_mat("booth_floor", "#c9d6da", "#b3c4ca", 3.0, rough=0.25))
    pad, seam = mat("booth_pad", "#e3eceb", 0.85), mat("booth_seam", "#9fb4b8", 0.8)
    strip = emit_mat("booth_strip", "#7fe9d6" if lt > 0.5 else "#ff4a4a", 1.8)
    B = Batch("booth_back")
    B.box((0, Y0 - 0.3, H / 2), (X1 - X0, 0.4, H), seam)
    for i in range(5):
        for j in range(3):
            B.box((X0 + 1.4 + i * 2.8, Y0 - 0.05, 1.6 + j * 3.05), (2.6, 0.3, 2.85), pad)
    B.box((0, Y0 + 0.12, H - 0.25), (X1 - X0, 0.1, 0.2), strip)
    cutaway(B.build(), (0, Y0, 0), (0, 1, 0))
    for sgn, nm in ((1, "l"), (-1, "r")):
        W = Batch("booth_" + nm)
        W.box((sgn * (X1 + 0.3), -1.0, H / 2), (0.4, 8.0, H), seam)
        for i in range(3):
            for j in range(3):
                W.box((sgn * (X1 + 0.05), Y0 + 1.3 + i * 2.7, 1.6 + j * 3.05), (0.3, 2.5, 2.85), pad)
        for z in (0.2, H - 0.25):
            W.box((sgn * (X1 - 0.12), -1.0, z), (0.1, 8.0, 0.2), strip)
        cutaway(W.build(), (sgn * X1, 0, 0), (-sgn, 0, 0))
    C = Batch("booth_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0, 12, 0.4), mat("booth_ceil", "#cfd9dc", 0.8))
    C.box((0, -1.5, H - 0.05), (5.0, 1.4, 0.1), emit_mat("booth_lamp", "#e9fbff", 2.6 if lt > 0.5 else 0.2))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, -0.5, H - 0.5), (6.0, 6.0), 420.0 * lt, "#dff4ff", shadow=True, square=True)
