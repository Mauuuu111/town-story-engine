"""Builds the cast and pictures of "Curly Fries Are A Felony" (python tools/curly_fries_cast.py)."""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "tools"))
import mix_character as MC  # noqa: E402
G, P = os.path.join(R, "assets", "generated"), "assets/generated/clothes/"
W, H = 585, 559
LIMB = [19, 85, 151, 217, 308, 374, 440, 506]


def font(s, wg=700, f="Fredoka-var.ttf"):
    f = ImageFont.truetype(os.path.join(R, "assets", "fonts", f), s)
    try:
        f.set_variation_by_axes([wg, 100])
    except Exception:
        pass
    return f


def tee(c, dk, sl=400):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, w in ((165, 64), (231, 128), (361, 64), (427, 128)): d.rectangle([x, 74, x + w - 1, 201], fill=c)
    for x in LIMB:
        d.rectangle([x, 355, x + 63, sl - 1], fill=c); d.rectangle([x, sl - 5, x + 63, sl], fill=dk)
    for x in (217, 308): d.rectangle([x, 289, x + 63, 352], fill=c)
    d.pieslice([271, 56, 319, 92], 0, 180, fill=dk)
    return im, d


def save(im, n):
    r = np.random.RandomState(1); a = np.asarray(im).astype(np.float32).copy()
    a[..., :3] = np.clip(a[..., :3] * r.uniform(.97, 1.03, a.shape[:2])[..., None], 0, 255)
    Image.fromarray(a.astype(np.uint8)).save(os.path.join(R, P, n))


def big(im, draw):                 # crisp text: draw the front at 8x, shrink
    f = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0)); draw(ImageDraw.Draw(f))
    f = f.resize((128, 128), Image.LANCZOS); im.alpha_composite(f, (231, 74))


