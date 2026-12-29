"""Prop library (Blender side): chunky, bevelled, Roblox-style props built from code. Sizes and hand grips:
core/propinfo.py. Every builder makes its parts around a root empty: base at z = 0, front facing +y, 1 unit = 1 stud.

    root = build("cookie_jar")            # -> empty with the parts parented to it
"""
import math
import random

import bmesh
import bpy

import sets as S

_MATS = {}


def _m(color, rough=0.5, emit=0.0, spec=0.35):
    key = (color, rough, emit)
    if key not in _MATS:
        _MATS[key] = S.mat("prop_%s" % color.strip("#"), color, rough, emit, spec)
    return _MATS[key]


class Kit:
    def __init__(self, name):
        self.root = bpy.data.objects.new(name, None)
        bpy.context.scene.collection.objects.link(self.root)
        self.name = name

    def _ob(self, bm, color, loc, rot, rough, emit, bevel, smooth):
        me = bpy.data.meshes.new(self.name)
        bm.to_mesh(me)
        bm.free()
        if smooth:
            for p in me.polygons:
                p.use_smooth = True
        me.materials.append(_m(color, rough, emit))
        ob = bpy.data.objects.new(self.name + "_part", me)
        bpy.context.scene.collection.objects.link(ob)
        ob.parent = self.root
        ob.location = loc
        ob.rotation_euler = tuple(math.radians(a) for a in rot)
        if bevel:
            md = ob.modifiers.new("bevel", "BEVEL")
            md.width = bevel
            md.segments = 2
            md.limit_method = "ANGLE"
        return ob

    def box(self, size, loc, color, rot=(0, 0, 0), rough=0.5, emit=0.0, bevel=0.05):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=size, verts=bm.verts)
        return self._ob(bm, color, loc, rot, rough, emit, min(bevel, min(size) * 0.3), False)

    def cyl(self, r, h, loc, color, rot=(0, 0, 0), r2=None, sides=24, rough=0.5, emit=0.0, bevel=0.03):
        """Cylinder / frustum centred on loc (axis = local z before rot)."""
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=sides, radius1=r,
                              radius2=r if r2 is None else r2, depth=h)
        return self._ob(bm, color, loc, rot, rough, emit, min(bevel, h * 0.3, r * 0.3), True)

    def torus(self, R, r, loc, color, rot=(0, 0, 0), seg=28, ring=10, rough=0.6, emit=0.0):
        bm = bmesh.new()
        rows = []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            row = []
            for j in range(ring):
                b = 2 * math.pi * j / ring
                x = (R + r * math.cos(b)) * math.cos(a)
                y = (R + r * math.cos(b)) * math.sin(a)
                z = r * math.sin(b)
                row.append(bm.verts.new((x, y, z)))
            rows.append(row)
        for i in range(seg):
            for j in range(ring):
                a, b = rows[i][j], rows[(i + 1) % seg][j]
                c, d = rows[(i + 1) % seg][(j + 1) % ring], rows[i][(j + 1) % ring]
                bm.faces.new((a, b, c, d))
        return self._ob(bm, color, loc, rot, rough, emit, 0.0, True)

    def sphere(self, r, loc, color, scale=(1, 1, 1), rough=0.5, emit=0.0):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r)
        bmesh.ops.scale(bm, vec=scale, verts=bm.verts)
        return self._ob(bm, color, loc, (0, 0, 0), rough, emit, 0.0, True)


# ------------------------------------------------------------------ hand props

def controller(k):
    k.box((1.1, 0.55, 0.32), (0, 0, 0.16), "#2b2f3a", bevel=0.12)
    for sx in (-1, 1):
        k.box((0.36, 0.5, 0.36), (sx * 0.52, -0.15, 0.16), "#2b2f3a", rot=(0, 0, sx * 18), bevel=0.14)
    k.cyl(0.11, 0.12, (-0.28, 0.08, 0.36), "#111318")                           # sticks
    k.cyl(0.11, 0.12, (0.12, -0.1, 0.36), "#111318")
    for (x, y, c) in ((0.38, 0.14, "#ef4444"), (0.48, 0.04, "#3b82f6"), (0.28, 0.04, "#22c55e"), (0.38, -0.06, "#facc15")):
        k.cyl(0.05, 0.06, (x, y, 0.34), c, bevel=0.01)
    k.box((0.3, 0.12, 0.04), (0, 0.12, 0.33), "#60a5fa", emit=0.8, bevel=0.01)  # light bar


def mug(k):
    k.cyl(0.32, 0.8, (0, 0, 0.4), "#f8fafc", sides=24)
    k.cyl(0.27, 0.05, (0, 0, 0.78), "#5b3a1e", bevel=0.0)                       # coffee
    k.torus(0.2, 0.06, (0.36, 0, 0.42), "#f8fafc", rot=(90, 0, 0))
    k.cyl(0.325, 0.12, (0, 0, 0.5), "#ef4444", bevel=0.01)                      # stripe


def knife(k):
    k.box((0.16, 0.8, 0.12), (0, -0.55, 0.06), "#3a2416", bevel=0.05)            # handle
    k.box((0.2, 0.08, 0.16), (0, -0.13, 0.06), "#9ca3af", bevel=0.02)            # bolster
    k.box((0.22, 1.05, 0.03), (0, 0.45, 0.06), "#e5e7eb", rough=0.2, bevel=0.01)  # blade
    k.box((0.12, 0.25, 0.03), (0.04, 0.95, 0.06), "#e5e7eb", rot=(0, 0, 20), rough=0.2, bevel=0.01)


def soda(k):
    k.cyl(0.26, 0.95, (0, 0, 0.475), "#dc2626", sides=24, rough=0.3)
    k.cyl(0.2, 0.05, (0, 0, 0.97), "#d1d5db", rough=0.25)
    k.cyl(0.265, 0.25, (0, 0, 0.55), "#f8fafc", bevel=0.0)                       # label band


def toothbrush(k):
    k.box((0.12, 1.2, 0.1), (0, 0, 0.05), "#38bdf8", bevel=0.04)
    k.box((0.16, 0.32, 0.12), (0, 0.55, 0.15), "#f8fafc", bevel=0.03)            # bristles
    k.box((0.14, 0.2, 0.05), (0, 0.6, 0.24), "#7dd3fc", bevel=0.02)             # toothpaste


def ticket(k):
    k.box((1.0, 0.03, 0.5), (0, 0, 0.25), "#fbbf24", bevel=0.01)
    k.box((0.04, 0.035, 0.5), (0.3, 0, 0.25), "#b45309", bevel=0.0)
    k.box((0.5, 0.035, 0.12), (-0.15, 0, 0.32), "#7c2d12", bevel=0.0)


def remote(k):
    k.box((0.36, 1.2, 0.16), (0, 0, 0.08), "#1f2937", bevel=0.08)
    k.cyl(0.07, 0.04, (0, 0.42, 0.17), "#ef4444", bevel=0.01)
    for i in range(3):
        for j in range(2):
            k.box((0.08, 0.08, 0.03), (-0.07 + j * 0.14, 0.1 - i * 0.16, 0.17), "#9ca3af", bevel=0.01)


def remote_floor(k):
    remote(k)


def cookie(k):
    k.cyl(0.28, 0.12, (0, 0, 0.06), "#c98a4b", sides=20, bevel=0.04)
    rng = random.Random(3)
    for _ in range(5):
        k.box((0.06, 0.06, 0.04), (rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15), 0.13), "#3b2314", bevel=0.01)


def pizza_slice(k):
    me = bmesh.new()
    v = [me.verts.new(p) for p in ((-0.5, 0.7, 0), (0.5, 0.7, 0), (0, -0.7, 0))]
    me.faces.new(v)
    ret = bmesh.ops.extrude_face_region(me, geom=me.faces[:])
    for vv in [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]:
        vv.co.z = 0.08
    k._ob(me, "#f59e0b", (0, 0, 0), (0, 0, 0), 0.6, 0.0, 0.02, False)
    k.box((1.0, 0.18, 0.14), (0, 0.66, 0.07), "#d97706", bevel=0.06)             # crust
    for (x, y) in ((-0.15, 0.3), (0.15, 0.25), (0.0, -0.05), (0.05, 0.45)):
        k.cyl(0.09, 0.03, (x, y, 0.1), "#b91c1c", bevel=0.0)                     # pepperoni


def homework(k):
    k.box((1.3, 1.7, 0.08), (0, 0, 0.04), "#2563eb", bevel=0.03)                 # notebook cover
    k.box((1.2, 1.6, 0.04), (0.02, 0, 0.09), "#f8fafc", bevel=0.01)
    for i in range(6):
        k.box((1.0, 0.025, 0.005), (0.05, 0.6 - i * 0.22, 0.112), "#93c5fd", bevel=0.0)
    k.box((0.08, 0.9, 0.08), (0.3, -0.1, 0.16), "#facc15", rot=(0, 0, 30), bevel=0.02)  # pencil


def homework_desk(k):
    for i, (dx, dy, r) in enumerate(((0, 0, 0), (0.25, 0.1, 12), (-0.3, -0.05, -9))):
        k.box((1.2, 1.55, 0.02), (dx, dy, 0.012 + i * 0.022), "#f8fafc", rot=(0, 0, r), bevel=0.0)
    k.box((0.08, 0.9, 0.08), (0.5, 0.2, 0.1), "#facc15", rot=(0, 0, 30), bevel=0.02)


# ------------------------------------------------------------------ table / floor props

def lamp(k):
    k.cyl(0.55, 0.15, (0, 0, 0.075), "#374151", bevel=0.05)
    k.cyl(0.08, 2.2, (0, 0, 1.25), "#9ca3af")
    k.cyl(0.65, 0.8, (0, 0, 2.7), "#fde68a", r2=0.38, rough=0.8, emit=0.6)
    k.sphere(0.2, (0, 0, 2.45), "#fff7d6", emit=2.0)


def lamp_broken(k):
    k.cyl(0.55, 0.15, (-0.6, 0.2, 0.075), "#374151", bevel=0.05)                  # base on its side
    k.cyl(0.08, 2.0, (0.2, -0.1, 0.12), "#9ca3af", rot=(0, 90, 25))               # pole lying down
    k.cyl(0.65, 0.8, (1.2, -0.4, 0.45), "#fde68a", r2=0.38, rot=(80, 0, 40), rough=0.8)   # shade tipped over
    rng = random.Random(7)
    for _ in range(6):                                                             # bulb glass shards
        s = rng.uniform(0.1, 0.22)
        k.box((s, s * 0.7, 0.03), (rng.uniform(-1.2, 1.4), rng.uniform(-1.0, 1.0), 0.02), "#e0f2fe",
              rot=(0, 0, rng.uniform(0, 90)), rough=0.15, bevel=0.0)


def mud(k):
    k.cyl(1.4, 0.04, (0, 0, 0.02), "#5b3a1e", sides=14, rough=0.9, bevel=0.0)
    k.cyl(0.8, 0.045, (1.2, 0.6, 0.022), "#4a2e17", sides=11, rough=0.9, bevel=0.0)
    for i in range(4):                                                              # muddy footprints leading off
        side = 0.35 if i % 2 else -0.35
        k.box((0.45, 0.75, 0.02), (1.6 + i * 0.75, -0.6 + side * 0.3, 0.012), "#5b3a1e", rot=(0, 0, -70), rough=0.9,
              bevel=0.0)


