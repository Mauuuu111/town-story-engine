"""Bug creatures for the cooties story (2026-11-19): chunky Roblox-style bugs built from bevelled parts.

Styles (all face +y at yaw 0, base at z = 0, kid-sized so `scale` sets the size the same way turkeys do):
  beetle      a kid turned into a beetle: green shell, big cartoon eyes      ("beetle:#ef4444" adds a cap in that colour)
  ladybug     red shell with black dots                                       ("ladybug:sash" adds the mayor's sash)
  firefly     dark body, glowing yellow tail, flapping wings (fly it with "z")
  cootie      the small cootie bug that spreads it (green, big eyes); scale 0.3-0.5 for swarms
  queen       the Cootie Queen: crowned, angry face, purple-spotted, big wings; use scale 3.5-4.5
  dog         a friendly brown dog with floppy ears and a red collar (scale 0.8)
  gatekeeper  the maze's stone giant ("gatekeeper[:reach|:wide][:red]"); use scale 3.5-4.5
  beast       the town monster: a shaggy brown bear-man on two legs, roaring, clawed; animated limbs; scale 2.5-3.5

Wing pivots are empties named "bugwing_L/R"; sets.prop() keyframes their flap along the prop's path.
Used through the turkey/creature system: plan beat "turkeys": [{"id": "q", "style": "queen", "scale": 4, ...}].
"""
import math

import proplib

STYLES = ("beetle", "ladybug", "firefly", "cootie", "queen", "dog", "gatekeeper", "beast", "stalker")