def heart(d, cx, cy, q, c):
    d.polygon([(cx + q * 16 * math.sin(t) ** 3, cy - q * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in np.linspace(0, 6.283, 60)], fill=c)


def clothes():
    im, d = tee("#f4f1e8", "#27406b")
    for y in range(100, 200, 20): [d.rectangle([x, y, x + w - 1, y + 8], fill="#27406b") for x, w in ((165, 64), (231, 128), (361, 64), (427, 128))]
    for x in LIMB: d.rectangle([x, 372, x + 63, 380], fill="#27406b")
    save(im, "finn_stripes.png")
    for n, c, dk, a, b, fc in (("doug_wife", "#ffffff", "#c9ced6", "I", "MY WIFE", "#1d1f24"), ("gary_truck", "#3b4a3f", "#2b362e", "I", "MY TRUCK", "#ffffff")):
        im, d = tee(c, dk)
        def dr(q, a=a, b=b, fc=fc):
            q.text((330, 420), a, font=font(330), fill=fc, anchor="mm"); heart(q, 610, 420, 11, "#e5383b"); q.text((512, 740), b, font=font(225 if "WIFE" in b else 200), fill=fc, anchor="mm")
        big(im, dr); save(im, n + ".png")
    # Dad: red plaid shirt under a grill apron
    im, d = tee("#b3302b", "#7d1d1a", 470)
    def plaid(x0, y0, x1, y1):
        for x in range(x0, x1, 16): d.rectangle([x, y0, min(x + 5, x1), y1], fill="#7d1d1a")
        for y in range(y0, y1, 16): d.rectangle([x0, y, x1, min(y + 5, y1)], fill="#5e1513")
    for x, w in ((165, 64), (231, 128), (361, 64), (427, 128)): plaid(x, 74, x + w - 1, 201)
    for x in LIMB: plaid(x, 355, x + 63, 468)
    d.rectangle([249, 92, 340, 201], fill="#26292f"); d.line([(249, 92), (243, 74)], fill="#26292f", width=5); d.line([(340, 92), (346, 74)], fill="#26292f", width=5)
    big(im, lambda q: (q.text((512, 420), "GRILL", font=font(250), fill="#ffd60a", anchor="mm"), q.text((512, 660), "DAD", font=font(290), fill="#ffd60a", anchor="mm")))
    save(im, "dad_grill.png")
    # the sheriff
    im, d = tee("#c8a876", "#a5865a", 470)
    d.rectangle([289, 78, 300, 176], fill="#4a3322"); d.rectangle([165, 192, 554, 201], fill="#2b1c12"); d.rectangle([286, 190, 303, 201], fill="#e8b923")
    d.rectangle([242, 104, 270, 128], outline="#a5865a", width=2)
    big(im, lambda q: q.polygon([(700 + (105 if i % 2 == 0 else 46) * math.sin(i * math.pi / 5), 330 - (105 if i % 2 == 0 else 46) * math.cos(i * math.pi / 5)) for i in range(10)], fill="#ffd22e", outline="#a87b00"))
    save(im, "sheriff_shirt.png")
    for n, c, dk in (("lady_0", "#ff8fab", "#d96c89"), ("lady_1", "#48bfae", "#33998a"), ("lady_2", "#b58ce8", "#926cc2"), ("lady_3", "#ffd166", "#d9ab42"), ("lady_4", "#ff7d5c", "#d65f40"), ("mom_plum", "#8c4a7a", "#6d365e")):
        im, d = tee(c, dk); save(im, n + ".png")


def tint(name, i, mul):
    a = json.load(open(os.path.join(MC.A, name, "avatar.json"))); p = os.path.join(MC.A, name, a["accessories"][i]["texture"])
    q = np.asarray(Image.open(p).convert("RGBA")).astype(np.float32).copy(); g = q[..., :3].mean(-1, keepdims=True)
    g = g / max(1.0, np.percentile(g[q[..., 3] > 20], 90)) * 215
    q[..., :3] = np.clip(g * np.array(mul), 0, 255); Image.fromarray(q.astype(np.uint8)).save(p)


def hat(name):
    """A tan cowboy hat, built as a head accessory (head space: y up, front -z)."""
    a = json.load(open(os.path.join(MC.A, name, "avatar.json"))); V, N, U, F = [], [], [], []
    prof = [(0.70, .40, 1), (1.28, .42, 0), (1.31, .47, 0), (1.28, .50, 0), (.72, .50, 0), (.70, .62, 2), (.72, .50, 2), (.70, .64, 0), (.64, 1.05, 0), (.56, 1.27, 0), (.38, 1.30, 0), (0.0, 1.18, 0)]
    n = 40
    for j, (r, y, band) in enumerate(prof):
        for i in range(n + 1):
            t = 2 * math.pi * i / n; x, z = r * math.sin(t), r * 1.08 * math.cos(t); k = max(0, r - .72)
            V.append([round(x * (1 - .12 * k), 4), round(y + .95 * k * math.sin(t) ** 2 * k * 1.6 - .12 * k * math.cos(t) ** 2, 4), round(z, 4)])
            U.append([(0.25 if band != 2 else .75), .5])
    for j in range(len(prof) - 1):
        for i in range(n):
            q = [j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i]; F += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]
    v = np.array(V); nn = np.zeros_like(v)
    for f in F:
        c = np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]]); nn[f] += c
    nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
    Image.fromarray(np.concatenate([np.full((8, 8, 3), (178, 134, 82)), np.full((8, 8, 3), (62, 40, 24))], 1).astype(np.uint8)).save(os.path.join(MC.A, name, "acc_hat.png"))
    a["accessories"].append(dict(id=1, name="sheriff hat", part="Head", texture="acc_hat.png", tint=[1.0, 1.0, 1.0], verts=V, normals=nn.round(4).tolist(), uvs=U, faces=F))
    json.dump(a, open(os.path.join(MC.A, name, "avatar.json"), "w"))


