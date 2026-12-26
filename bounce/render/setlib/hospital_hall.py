"""hospital_hall: a long hospital corridor running away from the camera (x -6 .. 6, y -60 .. 16; saved set)."""
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway


def build(rng, lk):
    X, Y0, Y1, H = 6.5, -60.0, 16.0, 10.0
    lt = lk.get("lights", 1.0)
    plane("hh_floor", -X, Y0, X, Y1 + 30, 0.0, K.checker_mat("hh_floor", "#c9d6da", "#b3c4ca", 3.0, rough=0.22))
    wall, low, trim = mat("hh_wall", "#dfe9ea", 0.8), mat("hh_low", "#6fa3a5", 0.6), mat("hh_trim", "#8b9aa3", 0.4)
    door, glass = mat("hh_door", "#8fb0b5", 0.5), emit_mat("hh_glass", "#26343c", 0.6)
    for s, nm in ((1, "l"), (-1, "r")):
        W = Batch("hh_" + nm)
        W.box((s * (X + 0.25), (Y0 + Y1) / 2, H / 2), (0.5, Y1 - Y0, H), wall)
        W.box((s * (X - 0.03), (Y0 + Y1) / 2, 1.5), (0.1, Y1 - Y0, 3.0), low)
        W.box((s * (X - 0.12), (Y0 + Y1) / 2, 3.1), (0.3, Y1 - Y0, 0.3), trim)
        for k in range(6):
            y = 8.0 - k * 11.0 + (0 if s > 0 else -5.0)
            W.box((s * (X - 0.1), y, 3.8), (0.25, 4.0, 7.6), door)
            W.box((s * (X - 0.24), y, 5.4), (0.06, 1.5, 2.2), glass)
        cutaway(W.build(), (s * X, 0, 0), (-s, 0, 0))
    E = Batch("hh_end")
    E.box((0, Y0, H / 2), (2 * X, 0.5, H), wall)
    E.box((0, Y0 + 0.4, 4.0), (8.0, 0.2, 8.0), emit_mat("hh_exit", "#ffd6b0", 1.5))
    E.build()
    C = Batch("hh_ceiling")
    C.box((0, (Y0 + Y1) / 2, H + 0.2), (2 * X, Y1 - Y0, 0.4), mat("hh_ceil", "#cfd9dc", 0.8))
    on = emit_mat("hh_lamp", "#e9fbff", 2.8 if lt > 0.5 else 0.8)
    off = mat("hh_lamp_off", "#7f8a90", 0.6)
    red = emit_mat("hh_alarm", "#ff3030", 5.0)
    for k in range(8):
        C.box((0, 9.0 - k * 9.0, H - 0.05), (4.4, 1.3, 0.12), on if k % 3 != 1 else off)
        if k % 2:
            C.box((3.6, 5.0 - k * 9.0, H - 0.3), (0.9, 0.9, 0.6), red)
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    for y in (6.0, -8.0, -24.0, -42.0):
        K.area_light((0, y, H - 0.4), (8.0, 10.0), 480.0 * max(lt, 0.45), "#dff4ff", shadow=True)
