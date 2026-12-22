"""town_square: the city's main plaza with a tall stone clock tower (hands on 12:00), a fountain, flower beds and
city towers all around (saved set; metadata in town_square.json).

Actors on the plaza around the origin facing +y. The clock tower stands behind them at (0, -34), its face toward the
camera at z ~ 52 ("m:clock" is not a part: frame it with cam to [0, -27, 52]).
"""
import importlib.util
import math
import os

import bpy
import sets as S
import sets_school as K
from sets import Batch, _noise_mat, plane, occluder, concrete_mat

_spec = importlib.util.spec_from_file_location("setlib_city_street_lib",
                                               os.path.join(os.path.dirname(os.path.abspath(__file__)), "city_street.py"))
CS = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(CS)
mat, emit_mat = CS.mat, CS.emit_mat


def disc(name, center, r, material, sides=40, rot_x=90.0):
    """Flat round disc facing +y (or any way with rot_x)."""
    me = bpy.data.meshes.new(name)
    v = [(0, 0, 0)] + [(r * math.cos(2 * math.pi * i / sides), r * math.sin(2 * math.pi * i / sides), 0)
                       for i in range(sides)]
    f = [(0, i + 1, (i + 1) % sides + 1) for i in range(sides)]
    me.from_pydata(v, [], f)
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = center
    ob.rotation_euler = (math.radians(-rot_x), 0, 0)
    return ob


