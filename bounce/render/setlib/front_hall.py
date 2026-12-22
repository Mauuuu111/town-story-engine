"""front_hall: the entry of a family house (saved set; metadata in front_hall.json).

The back wall (y -9) has the front door opening on screen-right (x -6.2 .. -2.4: put the "front_door" prop at
[-6.15, -9.0, 0] so it can shake) and a real window (x 0 .. 6.4, z 3 .. 7.8) you can see the front yard through: porch,
lawn, path, a street lamp and the dark houses across the street. Outdoor actors may stand at y < -10.5.
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, occluder, grass_mat, concrete_mat, asphalt_mat


def build(rng, lk):
    X0, X1, Y0, Y1, H = -14.0, 14.0, -9.0, 13.0, 10.5
    lt = lk.get("lights", 1.0)
    plank = [mat("hall_floor%d" % k, c, 0.5) for k, c in enumerate(("#8a5a38", "#7d5031", "#94623e"))]
    F = Batch("hall_floor")
    for i, x in enumerate(range(-16, 17, 2)):
        F.box((x, 2.0, -0.1), (1.96, 23.0, 0.2), plank[i % 3])
    F.box((1.0, 3.0, 0.03), (8.0, 9.0, 0.06), mat("hall_rug", "#7b2f3a", 0.95))
    F.box((1.0, 3.0, 0.045), (7.0, 8.0, 0.06), mat("hall_rug2", "#a5524e", 0.95))
    F.build()
    wall, base = mat("hall_wall", "#b9a58c", 0.85), mat("hall_base", "#5f7a78", 0.7)
    trim = mat("trim", "#efe6d6", 0.5)

    def wainscot(B, c, s):                    # lower panel colour
        B.box(c, s, base)

    B = Batch("hall_back")                    # wall pieces around the door and the window
    T = 0.5
    for (xa, xb, za, zb) in ((X0, -6.2, 0, H), (-2.4, 0.0, 0, H), (6.4, X1, 0, H), (-6.2, -2.4, 7.05, H),
                             (0.0, 6.4, 0, 3.0), (0.0, 6.4, 7.8, H)):
        B.box(((xa + xb) / 2, Y0 - T / 2, (za + zb) / 2), (xb - xa, T, zb - za), wall)
        if za == 0:
            B.box(((xa + xb) / 2, Y0 + 0.04, 1.4), (xb - xa, 0.1, 2.8), base)
            B.box(((xa + xb) / 2, Y0 + 0.08, 2.85), (xb - xa, 0.16, 0.2), trim)
    for x in (-6.35, -2.25):
        B.box((x, Y0 + 0.05, 3.6), (0.4, 0.8, 7.2), trim)
    B.box((-4.3, Y0 + 0.05, 7.25), (4.5, 0.8, 0.4), trim)
    for x in (-0.1, 3.2, 6.5):
        B.box((x, Y0 - 0.1, 5.4), (0.3, 0.7, 4.9), trim)
    for z in (2.95, 7.85):
        B.box((3.2, Y0 + 0.05, z), (7.0, 0.9, 0.3), trim)
    for x in (-1.0, 7.4):                      # curtains pulled aside
        for k in range(3):
            B.box((x + (k - 1) * 0.55, Y0 + 0.45 + 0.12 * (k % 2), 5.2), (0.5, 0.25, 5.8), mat("curtain", "#6d3b4a", 0.9))
    for k, (x, z) in enumerate(((9.6, 6.4), (11.8, 6.9), (10.6, 4.6))):       # family photos
        B.box((x, Y0 + 0.12, z), (1.6, 0.15, 1.5), mat("frame", "#5a3a22", 0.6))
        B.box((x, Y0 + 0.21, z), (1.25, 0.06, 1.15), mat("photo%d" % k, ("#8fc1e3", "#f6c28b", "#b8e0a8")[k], 0.6))
    cutaway(B.build(), (0, Y0, 0), (0, 1, 0))

    def side(name, c, s, p, n, deco=None):
        W = Batch(name)
        W.box((c[0], c[1], H / 2), (s[0], s[1], H), wall)
        W.box((c[0] + n[0] * 0.3, c[1] + n[1] * 0.3, 1.4), (s[0] if n[1] else 0.1, s[1] if n[0] else 0.1, 2.8), base)
        W.box((c[0] + n[0] * 0.34, c[1] + n[1] * 0.34, 2.85), (s[0] if n[1] else 0.16, s[1] if n[0] else 0.16, 0.2), trim)
        if deco:
            deco(W)
        cutaway(W.build(), p, n)

    def stairs(W):                             # stairs going up along the right-hand (+x) wall
        for k in range(9):
            W.box((X1 - 2.2, -6.5 + k * 1.3, (k + 1) * 0.5), (3.8, 1.35, (k + 1) * 1.0), mat("stair", "#6e4529", 0.6))
            W.box((X1 - 4.0, -6.5 + k * 1.3, (k + 1) * 1.0 + 1.4), (0.2, 0.2, 2.8), trim)
    side("hall_left", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0), stairs)
    side("hall_right", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0))
    side("hall_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))

    D = Batch("hall_table")                    # side table with a lamp (the one warm light), coat rack
    w = mat("table_wood", "#5e3a22", 0.5)
    D.box((-10.6, -7.4, 2.9), (3.6, 1.8, 0.25), w)
    for dx in (-1.6, 1.6):
        for dy in (-0.7, 0.7):
            D.box((-10.6 + dx, -7.4 + dy, 1.4), (0.25, 0.25, 2.8), w)
    D.cone((-10.6, -7.4, 3.0), 0.45, 0.3, 1.2, mat("lampbase", "#3f6f78", 0.4), sides=12)
    D.cone((-10.6, -7.4, 4.1), 1.0, 0.6, 1.2, emit_mat("hall_lampshade", "#ffcf8a", 2.6), sides=14)
    occluder(D.build())
    S.point((-10.4, -5.9, 5.2), "#ffb868", 420.0, 0.8)

    C = Batch("hall_ceiling")
    C.box((0, 2, H + 0.2), (X1 - X0, Y1 - Y0 + 1, 0.4), mat("ceiling", "#cfc4b2", 0.8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 3.0, H - 0.4), (12.0, 12.0), 700.0 * lt, "#cdd8ff", shadow=True, square=True)
    K.area_light((3.2, Y0 + 0.8, 5.6), (6.0, 4.6), 160.0, "#9fd0e8", shadow=False, rot=(math.radians(90), 0, 0))

    # ---- outside: porch, lawn, path, road, far houses
    plane("yard", -300, -400, 300, Y0 - 0.5, -0.02, grass_mat("yard_grass"))
    O = Batch("yard")
    conc = concrete_mat("yard_path", "#bdb6c0")
    O.box((-1.0, Y0 - 2.6, 0.0), (16.0, 4.0, 0.12), conc)
    O.box((-4.3, Y0 - 18.0, 0.0), (4.0, 30.0, 0.08), conc)
    O.box((0, -46.0, 0.0), (400.0, 18.0, 0.08), asphalt_mat("yard_road"))
    dark, roof = mat("far_house", "#3d4656", 0.9), mat("far_roof", "#23262f", 0.9)
    lit = emit_mat("far_window", "#ffcf7a", 1.6)
    for k, x in enumerate((-62, -34, -6, 24, 54)):
        O.box((x, -72.0, 6.0), (20.0, 12.0, 12.0), dark)
        O.box((x, -72.0, 13.0), (22.0, 14.0, 2.0), roof)
        O.box((x, -72.0, 15.0), (15.0, 9.0, 2.4), roof)
        O.box((x + 5, -65.9, 7.0), (3.6, 0.2, 3.4), lit if k % 2 else roof)
        O.box((x - 5, -65.9, 7.0), (3.6, 0.2, 3.4), roof)
        O.box((x, -65.9, 3.4), (3.2, 0.2, 6.6), roof)
    O.box((9.0, -34.0, 6.0), (0.5, 0.5, 12.0), roof)
    O.box((9.0, -34.0, 12.2), (1.6, 1.6, 1.4), emit_mat("yard_lamp", "#ffd890", 5.0))
    O.build()
    S.point((9.0, -33.0, 11.0), "#ffd08a", 2600.0, 1.0)
    S.point((-1.0, -15.0, 9.0), "#9fd0e8", 900.0, 2.0)           # moonlight on whoever is at the door