def cookie_jar(k):
    k.cyl(0.6, 1.2, (0, 0, 0.6), "#bfe3f5", rough=0.15, sides=28)                  # glass
    k.cyl(0.66, 0.2, (0, 0, 1.3), "#b45309", sides=28)                             # lid
    k.sphere(0.16, (0, 0, 1.48), "#92400e")
    k.box((0.7, 0.04, 0.35), (0, 0.6, 0.65), "#fef3c7", bevel=0.02)                # label
    k.box((0.5, 0.045, 0.08), (0, 0.61, 0.7), "#b45309", bevel=0.0)


def plates_broken(k):
    rng = random.Random(11)
    for _ in range(9):
        s = rng.uniform(0.3, 0.7)
        x, y = rng.uniform(-1.4, 1.4), rng.uniform(-1.1, 1.1)
        k.box((s, s * 0.6, 0.05), (x, y, 0.03), "#f8fafc", rot=(rng.uniform(-8, 8), 0, rng.uniform(0, 180)), rough=0.7,
              bevel=0.01)
        k.box((s * 0.9, 0.04, 0.055), (x, y + s * 0.25, 0.035), "#2563eb", rot=(0, 0, rng.uniform(0, 180)), bevel=0.0)
    k.cyl(0.5, 0.06, (1.0, -0.8, 0.03), "#f8fafc", r2=0.4, rough=0.7)               # one plate still whole


def tray(k):
    k.box((1.8, 1.3, 0.1), (0, 0, 0.05), "#ff7a59", bevel=0.05)
    for sx in (-1, 1):
        k.box((0.08, 1.3, 0.16), (sx * 0.86, 0, 0.12), "#e8663f", bevel=0.03)
    k.cyl(0.35, 0.08, (-0.45, 0.15, 0.14), "#f8fafc", rough=0.6)                     # plate
    k.sphere(0.24, (-0.45, 0.15, 0.24), "#fbbf24", scale=(1, 1, 0.5))               # mac and cheese
    k.box((0.55, 0.4, 0.22), (0.35, 0.25, 0.21), "#7cb342", bevel=0.06)              # salad cup
    k.box((0.3, 0.3, 0.45), (0.45, -0.35, 0.32), "#f8fafc", bevel=0.05)              # milk carton
    k.box((0.31, 0.31, 0.12), (0.45, -0.35, 0.4), "#3b82f6", bevel=0.02)
    k.box((0.5, 0.35, 0.1), (-0.3, -0.35, 0.15), "#c98a4b", bevel=0.04)              # cookie


def plate_stack(k):
    for i in range(5):
        k.cyl(0.75, 0.08, (0, 0, 0.05 + i * 0.1), "#f8fafc", r2=0.65, rough=0.7)
        k.cyl(0.76, 0.02, (0, 0, 0.08 + i * 0.1), "#60a5fa", bevel=0.0)


def pizza_box(k):
    k.box((2.4, 2.4, 0.3), (0, 0, 0.15), "#d4a373", rough=0.8)
    k.box((2.4, 0.06, 2.4), (0, -1.2, 1.3), "#d4a373", rot=(-15, 0, 0), rough=0.8)  # open lid
    k.box((1.2, 0.07, 0.5), (0, -1.22, 1.6), "#dc2626", rot=(-15, 0, 0), rough=0.8)
    k.cyl(1.05, 0.08, (0, 0, 0.34), "#d97706")
    k.cyl(0.95, 0.06, (0, 0, 0.39), "#f59e0b")
    for a in range(8):
        r = 0.55 if a % 2 else 0.3
        k.cyl(0.13, 0.04, (r * math.cos(a), r * math.sin(a), 0.43), "#b91c1c", bevel=0.0)


def nest(k):
    for i in range(3):
        k.torus(0.7 - i * 0.05, 0.16, (0, 0, 0.18 + i * 0.13), ("#7a5230", "#8b6238", "#6b4423")[i])
    k.cyl(0.62, 0.12, (0, 0, 0.12), "#6b4423")
    for (x, y) in ((-0.18, 0.1), (0.15, 0.12), (0.0, -0.18)):
        k.sphere(0.17, (x, y, 0.32), "#bfdbfe", scale=(1, 1, 1.3))                   # eggs


def night_light(k):
    k.box((0.5, 0.15, 0.5), (0, 0, 0.25), "#f8fafc", bevel=0.06)
    k.sphere(0.2, (0, 0.1, 0.3), "#fff3a0", scale=(1, 0.6, 1), emit=4.0)


def console(k):
    k.box((3.0, 1.4, 1.2), (0, 0, 0.6), "#8b5a2b", rough=0.7)                    # TV stand
    k.box((2.8, 0.25, 1.6), (0, -0.2, 2.0), "#111318", rough=0.3, bevel=0.06)     # TV
    k.box((2.5, 0.05, 1.35), (0, -0.06, 2.0), "#38bdf8", emit=1.2, bevel=0.0)     # game on screen
    k.box((1.6, 0.06, 0.35), (0, -0.04, 2.25), "#22c55e", emit=1.4, bevel=0.0)
    k.box((0.9, 0.8, 0.25), (0.6, 0.1, 1.33), "#f8fafc", bevel=0.06)              # console


def skateboard(k):
    k.box((0.8, 2.6, 0.08), (0, 0, 0.36), "#7c3aed", bevel=0.04)
    k.box((0.78, 2.4, 0.01), (0, 0, 0.405), "#1f2937", bevel=0.0)                 # grip tape
    for y in (-0.85, 0.85):
        k.box((0.6, 0.12, 0.12), (0, y, 0.26), "#9ca3af", bevel=0.02)
        for x in (-0.33, 0.33):
            k.cyl(0.12, 0.12, (x, y, 0.13), "#facc15", rot=(0, 90, 0))


def bike(k):
    for y in (-1.6, 1.6):
        k.torus(0.8, 0.12, (0, y, 0.92), "#111318", rot=(0, 90, 0))
        k.cyl(0.08, 0.2, (0, y, 0.92), "#9ca3af", rot=(0, 90, 0))
        for a in range(0, 180, 45):                                                   # spokes
            k.box((0.03, 1.5, 0.03), (0, y, 0.92), "#d1d5db", rot=(a, 0, 0), bevel=0.0)
    col = "#ef4444"
    k.box((0.14, 2.1, 0.14), (0, 0.1, 1.75), col, rot=(-8, 0, 0), bevel=0.05)        # top tube
    k.box((0.14, 1.8, 0.14), (0, -0.6, 1.25), col, rot=(38, 0, 0), bevel=0.05)        # down tube
    k.box((0.14, 0.14, 1.3), (0, -0.55, 1.55), col, rot=(-15, 0, 0), bevel=0.05)      # seat tube
    k.box((0.14, 0.14, 1.2), (0, 1.35, 1.45), col, rot=(18, 0, 0), bevel=0.05)        # fork
    k.box((0.4, 0.8, 0.14), (0, -0.75, 2.27), "#1f2937", bevel=0.06)                   # seat
    k.box((1.4, 0.12, 0.12), (0, 1.15, 2.2), "#1f2937", bevel=0.04)                    # handlebar
    k.cyl(0.18, 0.2, (0, -0.1, 0.92), "#9ca3af", rot=(0, 90, 0))                        # pedals hub


def swing_set(k):
    wood, rope = "#8b5a2b", "#d6c4a8"
    for x in (-4.8, 4.8):
        for dy in (-1.6, 1.6):
            k.box((0.35, 0.35, 7.3), (x, dy * 0.5, 3.4), wood, rot=(math.degrees(math.atan2(dy, 7.0)) * -1, 0, 0),
                  bevel=0.06)
    k.box((10.0, 0.4, 0.4), (0, 0, 6.9), wood, bevel=0.06)
    for x in (-2.2, 2.2):
        for dx in (-0.55, 0.55):
            k.cyl(0.05, 5.2, (x + dx, 0, 4.25), rope, sides=8)
        k.box((1.4, 0.6, 0.12), (x, 0, 1.6), "#ef4444" if x < 0 else "#3b82f6", bevel=0.04)   # seats


def bleachers(k):
    for i in range(4):
        z = 0.9 + i * 1.0
        y = 2.0 - i * 1.3
        k.box((12.0, 1.0, 0.18), (0, y, z), "#cbd5e1", rough=0.3, bevel=0.03)              # bench plank
        k.box((12.0, 0.12, z - 0.1), (0, y + 0.55, (z - 0.1) / 2), "#64748b", bevel=0.0)      # riser
    for x in (-5.8, -2, 2, 5.8):
        k.box((0.2, 5.4, 0.2), (x, 0.0, 2.2), "#475569", rot=(-37, 0, 0), bevel=0.03)


def stairs(k):
    for i in range(6):
        k.box((5.0, 1.0, 0.5 * (i + 1)), (0, 2.5 - i * 1.0, 0.25 * (i + 1)), "#d6d3d1", rough=0.8, bevel=0.04)
    for x in (-2.6, 2.6):
        k.box((0.15, 6.4, 0.15), (x, 0, 3.4), "#9ca3af", rot=(-26, 0, 0), bevel=0.04)       # rails
        for i in range(4):
            k.box((0.12, 0.12, 1.2), (x, 2.2 - i * 1.6, 0.5 * (2 + i * 1.6) + 0.6), "#9ca3af", bevel=0.03)


# ------------------------------------------------------------------ cooties props (2026-11-19)

def marker(k):
    # chunky cartoon marker (about 1.7x real size, so it reads in a medium shot)
    k.cyl(0.24, 1.9, (0, 0, 0.95), "#f8fafc", sides=16, bevel=0.05)                    # barrel
    k.cyl(0.26, 0.7, (0, 0, 2.15), "#16a34a", sides=16, bevel=0.05)                     # cap
    k.cyl(0.25, 0.3, (0, 0, 0.6), "#16a34a", sides=16, bevel=0.03)                      # colour band
    k.cyl(0.11, 0.24, (0, 0, 2.62), "#16a34a", r2=0.04, sides=12, bevel=0.0)            # nib


def pool_noodle(k):
    k.cyl(0.32, 5.0, (0, 1.9, 0.32), "#f472b6", rot=(90, 0, 0), sides=10, rough=0.7, bevel=0.06)
    k.cyl(0.12, 5.02, (0, 1.9, 0.32), "#be185d", rot=(90, 0, 0), sides=10, bevel=0.0)   # hollow core


def oven_mitt(k):
    k.box((0.75, 0.6, 1.0), (0, 0, 0.5), "#ef4444", rough=0.9, bevel=0.22)
    k.box((0.3, 0.45, 0.55), (0.42, 0.05, 0.62), "#ef4444", rot=(0, 25, 0), rough=0.9, bevel=0.12)  # thumb
    k.box((0.8, 0.65, 0.25), (0, 0, 0.05), "#fde68a", rough=0.9, bevel=0.08)            # cuff


def mailbag(k):
    k.box((1.5, 0.6, 1.2), (0, 0, 0.6), "#1e3a8a", rough=0.8, bevel=0.15)
    k.box((1.52, 0.62, 0.45), (0, 0.02, 1.0), "#1e40af", rough=0.8, bevel=0.1)          # flap
    for i, c in enumerate(("#f8fafc", "#fde68a", "#f8fafc")):                            # letters poking out
        k.box((0.5, 0.06, 0.4), (-0.4 + i * 0.4, -0.1, 1.3), c, rot=(0, 0, 6 - i * 6), bevel=0.01)


