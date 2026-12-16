"""city_street: downtown sidewalk with a 4-lane road, crosswalk, traffic lights, parked cars, shops and a skyline of
tall towers (saved set; metadata in city_street.json).

Actors on the near sidewalk around the origin facing +y (camera). The road runs along x behind them (y -5..-23),
shops with awnings on the far side (y -28), towers behind those, more towers far out on every side.
"""
import math

import sets as S
import sets_school as K
from sets import Batch, _noise_mat, plane, occluder, asphalt_mat, concrete_mat

_MC = {}


def mat(name, color, rough=0.6, emit=0.0, spec=0.35):
    k = ("m", name, color, rough, emit, spec)
    if k not in _MC:
        _MC[k] = S.mat(name, color, rough, emit, spec)
    return _MC[k]


def emit_mat(name, color, strength=1.0):
    k = ("e", name, color, strength)
    if k not in _MC:
        _MC[k] = S.emit_mat(name, color, strength)
    return _MC[k]

CAR_COLS = ("#d23a3a", "#2f6fd6", "#f2c230", "#f4f4f2", "#2b2b30", "#3aa35b", "#8a5ad6")


def car(B, x, y, yaw_x, col, glass, tire, rng):
    """Blocky car along x (yaw_x: 0 = along x)."""
    body = mat("car_%s" % col, col, 0.25)
    B.box((x, y, 1.15), (7.6, 3.4, 1.5), body)
    B.box((x - 0.3, y, 2.55), (4.2, 3.1, 1.4), body)
    B.box((x - 0.3, y, 2.55), (4.3, 3.2, 1.0), glass)
    for dx in (-2.5, 2.5):
        for dy in (-1.65, 1.65):
            B.box((x + dx, y + dy, 0.6), (1.4, 0.5, 1.2), tire)
    B.box((x + 3.85, y - 1.1, 1.4), (0.1, 0.7, 0.4), emit_mat("headlight", "#fff6d8", 2.0))
    B.box((x + 3.85, y + 1.1, 1.4), (0.1, 0.7, 0.4), emit_mat("headlight", "#fff6d8", 2.0))


def tower(B, x, y, w, d, h, wall, win, rng, face=1, floors=3.2, cap=None):
    B.box((x, y, h / 2), (w, d, h), wall)
    if cap:
        B.box((x, y, h + 0.4), (w + 0.6, d + 0.6, 0.8), cap)
    n = int((h - 4) / floors)
    glass, lit = win

    def row(cx, cy, span, along_x, z):
        m = max(1, int(span / 2.6))
        step = span / m
        for j in range(m):
            o = -span / 2 + step * (j + 0.5)
            g = lit if rng.random() < 0.22 else glass
            if along_x:
                B.box((cx + o, cy, z), (step * 0.62, 0.14, floors * 0.5), g)
            else:
                B.box((cx, cy + o, z), (0.14, step * 0.62, floors * 0.5), g)

    for k in range(n):
        z = 5.0 + k * floors
        row(x, y + face * (d / 2 + 0.06), w - 1.6, True, z)
        for sd in (-1, 1):
            row(x + sd * (w / 2 + 0.06), y, d - 1.6, False, z)


