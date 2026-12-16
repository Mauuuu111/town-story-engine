"""classroom: a school classroom (saved set; metadata in classroom.json).

Rows of desks with chairs around the actors, the green chalkboard on the back wall (y -14) behind them, the
teacher's desk in front of it, big windows on screen-left (x -20), posters, clock, ceiling lights.
Indoor: every wall and the ceiling are cutaways. Desk tops at z 2.7; seats at z 1.6.
Desk centres: x in (-12, -4, 4, 12), y in (-4, 2, 8) (chair 1.8 behind each desk, toward +y).
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane, cutaway, occluder

DESKS = [(x, y) for y in (-4.0, 2.0, 8.0) for x in (-12.0, -4.0, 4.0, 12.0)]


def build(rng, lk):
    X0, X1, Y0, Y1, H = -20.0, 20.0, -14.0, 16.0, 12.0
    floor = K.checker_mat("cls_floor", "#d9d2c3", "#bfb6a5", 4.0, rough=0.4)
    plane("cls_floor", X0 - 40, Y0 - 40, X1 + 40, Y1 + 40, 0.0, floor)
    wall, low = mat("cls_wall", "#f1e7c8", 0.85), mat("cls_low", "#5f86a8", 0.6)
    trim = mat("trim", "#fff8ec", 0.5)
    sky = emit_mat("cls_window", "#cfe8ff", 1.6)
    cork = mat("cork", "#b98a58", 0.9)

    def wall_group(name, center, size, p, n, extra=None):
        B = Batch(name)
        cx, cy = center
        B.box((cx, cy, 1.75), (size[0], size[1], 3.5), low)
        B.box((cx, cy, 3.5 + (H - 3.5) / 2), (size[0], size[1], H - 3.5), wall)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):                                 # chalkboard + alphabet strip + clock
        B.box((0, Y0 + 0.3, 6.2), (22.0, 0.3, 6.4), mat("board_frame", "#8a6a44", 0.6))
        B.box((0, Y0 + 0.45, 6.2), (21.0, 0.1, 5.6), mat("chalkboard", "#2f5d46", 0.9))
        B.box((0, Y0 + 0.6, 3.1), (21.0, 0.6, 0.2), mat("board_frame", "#8a6a44", 0.6))
        cols = ("#e84a5f", "#ffd23f", "#4caf50", "#2196f3", "#9b5de5")
        for k in range(26):
            B.box((-19.0 + k * 1.5, Y0 + 0.35, 10.6), (1.2, 0.1, 1.0), mat("abc%d" % (k % 5), cols[k % 5], 0.7))
        B.box((15.5, Y0 + 0.35, 7.0), (5.0, 0.1, 4.0), cork)
        for k in range(4):
            B.box((14.0 + (k % 2) * 2.8, Y0 + 0.42, 8.0 - (k // 2) * 1.9), (2.0, 0.05, 1.5),
                  mat("paper%d" % k, ("#ffffff", "#fff2a8", "#ffd1dc", "#c8f0ff")[k], 0.8))
        B.box((-15.5, Y0 + 0.4, 6.0), (3.5, 0.6, 7.0), mat("cls_door", "#7a4a2c", 0.6))

    def left(B):                                 # windows with daylight
        for y in (-8.0, 1.0, 10.0):
            B.box((X0 + 0.3, y, 7.0), (0.2, 7.0, 6.0), trim)
            B.box((X0 + 0.42, y, 7.0), (0.1, 6.4, 5.4), sky)
            B.box((X0 + 0.5, y, 7.0), (0.1, 0.2, 5.4), trim)
            B.box((X0 + 0.5, y, 7.0), (0.1, 6.4, 0.2), trim)

    def right(B):                                # posters + cubbies
        cols = ("#e84a5f", "#ffd23f", "#4caf50", "#2196f3", "#ff9f1c", "#9b5de5")
        for k, y in enumerate((-9.0, -3.0, 3.0, 9.0)):
            B.box((X1 - 0.35, y, 7.5), (0.1, 3.6, 4.4), mat("poster%d" % k, cols[k], 0.7))
        for k in range(6):
            for j in range(2):
                B.box((X1 - 1.0, -6.0 + k * 2.4, 1.0 + j * 1.6), (2.0, 2.2, 1.4),
                      mat("cubby%d" % ((k + j) % 6), cols[(k + j) % 6], 0.6))

    wall_group("cls_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    wall_group("cls_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    wall_group("cls_left", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), left)
    wall_group("cls_right", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1 - 2.0, 0, 0), (-1, 0, 0), right)
    K.text("ABC  123", (0, Y0 + 0.55, 7.6), 1.3, "#f4f4ee")
    K.text("2 + 2 = 4", (0, Y0 + 0.55, 5.3), 1.0, "#f4f4ee")
    K.place("clock", (8.5, Y0 + 0.6, 10.3), yaw=0, scale=0.6)

    # desks + chairs
    top, metal = mat("desk_top", "#c8925a", 0.45), mat("desk_metal", "#6b7480", 0.4)
    seat = mat("chair_seat", "#3a78c2", 0.5)
    for (x, y) in DESKS:
        D = Batch("desk")
        D.box((x, y, 2.7), (4.0, 2.6, 0.25), top)
        D.box((x, y - 0.2, 2.1), (3.6, 2.0, 0.6), metal)
        for dx in (-1.7, 1.7):
            D.box((x + dx, y, 1.2), (0.2, 2.2, 2.4), metal)
        D.box((x, y + 2.2, 1.6), (2.4, 2.0, 0.25), seat)
        D.box((x, y + 3.15, 2.8), (2.4, 0.2, 2.4), seat)
        for dx in (-1.0, 1.0):
            D.box((x + dx, y + 2.2, 0.8), (0.15, 1.6, 1.6), metal)
        if rng.random() < 0.6:
            D.box((x + rng.uniform(-1, 1), y - 0.2, 2.9), (1.4, 1.0, 0.15),
                  mat("book%d" % (int(x + y) % 4), ("#e84a5f", "#2196f3", "#ffd23f", "#4caf50")[int(x + y) % 4], 0.7))
        occluder(D.build())
    # teacher's desk
    T = Batch("teacher_desk")
    T.box((-8.0, -10.5, 1.6), (8.0, 3.2, 3.2), mat("tdesk", "#8a5a34", 0.5))
    T.box((-8.0, -10.5, 3.3), (8.4, 3.6, 0.25), mat("tdesk_top", "#6e4426", 0.4))
    T.box((-10.0, -10.5, 3.9), (1.0, 1.0, 1.0), mat("apple", "#d62828", 0.4))
    T.box((-6.0, -10.5, 3.6), (2.4, 1.8, 0.4), mat("book_stack", "#2196f3", 0.7))
    T.build()

    C = Batch("cls_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 80, Y1 - Y0 + 80, 0.4), mat("ceiling", "#f7f4ee", 0.8))
    for x in (-10.0, 0.0, 10.0):
        for y in (-6.0, 6.0):
            C.box((x, y, H - 0.1), (6.0, 1.6, 0.2), emit_mat("tube", "#f4f8ff", 3.0))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 0.0, H - 0.5), (26.0, 18.0), 2200.0, "#f4f6ff", shadow=True)
    K.area_light((X0 + 1.0, 0.0, 7.0), (24.0, 6.0), 600.0, "#d6ecff", shadow=False, rot=(0, math.radians(90), 0))