def microphone(k):
    k.cyl(0.6, 0.12, (0, 0, 0.06), "#1f2937", sides=20)
    k.cyl(0.07, 4.2, (0, 0, 2.15), "#4b5563", sides=10, bevel=0.0)
    k.cyl(0.12, 0.6, (0, 0.1, 4.35), "#111827", rot=(-25, 0, 0), sides=12)
    k.sphere(0.2, (0, 0.25, 4.65), "#9ca3af", rough=0.3)


def soccer_ball(k):
    k.sphere(0.65, (0, 0, 0.65), "#f8fafc", rough=0.4)
    for i in range(12):                                   # small dark patches spread over the whole ball
        th = math.acos(1 - 2 * (i + 0.5) / 12)
        ph = math.pi * (1 + 5 ** 0.5) * i
        x, y, z = math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)
        k.sphere(0.13, (0.6 * x, 0.6 * y, 0.65 + 0.6 * z), "#111827", rough=0.4)


def cereal_bowl(k):
    k.cyl(0.65, 0.5, (0, 0, 0.25), "#60a5fa", r2=0.8, sides=24, bevel=0.04)
    k.cyl(0.72, 0.06, (0, 0, 0.47), "#fef3c7", sides=24, bevel=0.0)                     # milk
    for i in range(9):
        a = i * 0.7
        k.torus(0.1, 0.04, (math.cos(a) * 0.4 * (i % 3) / 2, math.sin(a) * 0.4 * (i % 3) / 2, 0.52),
                ("#f59e0b", "#ef4444", "#22c55e")[i % 3], seg=10, ring=6)
    k.box((0.12, 1.1, 0.06), (0.35, 0.2, 0.62), "#d1d5db", rot=(20, 0, 30), rough=0.25, bevel=0.02)  # spoon


def wedding_arch(k):
    for x in (-3.4, 3.4):
        k.box((0.4, 0.4, 6.0), (x, 0, 3.0), "#f8fafc", bevel=0.08)
    for i in range(9):                                                                   # arched top
        a = math.radians(180 * i / 8)
        k.box((0.5, 0.5, 0.9), (-3.4 * math.cos(a), 0, 6.0 + 1.6 * math.sin(a)), "#f8fafc", rot=(0, -90 + 180 * i / 8, 0), bevel=0.08)
    for i in range(14):                                                                  # flowers
        a = math.radians(180 * i / 13)
        k.sphere(0.32, (-3.4 * math.cos(a), 0.25, 6.0 + 1.6 * math.sin(a)), ("#f9a8d4", "#fde68a", "#f8fafc")[i % 3])
    for x in (-3.4, 3.4):
        for j in range(4):
            k.sphere(0.28, (x, 0.25, 1.2 + j * 1.3), ("#f9a8d4", "#86efac")[j % 2])


def rocking_chair(k):
    wood = "#92400e"
    for x in (-0.9, 0.9):
        k.box((0.2, 2.6, 0.2), (x, 0, 0.15), wood, rot=(0, 0, 0), bevel=0.06)           # rockers
        k.box((0.2, 0.2, 1.4), (x, 0.8, 0.85), wood, bevel=0.05)
        k.box((0.2, 0.2, 3.4), (x, -0.8, 1.9), wood, rot=(-8, 0, 0), bevel=0.05)
        k.box((0.18, 1.6, 0.18), (x, 0.05, 2.3), wood, bevel=0.05)                     # arms
    k.box((2.0, 1.8, 0.25), (0, 0, 1.55), wood, bevel=0.06)                             # seat
    k.box((1.6, 0.18, 2.0), (0, -0.85, 2.9), wood, rot=(-8, 0, 0), bevel=0.06)          # back
    k.box((1.7, 1.5, 0.2), (0, 0.05, 1.75), "#dc2626", rough=0.9, bevel=0.08)           # cushion


def shelf_photo(k):
    k.box((3.0, 0.9, 0.18), (0, 0, 0), "#a16207", bevel=0.04)
    k.box((1.0, 0.12, 1.2), (-0.6, 0.0, 0.7), "#78350f", rot=(-8, 0, 0), bevel=0.04)    # frame
    k.box((0.8, 0.04, 1.0), (-0.6, 0.07, 0.7), "#93c5fd", rot=(-8, 0, 0), bevel=0.0)    # photo
    k.box((0.3, 0.05, 0.45), (-0.6, 0.1, 0.6), "#ef4444", rot=(-8, 0, 0), bevel=0.0)    # kid in the photo
    k.box((0.22, 0.05, 0.22), (-0.6, 0.1, 0.92), "#facc15", rot=(-8, 0, 0), bevel=0.0)


def sandbox(k):
    for (sx, sy, x, y) in ((9.0, 0.6, 0, 3.9), (9.0, 0.6, 0, -3.9), (0.6, 8.4, 4.2, 0), (0.6, 8.4, -4.2, 0)):
        k.box((sx, sy, 0.9), (x, y, 0.45), "#a16207", rough=0.8, bevel=0.08)
    k.box((7.8, 7.2, 0.5), (0, 0, 0.3), "#f2d48a", rough=1.0, bevel=0.0)                # sand
    k.box((1.0, 1.0, 0.8), (-2.5, 1.5, 0.75), "#ef4444", rot=(0, 0, 20), bevel=0.12)    # toy bucket
    k.box((0.4, 1.2, 0.15), (2.0, -1.8, 0.6), "#3b82f6", rot=(10, 0, -30), bevel=0.05)  # spade
    for i in range(5):                                                                   # mounds
        k.sphere(0.9, (-2.6 + i * 1.3, -0.6 + (i % 2) * 1.4, 0.45), "#ebc877", scale=(1, 1, 0.45), rough=1.0)


def slide(k):
    k.box((3.0, 3.0, 0.3), (0, -3.0, 5.0), "#f59e0b", bevel=0.08)                       # deck
    for (x, y) in ((-1.4, -4.4), (1.4, -4.4), (-1.4, -1.6), (1.4, -1.6)):
        k.cyl(0.18, 5.0, (x, y, 2.5), "#2563eb", sides=12)
    for i in range(6):                                                                   # ladder
        k.box((2.0, 0.2, 0.2), (0, -4.6, 0.8 * (i + 1)), "#2563eb", bevel=0.05)
    k.box((2.4, 8.0, 0.25), (0, 2.4, 2.6), "#ef4444", rot=(-35, 0, 0), bevel=0.06)       # chute
    for x in (-1.25, 1.25):
        k.box((0.18, 8.0, 0.6), (x, 2.4, 2.9), "#dc2626", rot=(-35, 0, 0), bevel=0.05)
    for x in (-1.4, 1.4):
        k.box((0.15, 3.0, 0.15), (x, -3.0, 6.2), "#2563eb", bevel=0.04)                 # rails


def jungle_gym(k):
    blue, yel = "#2563eb", "#facc15"
    for x in (-3.0, 0.0, 3.0):
        for y in (-1.5, 1.5):
            k.cyl(0.14, 5.0, (x, y, 2.5), blue, sides=10)
    for z in (1.6, 3.2, 4.8):
        for y in (-1.5, 1.5):
            k.cyl(0.11, 6.0, (0, y, z), yel, rot=(0, 90, 0), sides=10)
        for x in (-3.0, 0.0, 3.0):
            k.cyl(0.11, 3.0, (x, 0, z), yel, rot=(90, 0, 0), sides=10)


def _glass(k, size, loc, rot=(0, 0, 0), color="#bfeaf6", strength=0.35, alpha=0.10):
    """See-through sheet: faint glow, no shadow."""
    ob = k.box(size, loc, color, rot=rot, bevel=0.0)
    key = ("glass", color, strength, alpha)
    if key not in _MATS:
        _MATS[key] = S.emit_mat("prop_glass_%d" % int(alpha * 100), color, strength, alpha=alpha)
    ob.data.materials.clear()
    ob.data.materials.append(_MATS[key])
    ob.visible_shadow = False
    return ob


