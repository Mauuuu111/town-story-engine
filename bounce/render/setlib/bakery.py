"""bakery: the alley behind the town bakery (saved set; metadata in bakery.json). Pink brick wall at y -8 with a back
door (x 0..), a lit BAKERY sign, a striped awning, flour sacks and a bin; the pavement runs toward the camera."""
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, concrete_mat, _brick_mat


def build(rng, lk):
    Y = -8.0
    plane("bk_ground", -300, -300, 300, 300, 0.0, concrete_mat("bk_paving", "#c9bfb6"))
    brick, trim, dark = _brick_mat("bk_brick", "#d98a86", "#cc7a78", "#f3ded6", 0.9), mat("bk_trim", "#fff6ea", 0.5), mat("bk_dark", "#4a3830", 0.6)
    B = Batch("bk_wall")
    B.box((0, Y - 5.0, 9.0), (46.0, 10.0, 18.0), brick)
    B.box((0, Y - 5.0, 18.3), (47.0, 11.0, 0.8), trim)
    B.box((0, Y + 0.1, 4.0), (5.0, 0.3, 8.0), trim)
    B.box((0, Y + 0.2, 3.8), (4.2, 0.3, 7.4), mat("bk_door", "#7a4a28", 0.6))
    B.box((1.6, Y + 0.45, 3.8), (0.3, 0.3, 0.3), mat("gold", "#e0b040", 0.3))
    for s in (-1, 1):
        B.box((s * 10.5, Y + 0.1, 5.6), (7.0, 0.3, 5.0), trim)
        B.box((s * 10.5, Y + 0.2, 5.6), (6.4, 0.3, 4.4), emit_mat("bk_lit", "#ffdf9e", 1.3))
        B.box((s * 10.5, Y + 0.35, 5.6), (0.2, 0.2, 4.4), trim)
        for k in range(8):                                       # striped awnings
            B.box((s * 10.5 - 3.5 + k, Y + 1.1, 8.7), (1.0, 2.2, 0.35), mat("aw%d" % (k % 2), ("#e64980", "#ffffff")[k % 2], 0.7))
    B.build()
    P = Batch("bk_stuff")
    for x, y in ((-5.2, -6.4), (-6.8, -6.2), (-6.0, -6.5)):
        P.box((x, y, 0.9 + (1.6 if x == -6.0 else 0)), (1.4, 1.2, 1.7), mat("sack", "#efe3cb", 0.9))
    P.box((16.0, -6.0, 1.9), (4.6, 2.8, 3.8), mat("bin", "#2f7d5b", 0.6))
    P.box((16.0, -6.0, 3.95), (4.9, 3.0, 0.4), mat("binlid", "#23262b", 0.6))
    for z in (0.5, 1.5):
        P.box((-13.5, -6.2, z), (3.0, 2.0, 0.9), mat("crate", "#b07a42", 0.8))
    P.build()
    K.text("BAKERY", (0, Y + 0.4, 12.2), 3.9, "#ff5d8f", emit=2.0, extrude=0.25)
    F = Batch("bk_far")
    for k, x in enumerate((-70, -44, 44, 70)):
        F.box((x, Y - 8.0, 8 + k % 2 * 3), (22.0, 14.0, 16.0 + k % 2 * 6), mat("bkf%d" % k, ("#8aa9c9", "#e0b45a", "#9ab87a", "#c98f6a")[k], 0.8))
    for k, x in enumerate((-60, -30, 0, 30, 60)):
        F.box((x, 46.0, 8.0), (26.0, 12.0, 16.0), mat("bkg%d" % (k % 3), ("#c9b08a", "#9ab8c9", "#c9988a")[k % 3], 0.8))
    F.build()