def _eyes(k, x0, y, z, r=0.32, angry=False):
    for sx in (-1, 1):
        k.sphere(r, (sx * x0, y, z), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(r * 0.48, (sx * x0 * 0.92, y + r * 0.42, z - r * 0.15), "#111111", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(r * 0.14, (sx * x0 * 0.86, y + r * 0.62, z), "#ffffff", rough=0.2)           # catch-light
        if angry:
            k.box((r * 2.2, 0.18, 0.2), (sx * x0, y + 0.05, z + r * 1.25), "#111111", rot=(0, sx * 22, 0), bevel=0.05)


def _legs(k, color, n=3, half_w=1.1, ys=(0.9, 0.0, -0.9), z=0.75, thick=0.22, reach=0.9):
    for sx in (-1, 1):
        for y in ys[:n]:
            k.box((reach, thick, thick), (sx * (half_w + reach / 2 - 0.1), y, z), color, rot=(0, sx * -20, 0), bevel=0.06)
            k.box((thick, thick, z + 0.1), (sx * (half_w + reach - 0.15), y, (z + 0.1) / 2), color, bevel=0.06)


def _antennae(k, x0, y, z, color, tip, length=1.1):
    for sx in (-1, 1):
        k.box((0.1, 0.1, length), (sx * x0, y + 0.25, z + length / 2), color, rot=(-25, sx * 20, 0), bevel=0.03)
        k.sphere(0.16, (sx * (x0 + 0.2), y + 0.55, z + length * 0.95), tip)


def _wings(k, x0, y, z, L, W, color="#dff6ff", emit=0.35, tilt=20):
    """Two wing pivots (bugwing_L / bugwing_R) at the back; each holds a translucent-looking pane + a vein."""
    import bpy
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * x0, y, z)
        piv["side"] = sx
        w = k.sphere(1.0, (0, 0, 0), color, scale=(L / 2, W / 2, 0.05), emit=emit, rough=0.2)   # oval wing
        v = k.box((L * 0.85, 0.08, 0.07), (0, 0, 0), "#7dd3fc", bevel=0.02)                     # vein
        for o in (w, v):
            o.parent = piv
            o.location = (sx * L / 2, -W * 0.3, 0.0 if o is w else 0.05)
            o.rotation_euler = (0, 0, math.radians(sx * -tilt))


def beetle(k, cap=None, shell="#2fa84f", dots=None):
    dark = "#14532d" if not dots else "#111111"
    k.box((2.3, 3.0, 0.6), (0, -0.1, 0.75), "#1f2937", bevel=0.2)                          # belly
    k.sphere(1.45, (0, -0.25, 1.35), shell, scale=(0.95, 1.2, 0.62), rough=0.25)           # shell
    k.box((0.09, 3.2, 0.12), (0, -0.25, 2.25), dark, rot=(0, 0, 0), bevel=0.02)             # wing-case split
    if dots:
        for (x, y) in ((-0.7, 0.4), (0.7, 0.4), (-0.85, -0.7), (0.85, -0.7), (-0.4, -1.5), (0.4, -1.5), (0, 0.9)):
            k.sphere(0.28, (x, y - 0.25, 2.0 - 0.15 * abs(x)), "#111111", scale=(1, 1, 0.45), rough=0.3)
    k.box((1.5, 1.2, 1.15), (0, 1.7, 1.3), "#1f2937", bevel=0.3)                            # head
    _eyes(k, 0.42, 2.25, 1.55, r=0.3)
    k.box((0.5, 0.1, 0.12), (0, 2.32, 0.95), "#111111", bevel=0.03)                         # mouth
    _antennae(k, 0.35, 1.9, 1.85, "#111111", "#111111")
    _legs(k, "#111111", half_w=1.0, ys=(0.8, -0.1, -1.0), z=0.7)
    if cap:                                                                                 # the kid's cap
        k.box((1.3, 1.2, 0.45), (0, 1.65, 2.05), cap, bevel=0.15)
        k.box((1.2, 0.8, 0.12), (0, 2.4, 1.86), cap, bevel=0.04)


def ladybug(k, sash=False):
    beetle(k, shell="#e11d2e", dots=True)
    if sash:
        k.box((0.35, 0.12, 2.6), (0, 0.5, 1.75), "#facc15", rot=(55, 0, 90), bevel=0.04)


def firefly(k):
    k.box((1.3, 1.4, 1.1), (0, 0.4, 1.5), "#3f2a1d", bevel=0.3)                             # thorax
    k.box((1.15, 1.8, 1.0), (0, -1.1, 1.35), "#fde047", emit=3.0, bevel=0.35)               # glowing tail
    k.box((1.1, 1.0, 1.0), (0, 1.5, 1.6), "#1f2937", bevel=0.3)                             # head
    k.box((1.25, 0.5, 0.25), (0, 1.3, 2.15), "#ef4444", bevel=0.08)                         # red head shield
    _eyes(k, 0.32, 2.0, 1.65, r=0.26)
    _antennae(k, 0.25, 1.6, 2.0, "#111111", "#111111", length=1.0)
    _legs(k, "#111111", half_w=0.6, ys=(0.7, 0.2, -0.3), z=0.85, thick=0.16, reach=0.6)
    _wings(k, 0.35, 0.2, 2.1, 2.3, 1.3)


def cootie(k):
    k.sphere(1.0, (0, -0.1, 1.15), "#5fd13f", scale=(1.0, 1.2, 0.85), rough=0.4)            # round body
    for (x, y, z) in ((-0.55, -0.6, 1.7), (0.6, -0.2, 1.8), (0.0, -1.1, 1.3), (0.7, -0.9, 1.1)):
        k.sphere(0.22, (x, y, z), "#3c9a2a", scale=(1, 1, 0.5), rough=0.4)
    k.sphere(0.75, (0, 1.05, 1.4), "#7ee05a", rough=0.4)                                     # head
    _eyes(k, 0.3, 1.62, 1.55, r=0.3)
    k.box((0.45, 0.1, 0.1), (0, 1.78, 1.05), "#14532d", bevel=0.03)
    _antennae(k, 0.3, 1.05, 2.0, "#14532d", "#a3e635", length=0.9)
    _legs(k, "#14532d", half_w=0.85, ys=(0.6, -0.1, -0.8), z=0.6, thick=0.17, reach=0.7)


def queen(k):
    body, spot, dark = "#4fbf35", "#7c3aed", "#14532d"
    k.sphere(1.3, (0, -1.4, 1.5), body, scale=(1.0, 1.35, 0.8), rough=0.35)                 # abdomen
    k.box((2.1, 1.6, 1.6), (0, 0.4, 1.7), body, bevel=0.4)                                   # thorax
    for (x, y, z) in ((-0.7, -1.2, 2.3), (0.75, -1.8, 2.1), (0.1, -2.5, 1.8), (-0.9, -2.2, 1.3), (0.9, -0.7, 2.2)):
        k.sphere(0.3, (x, y, z), spot, scale=(1, 1, 0.5), rough=0.3)
    k.box((2.0, 1.7, 1.7), (0, 1.75, 2.35), "#5fd13f", bevel=0.45)                           # big head
    _eyes(k, 0.48, 2.6, 2.55, r=0.38, angry=True)
    k.box((1.0, 0.12, 0.2), (0, 2.66, 1.85), "#111111", bevel=0.04)                          # frown
    for sx in (-1, 1):                                                                       # mandibles
        k.box((0.25, 0.8, 0.25), (sx * 0.45, 2.75, 1.55), dark, rot=(0, 0, sx * 25), bevel=0.08)
    gold = "#facc15"
    k.box((1.5, 1.2, 0.3), (0, 1.75, 3.35), gold, bevel=0.08)                                # crown band
    for i, x in enumerate((-0.55, 0.0, 0.55)):
        k.cyl(0.22, 0.6, (x, 1.75 + (0.35 if i == 1 else 0.0), 3.75), gold, r2=0.02, sides=4, bevel=0.0)
        k.sphere(0.1, (x, 2.3, 3.4), ("#ef4444", "#3b82f6", "#ef4444")[i])
    _antennae(k, 0.55, 1.75, 3.3, dark, "#a3e635", length=1.3)
    _legs(k, dark, half_w=1.0, ys=(0.9, 0.0, -0.9), z=1.0, thick=0.3, reach=1.2)
    _wings(k, 0.6, -0.2, 2.6, 3.2, 1.8, color="#e9d5ff", emit=0.4, tilt=25)


def dog(k, coat="#c58a50"):
    k.box((1.3, 2.6, 1.2), (0, 0, 1.55), coat, bevel=0.3)                                  # body
    k.box((1.15, 1.1, 1.05), (0, 1.55, 2.35), coat, bevel=0.3)                             # head
    k.box((0.7, 0.7, 0.5), (0, 2.25, 2.15), "#e8c79c", bevel=0.18)                         # snout
    k.sphere(0.16, (0, 2.62, 2.3), "#111111", rough=0.3)                                   # nose
    k.box((0.4, 0.04, 0.12), (0, 2.6, 1.98), "#7f1d1d", bevel=0.03)                        # mouth
    k.box((0.3, 0.15, 0.32), (0, 2.5, 1.8), "#f472b6", bevel=0.08)                         # tongue
    for sx in (-1, 1):
        k.sphere(0.13, (sx * 0.3, 2.1, 2.6), "#111111", rough=0.2)                         # eyes
        k.sphere(0.04, (sx * 0.27, 2.21, 2.65), "#ffffff", rough=0.2)
        k.box((0.3, 0.45, 0.7), (sx * 0.62, 1.4, 2.5), "#7c4a24", rot=(0, sx * -15, 0), bevel=0.1)   # floppy ears
        for y in (0.9, -0.9):
            k.box((0.38, 0.38, 1.0), (sx * 0.4, y, 0.5), coat, bevel=0.1)                  # legs
            k.box((0.42, 0.5, 0.18), (sx * 0.4, y + 0.08, 0.09), "#e8c79c", bevel=0.06)    # paws
    k.box((0.22, 0.9, 0.22), (0, -1.6, 2.2), coat, rot=(-40, 0, 0), bevel=0.08)            # tail
    k.box((1.2, 0.2, 0.25), (0, 1.0, 2.0), "#ef4444", bevel=0.06)                          # collar


def gatekeeper(k, pose="down", red=False):
    """The maze's Gatekeeper (2026-11-20): a hunched stone giant, mossy, heavy brow, glowing eyes (cyan, or red when
    it hunts), a big nose (it sniffs) and arms so long the fists hang by its ankles. Kid-sized like the other
    creatures: about 7.3 tall at scale 1, so scale 3.5-4.5 makes it 26-33 studs (the maze walls are 36).
    pose: "down" (arms hanging), "reach" (both arms straight forward, hands open), "wide" (arms out to the sides,
    wall to wall). Build variants and swap them with show/hide to change pose or eye colour."""
    import bpy
    st, st2, moss = "#a2a6aa", "#b3b6b8", "#4f9a3f"
    eye = "#ff2a2a" if red else "#5ef2ff"
    dark = eye                                                         # cracks glow with the eyes (reads at night)
    for sx in (-1, 1):                                                                    # legs + feet
        k.box((1.2, 1.3, 2.4), (sx * 0.8, -0.1, 1.3), st, rough=0.9, bevel=0.12)
        k.box((1.5, 1.9, 0.6), (sx * 0.8, 0.15, 0.3), st2, rough=0.9, bevel=0.12)
        k.box((0.7, 0.12, 0.07), (sx * 0.8, 0.56, 1.6), dark, emit=2.5, rough=0.9, bevel=0.0)       # knee crack
    k.box((2.9, 1.5, 0.9), (0, -0.1, 2.9), st2, rough=0.9, bevel=0.15)                   # hips
    k.box((3.8, 2.1, 2.9), (0, 0.1, 4.7), st, rot=(10, 0, 0), rough=0.9, bevel=0.2)       # hunched torso
    k.box((1.6, 0.12, 0.08), (0.6, 1.2, 4.2), dark, rot=(10, 0, 20), emit=2.5, rough=0.9, bevel=0.0)    # cracks
    k.box((0.08, 0.12, 1.0), (-0.9, 1.2, 5.2), dark, rot=(10, 12, 0), emit=2.5, rough=0.9, bevel=0.0)
    for sx in (-1, 1):                                                                    # mossy shoulders
        k.box((1.5, 1.9, 0.5), (sx * 1.6, 0.0, 6.25), moss, rough=0.95, bevel=0.15)
    k.box((2.2, 2.0, 1.8), (0, 0.75, 6.8), st2, rough=0.9, bevel=0.2)                     # head
    k.box((2.4, 0.7, 0.55), (0, 1.75, 7.35), st, rough=0.9, bevel=0.12)                   # heavy brow
    for sx in (-1, 1):
        k.box((0.6, 0.12, 0.3), (sx * 0.5, 1.78, 6.95), eye, emit=9.0, rough=0.4, bevel=0.03)   # glowing eyes
    k.box((0.55, 0.7, 0.75), (0, 1.95, 6.55), st, rough=0.9, bevel=0.12)                  # big nose
    k.box((1.3, 0.12, 0.14), (0, 1.77, 6.0), "#2b2f36", rough=0.9, bevel=0.0)                  # stone mouth slit
    k.box((1.2, 1.4, 0.4), (0.2, 0.6, 7.85), moss, rough=0.95, bevel=0.12)                # moss on its head
    for sx, nm in ((-1, "L"), (1, "R")):                                                  # long arms on pivots
        piv = bpy.data.objects.new("gk_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 2.35, 0.2, 6.0)
        parts = [k.box((1.1, 1.1, 2.8), (0, 0, -1.4), st, rough=0.9, bevel=0.12),        # upper arm
                 k.box((1.2, 1.2, 2.6), (0, 0.05, -4.0), st2, rough=0.9, bevel=0.12),     # forearm
                 k.box((1.6, 1.4, 1.3), (0, 0.1, -5.9), st, rough=0.9, bevel=0.15),       # big hand
                 k.box((0.35, 0.4, 0.8), (-0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),  # fingers
                 k.box((0.35, 0.4, 0.8), (0.0, 0.6, -6.75), st2, rough=0.9, bevel=0.06),
                 k.box((0.35, 0.4, 0.8), (0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),
                 k.box((0.6, 0.12, 0.07), (0.1, 0.6, -2.6), dark, emit=2.5, rough=0.9, bevel=0.0)]    # elbow crack
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        if pose == "reach":
            piv.rotation_euler = (math.radians(95), 0, math.radians(sx * 6))
        elif pose == "wide":
            piv.rotation_euler = (math.radians(-15), math.radians(sx * 95), 0)
        else:
            piv.rotation_euler = (math.radians(6), math.radians(sx * 6), 0)


_FUR = {}


def fur_mat(kind="dark"):
    """Matted monster fur: streaky noise (long along z) mixing near-black / dark / brown, sheen, deep bump.
    kind: dark (body) | light (muzzle) | claw (yellowed bone) | spine (dark bone) | maw (glowing red throat) |
    eye (burning red)."""
    import bpy
    if kind in _FUR:
        return _FUR[kind]
    import sets as S
    if kind in ("maw", "eye"):
        m = S.mat("beast_" + kind, "#ff1a00" if kind == "eye" else "#ff3a00", 0.5,
                  emit=5.0 if kind == "eye" else 3.0)
        _FUR[kind] = m
        return m
    stops = {"dark": ("#0e0805", "#22140b", "#46291a"), "light": ("#1e120a", "#36231a", "#55382a"),
             "claw": ("#8a7a5a", "#c2b48e", "#e6dcbc"), "spine": ("#0d0b0a", "#1f1a16", "#3a322a")}[kind]
    m = bpy.data.materials.new("beast_fur_" + kind)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (6.0, 6.0, 0.8) if kind in ("dark", "light") else (2, 2, 3)
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 7.0
    nz.inputs["Detail"].default_value = 10.0
    try:
        nz.inputs["Distortion"].default_value = 0.8
    except Exception:
        pass
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = 0.32, 0.75
    cr.color_ramp.elements[0].color = S.hexcol(stops[0])
    cr.color_ramp.elements[1].color = S.hexcol(stops[2])
    mid = cr.color_ramp.elements.new(0.52)
    mid.color = S.hexcol(stops[1])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.8 if kind in ("dark", "light") else 0.25
    L = nt.links.new
    L(tc.outputs["Object"], mp.inputs["Vector"])
    L(mp.outputs["Vector"], nz.inputs["Vector"])
    L(nz.outputs["Fac"], cr.inputs["Fac"])
    L(cr.outputs["Color"], b.inputs["Base Color"])
    L(nz.outputs["Fac"], bump.inputs["Height"])
    L(bump.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = 0.9 if kind in ("dark", "light") else 0.45
    for nm, v in (("Sheen Weight", 0.7 if kind in ("dark", "light") else 0.0), ("Specular IOR Level", 0.25)):
        try:
            b.inputs[nm].default_value = v
        except Exception:
            pass
    try:
        b.inputs["Sheen Tint"].default_value = S.hexcol("#4a3320")
    except Exception:
        pass
    _FUR[kind] = m
    return m


def beast(k):
    """The town monster (zero_power, 2026-12-15): a kaiju-sized shaggy bear-man on two legs, like the classic
    lake-monster drawing but nightmare-scary: near-black matted fur, hunched with a huge shoulder hump, bony spines
    down its back, a gaping mouth that glows red inside with rows of jagged teeth and long fangs, burning red eyes
    under a heavy brow, long curved claws on its paws and feet. Units like the other creatures: about 8.6 tall at
    scale 1 (scale 28 = ~240 studs, a skyscraper).
    Animated pivots (empties with ob["joint"]): leg_L/R (hips), arm_L/R (shoulders), head (neck), jaw. Rest pose =
    arms hanging, legs straight; plan_story writes per-frame rotations in the prop's "rig" keys. Signs: +x on a
    pivot swings a limb forward / tips the head up; the jaw opens with -x; arm_L raises outward with +y, arm_R -y."""
    import bpy
    import random as _r
    rng = _r.Random(11)
    dark, light, claw = fur_mat("dark"), fur_mat("light"), fur_mat("claw")
    spine, maw, eye = fur_mat("spine"), fur_mat("maw"), fur_mat("eye")

    def fur(ob, m=None):
        ob.data.materials[0] = m or dark
        return ob

    def pivot(name, loc, parent=None):
        p = bpy.data.objects.new("beast_" + name, None)
        bpy.context.scene.collection.objects.link(p)
        p.parent = parent or k.root
        p.location = loc
        p["joint"] = name
        return p

    def own(objs, piv):
        for o in objs:
            o.parent = piv
        return objs

    def tufts(piv, centre, half, n, length=0.55, down=0.6, m=None, sides=("x", "x", "y", "-y")):
        """Ragged matted fur tufts (cones) sticking out of a part's surface, drooping down: a shaggy silhouette."""
        cx, cy, cz = centre
        hx, hy, hz = half
        out = []
        for i in range(n):
            side = rng.choice(sides)
            u, v = rng.uniform(-1, 1), rng.uniform(-0.95, 0.95)
            if side == "x":
                sx = rng.choice((-1, 1))
                p = (cx + sx * hx, cy + u * hy, cz + v * hz)
                rot = (rng.uniform(-20, 20), sx * (90 + down * 60) + rng.uniform(-20, 20), 0)
            else:
                sy = 1 if side == "y" else -1
                p = (cx + u * hx, cy + sy * hy, cz + v * hz)
                rot = (-sy * (90 + down * 60) + rng.uniform(-20, 20), rng.uniform(-20, 20), 0)
            L = length * rng.uniform(0.6, 1.5)
            o = fur(k.cyl(0.2 * L / 0.55, L, p, "#1f120a", rot=rot, r2=0.0, sides=5, bevel=0.0), m)
            o.parent = piv
            o.location = p
            out.append(o)
        return out

    def claw_cone(piv, loc, length, rot, r=0.13, bend=28):
        """A long curved claw: a thick base cone + a thinner tip bent further (two pieces)."""
        a = fur(k.cyl(r, length * 0.6, loc, "#cdbf9c", rot=rot, r2=r * 0.55, sides=6, bevel=0.0), claw)
        rr = [math.radians(x) for x in rot]
        # tip continues along the base's axis, bent 28 deg more toward the palm
        import mathutils
        ax = mathutils.Euler(rr).to_matrix() @ mathutils.Vector((0, 0, 1))
        tip_loc = mathutils.Vector(loc) + ax * (length * 0.5)
        b = fur(k.cyl(r * 0.55, length * 0.5, tuple(tip_loc), "#cdbf9c", rot=(rot[0] + bend, rot[1], rot[2]), r2=0.0,
                      sides=6, bevel=0.0), claw)
        return own([a, b], piv)

    # ---- legs (hips at z 3.1): thick, bent, huge clawed feet
    for sx, nm in ((-1, "L"), (1, "R")):
        hip = pivot("leg_" + nm, (sx * 1.05, -0.2, 3.1))
        own([fur(k.box((1.6, 1.7, 1.9), (0, 0.05, -0.75), "#1f120a", bevel=0.45)),      # thigh
             fur(k.box((1.3, 1.4, 1.6), (0, -0.05, -2.1), "#1f120a", bevel=0.35)),       # shin
             fur(k.box((1.7, 2.3, 0.6), (0, 0.4, -2.85), "#1f120a", bevel=0.25))], hip)  # foot
        for j in range(4):                                                               # toe claws
            claw_cone(hip, (-0.6 + j * 0.4, 1.5, -2.95), 1.0, (-95, 0, 0), r=0.15, bend=-28)
        tufts(hip, (0, 0, -1.2), (0.8, 0.85, 1.2), 22, 0.75)
    # ---- body: hunched forward under a massive shoulder hump
    own([fur(k.box((3.6, 2.6, 2.3), (0, -0.1, 3.95), "#1f120a", rot=(10, 0, 0), bevel=0.7)),    # belly / hips
         fur(k.box((4.4, 3.0, 2.8), (0, 0.45, 5.6), "#1f120a", rot=(24, 0, 0), bevel=0.8)),     # chest
         fur(k.box((5.4, 2.6, 1.5), (0, 0.4, 6.55), "#1f120a", rot=(26, 0, 0), bevel=0.6)),     # shoulder hump
         fur(k.box((2.2, 2.0, 1.2), (0, 1.3, 6.85), "#1f120a", rot=(40, 0, 0), bevel=0.45))], k.root)   # neck
    tufts(k.root, (0, 0.2, 5.0), (2.15, 1.45, 1.7), 90, 1.1)
    tufts(k.root, (0, 0.4, 6.6), (2.7, 1.3, 0.7), 40, 1.3, down=0.9)
    for j in range(7):                                                                   # bony spines down the back
        z = 7.2 - j * 0.62
        y = -0.6 - 0.9 * math.sin(math.radians(24)) - 0.25 * j + 0.15 * j * j / 6
        L = 2.4 - 0.22 * j
        fur(k.cyl(0.42 - 0.03 * j, L, (0, y - L * 0.35, z + L * 0.25), "#5a4d3d", rot=(55 + 4 * j, 0, 0), r2=0.0,
                  sides=6, bevel=0.0), spine)
    for sx in (-1, 1):                                                                   # shoulder spikes
        for j in range(3):
            L = 1.3 - 0.25 * j
            fur(k.cyl(0.26, L, (sx * (1.6 + 0.55 * j), -0.35, 7.25 - 0.25 * j), "#5a4d3d",
                      rot=(35, sx * (25 + 14 * j), 0), r2=0.0, sides=6, bevel=0.0), spine)
    # ---- head (neck pivot, low and forward): heavy brow, burning eyes, gaping glowing mouth
    head = pivot("head", (0, 1.9, 6.95))
    H = [fur(k.box((2.4, 2.0, 1.7), (0, 0.4, 0.6), "#1f120a", bevel=0.55)),                      # skull
         fur(k.box((1.5, 1.5, 0.7), (0, 1.95, 0.5), "#3a2416", bevel=0.28), light),              # upper muzzle
         k.sphere(0.2, (0, 2.68, 0.78), "#050505", scale=(1.4, 0.8, 0.7), rough=0.25),           # wet nose
         fur(k.box((2.7, 0.85, 0.5), (0, 1.3, 1.28), "#120a06", rot=(-15, 0, 0), bevel=0.15)),   # heavy brow ridge
         k.box((1.3, 1.4, 0.1), (0, 1.95, 0.14), "#4a0606", rough=0.35, bevel=0.03),            # gums / mouth roof
         fur(k.sphere(0.5, (0, 1.05, -0.05), "#ff3a00"), maw)]                                   # fire in the throat
    for sx in (-1, 1):
        H.append(fur(k.sphere(0.34, (sx * 1.05, -0.05, 1.42), "#1f120a", scale=(0.9, 0.5, 1.1))))  # small torn ears
        H.append(k.box((0.66, 0.3, 0.42), (sx * 0.62, 1.42, 1.0), "#030202", bevel=0.08))         # dark eye socket
        H.append(fur(k.sphere(0.22, (sx * 0.62, 1.55, 0.99), "#ff1a00", scale=(1.3, 0.6, 0.75)), eye))  # burning eye
        H.append(fur(k.box((0.9, 0.34, 0.28), (sx * 0.64, 1.62, 1.26), "#050302", rot=(0, sx * 30, 0),
                         bevel=0.06)))                                                           # angry brow
        H.append(fur(k.cyl(0.16, 1.2, (sx * 0.56, 2.4, -0.3), "#ece2c6", rot=(185, sx * -6, 0), r2=0.0, sides=6,
                           bevel=0.0), claw))                                                    # big upper fang
        for j in range(5):                                                                        # jagged upper row
            H.append(fur(k.cyl(0.08, rng.uniform(0.3, 0.55), (sx * (0.58 - 0.05 * j), 2.2 - 0.22 * j, 0.0),
                               "#ece2c6", rot=(180 + rng.uniform(-12, 12), rng.uniform(-10, 10), 0), r2=0.0,
                               sides=5, bevel=0.0), claw))
    own(H, head)
    tufts(head, (0, 0.2, 0.75), (1.2, 1.0, 0.7), 34, 0.85, down=0.8, sides=("x", "x", "-y"))
    jaw = pivot("jaw", (0, 0.8, 0.12), head)
    J = [fur(k.box((1.45, 1.85, 0.55), (0, 1.0, -0.3), "#1f120a", bevel=0.22)),
         k.box((1.15, 1.6, 0.1), (0, 1.0, 0.0), "#3a0505", rough=0.35, bevel=0.03),            # inside
         k.box((0.7, 1.2, 0.14), (0, 0.85, 0.08), "#6a0f18", rough=0.3, bevel=0.05)]           # tongue
    for sx in (-1, 1):
        J.append(fur(k.cyl(0.13, 0.85, (sx * 0.52, 1.7, 0.32), "#ece2c6", rot=(-5, sx * 6, 0), r2=0.0, sides=6,
                           bevel=0.0), claw))                                                    # lower fang
        for j in range(4):
            J.append(fur(k.cyl(0.08, rng.uniform(0.28, 0.45), (sx * (0.52 - 0.05 * j), 1.45 - 0.27 * j, 0.22),
                               "#ece2c6", rot=(rng.uniform(-12, 12), rng.uniform(-10, 10), 0), r2=0.0, sides=5,
                               bevel=0.0), claw))
    own(J, jaw)
    tufts(jaw, (0, 0.8, -0.5), (0.65, 0.85, 0.12), 12, 0.6, down=1.0, sides=("x", "-y"))
    # ---- arms (shoulder pivots): long and heavy, hands to the knees, huge curved claws
    for sx, nm in ((-1, "L"), (1, "R")):
        sh = pivot("arm_" + nm, (sx * 2.7, 0.8, 6.3))
        own([fur(k.box((1.5, 1.55, 2.6), (sx * 0.1, 0, -1.15), "#1f120a", bevel=0.5)),        # upper arm
             fur(k.box((1.4, 1.45, 2.5), (sx * 0.15, 0.1, -3.4), "#1f120a", bevel=0.45)),      # forearm
             fur(k.box((1.7, 1.3, 1.15), (sx * 0.15, 0.25, -5.0), "#1f120a", bevel=0.4))], sh)  # paw
        for j in range(5):                                                                     # long curved claws
            claw_cone(sh, (sx * 0.15 - 0.64 + j * 0.32, 0.45, -5.5), 2.1, (195, 0, 0), r=0.14)
        tufts(sh, (sx * 0.12, 0.05, -2.2), (0.78, 0.78, 2.1), 30, 0.8)


def stalker(k):
    """Blind sound-hunter (silent_town, 2026-12-17): tall, gaunt and armoured in glossy grey-black plates, no eyes,
    a long smooth skull, huge ribbed ear fans swept back along the head, a split lower jaw full of needle teeth and
    arms so long the blade fingers drag on the ground. Same pivots as beast (leg_L/R, arm_L/R, head, jaw), so every
    beast pose, walk, grab and move works; about 9 tall at scale 1 (scale 1.6 = ~14 studs, three kids tall)."""
    import bpy
    import random as _r
    import sets as S
    rng = _r.Random(23)
    shell = _chitin("shell", ("#0b0c0e", "#1d2024", "#3c4249"), 0.32)
    plate = _chitin("plate", ("#15171a", "#2b3036", "#565d66"), 0.25)
    bone = fur_mat("claw")
    flesh = _chitin("flesh", ("#2a0d10", "#4d1a1f", "#7d3a40"), 0.4)
    mouth = S.mat("stalker_throat", "#3a0508", 0.5, emit=0.6)

    def m(ob, mm):
        ob.data.materials[0] = mm
        return ob

    def pivot(name, loc, parent=None):
        p = bpy.data.objects.new("beast_" + name, None)
        bpy.context.scene.collection.objects.link(p)
        p.parent = parent or k.root
        p.location = loc
        p["joint"] = name
        return p

    def own(objs, piv):
        for o in objs:
            o.parent = piv
        return objs

    def blade(piv, loc, length, rot, r=0.09):
        return own([m(k.cyl(r, length, loc, "#cdbf9c", rot=rot, r2=0.0, sides=5, bevel=0.0), bone)], piv)

    # ---- legs: thin, segmented, bent; three long toe blades
    for sx, nm in ((-1, "L"), (1, "R")):
        hip = pivot("leg_" + nm, (sx * 1.05, -0.2, 3.1))
        own([m(k.box((0.8, 0.85, 1.9), (0, 0.35, -0.8), "#222222", rot=(-14, 0, 0), bevel=0.25), shell),
             m(k.box((0.9, 0.6, 0.5), (0, 0.65, -1.7), "#333333", bevel=0.2), plate),             # knee plate
             m(k.box((0.6, 0.65, 1.6), (0, 0.15, -2.35), "#222222", rot=(16, 0, 0), bevel=0.2), shell),
             m(k.box((1.0, 1.2, 0.35), (0, 0.45, -3.0), "#222222", bevel=0.12), shell)], hip)
        for j in (-1, 0, 1):
            blade(hip, (j * 0.35, 1.0, -3.08), 1.1, (-96, 0, j * 14), r=0.1)
    # ---- torso: narrow, hunched, armoured rib plates and a ridge of back plates
    own([m(k.box((1.7, 1.3, 1.5), (0, -0.05, 3.9), "#222222", rot=(8, 0, 0), bevel=0.45), shell),       # pelvis
         m(k.box((2.2, 1.7, 2.4), (0, 0.45, 5.4), "#222222", rot=(28, 0, 0), bevel=0.55), shell),       # chest
         m(k.box((4.6, 1.5, 0.9), (0, 0.55, 6.45), "#333333", rot=(26, 0, 0), bevel=0.4), plate),       # shoulder yoke
         m(k.box((1.0, 1.4, 1.0), (0, 1.35, 6.75), "#222222", rot=(45, 0, 0), bevel=0.3), shell)], k.root)   # neck
    for j in range(5):                                                                    # rib plates (front)
        z = 4.55 + j * 0.42
        own([m(k.box((2.35 - 0.05 * j, 0.25, 0.22), (0, 1.12 + 0.22 * j, z), "#333333", rot=(28, 0, 0), bevel=0.08),
               plate)], k.root)
    for j in range(8):                                                                    # back ridge plates
        z = 7.0 - j * 0.48
        y = -0.55 - 0.18 * j + 0.02 * j * j
        own([m(k.box((0.35, 0.9 - 0.05 * j, 0.35), (0, y, z), "#333333", rot=(50, 0, 0), bevel=0.08), plate)], k.root)
    # ---- head: long eyeless skull, ear fans swept back, no eyes at all
    head = pivot("head", (0, 1.9, 6.95))
    H = [m(k.sphere(0.85, (0, 0.9, 0.55), "#222222", scale=(0.95, 1.9, 0.8)), shell),               # long skull
         m(k.box((1.35, 1.6, 0.35), (0, 1.55, 0.98), "#333333", rot=(-8, 0, 0), bevel=0.15), plate),  # crown plate
         m(k.box((1.2, 1.2, 0.45), (0, 2.2, 0.22), "#222222", bevel=0.18), shell),                 # upper jaw
         m(k.box((1.0, 1.0, 0.1), (0, 2.25, -0.02), "#330000", rough=0.4, bevel=0.03), mouth)]     # mouth roof
    for sx in (-1, 1):
        for j in range(6):                                                                # upper needle teeth
            H.append(m(k.cyl(0.05, rng.uniform(0.35, 0.6), (sx * (0.5 - 0.02 * j), 2.7 - 0.18 * j, -0.05),
                             "#e8dcc0", rot=(180 + rng.uniform(-10, 10), rng.uniform(-8, 8), 0), r2=0.0, sides=5,
                             bevel=0.0), bone))
        fan = bpy.data.objects.new("stalker_fan", None)                                   # ribbed ear fan
        bpy.context.scene.collection.objects.link(fan)
        fan.parent = head
        fan.location = (sx * 0.75, 0.6, 0.75)
        fan.rotation_euler = (math.radians(-20), math.radians(sx * 35), math.radians(sx * -25))
        for r in range(5):                                                                # ribs + membrane
            a = math.radians(-50 + r * 25)
            L = 2.2 - abs(r - 2) * 0.3
            rib = m(k.cyl(0.07, L, (0, -math.cos(a) * L / 2, math.sin(a) * L / 2), "#333333",
                          rot=(90 + math.degrees(a), 0, 0), r2=0.02, sides=5, bevel=0.0), plate)
            rib.parent = fan
            mem = m(k.box((0.04, L * 0.92, 0.42), (0, -math.cos(a) * L / 2, math.sin(a) * L / 2), "#4d1a1f",
                          rot=(math.degrees(a), 0, 0), bevel=0.0), flesh)                   # membrane strip
            mem.parent = fan
    own(H, head)
    jaw = pivot("jaw", (0, 1.4, 0.15), head)
    J = [m(k.box((1.25, 1.6, 0.4), (0, 0.85, -0.25), "#222222", bevel=0.15), shell),
         m(k.box((1.0, 1.35, 0.08), (0, 0.85, 0.0), "#330000", rough=0.4, bevel=0.02), mouth)]
    for sx in (-1, 1):
        for j in range(5):
            J.append(m(k.cyl(0.05, rng.uniform(0.3, 0.5), (sx * (0.48 - 0.02 * j), 1.55 - 0.2 * j, 0.15),
                             "#e8dcc0", rot=(rng.uniform(-10, 10), rng.uniform(-8, 8), 0), r2=0.0, sides=5,
                             bevel=0.0), bone))
    own(J, jaw)
    # ---- arms: very long and thin, three blade fingers that reach the ground
    for sx, nm in ((-1, "L"), (1, "R")):
        sh = pivot("arm_" + nm, (sx * 2.7, 0.8, 6.3))
        own([m(k.box((0.9, 0.9, 0.7), (sx * 0.05, 0, 0.1), "#333333", bevel=0.25), plate),          # shoulder cap
             m(k.box((0.55, 0.6, 2.7), (sx * 0.05, 0, -1.4), "#222222", bevel=0.2), shell),
             m(k.sphere(0.36, (sx * 0.05, 0.05, -2.85), "#333333"), plate),                          # elbow knob
             m(k.box((0.45, 0.5, 2.6), (sx * 0.05, 0.1, -4.2), "#222222", bevel=0.18), shell),
             m(k.box((0.7, 0.45, 0.5), (sx * 0.05, 0.15, -5.65), "#222222", bevel=0.15), shell)], sh)
        for j in (-1, 0, 1):
            blade(sh, (sx * 0.05 + j * 0.24, 0.2, -6.7), 1.9, (180 + j * 3, j * 8, 0), r=0.08)


def _chitin(kind, stops, rough):
    """Glossy insect / armour shell: mottled noise in three greys, sharp highlights, fine bump."""
    import bpy
    key = "chitin_" + kind
    if key in _FUR:
        return _FUR[key]
    import sets as S
    m = bpy.data.materials.new("stalker_" + kind)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.6
    nz.inputs["Detail"].default_value = 2.0
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = 0.42, 0.62
    cr.color_ramp.elements[0].color = S.hexcol(stops[0])
    cr.color_ramp.elements[1].color = S.hexcol(stops[2])
    cr.color_ramp.elements.new(0.52).color = S.hexcol(stops[1])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.12
    L = nt.links.new
    L(tc.outputs["Object"], nz.inputs["Vector"])
    L(nz.outputs["Fac"], cr.inputs["Fac"])
    L(cr.outputs["Color"], b.inputs["Base Color"])
    L(nz.outputs["Fac"], bump.inputs["Height"])
    L(bump.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = rough
    _FUR[key] = m
    return m


def build(style_spec, loc=(0, 0, 0), yaw=0.0, scale=1.0):
    style, _, arg = str(style_spec).partition(":")
    k = proplib.Kit("bug_" + style)
    if style in ("beast", "stalker"):
        (stalker if style == "stalker" else beast)(k)
        k.root.location = loc
        k.root.rotation_euler = (0, 0, math.radians(yaw))
        k.root.scale = (scale, scale, scale)
        return k.root
    if style == "beetle":
        beetle(k, cap=arg or None)
    elif style == "ladybug":
        ladybug(k, sash=(arg == "sash"))
    elif style == "firefly":
        firefly(k)
    elif style == "cootie":
        cootie(k)
    elif style == "queen":
        queen(k)
    elif style == "dog":
        dog(k)
    elif style == "gatekeeper":                      # "gatekeeper", "gatekeeper:reach", "gatekeeper:wide:red"
        opts = arg.split(":") if arg else []
        gatekeeper(k, pose=next((o for o in opts if o in ("down", "reach", "wide")), "down"), red="red" in opts)
    else:
        raise ValueError("unknown creature style %r" % style_spec)
    k.root.location = loc
    k.root.rotation_euler = (0, 0, math.radians(yaw))
    k.root.scale = (scale, scale, scale)
    return k.root


def is_bug(style_spec):
    return str(style_spec).partition(":")[0] in STYLES