def _picture(k, path, w, h, loc, emit=0.35):
    """A flat image facing +y (w x h studs), read from assets/generated/<path>."""
    import os
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in ((w / 2, 0, -h / 2), (-w / 2, 0, -h / 2), (-w / 2, 0, h / 2), (w / 2, 0, h / 2))]
    f = bm.faces.new(vs)
    uv = bm.loops.layers.uv.new("UVMap")
    for lp, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lp[uv].uv = c
    f.normal_update()
    if f.normal.y < 0:
        f.normal_flip()
    me = bpy.data.meshes.new(k.name + "_pic")
    bm.to_mesh(me)
    bm.free()
    m = S.mat("pic_" + path, "#ffffff", 0.7, 0.0, 0.1)
    nt = m.node_tree
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(os.path.join(root, "assets", "generated", path), check_existing=True)
    b = nt.nodes["Principled BSDF"]
    nt.links.new(im.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(im.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = emit
    me.materials.append(m)
    ob = bpy.data.objects.new(k.name + "_pic", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.parent = k.root
    ob.location = loc
    return ob


# ------------------------------------------------------------------ the hospital (the dead come home part 3, 2026-12-26)

def cage(k):
    """A steel holding cage, 6 x 6 x 8, bars on all four sides (someone stands inside)."""
    st, dk = "#5b636e", "#343a43"
    for z in (0.15, 7.85):
        for y in (-3.0, 3.0):
            k.box((6.4, 0.4, 0.4), (0, y, z), dk, rough=0.4, bevel=0.05)
        for x in (-3.0, 3.0):
            k.box((0.4, 6.4, 0.4), (x, 0, z), dk, rough=0.4, bevel=0.05)
    k.box((6.2, 6.2, 0.12), (0, 0, 0.06), "#2a2f37", rough=0.6, bevel=0.0)
    for x in (-3.0, 3.0):
        for y in (-3.0, 3.0):
            k.box((0.42, 0.42, 8.0), (x, y, 4.0), dk, rough=0.4, bevel=0.05)
    for i in range(1, 6):
        q = -3.0 + i
        for y in (-3.0, 3.0):
            k.cyl(0.085, 7.6, (q, y, 4.0), st, rough=0.3, sides=10, bevel=0.0)
        for x in (-3.0, 3.0):
            k.cyl(0.085, 7.6, (x, q, 4.0), st, rough=0.3, sides=10, bevel=0.0)
    k.box((0.7, 0.3, 0.9), (2.4, 3.15, 3.4), "#c9a227", rough=0.35, bevel=0.06)


def glass_wall(k):
    """One big sheet of thick glass in a steel frame, 9 wide x 9 high (actors behind it stay visible)."""
    fr = "#9fb0ba"
    for x in (-4.5, 4.5):
        k.box((0.4, 0.5, 9.0), (x, 0, 4.5), fr, rough=0.3, bevel=0.05)
    for z in (0.2, 8.9):
        k.box((9.4, 0.5, 0.4), (0, 0, z), fr, rough=0.3, bevel=0.05)
    _glass(k, (8.7, 0.08, 8.4), (0, 0, 4.55))
    for x, w in ((-2.6, 0.5), (-1.7, 0.18), (2.5, 0.32)):
        _glass(k, (w, 0.02, 9.3), (x, 0.08, 4.55), rot=(0, 24, 0), color="#ffffff", strength=0.8, alpha=0.13)


def hospital_door(k):
    """One leaf of the hospital's glass front doors, 4.9 wide x 8 high, bottom edge at the root (pitch it to fall)."""
    fr = "#7d8b95"
    for x in (-2.3, 2.3):
        k.box((0.32, 0.36, 8.0), (x, 0, 4.0), fr, rough=0.3, bevel=0.04)
    for z, h in ((0.45, 0.9), (3.3, 0.3), (7.8, 0.4)):
        k.box((4.9, 0.36, h), (0, 0, z), fr, rough=0.3, bevel=0.04)
    _glass(k, (4.4, 0.06, 6.9), (0, 0, 4.3))
    _glass(k, (0.35, 0.02, 7.0), (0.7, 0.05, 4.3), rot=(0, 22, 0), color="#ffffff", strength=0.8, alpha=0.06)
    k.box((0.9, 0.05, 0.28), (0, 0.06, 5.9), "#d92d2d", rough=0.5, emit=0.4, bevel=0.0)
    k.box((0.28, 0.05, 0.9), (0, 0.07, 5.9), "#d92d2d", rough=0.5, emit=0.4, bevel=0.0)


def lock_bar(k):
    """A heavy steel bar that drops across the double doors, with a red light."""
    k.box((10.6, 0.5, 0.8), (0, 0, 0.4), "#4a525c", rough=0.35, bevel=0.08)
    for i in range(6):
        k.box((0.5, 0.06, 0.7), (-4.4 + i * 1.76, 0.26, 0.4), "#e0b420", rot=(0, 18, 0), rough=0.5, bevel=0.0)
    k.sphere(0.36, (0, 0.34, 0.4), "#ff2a2a", emit=6.0)


def vial(k):
    """A small glass bottle of glowing green medicine with a dropper top."""
    k.cyl(0.3, 0.95, (0, 0, 0.5), "#4dff95", rough=0.15, emit=0.9, sides=16)
    k.cyl(0.33, 0.14, (0, 0, 0.08), "#dfeef2", rough=0.2, sides=16)
    k.cyl(0.2, 0.3, (0, 0, 1.1), "#dfeef2", rough=0.2, sides=14)
    k.cyl(0.17, 0.45, (0, 0, 1.42), "#c0392b", rough=0.6, sides=14)


def syringe(k):
    """A big hospital syringe of glowing green, needle down (z 0)."""
    k.cyl(0.035, 0.7, (0, 0, 0.35), "#dfe7ec", rough=0.2, sides=8, bevel=0.0)
    k.cyl(0.13, 0.2, (0, 0, 0.75), "#ffffff", rough=0.3, sides=12)
    k.cyl(0.2, 0.9, (0, 0, 1.28), "#4dff95", rough=0.15, emit=0.9, sides=16)
    k.cyl(0.21, 0.35, (0, 0, 1.88), "#eef6f8", rough=0.2, sides=16)
    k.box((0.7, 0.2, 0.08), (0, 0, 2.05), "#ffffff", bevel=0.02)
    k.cyl(0.07, 0.4, (0, 0, 2.25), "#cfd8dd", sides=10, bevel=0.0)
    k.cyl(0.2, 0.08, (0, 0, 2.46), "#ffffff", sides=14)


def drop(k):
    """One glowing green drop."""
    k.sphere(0.2, (0, 0, 0.2), "#4dff95", rough=0.1, emit=2.2)
    k.cyl(0.15, 0.36, (0, 0, 0.46), "#4dff95", r2=0.01, rough=0.1, emit=2.2, sides=14, bevel=0.0)


def wall_photo(k):
    """The framed photo of Nova in the hospital (assets/generated/photo_nova.png), 3 x 3.7, back at y = 0."""
    k.box((3.3, 0.16, 4.0), (0, 0.08, 2.0), "#2f2a28", rough=0.5, bevel=0.05)
    k.box((3.0, 0.06, 3.7), (0, 0.17, 2.0), "#f4f1e8", rough=0.8, bevel=0.0)
    _picture(k, "photo_nova.png", 2.9, 3.6, (0, 0.215, 2.0))


def hospital_bed(k):
    """A rolling hospital bed (gurney)."""
    k.box((2.8, 6.4, 0.6), (0, 0, 2.5), "#dfe9ee", rough=0.8, bevel=0.14)
    k.box((2.4, 1.4, 0.4), (0, -2.3, 2.95), "#ffffff", rough=0.9, bevel=0.14)
    for x in (-1.25, 1.25):
        k.box((0.12, 5.6, 0.12), (x, 0, 2.05), "#9fb0ba", rough=0.3, bevel=0.0)
        for y in (-2.6, 2.6):
            k.box((0.14, 0.14, 1.8), (x, y, 1.15), "#9fb0ba", rough=0.3, bevel=0.0)
            k.sphere(0.26, (x, y, 0.27), "#22262c", rough=0.7)


def exam_bed(k):
    k.box((2.6, 6.0, 0.5), (0, 0, 2.6), "#93c5fd", rough=0.7, bevel=0.12)                # padded top
    k.box((2.7, 6.1, 0.2), (0, 0, 2.3), "#e5e7eb", bevel=0.05)
    for (x, y) in ((-1.1, -2.6), (1.1, -2.6), (-1.1, 2.6), (1.1, 2.6)):
        k.box((0.25, 0.25, 2.2), (x, y, 1.1), "#9ca3af", bevel=0.04)
    k.box((2.4, 1.6, 0.2), (0, -2.3, 3.1), "#bfdbfe", rot=(-20, 0, 0), bevel=0.08)       # pillow end
    k.box((2.5, 5.8, 0.04), (0, 0.3, 2.87), "#f8fafc", rough=0.9, bevel=0.0)           # paper sheet


def medical_cabinet(k):
    k.box((4.0, 1.6, 3.2), (0, 0, 1.6), "#f8fafc", bevel=0.06)
    k.box((4.1, 1.7, 0.15), (0, 0, 3.25), "#cbd5e1", bevel=0.04)
    for x in (-1.0, 1.0):
        k.box((1.85, 0.06, 2.8), (x, 0.82, 1.6), "#e2e8f0", bevel=0.02)
        k.box((0.12, 0.1, 0.6), (x * 0.2, 0.88, 1.8), "#94a3b8", bevel=0.02)
    k.box((1.2, 0.1, 1.2), (0, 0.85, 4.6), "#f8fafc", bevel=0.04)                       # red cross sign
    k.box((0.8, 0.12, 0.25), (0, 0.9, 4.6), "#ef4444", bevel=0.0)
    k.box((0.25, 0.12, 0.8), (0, 0.9, 4.6), "#ef4444", bevel=0.0)
    k.cyl(0.3, 0.7, (1.3, 0, 3.7), "#fbbf24", sides=12)                                  # jar of lollipops
    for i in range(4):
        k.sphere(0.13, (1.15 + i * 0.1, 0.1 * (i % 2), 4.25), ("#ef4444", "#22c55e", "#3b82f6", "#f472b6")[i])



# ------------------------------------------------------------------ the maze (2026-11-20)

STONE, STONE2, GROOVE, IVY = "#8a8e93", "#9da0a3", "#55595e", "#2f8f3a"


def maze_door(k):
    """One leaf of the great gate: a 36-stud stone slab with iron bands (slides sideways to shut)."""
    k.box((7.4, 2.0, 36.0), (0, 0, 18.0), STONE, rough=0.9, bevel=0.1)
    for z in range(3, 36, 3):
        k.box((7.5, 2.06, 0.18), (0, 0, z), GROOVE, rough=0.9, bevel=0.0)
    for z in (6.0, 18.0, 30.0):
        k.box((7.6, 2.3, 0.8), (0, 0, z), "#3a3f47", rough=0.45, bevel=0.06)
        for x in (-2.8, 0.0, 2.8):
            k.sphere(0.28, (x, 1.18, z), "#2b2f36", rough=0.4)
    k.box((1.2, 0.3, 14.0), (2.4, 1.05, 22.0), IVY, rough=0.9, bevel=0.05)


def maze_slab(k):
    """A moving maze wall segment, 16 long x 3 thick x 36 tall (slides across a hall at night)."""
    k.box((16.0, 3.0, 36.0), (0, 0, 18.0), STONE, rough=0.9, bevel=0.1)
    for z in range(3, 36, 3):
        k.box((16.1, 3.06, 0.18), (0, 0, z), GROOVE, rough=0.9, bevel=0.0)
    k.box((16.6, 3.6, 0.8), (0, 0, 36.4), "#b9bcbf", rough=0.85, bevel=0.05)
    k.box((16.5, 3.5, 1.2), (0, 0, 0.6), "#3f7d36", rough=0.95, bevel=0.05)
    for (x, L) in ((-5.0, 16.0), (3.5, 11.0)):
        k.box((2.2, 3.4, L), (x, 0, 36 - L / 2), IVY, rough=0.9, bevel=0.05)


def door_leaf(k):
    """The tiny door's wooden leaf, hinged at x = 0 and extending to +x (swing it with path yaw)."""
    k.box((3.5, 0.3, 5.5), (1.8, 0, 2.75), "#7c4a24", rough=0.7, bevel=0.06)
    for z in (1.0, 4.4):
        k.box((3.6, 0.42, 0.35), (1.8, 0, z), "#3a3f47", rough=0.45, bevel=0.04)
    k.sphere(0.2, (3.1, 0.28, 2.7), "#facc15", rough=0.3)


def statue_broken(k):
    """A broken stone statue on a pedestal: legs and half a torso standing, the head on the ground."""
    k.box((4.0, 4.0, 2.4), (0, 0, 1.2), STONE2, rough=0.9, bevel=0.15)
    k.box((4.4, 4.4, 0.4), (0, 0, 2.5), STONE, rough=0.9, bevel=0.1)
    for x in (-0.6, 0.6):
        k.box((1.0, 1.0, 3.0), (x, 0, 4.2), STONE2, rough=0.9, bevel=0.1)
    k.box((2.4, 1.2, 2.0), (0, 0, 6.6), STONE2, rough=0.9, bevel=0.1)
    k.box((1.2, 1.1, 0.8), (-0.4, 0.1, 7.9), STONE2, rot=(0, 25, 10), rough=0.9, bevel=0.1)
    k.box((1.0, 1.0, 1.0), (1.5, 0.2, 3.2), STONE2, rot=(30, 10, 0), rough=0.9, bevel=0.1)
    k.box((1.6, 1.6, 1.6), (2.6, 2.0, 0.8), STONE2, rot=(15, 0, 35), rough=0.9, bevel=0.2)
    for x in (2.3, 2.9):
        k.box((0.3, 0.1, 0.3), (x, 2.75, 1.05), "#3b3f45", rot=(15, 0, 35), rough=0.9, bevel=0.0)
    k.box((1.5, 0.35, 6.0), (-1.4, 2.0, 4.0), IVY, rough=0.9, bevel=0.05)


def puddle(k):
    """A dark, shiny puddle with two ripple rings (the stomps make it ripple)."""
    k.cyl(2.2, 0.05, (0, 0, 0.04), "#1e3a5f", rough=0.05, bevel=0.0, sides=28)
    k.cyl(1.4, 0.06, (0.4, -0.5, 0.045), "#27507d", rough=0.04, bevel=0.0, sides=24)
    k.torus(1.0, 0.05, (0.3, 0.2, 0.08), "#9cc3e6", rough=0.1)
    k.torus(1.6, 0.04, (0.3, 0.2, 0.08), "#7ea7cf", rough=0.1)


def fallen_slab(k):
    """A big wall slab fallen against the wall behind it (-y), leaving a low gap underneath to hide in."""
    k.box((9.0, 1.6, 9.5), (0, -1.8, 3.6), STONE, rot=(-48, 0, 0), rough=0.9, bevel=0.12)
    for (x, y, sz) in ((-4.0, 1.2, 1.2), (4.2, 0.8, 1.0), (3.4, 2.0, 0.7), (-3.0, 2.1, 0.6)):
        k.box((sz, sz, sz), (x, y, sz / 2), STONE2, rot=(0, 0, 25), rough=0.9, bevel=0.1)
    k.box((2.0, 0.4, 5.0), (-2.5, -0.2, 6.0), IVY, rot=(-48, 0, 0), rough=0.9, bevel=0.05)


def _maze_lines(k, w, h, y, z0, color="#3b2f2f", seed=3):
    r = random.Random(seed)
    for i in range(7):
        horiz = r.random() < 0.5
        L = r.uniform(0.25, 0.7) * (w if horiz else h)
        x, z = r.uniform(-w / 2 + 0.1, w / 2 - 0.1), r.uniform(z0 - h / 2 + 0.1, z0 + h / 2 - 0.1)
        sx, sz = (L, 0.05) if horiz else (0.05, L)
        x = max(-w / 2 + sx / 2, min(w / 2 - sx / 2, x))
        z = max(z0 - h / 2 + sz / 2, min(z0 + h / 2 - sz / 2, z))
        k.box((sx, 0.02, sz), (x, y, z), color, rough=0.8, bevel=0.0)


def map_paper(k):
    """A hand-drawn paper map of the maze (held up in the fist, face toward +y)."""
    k.box((1.5, 0.04, 1.15), (0, 0, 0.58), "#f3e3bf", rough=0.85, bevel=0.0)
    _maze_lines(k, 1.4, 1.05, 0.03, 0.58)


def map_stack(k):
    """A tall wobbly stack of paper maps (stack several to reach a ceiling)."""
    r = random.Random(9)
    z = 0.0
    while z < 9.6:
        t = r.uniform(0.25, 0.6)
        k.box((2.4, 1.8, t), (r.uniform(-0.15, 0.15), r.uniform(-0.12, 0.12), z + t / 2),
              r.choice(("#f3e3bf", "#efe0bb", "#f8ecd0", "#e9d6aa")), rot=(0, 0, r.uniform(-6, 6)), rough=0.9, bevel=0.0)
        z += t
    k.box((2.0, 0.02, 1.4), (0.1, 0.92, 9.0), "#f3e3bf", rot=(70, 0, 8), rough=0.9, bevel=0.0)


def map_pile(k):
    """Maps spread on a desk, the same corner circled in red on every one (top at z ~0.3)."""
    r = random.Random(4)
    for i in range(6):
        x, y = r.uniform(-1.1, 1.1), r.uniform(-0.6, 0.6)
        k.box((1.5, 1.15, 0.04), (x, y, 0.05 + i * 0.045), "#f3e3bf", rot=(0, 0, r.uniform(-20, 20)), rough=0.9, bevel=0.0)
        k.torus(0.18, 0.025, (x + 0.45, y - 0.3, 0.09 + i * 0.045), "#dc2626", rough=0.6)


def pizza_box_open(k):
    """An open pizza box, lid up, completely empty except crumbs."""
    k.box((2.4, 2.4, 0.3), (0, 0, 0.15), "#d4a373", rough=0.8)
    k.box((2.2, 2.2, 0.04), (0, 0, 0.31), "#c08a5a", rough=0.85, bevel=0.0)
    k.box((2.4, 0.06, 2.4), (0, -1.2, 1.3), "#d4a373", rot=(-15, 0, 0), rough=0.8)
    k.box((1.2, 0.07, 0.5), (0, -1.22, 1.6), "#dc2626", rot=(-15, 0, 0), rough=0.8)
    for (x, y) in ((0.3, 0.2), (-0.5, -0.1), (0.1, -0.6)):
        k.box((0.12, 0.12, 0.06), (x, y, 0.35), "#b45309", rough=0.9, bevel=0.0)


def finish_ribbon(k):
    """Two posts with a finish banner on top and a ribbon across (race finish line)."""
    for x in (-4.0, 4.0):
        k.box((0.35, 0.35, 4.6), (x, 0, 2.3), "#f8fafc", rough=0.5, bevel=0.05)
    k.box((8.4, 0.2, 1.0), (0, 0, 4.3), "#16a34a", rough=0.6, bevel=0.05)
    k.box((8.0, 0.06, 0.14), (0, 0, 2.7), "#ef4444", rough=0.6, bevel=0.0)
    for x in range(-3, 4):
        k.box((0.45, 0.22, 0.45), (x * 1.1, 0.02, 4.3), "#111827" if x % 2 else "#ffffff", rough=0.6, bevel=0.0)


def big_bell(k):
    """The clock tower's bronze bell, root at its axle: body hangs below (mouth at z -6.8), a hammer (clapper)
    inside down to z -9.6 with the cut rope stub. Swing it with path pitch (axle along x)."""
    BR = "#8a6a2e"
    k.cyl(4.2, 5.5, (0, 0, -3.75), BR, r2=2.0, sides=28, rough=0.35)
    k.cyl(2.0, 0.8, (0, 0, -0.6), BR, r2=1.2, sides=20, rough=0.35)
    k.cyl(4.4, 0.5, (0, 0, -6.55), BR, sides=28, rough=0.35)
    k.box((0.6, 1.4, 0.6), (0, 0, 0.0), "#24180f", rough=0.8)
    k.cyl(0.14, 7.4, (0, 0, -4.4), "#3a3f47", sides=10, rough=0.45)                # hammer rod
    k.sphere(0.75, (0, 0, -8.4), "#4b4f57", rough=0.4)                              # hammer ball
    k.cyl(0.07, 1.4, (0, 0, -9.4), "#b89a66", sides=8, rough=0.9)                  # cut rope stub


def big_bell_bare(k):
    """The same bell after its hammer was taken (Part 3): body, crown, lip and axle block only."""
    BR = "#8a6a2e"
    k.cyl(4.2, 5.5, (0, 0, -3.75), BR, r2=2.0, sides=28, rough=0.35)
    k.cyl(2.0, 0.8, (0, 0, -0.6), BR, r2=1.2, sides=20, rough=0.35)
    k.cyl(4.4, 0.5, (0, 0, -6.55), BR, sides=28, rough=0.35)
    k.box((0.6, 1.4, 0.6), (0, 0, 0.0), "#24180f", rough=0.8)
    k.cyl(0.55, 0.35, (0, 0, -5.9), "#1a1208", sides=16, rough=0.9)                 # empty hook inside


def bell_hammer(k):
    """The bell's hammer (clapper) taken off the bell, hanging from a belt loop: root at the loop, hangs down."""
    k.box((0.5, 0.18, 0.5), (0, 0, 0.0), "#24180f", rough=0.8)                      # leather loop
    k.cyl(0.11, 1.5, (0, 0, -0.85), "#9a7432", sides=10, rough=0.35)                # rod
    k.sphere(0.48, (0, 0, -1.9), "#c99a3c", rough=0.3)                               # ball


def slipper(k):
    """A fuzzy pink slipper, lying on its side (Mom's)."""
    k.box((0.9, 2.0, 0.5), (0, 0, 0.25), "#f9a8d4", rough=0.95, bevel=0.2)
    k.box((0.95, 0.9, 0.5), (0, 0.5, 0.65), "#f9a8d4", rough=0.95, bevel=0.2)
    k.box((0.92, 2.05, 0.12), (0, 0, 0.06), "#9d174d", rough=0.9, bevel=0.04)


def fence_panel(k):
    """8 studs of tall board fence with two rails and a few nailed-on extra planks (root on the ground: pitch it to fall)."""
    for i in range(8):
        k.box((0.94, 0.22, 7.2 + (0.35 if i % 3 == 1 else 0)), (-3.5 + i, 0, 3.6), ("#8a6844", "#7a5a3a", "#94724c")[i % 3], rough=0.9, bevel=0.03)
    for z in (1.4, 5.6):
        k.box((8.0, 0.3, 0.5), (0, -0.24, z), "#5e432b", rough=0.9, bevel=0.03)
        k.box((8.0, 0.3, 0.5), (0, 0.24, z), "#5e432b", rough=0.9, bevel=0.03)
    k.box((7.0, 0.25, 0.7), (0.2, 0.42, 3.6), "#a98658", rot=(0, 14, 0), rough=0.9, bevel=0.03)


def fence_gate(k):
    """A metal bar gate in a frame, 7 wide (you can see through it)."""
    for x in (-3.4, 3.4):
        k.box((0.4, 0.4, 7.4), (x, 0, 3.7), "#4a4f57", rough=0.4, bevel=0.04)
    for z in (0.5, 3.7, 7.2):
        k.box((6.8, 0.3, 0.32), (0, 0, z), "#4a4f57", rough=0.4, bevel=0.04)
    for i in range(7):
        k.box((0.2, 0.2, 7.0), (-2.7 + i * 0.9, 0, 3.7), "#6b727c", rough=0.4, bevel=0.03)
    k.box((1.0, 0.5, 0.6), (3.0, 0.2, 3.7), "#c9a227", rough=0.35, bevel=0.05)


def front_door(k):
    """The family's front door (3.7 x 7), hinge at x = 0, extends to +x; an open window up top (cover it with
    "door_curtain" at the same pos), brass knob, two bolts."""
    C, C2 = "#7a3a2a", "#8c4634"
    k.box((3.7, 0.35, 3.8), (1.85, 0, 1.9), C, rough=0.6, bevel=0.05)
    k.box((3.7, 0.35, 0.6), (1.85, 0, 6.7), C, rough=0.6, bevel=0.05)
    for x in (0.35, 3.35):
        k.box((0.7, 0.35, 2.7), (x, 0, 5.1), C, rough=0.6, bevel=0.03)
    for s in (1, -1):
        k.box((2.6, 0.08, 2.4), (1.85, s * 0.19, 1.9), C2, rough=0.6, bevel=0.03)
        for x in (0.68, 3.02):
            k.box((0.16, 0.12, 2.8), (x, s * 0.2, 5.1), "#efe6d6", rough=0.5, bevel=0.02)
        for z in (3.78, 6.42):
            k.box((2.5, 0.12, 0.16), (1.85, s * 0.2, z), "#efe6d6", rough=0.5, bevel=0.02)
        k.sphere(0.2, (3.35, s * 0.34, 3.1), "#facc15", rough=0.3)
        k.box((0.5, 0.14, 0.3), (3.42, s * 0.22, 4.4), "#c9ccd2", rough=0.3, bevel=0.03)
        k.box((0.5, 0.14, 0.3), (3.42, s * 0.22, 5.8), "#c9ccd2", rough=0.3, bevel=0.03)


def door_curtain(k):
    """The little pleated curtain behind the front door's window (slide it in x to open)."""
    for i in range(8):
        k.box((0.32, 0.1, 2.75), (0.72 + i * 0.32, 0.24 + 0.05 * (i % 2), 5.1), "#d8cba8", rough=0.95, bevel=0.03)
    k.box((2.8, 0.1, 0.1), (1.85, 0.34, 6.5), "#c9a227", rough=0.35, bevel=0.02)


def police_car(k):
    """A boxy town police car, 6 wide x 13 long, nose to +y, red and blue light bar (glowing) on the roof."""
    W, D = "#f1f3f5", "#20242c"
    k.box((5.8, 13.0, 1.9), (0, 0, 1.75), D, rough=0.35, bevel=0.25)
    k.box((5.86, 5.2, 1.7), (0, -0.4, 1.8), W, rough=0.35, bevel=0.15)            # white doors
    k.box((5.0, 6.2, 1.7), (0, -0.7, 3.5), W, rough=0.35, bevel=0.35)             # cabin
    k.box((4.4, 0.16, 1.25), (0, 2.42, 3.5), "#1b2a3a", rough=0.1, bevel=0.05)    # windshield
    k.box((4.4, 0.16, 1.25), (0, -3.82, 3.5), "#1b2a3a", rough=0.1, bevel=0.05)
    for s in (1, -1):
        k.box((0.12, 2.5, 1.15), (s * 2.5, 0.8, 3.5), "#1b2a3a", rough=0.1, bevel=0.04)
        k.box((0.12, 2.3, 1.15), (s * 2.5, -2.0, 3.5), "#1b2a3a", rough=0.1, bevel=0.04)
        k.sphere(0.55, (s * 2.98, 0.8, 1.9), "#c9a227", scale=(0.1, 1, 1), rough=0.4)   # badge
        for y in (4.1, -4.1):
            k.cyl(1.15, 0.9, (s * 2.65, y, 1.15), "#15171b", rot=(0, 90, 0), rough=0.8)
            k.cyl(0.55, 0.96, (s * 2.65, y, 1.15), "#aeb4bd", rot=(0, 90, 0), rough=0.3)
        k.box((1.1, 0.2, 0.55), (s * 2.0, 6.5, 2.0), "#fff3c4", rough=0.2, emit=2.5, bevel=0.05)
        k.box((1.0, 0.2, 0.45), (s * 2.0, -6.5, 2.0), "#c81e1e", rough=0.3, emit=0.8, bevel=0.05)
    k.box((2.4, 0.18, 0.6), (0, 6.5, 1.9), "#3a3f48", rough=0.4, bevel=0.03)
    k.box((5.4, 0.4, 0.5), (0, 6.6, 1.0), "#3a3f48", rough=0.5, bevel=0.08)
    k.box((3.8, 0.8, 0.16), (0, -0.4, 4.4), "#30343c", rough=0.4, bevel=0.03)
    k.box((1.75, 0.75, 0.5), (0.95, -0.4, 4.7), "#ff2a2a", rough=0.2, emit=5.0, bevel=0.08)
    k.box((1.75, 0.75, 0.5), (-0.95, -0.4, 4.7), "#2a5cff", rough=0.2, emit=5.0, bevel=0.08)


def police_radio(k):
    """A chunky handheld police radio standing up: speaker grille, small red light, antenna, knobs."""
    k.box((1.5, 0.8, 2.6), (0, 0, 1.3), "#23272f", rough=0.55, bevel=0.12)
    k.box((1.2, 0.1, 1.1), (0, 0.4, 0.85), "#3b414c", rough=0.6, bevel=0.03)
    for i in range(5):
        k.box((1.0, 0.08, 0.09), (0, 0.47, 0.5 + i * 0.18), "#0f1115", rough=0.8, bevel=0.0)
    k.box((1.1, 0.08, 0.6), (0, 0.42, 1.95), "#7fe3b0", rough=0.3, emit=1.4, bevel=0.03)
    k.sphere(0.13, (0.45, 0.44, 2.42), "#ff2a2a", emit=6.0)
    k.cyl(0.13, 2.0, (-0.5, 0, 3.5), "#15171b", rough=0.7)
    k.cyl(0.2, 0.35, (0.2, 0, 2.75), "#15171b", rough=0.6)
    k.cyl(0.2, 0.3, (0.55, 0, 2.7), "#15171b", rough=0.6)


def _cake(k, lit):
    """A birthday cake on a plate: two layers, dripping icing, ten candles (lit or just blown out)."""
    k.cyl(1.35, 0.1, (0, 0, 0.05), "#eef2f6", sides=40, bevel=0.03)
    k.cyl(1.12, 0.62, (0, 0, 0.42), "#f7c9da", sides=40, bevel=0.06)
    k.cyl(1.17, 0.16, (0, 0, 0.72), "#ffffff", sides=40, bevel=0.06)
    k.cyl(0.8, 0.45, (0, 0, 1.0), "#f7c9da", sides=36, bevel=0.06)
    k.cyl(0.85, 0.14, (0, 0, 1.24), "#ffffff", sides=36, bevel=0.06)
    for i in range(14):                                                                  # icing drips
        a = 2 * math.pi * i / 14
        k.sphere(0.13, (1.13 * math.cos(a), 1.13 * math.sin(a), 0.6 - 0.08 * (i % 3)), "#ffffff", scale=(1, 1, 1.7))
    cols = ("#38bdf8", "#facc15", "#f472b6", "#4ade80", "#a78bfa")
    for i in range(10):
        if i < 7:
            a, r = 2 * math.pi * i / 7 + 0.2, 0.62
        else:
            a, r = 2 * math.pi * (i - 7) / 3 + 0.5, 0.24
        x, y = r * math.cos(a), r * math.sin(a)
        k.cyl(0.055, 0.5, (x, y, 1.55), cols[i % 5], sides=12, bevel=0.0)
        if lit:
            k.sphere(0.085, (x, y, 1.92), "#ffb02e", scale=(1, 1, 1.75), emit=9.0)
        else:
            k.sphere(0.03, (x, y, 1.83), "#2a2a2a")


def stove(k):
    """A cooker with a big steaming pot of soup on top."""
    k.box((3.4, 2.0, 2.3), (0, 0, 1.15), "#e9edf1", rough=0.4, bevel=0.08)
    k.box((2.6, 0.08, 1.2), (0, 1.02, 0.95), "#2a2f37", rough=0.3, bevel=0.04)
    k.cyl(0.07, 2.3, (0, 1.12, 1.72), "#9aa3ad", rot=(0, 90, 0), sides=12, bevel=0.0)
    for i in range(4):
        k.cyl(0.12, 0.12, (-1.2 + 0.8 * i, 1.03, 2.05), "#e84a5f", rot=(90, 0, 0), sides=14, bevel=0.02)
    k.cyl(0.95, 0.85, (0, 0, 2.75), "#d8402f", sides=36, rough=0.35, bevel=0.06)
    k.cyl(0.86, 0.04, (0, 0, 3.16), "#ff9f2e", sides=36, bevel=0.0)
    for x, y in ((0.3, 0.2), (-0.35, 0.1), (0.05, -0.4)):
        k.sphere(0.13, (x, y, 3.2), "#7ccf4a", scale=(1, 1, 0.5))
    for sx in (-1, 1):
        k.box((0.3, 0.5, 0.12), (sx * 1.05, 0, 2.95), "#2a2f37", bevel=0.04)


def ladle(k):
    k.cyl(0.07, 1.6, (0, 0, 0.9), "#b98a58", sides=12, bevel=0.0)
    k.sphere(0.26, (0, 0, 0.1), "#b98a58", scale=(1, 0.6, 1.2))


def pencil(k):
    """A chunky yellow pencil, point down (z 0)."""
    k.cyl(0.13, 1.5, (0, 0, 1.1), "#ffc72e", sides=6, bevel=0.0)
    k.cyl(0.14, 0.18, (0, 0, 1.92), "#b9c0c8", sides=16, bevel=0.0)
    k.cyl(0.13, 0.22, (0, 0, 2.1), "#f28aa5", sides=16, bevel=0.03)
    k.sphere(0.12, (0, 0, 0.32), "#f0d3a4", scale=(1, 1, 1.9))
    k.sphere(0.05, (0, 0, 0.12), "#222222", scale=(1, 1, 1.8))


def room_door(k):
    """A white bedroom door in its frame, seen from inside (faces +y), 4.8 x 8.2."""
    k.box((4.8, 0.3, 8.8), (0, 0, 4.4), "#f7efe2", rough=0.6, bevel=0.05)
    k.box((3.9, 0.2, 8.1), (0, 0.16, 4.05), "#b9794a", rough=0.6, bevel=0.05)
    for z, h in ((2.1, 2.7), (5.6, 2.9)):
        for sx in (-1, 1):
            k.box((1.4, 0.1, h), (sx * 0.88, 0.27, z), "#a5683c", rough=0.6, bevel=0.04)
    k.sphere(0.2, (1.65, 0.42, 3.7), "#f2c84b", rough=0.3)


def pizza_pan(k):
    """One whole pizza on a round pan, carried flat on a hand."""
    k.cyl(0.98, 0.1, (0, 0, 0.05), "#9aa3ad", sides=40, rough=0.35, bevel=0.03)
    k.cyl(0.88, 0.16, (0, 0, 0.15), "#d08a3c", sides=40, bevel=0.06)
    k.cyl(0.74, 0.06, (0, 0, 0.23), "#ffce4a", sides=40, bevel=0.02)
    for i, (x, y) in enumerate(((0, 0), (.4, .2), (-.35, .3), (.1, .5), (-.45, -.15), (.3, -.4), (-.12, -.45))):
        k.cyl(0.13, 0.04, (x, y, 0.27), "#c0392b", sides=16, bevel=0.01)


def cake(k):
    _cake(k, True)


def cake_out(k):
    _cake(k, False)


# ------------------------------------------------------------------ I have to tell my dads (2026-12-29)
def torch(k):
    """A party torch: wooden stick, wrapped head and a big glowing flame."""
    k.cyl(0.11, 2.3, (0, 0, 1.15), "#7a4a24", sides=12)
    k.cyl(0.24, 0.55, (0, 0, 2.35), "#4a3524", r2=0.3, sides=14)
    k.sphere(0.36, (0, 0, 2.95), "#ff7a1a", scale=(1, 1, 1.5), emit=5.0)
    k.sphere(0.23, (0.02, 0.05, 3.2), "#ffd34d", scale=(1, 1, 1.9), emit=8.0)
    k.sphere(0.12, (-0.12, 0, 3.65), "#ff9d2e", scale=(1, 1, 1.8), emit=6.0)


def pride_flag(k):
    """A rainbow flag on a pole (six stripes, a little wave)."""
    k.cyl(0.07, 5.2, (0, 0, 2.6), "#e9ecef", sides=10)
    for i, c in enumerate(("#e5383b", "#ff8c1a", "#ffd60a", "#2fb344", "#2f6fed", "#8f3fd1")):
        for j in range(5):
            k.box((0.72, 0.06, 0.42), (0.4 + 0.7 * j, 0.14 * math.sin(j * 1.3), 4.95 - i * 0.42), c,
                  rot=(0, 0, 14 * math.cos(j * 1.3)), rough=0.8, emit=0.12, bevel=0.0)


def bouquet(k):
    k.cyl(0.12, 1.0, (0, 0, 0.55), "#f8f3e6", r2=0.5, sides=12)
    for i, (x, y, z) in enumerate(((0, 0, 1.35), (.34, .1, 1.2), (-.34, .1, 1.2), (.15, -.3, 1.15), (-.15, .33, 1.1))):
        k.sphere(0.27, (x, y, z), ("#e5383b", "#ff5d8f", "#e5383b", "#ff8fab", "#ff5d8f")[i], rough=0.7)
        k.sphere(0.2, (x * 1.3, y * 1.3, z - 0.28), "#2f9e44", rough=0.8)


def heart(k):
    """A chunky glowing red heart, front +y, base at z = 0."""
    import bmesh as _bm
    bm = _bm.new()
    pts = []
    for i in range(40):
        t = 2 * math.pi * i / 40
        pts.append((16 * math.sin(t) ** 3 / 17.0, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17.0 + 1.0))
    a = [bm.verts.new((x, 0.16, z)) for x, z in pts]
    b = [bm.verts.new((x, -0.16, z)) for x, z in pts]
    bm.faces.new(a)
    bm.faces.new(list(reversed(b)))
    for i in range(40):
        bm.faces.new((a[i], b[i], b[(i + 1) % 40], a[(i + 1) % 40]))
    _bm.ops.recalc_face_normals(bm, faces=bm.faces)
    k._ob(bm, "#ff2f55", (0, 0, 0), (0, 0, 0), 0.35, 1.1, 0.06, False)


def cake_party(k):
    """A big sheet cake tipped toward the camera so everybody can read it."""
    tilt = 24
    k.box((6.2, 0.16, 4.3), (0, 0.0, 2.1), "#d9a441", rot=(tilt, 0, 0), rough=0.4)
    k.box((5.8, 0.9, 3.9), (0, 0.5, 2.32), "#f7c9da", rot=(tilt, 0, 0), bevel=0.15)
    pic = _picture(k, "cake_dumbass.png", 5.3, 3.4, (0, 0.5 + 0.475 * math.cos(math.radians(tilt)), 2.32 + 0.475 * math.sin(math.radians(tilt))), emit=0.28)
    pic.rotation_euler = (math.radians(tilt), 0, 0)
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    n = 0
    for i in range(17):
        for z in (-1.85, 1.85):
            x = -2.8 + 5.6 * i / 16
            k.sphere(0.24, (x, 0.5 + 0.44 * c - z * s, 2.32 + 0.44 * s + z * c), ("#ffffff", "#ff8fab")[n % 2])
            n += 1
    for i in range(1, 11):
        for x in (-2.8, 2.8):
            z = -1.85 + 3.7 * i / 11
            k.sphere(0.24, (x, 0.5 + 0.44 * c - z * s, 2.32 + 0.44 * s + z * c), ("#ffffff", "#ff8fab")[n % 2])
            n += 1


def cake_plain(k):
    """Grandma's cake (no candles)."""
    k.cyl(1.35, 0.1, (0, 0, 0.05), "#eef2f6", sides=40)
    k.cyl(1.12, 0.62, (0, 0, 0.42), "#6b3a1e", sides=40, bevel=0.06)
    k.cyl(1.17, 0.18, (0, 0, 0.74), "#fff3e6", sides=40, bevel=0.06)
    k.cyl(0.78, 0.5, (0, 0, 1.05), "#6b3a1e", sides=36, bevel=0.06)
    k.cyl(0.83, 0.16, (0, 0, 1.32), "#fff3e6", sides=36, bevel=0.06)
    for i in range(8):
        a = 2 * math.pi * i / 8
        k.sphere(0.13, (0.98 * math.cos(a), 0.98 * math.sin(a), 0.9), "#e5383b")
    k.sphere(0.2, (0, 0, 1.52), "#e5383b")


def cake_smash(k):
    """The same cake after meeting the floor."""
    r = random.Random(5)
    k.cyl(1.9, 0.07, (0, 0, 0.04), "#fff3e6", sides=26)
    k.cyl(1.35, 0.1, (0.9, -0.5, 0.35), "#eef2f6", rot=(24, 10, 0), sides=40)
    for i in range(30):
        a, d = r.uniform(0, 6.28), r.uniform(0.1, 2.0)
        q = r.uniform(0.16, 0.5)
        k.sphere(q, (d * math.cos(a), d * math.sin(a), q * 0.45), ("#6b3a1e", "#fff3e6", "#6b3a1e", "#5a2f18")[i % 4],
                 scale=(1.2, 1, 0.65), rough=0.8)
    for i in range(9):
        a, d = r.uniform(0, 6.28), r.uniform(0.6, 2.7)
        k.sphere(0.14, (d * math.cos(a), d * math.sin(a), 0.14), "#e5383b")


def cargo_pants(k):
    """One pair of cargo shorts (hangs from its waistband: top at z = 0, 1.9 tall)."""
    A, D, L = "#b59b6a", "#8d7548", "#cbb283"
    k.box((1.9, 0.5, 0.75), (0, 0, -0.38), A, rough=0.9, bevel=0.1)
    k.box((1.94, 0.54, 0.16), (0, 0, -0.08), "#5a4126", rough=0.7)
    k.box((0.26, 0.6, 0.2), (0, 0.01, -0.08), "#e0c060", rough=0.3)
    for s in (1, -1):
        k.box((0.9, 0.5, 1.3), (s * 0.5, 0, -1.25), A, rot=(0, -4 * s, 0), rough=0.9, bevel=0.1)
        k.box((0.6, 0.62, 0.62), (s * 0.55, 0, -1.25), L, rough=0.9, bevel=0.05)
        k.box((0.66, 0.68, 0.22), (s * 0.55, 0, -0.98), D, rough=0.9, bevel=0.04)


def shorts_line(k):
    """Nine pairs of cargo shorts on a washing line (3 rows of 3, 8.4 wide)."""
    for x in (-4.4, 4.4):
        k.cyl(0.16, 9.2, (x, 0, 4.6), "#8a5a30", sides=12)
    for z in (9.0, 6.45, 3.9):
        k.cyl(0.05, 8.8, (0, 0, z), "#f1f3f5", rot=(0, 90, 0), sides=8)
        for x in (-2.75, 0.0, 2.75):
            sub = Kit(k.name + "_s")
            cargo_pants(sub)
            sub.root.parent = k.root
            sub.root.location = (x, 0, z)
            sub.root.scale = (1.15, 1.0, 1.12)
            for dx in (-0.8, 0.8):
                k.box((0.12, 0.3, 0.4), (x + dx, 0, z), "#e8743b", bevel=0.0)


def fire(k):
    """A friendly bonfire flame, 2.6 wide x 4 tall."""
    for x, y, h, q, c, e in ((0, 0, 3.6, 0.95, "#e8380d", 1.5), (0.75, -0.1, 2.5, 0.6, "#f04a10", 1.5), (-0.8, -0.05, 2.8, 0.62, "#f04a10", 1.5),
                             (0.1, 0.35, 2.5, 0.62, "#ff8a1a", 2.0), (0.62, 0.3, 1.6, 0.4, "#ff9d2e", 2.0), (-0.55, 0.3, 1.8, 0.42, "#ff9d2e", 2.0),
                             (0, 0.6, 1.4, 0.36, "#ffd34d", 2.6)):
        k.sphere(q, (x, y, q * 0.8), c, scale=(1, 0.7, 0.8), emit=e)
        k.cyl(q * 0.97, h - q * 0.9, (x, y, q * 0.9 + (h - q * 0.9) / 2), c, r2=0.02, sides=20, emit=e, bevel=0.0)


def splash(k):
    """A frozen splash of coffee (fly it with a path)."""
    r = random.Random(3)
    k.sphere(0.55, (0, 0, 0), "#6b3d1c", scale=(1.5, 1.2, 0.8), rough=0.1)
    for i in range(26):
        a = r.uniform(0, 6.28)
        d = r.uniform(0.4, 1.5)
        k.sphere(r.uniform(0.08, 0.3), (d * math.cos(a), r.uniform(-1.2, 0.6), d * 0.7 * math.sin(a)), "#6b3d1c",
                 scale=(1, 1.7, 1), rough=0.1)


def barbell(k):
    k.cyl(0.09, 6.4, (0, 0, 0), "#ced4da", rot=(0, 90, 0), sides=14, rough=0.2)
    for s in (1, -1):
        for x, q, c in ((2.35, 1.0, "#23262b"), (2.65, 1.0, "#c92a2a"), (2.92, 0.7, "#23262b")):
            k.cyl(q, 0.26, (s * x, 0, 0), c, rot=(0, 90, 0), sides=30, rough=0.5)


def moving_box(k):
    k.box((2.2, 1.9, 1.6), (0, 0, 0.8), "#c08b52", rough=0.9)
    k.box((0.36, 1.94, 1.63), (0, 0, 0.8), "#e3c08d", rough=0.6, bevel=0.0)


def party_table(k):
    k.box((8.2, 3.2, 0.3), (0, 0, 2.55), "#ffffff", rough=0.7)
    k.box((8.0, 3.0, 2.4), (0, 0, 1.2), "#f8f0ff", rough=0.9)
    for i, c in enumerate(("#e5383b", "#ff8c1a", "#ffd60a", "#2fb344", "#2f6fed", "#8f3fd1")):
        k.box((1.34, 0.08, 0.5), (-3.34 + 1.336 * i, 1.6, 2.2), c, rough=0.8, bevel=0.0)


def cafe_table(k):
    k.cyl(1.9, 0.22, (0, 0, 2.75), "#8a5a30", sides=36)
    k.cyl(0.2, 2.7, (0, 0, 1.35), "#2b2d33", sides=14)
    k.cyl(1.0, 0.14, (0, 0, 0.07), "#2b2d33", sides=26)


def stool(k):
    k.cyl(0.95, 0.3, (0, 0, 1.4), "#c0392b", sides=28)
    k.cyl(0.16, 1.3, (0, 0, 0.65), "#2b2d33", sides=12)
    k.cyl(0.7, 0.1, (0, 0, 0.05), "#2b2d33", sides=20)


# ------------------------------------------------------------------ curly fries are a felony (2026-12-29)
FRY, FRY_D = "#f2a72e", "#d98a1c"


def _coil(k, turns, R, r, pitch, loc=(0, 0, 0), axis="z", color=FRY, taper=0.0):
    """A spring-shaped fry: a square-ish tube along a helix (base at loc)."""
    bm = bmesh.new()
    n, m = int(turns * 26), 8
    rows = []
    for i in range(n + 1):
        u = i / n
        a = 2 * math.pi * turns * u
        q = R * (1 - taper * u)
        c = (q * math.cos(a), q * math.sin(a), pitch * turns * u)
        row = []
        for j in range(m):
            b = 2 * math.pi * j / m
            e = r * (1.0 if j % 2 else 1.12)
            x = (q + e * math.cos(b)) * math.cos(a), (q + e * math.cos(b)) * math.sin(a), c[2] + e * math.sin(b)
            row.append(bm.verts.new((x[2], x[1], x[0]) if axis == "x" else x))
        rows.append(row)
    for i in range(n):
        for j in range(m):
            bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][(j + 1) % m], rows[i][(j + 1) % m]))
    bm.faces.new(rows[0])
    bm.faces.new(list(reversed(rows[-1])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return k._ob(bm, color, loc, (0, 0, 0), 0.6, 0.12, 0.0, True)


def curly_fry(k):
    """One curly fry standing on end, 1.5 wide x 2.4 tall."""
    _coil(k, 3.4, 0.4, 0.15, 0.42, (0, 0, 0.16))


def curly_fries(k):
    """A red paper box of curly fries (held or on a table)."""
    k.box((1.3, 0.8, 1.2), (0, 0, 0.6), "#d6281f", rough=0.7)
    k.box((1.32, 0.82, 0.28), (0, 0, 0.62), "#ffffff", rough=0.7, bevel=0.0)
    for i, (x, y, t) in enumerate(((-0.36, 0.08, 2.4), (0.0, -0.1, 3.0), (0.36, 0.1, 2.3), (-0.16, 0.14, 2.0), (0.2, -0.05, 2.7))):
        _coil(k, t, 0.2, 0.085, 0.34, (x, y, 1.0), color=(FRY, FRY_D)[i % 2])


def fry_feast(k):
    """A long table buried in curly fries."""
    k.box((8.6, 3.2, 0.3), (0, 0, 2.55), "#ffffff", rough=0.7)
    for i in range(11):
        k.box((0.4, 3.24, 0.34), (-4.1 + 0.82 * i, 0, 2.55), "#d6281f", rough=0.7, bevel=0.0)
    for s in (1, -1):
        k.box((0.3, 2.6, 2.4), (s * 3.9, 0, 1.2), "#8a5a30", rough=0.8)
    r = random.Random(4)
    for i in range(34):
        x = r.uniform(-3.7, 3.7)
        h = 0.9 * (1 - abs(x) / 4.6)
        _coil(k, r.uniform(1.8, 3.2), r.uniform(0.3, 0.46), 0.14, 0.38, (x, r.uniform(-0.9, 1.0), 2.8 + r.uniform(0, h)), axis=("z", "x")[i % 2], color=(FRY, FRY_D)[i % 3 == 0])


def banana_straight(k):
    """A perfectly straight banana (this town takes no chances)."""
    k.cyl(0.2, 1.7, (0, 0, 1.0), "#ffdd2e", sides=8, rough=0.5, bevel=0.0)
    k.cyl(0.2, 0.25, (0, 0, 1.96), "#e6c01c", r2=0.09, sides=8)
    k.cyl(0.07, 0.3, (0, 0, 2.2), "#6b4a16", sides=8)
    k.cyl(0.08, 0.2, (0, 0, 0.08), "#6b4a16", r2=0.2, sides=8)


def banana_crate(k):
    """A fruit stand crate with a row of ruler-straight bananas, front +y."""
    k.box((7.0, 2.4, 1.5), (0, -0.2, 0.75), "#a9713c", rough=0.9)
    for z in (0.45, 1.2):
        k.box((7.1, 0.12, 0.5), (0, 1.04, z), "#c48d55", rough=0.9)
    for i in range(9):
        sub = Kit(k.name + "_b")
        banana_straight(sub)
        sub.root.parent = k.root
        sub.root.location = (-2.9 + 0.725 * i, 0.2, 1.3)
        sub.root.scale = (1.1, 1.1, 0.95)


def umbrella(k):
    """An open umbrella, 5.4 wide, pole through the fist."""
    k.cyl(0.07, 5.0, (0, 0, 2.5), "#30343c", sides=10)
    k.torus(0.22, 0.07, (0.22, 0, 0.02), "#7a4a24", rot=(90, 0, 0))
    for i in range(8):
        a = 45 * i
        bm = bmesh.new()
        p = lambda t, q, z: (q * math.cos(math.radians(t)), q * math.sin(math.radians(t)), z)
        rows = [[bm.verts.new(p(a, q, z)), bm.verts.new(p(a + 22.5, q * 0.965, z - 0.1 * q / 2.7)), bm.verts.new(p(a + 45, q, z))] for q, z in ((0.05, 5.2), (1.3, 4.9), (2.2, 4.3), (2.75, 3.6))]
        for r0, r1 in zip(rows, rows[1:]):
            for j in (0, 1):
                bm.faces.new((r0[j], r1[j], r1[j + 1], r0[j + 1]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        k._ob(bm, ("#e5383b", "#ffffff")[i % 2], (0, 0, 0), (0, 0, 0), 0.7, 0.08, 0.0, False)
    k.cyl(0.05, 0.4, (0, 0, 5.35), "#30343c", sides=8)


def straight_road(k):
    """A ruler-straight road running away from the camera (-y) through grass, 12 wide, 300 long."""
    k.box((400, 340, 0.1), (0, -140, 0.0), "#69b34c", rough=0.95, bevel=0.0)
    k.box((12, 330, 0.12), (0, -140, 0.03), "#4a4e57", rough=0.9, bevel=0.0)
    for s in (1, -1):
        k.box((0.35, 330, 0.13), (s * 5.4, -140, 0.05), "#ffffff", rough=0.7, bevel=0.0)
        for i in range(16):
            y = 6 - 15 * i
            k.cyl(0.45, 3.2, (s * 11, y, 1.6), "#8a5a30", sides=10)
            k.box((3.4, 3.4, 5.0), (s * 11, y, 5.4), "#3f9142", rough=0.95, bevel=0.3)       # even the trees are square
    for i in range(40):
        k.box((0.4, 3.4, 0.14), (0, 14 - 6.5 * i, 0.05), "#ffd60a", rough=0.7, bevel=0.0)


def big_ruler(k):
    """A giant yellow ruler lying along y, 9 long."""
    k.box((1.3, 9.0, 0.16), (0, 0, 0.08), "#ffd23f", rough=0.5)
    for i in range(36):
        w = 0.8 if i % 4 == 0 else 0.4
        k.box((w, 0.07, 0.02), (0.65 - w / 2, -4.3 + i * 0.246, 0.17), "#23262b", bevel=0.0)


def town_sign(k):
    for x in (-3.6, 3.6):
        k.box((0.4, 0.4, 8.4), (x, -0.25, 4.2), "#8d99a6", rough=0.5)
    k.box((10.2, 0.25, 6.2), (0, 0, 6.2), "#e9ecef", rough=0.5)
    _picture(k, "sign_straightville.png", 9.9, 5.95, (0, 0.14, 6.2), emit=0.25)


def wanted_poster(k):
    k.box((0.5, 0.5, 9.0), (0, -0.3, 4.5), "#7a5230", rough=0.9)
    k.box((5.3, 0.2, 7.0), (0, 0, 5.4), "#a9713c", rough=0.9)
    _picture(k, "poster_wanted.png", 4.9, 6.55, (0, 0.12, 5.4), emit=0.25)


def fire_poster(k):
    """The giant firefighter poster, base on the floor against the wall."""
    k.box((6.2, 0.12, 9.2), (0, 0, 4.6), "#ffffff", rough=0.8, bevel=0.0)
    _picture(k, "poster_firefighter.png", 5.9, 8.85, (0, 0.08, 4.6), emit=0.25)


def phone_big(k):
    """My sister's texts on a huge phone."""
    k.box((4.7, 0.4, 9.0), (0, 0, 4.5), "#1b1d22", rough=0.3, bevel=0.2)
    _picture(k, "phone_sister.png", 4.3, 8.4, (0, 0.215, 4.5), emit=0.12)


def straight_menu(k):
    """The cafe menu board of Straightville (hangs over the cafe set's own board)."""
    k.box((12.1, 0.1, 6.1), (0, 0, 0), "#22302a", bevel=0.0)
    _picture(k, "menu_straight.png", 12.0, 6.0, (0, 0.07, 0), emit=0.4)


def stopwatch(k):
    k.cyl(0.95, 0.3, (0, 0, 1.0), "#c9ced6", rot=(90, 0, 0), sides=36, rough=0.25)
    k.box((0.28, 0.28, 0.4), (0, 0, 2.05), "#c92a2a", rough=0.4)
    k.cyl(0.8, 0.32, (0, 0, 1.0), "#ffffff", rot=(90, 0, 0), sides=36, emit=0.3)
    _picture(k, "watch_nine.png", 1.05, 1.05, (0, 0.18, 1.0), emit=0.4)


def grill(k):
    """A round kettle grill with a steak-ready grate, 3.4 high."""
    k.sphere(1.6, (0, 0, 2.6), "#22252b", scale=(1, 1, 0.7), rough=0.3)
    k.cyl(1.62, 0.12, (0, 0, 2.95), "#3b3f47", sides=36)
    k.cyl(1.45, 0.06, (0, 0, 3.04), "#ff6a1a", sides=36, emit=1.6)
    for i in range(9):
        x = -1.3 + 0.325 * i
        k.box((0.09, 2 * math.sqrt(max(0.05, 1.5 ** 2 - x * x)), 0.09), (x, 0, 3.14), "#aeb4bd", rough=0.3, bevel=0.0)
    for i in range(3):
        a = math.radians(30 + 120 * i)
        k.box((0.18, 0.18, 2.1), (0.95 * math.cos(a), 0.95 * math.sin(a), 1.0), "#aeb4bd", rough=0.3)


def steak(k):
    k.cyl(0.95, 0.34, (0, 0, 0.17), "#7a3420", sides=22, bevel=0.1)
    k.cyl(0.55, 0.36, (0.75, 0.25, 0.17), "#7a3420", sides=18, bevel=0.1)
    k.cyl(0.99, 0.2, (0, 0, 0.15), "#e8cdb0", sides=22, bevel=0.06)
    k.box((0.7, 0.16, 0.38), (0.25, 0.1, 0.17), "#f4ead9", rot=(0, 0, 30), bevel=0.04)
    for i in range(-2, 3):
        k.box((0.1, 1.4 - abs(i) * 0.25, 0.02), (i * 0.32, 0, 0.35), "#3b1a10", bevel=0.0)


def sheriff_hat(k):
    """The sheriff's hat held upside down like a bowl, with the evidence in it."""
    k.cyl(0.85, 1.15, (0, 0, 0.6), "#b28652", r2=1.05, sides=36, rough=0.9)
    k.torus(1.05, 0.05, (0, 0, 1.1), "#3e2818")
    k.cyl(1.85, 0.12, (0, 0, 1.2), "#b28652", sides=40, rough=0.9)
    k.cyl(0.98, 0.04, (0, 0, 1.27), "#3a2a1b", sides=36)


def tumbleweed(k):
    """The only curvy thing left in town."""
    r = random.Random(2)
    for i in range(13):
        k.torus(r.uniform(0.75, 1.15), 0.045, (0, 0, 1.15), ("#a9814a", "#8a6636", "#c09a5e")[i % 3], rot=(r.uniform(0, 180), r.uniform(0, 180), 0), ring=5)


BUILDERS = {name: fn for name, fn in globals().items() if callable(fn) and name in (
    "controller mug knife soda toothbrush ticket remote remote_floor cookie pizza_slice homework homework_desk lamp "
    "curly_fry curly_fries fry_feast banana_straight banana_crate umbrella straight_road big_ruler town_sign wanted_poster fire_poster "
    "phone_big straight_menu stopwatch grill steak sheriff_hat tumbleweed "
    "fire torch pride_flag bouquet heart cake_party cake_plain cake_smash cargo_pants shorts_line splash barbell moving_box "
    "party_table cafe_table stool lamp_broken mud cookie_jar plates_broken plate_stack tray pizza_box nest night_light console skateboard bike "
    "swing_set bleachers stairs marker pool_noodle oven_mitt mailbag microphone soccer_ball cereal_bowl wedding_arch "
    "rocking_chair shelf_photo sandbox slide jungle_gym exam_bed medical_cabinet maze_door maze_slab door_leaf "
    "statue_broken puddle fallen_slab map_paper map_stack map_pile pizza_box_open finish_ribbon big_bell big_bell_bare bell_hammer slipper fence_panel fence_gate front_door door_curtain police_car police_radio cake cake_out cage glass_wall hospital_door lock_bar vial syringe drop wall_photo hospital_bed pizza_pan stove ladle pencil room_door").split()}


def build(name, parent=None):
    k = Kit("prop_" + name)
    BUILDERS[name](k)
    if parent is not None:
        k.root.parent = parent
    return k.root