def build(rng, lk):
    asphalt = asphalt_mat("asphalt")
    side = concrete_mat("sidewalk", "#cfcbd2")
    plane("city_ground", -900, -900, 900, 900, 0.0, side)
    white, yellow = mat("road_white", "#f4f4f2", 0.6), mat("road_yellow", "#f2c230", 0.6)
    curb = mat("curb", "#a9a5ad", 0.7)
    G = Batch("road")
    G.box((0, -14.0, 0.03), (900, 18.0, 0.06), asphalt)               # main road along x
    G.box((-60.0, 60.0, 0.03), (16.0, 900, 0.06), asphalt)             # cross streets
    G.box((60.0, 60.0, 0.03), (16.0, 900, 0.06), asphalt)
    G.box((0, -14.0, 0.07), (900, 0.25, 0.02), yellow)
    G.box((0, -14.5, 0.07), (900, 0.25, 0.02), yellow)
    for k in range(-60, 61):
        x = k * 8.0
        if abs(x) < 9:
            continue
        G.box((x, -9.5, 0.07), (3.5, 0.25, 0.02), white)
        G.box((x, -19.0, 0.07), (3.5, 0.25, 0.02), white)
    for k in range(-5, 6):                                              # crosswalk at x = 0
        G.box((k * 1.6, -14.0, 0.075), (0.9, 17.0, 0.02), white)
    for yy in (-4.85, -23.15):
        G.box((0, yy, 0.25), (900, 0.3, 0.5), curb)
    G.build()

    glass = mat("car_glass", "#26323f", 0.05)
    tire = mat("tire", "#1c1c1f", 0.8)
    C = Batch("cars")
    for x in (-34.0, -20.0, 22.0, 36.0, -48.0, 50.0):                   # parked on the near side
        car(C, x, -7.0, 0, rng.choice(CAR_COLS), glass, tire, rng)
    for x in (-28.0, 14.0, 42.0):                                       # parked on the far side
        car(C, x, -21.0, 0, rng.choice(CAR_COLS), glass, tire, rng)
    C.build()

    # far-side shops (street level) with awnings and signs
    lit = emit_mat("city_win", "#ffe2a0", 0.9)
    wins = [(mat("city_glass", "#4f6f8e", 0.08, spec=0.8), lit), (mat("city_glass_b", "#6a8fae", 0.08, spec=0.8), lit)]
    shop_cols = ("#b5523b", "#3f6fa6", "#e0b04a", "#6aa36b", "#9a5aa6", "#d77a4a", "#5a8a9a")
    B = Batch("shops")
    names = ["PIZZA", "BANK", "DINER", "TOYS", "CITY NEWS", "BAKERY", "GYM", "BOOKS"]
    x = -70.0
    i = 0
    while x < 70.0:
        w = rng.uniform(13.0, 18.0)
        h = rng.uniform(28.0, 60.0)
        col = shop_cols[i % len(shop_cols)]
        wall = _noise_mat("shopwall%d" % i, col, col, scale=12.0, rough=0.7, bump=0.05)
        tower(B, x + w / 2, -34.0, w - 0.6, 12.0, h, wall, wins[i % 2], rng, face=1,
              cap=mat("cap", "#5b5660", 0.6))
        B.box((x + w / 2, -27.9, 3.6), (w - 2.5, 0.2, 5.0), mat("shopglass", "#8fb6cf", 0.05))
        aw = mat("awning%d" % i, ("#d63a3a", "#2f6fd6", "#2f9a5a", "#f2a23a")[i % 4], 0.6)
        B.box((x + w / 2, -26.6, 7.0), (w - 2.0, 2.8, 0.35), aw)
        K.text(names[i % len(names)], (x + w / 2, -27.7, 9.6), 1.6, "#fff6d8", emit=1.5)
        x += w
        i += 1
    B.build()

    # near-side building fronts behind the camera (for reverse shots) and side towers
    T = Batch("towers")
    tower_cols = ("#7d8aa0", "#9aa3b5", "#5f6b80", "#b9b2a6", "#8b7f74", "#6d7f8f", "#a7b4c4")
    for k in range(70):                                                 # skyline: tall towers far out
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(80, 330)
        px, py = math.cos(a) * r, math.sin(a) * r
        if py > -20 and abs(px) < 70 and py < 120:
            continue
        w = rng.uniform(16, 34)
        h = rng.uniform(50, 190) * (1.15 if py < 0 else 0.8)
        col = tower_cols[k % len(tower_cols)]
        tower(T, px, py, w, w, h, mat("tower%d" % (k % 7), col, 0.35, spec=0.6), wins[k % 2], rng,
              face=1 if py < 0 else -1, cap=mat("cap", "#5b5660", 0.6))
        if rng.random() < 0.3:
            T.box((px, py, h + 6.0), (0.4, 0.4, 12.0), mat("antenna", "#cfcfd4", 0.4))
            T.box((px, py, h + 12.2), (0.7, 0.7, 0.7), emit_mat("beacon", "#ff3b30", 4.0))
    for k, x in enumerate((-90.0, -72.0, 74.0, 92.0)):                 # second row behind the shops
        tower(T, x, -60.0, 16.0, 16.0, rng.uniform(70, 120), mat("tower%d" % k, tower_cols[k], 0.35, spec=0.6),
              wins[k % 2], rng, face=1, cap=mat("cap", "#5b5660", 0.6))
    for k, x in enumerate((-40.0, -14.0, 12.0, 38.0)):
        tower(T, x, -62.0, 22.0, 18.0, rng.uniform(80, 140), mat("tower%d" % (k + 3), tower_cols[k + 3], 0.35,
              spec=0.6), wins[(k + 1) % 2], rng, face=1, cap=mat("cap", "#5b5660", 0.6))
    for k, x in enumerate((-36.0, -10.0, 16.0, 42.0)):                  # behind the camera (reverse shots)
        tower(T, x, 52.0, 20.0, 14.0, rng.uniform(40, 80), mat("tower%d" % (k + 1), tower_cols[k + 1], 0.35,
              spec=0.6), wins[k % 2], rng, face=-1, cap=mat("cap", "#5b5660", 0.6))
    T.build()

    # traffic lights at the crosswalk, street lamps, trees in planters
    pole = mat("pole", "#2c2f36", 0.4)
    L = Batch("traffic")
    for (x, y, f) in ((-10.0, -4.0, -1), (10.0, -24.0, 1)):
        L.box((x, y, 6.0), (0.5, 0.5, 12.0), pole)
        L.box((x - 2.5 * f, y, 11.6), (5.0, 0.4, 0.4), pole)
        L.box((x - 4.5 * f, y, 10.0), (1.2, 1.0, 3.4), mat("signal", "#1e2026", 0.5))
        for k, c in enumerate(("#ff3b30", "#ffcc00", "#34c759")):
            L.box((x - 4.5 * f, y + 0.55, 11.0 - k * 1.0), (0.7, 0.1, 0.7),
                  emit_mat("sig%d" % k, c, 5.0 if k == 0 else 0.4))
    objs = L.build()
    occluder(objs)
    for x in (-26.0, 26.0, -52.0, 52.0):
        K.place("lamp", (x, -4.2, 0.05), yaw=0, scale=0.9, occ=True)
    leaf, trunk = mat("leaf", "#3f9a4a", 0.7), mat("trunk", "#6b4426", 0.7)
    P = Batch("planters")
    for x in (-40.0, -14.0, 16.0, 44.0):
        P.box((x, -26.0, 0.6), (3.0, 3.0, 1.2), mat("planter", "#8a8590", 0.7))
        P.box((x, -26.0, 3.0), (0.6, 0.6, 4.0), trunk)
        P.cone((x, -26.0, 4.0), 2.6, 0.6, 5.0, leaf, sides=8)
    P.build()
    K.place("bin", (6.0, -3.8, 0.0), yaw=0, occ=True)
    K.place("park_bench", (-6.0, -3.6, 0.0), yaw=180, occ=True)
