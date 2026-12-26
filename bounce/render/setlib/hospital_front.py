"""hospital_front: the outside of the town hospital (saved set; metadata in hospital_front.json).

The building stands at y < -20; its glass front doors are a 10-wide opening at x -5 .. 5 (put two "hospital_door"
props at [-2.5, -20, 0] and [2.5, -20, 0]). A wide paved yard reaches toward the camera; a street and houses behind it.
"""
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, concrete_mat, asphalt_mat, grass_mat


def build(rng, lk):
    Y, H = -20.0, 30.0
    plane("hf_ground", -300, -300, 300, 300, -0.04, grass_mat("hf_grass"))
    G = Batch("hf_ground")
    G.box((0, 10.0, 0.0), (90.0, 60.0, 0.06), concrete_mat("hf_paving", "#b3a9b0"))
    G.box((0, 56.0, 0.0), (400.0, 18.0, 0.08), asphalt_mat("hf_road"))
    G.build()
    white, band, dark = mat("hf_wall", "#e6e4e2", 0.8), mat("hf_band", "#6fa3a5", 0.6), mat("hf_dark", "#2b3440", 0.25, spec=0.7)
    trim = mat("hf_trim", "#8b9aa3", 0.4)
    B = Batch("hf_building")
    for (xa, xb, za, zb) in ((-34.0, -5.0, 0, H), (5.0, 34.0, 0, H), (-5.0, 5.0, 8.05, H)):
        B.box(((xa + xb) / 2, Y - 6.0, (za + zb) / 2), (xb - xa, 12.0, zb - za), white)
    B.box((0, Y - 6.0, H + 0.4), (69.0, 13.0, 0.9), trim)
    for z in (10.4, 20.2):
        B.box((0, Y + 0.05, z), (68.0, 0.3, 0.8), band)
    lit = emit_mat("hf_lit", "#cfeee8", 0.9)
    for r, z in enumerate((14.6, 24.6)):
        for i in range(-5, 6):
            if abs(i) < 2 and r == 0:
                continue
            x = i * 6.0
            B.box((x, Y + 0.08, z), (3.8, 0.2, 5.0), trim)
            B.box((x, Y + 0.16, z), (3.3, 0.2, 4.5), lit if (i * 7 + r * 3) % 5 == 0 else dark)
            B.box((x, Y + 0.24, z), (0.16, 0.2, 4.5), trim)
    for s in (-1, 1):
        for k in range(3):
            B.box((s * (11.0 + k * 8.0), Y + 0.1, 5.2), (5.6, 0.2, 5.4), trim)
            B.box((s * (11.0 + k * 8.0), Y + 0.2, 5.2), (5.0, 0.2, 4.8), dark)
        B.box((s * 5.2, Y + 0.1, 4.1), (0.5, 1.0, 8.2), trim)
        B.box((s * 7.4, Y + 4.0, 4.3), (0.6, 0.6, 8.6), trim)                       # canopy posts
    B.box((0, Y + 2.6, 8.8), (16.6, 5.6, 0.7), trim)                                 # canopy
    B.box((0, Y + 5.42, 8.8), (16.6, 0.1, 0.5), emit_mat("hf_red", "#ff3b3b", 1.6))
    red = emit_mat("hf_cross", "#ff3b3b", 2.4)
    B.box((0, Y + 0.3, 17.6), (6.4, 0.3, 2.0), red)
    B.box((0, Y + 0.34, 17.6), (2.0, 0.3, 6.4), red)
    # the lit room you can see through the doors
    B.box((0, Y - 11.0, 4.0), (10.0, 0.3, 8.1), emit_mat("hf_inside", "#bfe3e2", 0.9))
    B.build()
    K.text("HOSPITAL", (0, Y + 5.6, 10.9), 3.1, "#ff3b3b", emit=2.2, extrude=0.2)
    S.point((0, Y - 3.0, 6.0), "#d8f6ff", 700.0, 1.0)
    F = Batch("hf_far")                        # what a camera at the doors looks out on: houses across the street
    dh, rf = mat("far_house", "#6d6478", 0.9), mat("far_roof", "#3a3548", 0.9)
    for k, x in enumerate((-90, -58, -28, 4, 36, 68, 98)):
        F.box((x, 84.0, 6.5), (22.0, 12.0, 13.0), dh)
        F.box((x, 84.0, 14.0), (24.0, 14.0, 2.4), rf)
        F.box((x + 5, 77.9, 7.0), (3.6, 0.2, 3.4), emit_mat("far_win", "#ffcf7a", 1.4) if k % 3 == 0 else rf)
    F.build()
