"""kitchen: a family kitchen at home (saved set; metadata in kitchen.json).

Counters + upper cabinets along the back wall (y -10) behind the actors, a window over the sink, fridge on
screen-right, stove, a small round table with chairs on screen-left, family photos, a hanging lamp.
Indoor: every wall and the ceiling are cutaways.
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane, cutaway, occluder


def build(rng, lk):
    X0, X1, Y0, Y1, H = -18.0, 18.0, -10.0, 14.0, 11.0
    floor = K.checker_mat("kit_floor", "#f2efe8", "#c94f4f", 3.0, rough=0.35)
    plane("kit_floor", X0 - 40, Y0 - 40, X1 + 40, Y1 + 40, 0.0, floor)
    wall, tile = mat("kit_wall", "#a9d3bf", 0.8), mat("kit_tile", "#ffffff", 0.3)
    trim = mat("trim", "#fff8ec", 0.5)
    sky = emit_mat("kit_window", "#d8efff", 1.7)
    cab, top = mat("kit_cab", "#f6f1e6", 0.5), mat("kit_top", "#5b5660", 0.25)
    steel = mat("steel", "#c9ccd2", 0.25, spec=0.8)

    def wall_group(name, center, size, p, n, extra=None):
        B = Batch(name)
        cx, cy = center
        B.box((cx, cy, H / 2), (size[0], size[1], H), wall)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):
        B.box((0, Y0 + 0.3, 4.6), (30.0, 0.1, 2.4), tile)                     # backsplash
        B.box((-2.0, Y0 + 0.3, 7.2), (7.0, 0.2, 4.4), trim)                     # window over the sink
        B.box((-2.0, Y0 + 0.42, 7.2), (6.4, 0.1, 3.8), sky)
        B.box((-2.0, Y0 + 0.5, 7.2), (0.2, 0.1, 3.8), trim)
        for x in (-12.0, -8.5, 5.0, 8.5):                                       # upper cabinets
            B.box((x, Y0 + 1.0, 8.0), (3.3, 2.0, 3.6), cab)
            B.box((x + 1.1, Y0 + 2.05, 7.0), (0.2, 0.1, 0.8), steel)
        for k in range(3):                                                      # family photos
            B.box((-14.0 + k * 0.1, Y0 + 0.35, 5.0), (0.1, 0.1, 0.1), trim)

    def left(B):
        for k, (y, z) in enumerate(((-2.0, 7.0), (2.0, 7.5), (6.0, 6.8))):
            B.box((X0 + 0.3, y, z), (0.15, 2.6, 2.0), mat("frame", "#7a4a2c", 0.6))
            B.box((X0 + 0.4, y, z), (0.1, 2.2, 1.6),
                  mat("photo%d" % k, ("#8fc1e3", "#f6c28b", "#b8e0a8")[k], 0.6))

    wall_group("kit_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    wall_group("kit_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    wall_group("kit_left", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), left)
    wall_group("kit_right", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1 - 4.0, 0, 0), (-1, 0, 0))

    K_ = Batch("counters")
    K_.box((0, Y0 + 1.5, 1.6), (30.0, 3.0, 3.2), cab)                          # base cabinets
    K_.box((0, Y0 + 1.5, 3.35), (30.4, 3.3, 0.3), top)
    for x in range(-14, 15, 3):
        K_.box((x, Y0 + 3.05, 2.6), (0.6, 0.1, 0.15), steel)
    K_.box((-2.0, Y0 + 1.5, 3.42), (4.0, 2.0, 0.1), mat("sink", "#9aa0a8", 0.2, spec=0.9))
    K_.box((-2.0, Y0 + 0.6, 4.6), (0.3, 0.3, 2.2), steel)
    K_.box((-2.0, Y0 + 1.1, 5.6), (0.3, 1.2, 0.3), steel)
    K_.box((7.0, Y0 + 1.5, 3.55), (4.0, 2.8, 0.15), mat("stove", "#222226", 0.3))   # stove top + pot
    K_.cone((6.0, Y0 + 1.5, 3.6), 0.9, 0.9, 1.2, mat("pot", "#d64545", 0.3), sides=14)
    K_.cone((-10.0, Y0 + 1.5, 3.5), 0.7, 0.55, 1.4, mat("jar", "#e0b04a", 0.4), sides=10)
    K_.box((-6.5, Y0 + 1.5, 3.7), (2.2, 1.6, 0.25), mat("cutboard", "#c58a50", 0.6))
    for k in range(4):
        K_.cone((-13.0 + k * 0.9, Y0 + 1.3, 3.5), 0.35, 0.35, 0.9,
                mat("cup%d" % k, ("#e84a5f", "#2196f3", "#ffd23f", "#4caf50")[k], 0.4), sides=10)
    # fridge on the right
    K_.box((X1 - 2.2, -6.0, 5.0), (4.0, 3.8, 10.0), mat("fridge", "#e9ecef", 0.25, spec=0.7))
    K_.box((X1 - 4.25, -6.8, 3.6), (0.1, 0.25, 3.0), steel)
    K_.box((X1 - 4.25, -6.8, 7.8), (0.1, 0.25, 1.6), steel)
    K_.box((X1 - 4.22, -5.5, 6.6), (0.05, 2.4, 0.1), mat("fridge_line", "#adb5bd", 0.4))
    for k in range(5):
        K_.box((X1 - 4.24, -6.8 + (k % 3) * 0.8, 5.0 + (k // 3) * 1.2), (0.06, 0.5, 0.5),
               mat("magnet%d" % k, ("#e84a5f", "#ffd23f", "#4caf50", "#2196f3", "#9b5de5")[k], 0.5))
    occluder(K_.build())
    # round table + chairs on the left
    T = Batch("kit_table")
    wood = mat("table_wood", "#a0673a", 0.5)
    T.cone((-11.0, 4.0, 0.0), 0.5, 0.5, 2.8, wood, sides=10)
    T.cone((-11.0, 4.0, 2.8), 3.2, 3.2, 0.25, wood, sides=24)
    T.cone((-11.0, 4.0, 3.05), 0.9, 0.9, 0.2, mat("plate", "#fbfbf8", 0.3), sides=16)
    for (dx, dy) in ((-3.8, 0), (3.8, 0), (0, -3.8)):
        T.box((-11.0 + dx, 4.0 + dy, 1.6), (1.8, 1.8, 0.25), wood)
        T.box((-11.0 + dx * 1.25, 4.0 + dy * 1.25, 2.9), (1.8 if dx == 0 else 0.25, 0.25 if dx == 0 else 1.8, 2.6),
              wood)
        for ox in (-0.7, 0.7):
            T.box((-11.0 + dx + (ox if dx == 0 else 0), 4.0 + dy + (ox if dx != 0 else 0), 0.8), (0.2, 0.2, 1.6), wood)
    occluder(T.build())

    C = Batch("kit_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 80, Y1 - Y0 + 80, 0.4), mat("ceiling", "#fbf6ee", 0.8))
    C.box((-11.0, 4.0, H - 1.5), (0.1, 0.1, 3.0), mat("cord", "#333333", 0.5))
    C.cone((-11.0, 4.0, H - 3.4), 1.4, 0.4, 1.0, emit_mat("lamp_shade", "#ffe0a8", 3.0), sides=14)
    for x in (-6.0, 6.0):
        C.cone((x, -2.0, H - 0.2), 1.0, 1.0, 0.15, emit_mat("ceiling_light", "#fff4e0", 4.0), sides=14)
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    lt = lk.get("lights", 1.0)                 # dark looks (dread_in) dim the room lights
    S.point((-11.0, 4.0, H - 4.0), "#ffcf8a", 180.0 * (1.6 if lt < 1 else 1.0), 1.0)   # the lamp stays: one warm pool
    K.area_light((0, -1.0, H - 0.4), (14.0, 14.0), 600.0 * lt, "#fff2e0", shadow=True, square=True)
    K.area_light((-2.0, Y0 + 1.0, 7.0), (8.0, 4.0), 150.0, "#9fb4ff" if lt < 1 else "#d8efff", shadow=False,
                 rot=(math.radians(90), 0, 0))