def cast():
    m = MC.mix; Q = P
    m("finn", "dad", "Finn, 26, Zoe's brother", 1.14, "#F5CDB0", Q + "finn_stripes.png", "dad", [("jax", 0)]); tint("finn", 0, (.86, .20, .13))
    m("mom_c", "mom", "Finn's mom", 1.12, "#F5CDB0", Q + "mom_plum.png", "mom", [("mom", 0)]); tint("mom_c", 0, (.62, .2, .14))
    m("dad_c", "dad", "Finn's dad, the king of the grill", 1.22, "#F0C3A2", Q + "dad_grill.png", "dad", [("principal", 1), ("dad_eli", 0)]); tint("dad_c", 1, (.62, .58, .55))
    m("doug", "pizza_guy", "Doug. He has a wife", 1.22, "#E0AC86", Q + "doug_wife.png", "dad", [("pizza_guy", 1), ("dad_eli", 0)])
    m("gary_c", "gary", "Gary, Doug's best friend", 1.18, "#8D5A3B", Q + "gary_truck.png", "gary", [("principal", 0), ("fogg", 1)])
    m("wife", "mom", "Doug's wife", 1.14, "#F5CDB0", Q + "lady_0.png", "mom", [("skye", 0)])
    for n in ("sheriff", "sheriff_bald"): m(n, "principal", "The sheriff", 1.26, "#E0AC86", Q + "sheriff_shirt.png", "gary", [("principal", 1)])
    hat("sheriff")
    for i, (hair, skin, mul) in enumerate(((("nora", 0), "#F5CDB0", None), (("rosa", 0), "#8D5A3B", None), (("mom", 0), "#E0AC86", (.25, .2, .2)), (("skye", 0), "#F5CDB0", None), (("tess", 0), "#8D5A3B", (.2, .15, .14)))):
        m("lady_%d" % i, "mom", "a grown-up woman in town", 1.1, skin, Q + "lady_%d.png" % i, "mom", [hair])
        if mul: tint("lady_%d" % i, 0, mul)


