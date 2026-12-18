"""belfry: the top of the clock tower at night (saved set; metadata in belfry.json). Made for silent_town.

A wooden plank floor 24 x 24 with a square stair hole at (7, 5) and stairs going down a dark shaft below it, stone
walls with tall arched openings onto the night sky (a moon on the left), a huge bronze bell hanging over the middle
on a timber frame, and its rope cut off at z 7 (the cut end lies on the floor). Front wall (+y) and ceiling are
cutaways. Moonlight from the openings, one dim lantern.
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane, cutaway, occluder

HX, HY = 7.0, 5.0          # stair hole centre (4 x 4)


def build(rng, lk, bell=True):
    X0, X1, Y0, Y1, H = -12.0, 12.0, -12.0, 12.0, 20.0
    plank = _noise_mat("bel_plank", "#3b2a1c", "#6a4b30", scale=6.0, rough=0.8, bump=0.3)
    stone = _noise_mat("bel_stone", "#3d3f46", "#62656e", scale=3.0, rough=0.9, bump=0.5)
    beam = _noise_mat("bel_beam", "#24180f", "#46301c", scale=4.0, rough=0.8, bump=0.3)
    sky = emit_mat("bel_sky", "#0e1630", 0.6)
    bronze = mat("bel_bronze", "#8a6a2e", 0.35, spec=0.9)
    rope_m = mat("bel_rope", "#b89a66", 0.9)
    # floor: four slabs around the stair hole
    F = Batch("bel_floor")
    hx0, hx1, hy0, hy1 = HX - 2, HX + 2, HY - 2, HY + 2
    for (a, b, c, d) in ((X0 - 30, hx0, Y0 - 30, Y1 + 30), (hx1, X1 + 30, Y0 - 30, Y1 + 30),
                         (hx0, hx1, Y0 - 30, hy0), (hx0, hx1, hy1, Y1 + 30)):
        F.box(((a + b) / 2, (c + d) / 2, -0.25), (b - a, d - c, 0.5), plank)
    for k in range(-12, 13, 2):                                            # plank seams
        F.box((k, 0, 0.01), (0.06, 24.0, 0.02), mat("bel_seam", "#1d140c", 0.9))
    F.build()
    # the shaft and stairs below the hole
    D = Batch("bel_shaft")
    for (cx, cy, sx, sy) in ((hx0 - 0.25, HY, 0.5, 4.5), (hx1 + 0.25, HY, 0.5, 4.5),
                             (HX, hy0 - 0.25, 4.5, 0.5), (HX, hy1 + 0.25, 4.5, 0.5)):
        D.box((cx, cy, -12.0), (sx, sy, 24.0), stone)
    for j in range(14):                                                    # steps going down along the back
        D.box((HX - 1.0 + (j % 2) * 0.1, hy0 + 0.6 + j * 0.25, -0.9 - j * 0.9), (2.0, 1.0, 0.3), plank)
    D.build()
    S.point((HX, HY, -6.0), "#ff9a50", 40.0, 0.5)                          # a faint glow from below
    # walls with arched openings
    def wall(name, center, size, p, n, openings):
        B = Batch(name)
        cx, cy = center
        horiz = size[0] > size[1]
        L = size[0] if horiz else size[1]
        xs = [-L / 2] + sum(([o - 2.2, o + 2.2] for o in openings), []) + [L / 2]
        for a, b in zip(xs[0::2], xs[1::2]):                               # solid piers
            c = (a + b) / 2
            B.box((cx + (c if horiz else 0), cy + (0 if horiz else c), H / 2),
                  ((b - a) if horiz else size[0], size[1] if horiz else (b - a), H), stone)
        for o in openings:                                                 # sill, lintel and sky
            for z, h in ((1.0, 2.0), (15.5, 9.0)):
                B.box((cx + (o if horiz else 0), cy + (0 if horiz else o), z),
                      (4.4 if horiz else size[0], size[1] if horiz else 4.4, h), stone)
            B.box((cx + (o if horiz else 0) - (0 if horiz else n[0] * 1.5), cy + (0 if horiz else o) - (n[1] * 1.5 if horiz else 0),
                   6.5), (4.4 if horiz else 0.1, 0.1 if horiz else 4.4, 9.0), sky)
        cutaway(B.build(), p, n)
    wall("bel_back", (0, Y0 - 0.5), (X1 - X0, 1.0), (0, Y0, 0), (0, 1, 0), [-6.0, 0.0, 6.0])
    wall("bel_front", (0, Y1 + 0.5), (X1 - X0, 1.0), (0, Y1, 0), (0, -1, 0), [-6.0, 0.0, 6.0])
    wall("bel_left", (X0 - 0.5, 0), (1.0, Y1 - Y0), (X0, 0, 0), (1, 0, 0), [-5.0, 4.0])
    wall("bel_right", (X1 + 0.5, 0), (1.0, Y1 - Y0), (X1, 0, 0), (-1, 0, 0), [-5.0, 4.0])
    M = Batch("bel_moon")
    M.cone((-60.0, -40.0, 30.0), 6.0, 6.0, 0.5, emit_mat("bel_moonlight", "#e8eeff", 3.0), sides=24)
    M.build(shadows=False)
    # the bell on its frame, the cut rope
    B = Batch("bel_bell")
    for x in (-6.0, 6.0):
        B.box((x, -2.0, H / 2), (0.9, 0.9, H), beam)
    B.box((0, -2.0, 17.0), (13.0, 1.0, 1.0), beam)
    if bell:        # belfry_live leaves the bell out: it is the plan prop "big_bell" (swings on its axle)
        B.cone((0, -2.0, 10.5), 4.2, 2.0, 5.5, bronze, sides=28)           # bell body (wide at the mouth)
        B.cone((0, -2.0, 16.0), 2.0, 1.2, 0.8, bronze, sides=20)
        B.cone((0, -2.0, 10.2), 4.4, 4.4, 0.5, bronze, sides=28)           # lip
        B.cone((0, -2.0, 7.6), 0.06, 0.06, 2.6, rope_m, sides=8)           # rope stub, cut at z 7.6
        for k in range(5):                                                 # frayed end
            a = 2 * math.pi * k / 5
            B.box((0.12 * math.cos(a), -2.0 + 0.12 * math.sin(a), 7.5), (0.03, 0.03, 0.35), rope_m)
    for k in range(10):                                                    # the cut-off rope, coiled on the floor
        a = k * 0.7
        B.box((-3.5 + 0.6 * math.cos(a) + k * 0.1, 3.0 + 0.6 * math.sin(a), 0.1), (0.6, 0.14, 0.14), rope_m,
              yaw=math.degrees(a) + 90)
    B.build()
    C = Batch("bel_ceiling")
    C.box((0, 0, H + 0.25), (X1 - X0 + 40, Y1 - Y0 + 40, 0.5), beam)
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    # light: cold moonlight through the openings + one dim lantern on the left pier
    K.area_light((0, -10.0, 15.0), (20.0, 10.0), 4200.0, "#9fb4ff", shadow=True, rot=(math.radians(-50), 0, 0))
    S.point((2.0, 6.0, 14.0), "#8fa4ef", 1600.0, 3.0)                      # cold fill from above
    S.point((7.0, 5.0, -3.0), "#7f9cff", 1400.0, 1.0)                      # cold glow up the stair shaft
    K.area_light((-14.0, 0, 9.0), (10.0, 20.0), 300.0, "#8fa4ef", shadow=False, rot=(0, math.radians(70), 0))
    L = Batch("bel_lantern")
    L.box((-10.6, -8.0, 7.0), (0.6, 0.6, 0.9), emit_mat("bel_lamp", "#ffb35c", 4.0))
    L.build(shadows=False)
    S.point((-10.0, -8.0, 7.0), "#ffb35c", 400.0, 0.6)
