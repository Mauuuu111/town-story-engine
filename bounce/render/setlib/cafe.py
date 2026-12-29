"""cafe: a cosy coffee shop (saved set; metadata in cafe.json). Counter and menu board along the back wall (y -9),
big windows on screen-right, open floor around the origin. Add "cafe_table" / "stool" props. Walls are cutaways."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane, cutaway


def build(rng, lk):
    X0, X1, Y0, Y1, H = -18.0, 18.0, -13.0, 14.0, 12.0
    plane("cf_floor", X0 - 40, Y0 - 40, X1 + 40, Y1 + 40, 0.0, _noise_mat("cf_planks", "#9c6a42", "#8a5a36", scale=6.0, rough=0.5, bump=0.1, detail=2))
    wall, low = mat("cf_wall", "#f1dfc4", 0.8), mat("cf_low", "#2f6b4a", 0.6)
    trim, wood = mat("cf_trim", "#fff8ec", 0.5), mat("cf_wood", "#7a4a28", 0.5)
    sky = emit_mat("cf_window", "#d8efff", 1.7)

    def wall_group(name, c, size, p, n, extra=None):
        B = Batch(name)
        B.box((c[0], c[1], 1.8), (size[0], size[1], 3.6), low)
        B.box((c[0], c[1], 3.6 + (H - 3.6) / 2), (size[0], size[1], H - 3.6), wall)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):
        for z in (6.0, 8.2):                                    # shelves of cups and jars either side of the menu
            for s in (-1, 1):
                B.box((s * 12.0, Y0 + 0.9, z), (8.4, 1.2, 0.2), wood)
                for k in range(9):
                    c = ("#e8743b", "#ffffff", "#2f6b4a", "#f2c81a", "#c0392b")[(k * 3 + s) % 5]
                    B.cone((s * 12.0 - 3.6 + k * 0.9, Y0 + 0.9, z + 0.1), 0.3, 0.34, 0.8, mat("cup" + c, c, 0.4), sides=12)
        B.box((0, Y0 + 0.4, 8.2), (12.6, 0.3, 6.6), wood)

    def side(B):
        for y in (-7.0, 1.0, 9.0):
            B.box((X0 + 0.3, y, 6.6), (0.2, 6.4, 6.4), trim)
            B.box((X0 + 0.42, y, 6.6), (0.1, 5.8, 5.8), sky)
            B.box((X0 + 0.5, y, 6.6), (0.1, 0.2, 5.8), trim)

    wall_group("cf_back", (0, Y0 - .25), (X1 - X0, .5), (0, Y0, 0), (0, 1, 0), back)
    wall_group("cf_front", (0, Y1 + .25), (X1 - X0, .5), (0, Y1, 0), (0, -1, 0))
    wall_group("cf_right", (X0 - .25, .5), (.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), side)
    wall_group("cf_left", (X1 + .25, .5), (.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    B = Batch("cf_counter")
    B.box((0, -8.4, 1.7), (22.0, 2.4, 3.4), low)
    B.box((0, -8.4, 3.5), (22.6, 2.9, 0.3), wood)
    steel, dark = mat("steel", "#c9ccd2", 0.25, spec=0.8), mat("cf_dark", "#2b2d33", 0.4)
    B.box((6.6, -8.7, 4.7), (4.0, 1.8, 2.1), steel)             # the coffee machine
    B.box((6.6, -7.75, 4.6), (3.2, 0.2, 1.0), dark)
    for x in (5.6, 7.6):
        B.cone((x, -7.6, 3.65), 0.25, 0.3, 0.6, mat("cupw", "#ffffff", 0.3), sides=12)
    B.box((-6.4, -8.4, 4.4), (4.6, 1.8, 1.5), emit_mat("cf_case", "#fff0cf", 0.8))    # pastry case
    for k in range(4):
        B.cone((-7.9 + k, -7.42, 3.9), 0.36, 0.3, 0.4, mat("bun", "#c98744", 0.7), sides=10)
    B.build()
    im = S.bpy.data.images.load(S.os.path.join(S.ROOT, "assets", "generated", "cafe_menu.png"), check_existing=True)
    m = S.mat("cf_menu", "#ffffff", 0.7)
    nt = m.node_tree
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = im
    b = nt.nodes["Principled BSDF"]
    nt.links.new(tx.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(tx.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 0.4
    me = S.bpy.data.meshes.new("cf_menu")
    me.from_pydata([(6, 0, -3), (-6, 0, -3), (-6, 0, 3), (6, 0, 3)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for lp, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lp.uv = c
    me.materials.append(m)
    ob = S.bpy.data.objects.new("cf_menu", me)
    S.bpy.context.scene.collection.objects.link(ob)
    ob.location = (0, Y0 + 0.6, 8.2)
    for x in (-8.0, 0.0, 8.0):
        L = Batch("cf_lamp")
        L.cone((x, -4.5, 8.6), 1.0, 0.3, 0.8, dark, sides=20)
        L.cone((x, -4.5, 8.45), 0.5, 0.5, 0.2, emit_mat("cf_bulb", "#ffdf9e", 6.0), sides=12)
        L.box((x, -4.5, 10.6), (0.08, 0.08, 2.8), dark)
        L.build()
    C = Batch("cf_ceiling")
    C.box((0, 0, H + .2), (X1 - X0 + 60, Y1 - Y0 + 60, .4), mat("ceiling", "#fbf6ee", .8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 0, H - .4), (9.0, 9.0), 1300.0, "#ffe8cc", shadow=True, square=True)
    K.area_light((0, 9.0, 7.0), (24.0, 5.0), 420.0, "#fff2e0", shadow=False, rot=(math.radians(-70), 0, 0))