def pictures():
    im = Image.new("RGB", (1500, 900), "#1f7a4d"); d = ImageDraw.Draw(im); d.rounded_rectangle([26, 26, 1474, 874], 40, outline="#ffffff", width=18)
    for t, y, s in (("WELCOME TO", 150, 130), ("STRAIGHTVILLE", 340, 162), ("NO CURVES.", 580, 190), ("WE MEAN IT.", 765, 130)): d.text((750, y), t, font=font(s), fill="#ffffff" if y < 500 else "#ffd60a", anchor="mm")
    im.save(G + "/sign_straightville.png")
    im = Image.new("RGB", (900, 1200), "#efe0b9"); d = ImageDraw.Draw(im); d.rectangle([24, 24, 876, 1176], outline="#5a4126", width=14)
    d.text((450, 160), "WANTED", font=font(172), fill="#3b2818", anchor="mm")
    pts = [(150 + t * 600 / 220 + 0, 560 + 150 * math.sin(t * 2 * math.pi / 55)) for t in range(221)]
    pts = [(450 + (t / 220 - .5) * 480 + 105 * math.cos(t * 2 * math.pi / 50), 560 + 165 * math.sin(t * 2 * math.pi / 50)) for t in range(221)]
    for c, w in (("#8a5210", 74), ("#f0a52a", 54)):
        d.line(pts, fill=c, width=w, joint="curve"); [d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=c) for x, y in pts[::3]]
    d.text((450, 900), "CURLY FRY", font=font(138), fill="#b3241c", anchor="mm"); d.text((450, 1060), "TOO DAMN CURVY", font=font(80), fill="#3b2818", anchor="mm")
    im.save(G + "/poster_wanted.png")
    im = Image.new("RGB", (1000, 1500), "#d9480f"); d = ImageDraw.Draw(im)
    for i in range(18): a = i * math.pi / 9; d.polygon([(500, 800), (500 + 1500 * math.cos(a), 800 + 1500 * math.sin(a)), (500 + 1500 * math.cos(a + .17), 800 + 1500 * math.sin(a + .17))], fill="#f08c00")
    sk, K = "#d9a27a", "#2b1c12"
    d.rectangle([330, 1080, 495, 1500], fill="#c9a227"); d.rectangle([505, 1080, 670, 1500], fill="#c9a227"); [d.rectangle([x, 1320, x + 165, 1360], fill="#f4f1e8") for x in (330, 505)]
    d.rectangle([330, 690, 670, 1090], fill=sk); d.rectangle([330, 1060, 670, 1092], fill=K)
    d.polygon([(170, 690), (322, 690), (322, 1010), (170, 1010)], fill=sk); d.polygon([(678, 690), (830, 690), (830, 430), (678, 430)], fill=sk); d.rectangle([678, 330, 830, 430], fill="#c79067")
    for x in (400, 600): d.arc([x - 78, 720, x + 78, 850], 20, 160, fill="#a8714a", width=11)
    d.line([(500, 850), (500, 1020)], fill="#a8714a", width=9); [d.line([(420, y), (580, y)], fill="#a8714a", width=9) for y in (900, 960)]
    for x in (372, 628): d.line([(x, 690), (x, 1070)], fill="#c92a2a", width=34)
    d.rounded_rectangle([392, 480, 608, 684], 50, fill=sk); d.ellipse([437, 560, 463, 600], fill=K); d.ellipse([537, 560, 563, 600], fill=K); d.arc([440, 575, 560, 655], 15, 165, fill=K, width=10)
    d.pieslice([372, 360, 628, 620], 180, 360, fill="#c92a2a"); d.rounded_rectangle([335, 480, 665, 515], 16, fill="#a61e1e"); d.polygon([(500, 385), (545, 415), (535, 465), (500, 482), (465, 465), (455, 415)], fill="#ffd22e")
    d.line([(754, 560), (754, 170)], fill="#7a4a24", width=26); d.polygon([(740, 170), (880, 130), (900, 265), (740, 235)], fill="#adb5bd"); d.rectangle([700, 178, 742, 226], fill="#c92a2a")
    d.text((500, 90), "HOT STUFF", font=font(160), fill="#ffffff", anchor="mm", stroke_width=10, stroke_fill="#7a1f00")
    im.save(G + "/poster_firefighter.png")
    im = Image.new("RGB", (900, 1700), "#ffffff"); d = ImageDraw.Draw(im); d.rectangle([0, 0, 900, 220], fill="#f1f3f5"); d.ellipse([375, 24, 525, 174], fill="#c92a2a"); d.text((450, 100), "Z", font=font(110), fill="#fff", anchor="mm"); d.text((450, 196), "ZOE", font=font(42), fill="#495057", anchor="mm")
    y = 420
    for t in ("sending you", "a man"):
        w = d.textlength(t, font=font(138, 600)); d.rounded_rectangle([40, y, 110 + w, y + 230], 80, fill="#c9ccd4"); d.text((75, y + 115), t, font=font(138, 600), fill="#111", anchor="lm"); y += 262
    d.rounded_rectangle([250, y + 60, 860, y + 290], 80, fill="#2f9bff"); d.text((555, y + 175), "a WHAT", font=font(138, 600), fill="#fff", anchor="mm")
    im.save(G + "/phone_sister.png")
    im = Image.open(G + "/cafe_menu.png").convert("RGB"); d = ImageDraw.Draw(im); d.rectangle([40, 40, 1160, 600], fill=im.getpixel((60, 60)))
    d.text((600, 100), "MANLY COFFEE", font=font(118), fill="#ffe3c2", anchor="mm")
    for i, (a, b) in enumerate((("black", "$4"), ("blacker", "$5"), ("just beans", "$6"), ("latte", "ILLEGAL"))): d.text((110, 240 + 96 * i), a, font=font(80, 600), fill="#fff", anchor="lm"); d.text((1090, 240 + 96 * i), b, font=font(80), fill="#ff6b5e" if i == 3 else "#ffcf5a", anchor="rm")
    im.save(G + "/menu_straight.png")
    im = Image.new("RGB", (512, 512), "#fff"); d = ImageDraw.Draw(im); d.text((256, 266), "9", font=font(430), fill="#c92a2a", anchor="mm"); im.save(G + "/watch_nine.png")


if __name__ == "__main__":
    clothes(); cast(); pictures()