def build(rng, lk):
    paving = _noise_mat("plaza", "#d8cfc0", "#c9bfae", scale=14.0, rough=0.8, bump=0.1)
    plane("plaza", -900, -900, 900, 900, 0.0, paving)
    G = Batch("plaza_pattern")
    tile = mat("plaza_tile", "#b49a7a", 0.8)
    for k in range(-8, 9):
        G.box((k * 6.0, -4.0, 0.03), (0.3, 70.0, 0.04), tile)
    for k in range(-6, 6):
        G.box((0, k * 6.0, 0.03), (100.0, 0.3, 0.04), tile)
    G.build()

    # clock tower at (0, -34)
    stone = _noise_mat("tower_stone", "#b9ad97", "#a89c86", scale=8.0, rough=0.85, bump=0.2)
    dark = mat("tower_dark", "#5b4f45", 0.7)
    roof = mat("tower_roof", "#3c5a7a", 0.5)
    gold = mat("gold", "#e0b040", 0.3, spec=0.8)
    TY, TW = -34.0, 12.0
    T = Batch("clock_tower")
    T.box((0, TY, 2.0), (TW + 4, TW + 4, 4.0), dark)
    T.box((0, TY, 30.0), (TW, TW, 60.0), stone)
    for z in (14.0, 28.0, 42.0):
        T.box((0, TY, z), (TW + 0.8, TW + 0.8, 0.8), dark)
    for z in (8.0, 22.0, 36.0):                                   # arched windows
        T.box((0, TY + TW / 2 + 0.05, z), (2.4, 0.2, 5.0), mat("tower_win", "#2a3442", 0.2))
    T.box((0, TY + TW / 2 + 0.05, 3.2), (4.0, 0.2, 6.4), mat("tower_door", "#6b3e22", 0.6))
    T.box((0, TY, 61.0), (TW + 2, TW + 2, 2.0), dark)
    T.cone((0, TY, 62.0), TW * 0.82, 0.3, 16.0, roof, sides=4, rot=45.0)
    T.box((0, TY, 80.0), (0.4, 0.4, 4.0), gold)
    T.build()
    FZ, FR = 50.0, 5.2                                             # the clock face (toward the camera, and back)
    for sgn in (1, -1):
        fy = TY + sgn * (TW / 2 + 0.08)
        disc("clock_rim", (0, fy, FZ), FR + 0.5, gold, rot_x=90 * sgn)
        disc("clock_face", (0, fy + sgn * 0.06, FZ), FR, emit_mat("clock_white", "#fff6e0", 1.4), rot_x=90 * sgn)
        H = Batch("clock_marks%d" % sgn)
        for i in range(12):
            a = math.radians(90 - i * 30)
            big = i % 3 == 0
            H.box((FR * 0.85 * math.cos(a), fy + sgn * 0.14, FZ + FR * 0.85 * math.sin(a)),
                  (0.35 if not big else 0.6, 0.06, 0.9 if big else 0.6), mat("clock_ink", "#1c1c22", 0.5))
        if lk.get("hour") == 9:                                    # hour hand to the left as you look at the face
            H.box((sgn * FR * 0.3, fy + sgn * 0.2, FZ), (FR * 0.6, 0.06, 0.55), mat("clock_ink", "#1c1c22", 0.5))
        else:
            H.box((0, fy + sgn * 0.2, FZ + FR * 0.3), (0.55, 0.06, FR * 0.6), mat("clock_ink", "#1c1c22", 0.5))  # hour
        H.box((0, fy + sgn * 0.26, FZ + FR * 0.4), (0.32, 0.06, FR * 0.85), mat("clock_ink", "#1c1c22", 0.5))  # minute
        H.box((0, fy + sgn * 0.3, FZ), (0.8, 0.06, 0.8), gold)
        H.build()

    # fountain in front of the tower
    F = Batch("fountain")
    F.cone((0, -18.0, 0.0), 6.0, 6.0, 1.4, stone, sides=24)
    F.cone((0, -18.0, 1.2), 5.4, 5.4, 0.3, mat("water", "#4fa6d8", 0.05, spec=0.9), sides=24)
    F.cone((0, -18.0, 1.4), 1.0, 0.8, 3.0, stone, sides=12)
    F.cone((0, -18.0, 4.4), 2.4, 2.4, 0.6, stone, sides=16)
    F.cone((0, -18.0, 5.0), 2.0, 2.0, 0.2, mat("water", "#4fa6d8", 0.05, spec=0.9), sides=16)
    objs = F.build()
    occluder(objs)

    # flower beds + lamps
    leaf = mat("leaf", "#3f9a4a", 0.7)
    P = Batch("beds")
    flowers = [mat("fl%d" % i, c, 0.6) for i, c in enumerate(("#e84a5f", "#ffd23f", "#9b5de5", "#ffffff"))]
    for x in (-20.0, 20.0):
        P.box((x, -14.0, 0.6), (8.0, 4.0, 1.2), stone)
        P.box((x, -14.0, 1.3), (7.4, 3.4, 0.3), leaf)
        for k in range(18):
            P.box((x + rng.uniform(-3.4, 3.4), -14.0 + rng.uniform(-1.4, 1.4), 1.6), (0.5, 0.5, 0.5),
                  flowers[k % 4])
    P.build()
    for x in (-12.0, 12.0, -28.0, 28.0):
        K.place("lamp", (x, -8.0, 0.05), yaw=0, scale=0.9, occ=True)
    for x in (-24.0, 24.0):
        K.place("park_bench", (x, -5.0, 0.0), yaw=180, occ=True)

    # buildings around the plaza and the skyline
    lit = emit_mat("city_win", "#ffe2a0", 0.9)
    wins = [(mat("city_glass", "#4f6f8e", 0.08, spec=0.8), lit), (mat("city_glass_b", "#6a8fae", 0.08, spec=0.8), lit)]
    cols = ("#b5523b", "#3f6fa6", "#e0b04a", "#6aa36b", "#9a5aa6", "#d77a4a", "#7d8aa0", "#9aa3b5")
    B = Batch("square_buildings")
    for k, (x, y, w, h) in enumerate(((-38, -40, 22, 40), (38, -40, 22, 46), (-62, -30, 18, 70), (62, -30, 18, 64),
                                      (-56, 2, 16, 36), (56, 2, 16, 40), (-30, 50, 24, 50), (30, 50, 24, 44))):
        face = 1 if y < 0 else -1
        CS.tower(B, x, y, w, 16.0, h, mat("sqb%d" % k, cols[k], 0.5), wins[k % 2], rng, face=face,
                 cap=mat("cap", "#5b5660", 0.6))
    for k in range(50):
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(100, 320)
        px, py = math.cos(a) * r, math.sin(a) * r
        w = rng.uniform(16, 32)
        CS.tower(B, px, py, w, w, rng.uniform(60, 180), mat("tower%d" % (k % 7), cols[k % 8], 0.35, spec=0.6),
                 wins[k % 2], rng, face=1 if py < 0 else -1, cap=mat("cap", "#5b5660", 0.6))
    B.build()
