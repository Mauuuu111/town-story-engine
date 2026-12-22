"""Turn a character into a zombie version of themselves (same clothes, so people can still tell who it was).

    python tools/make_zombie.py teacher dad_eli fogg      -> teacher_z, dad_eli_z, fogg_z
    python tools/make_zombie.py --bite nova nova_bit      -> a copy of nova with an old bite mark on one arm

Skin-coloured pixels turn grey-green with darker blotches, clothes get dirty and torn (skin shows through the rips),
hair goes dull. No blood: kid-safe.
"""
import json, os, random, shutil, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AV, REC = os.path.join(ROOT, "assets", "avatars_classic"), os.path.join(ROOT, "avatars_classic")
GREENS = ["#8fae74", "#7f9f78", "#9bb07e", "#86a68a"]


def rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)


def noise(w, h, cells, rng):
    n = Image.fromarray(rng.integers(0, 255, (max(2, h // cells), max(2, w // cells)), dtype=np.uint8))
    return np.asarray(n.resize((w, h), Image.BICUBIC)).astype(np.float32) / 255.0


def copy(src, dst, role):
    s, d = os.path.join(AV, src), os.path.join(AV, dst)
    if os.path.isdir(d):
        shutil.rmtree(d)
    shutil.copytree(s, d)
    rec = json.load(open(os.path.join(REC, src + ".json")))
    rec["name"], rec["role"] = dst, role
    av = json.load(open(os.path.join(d, "avatar.json")))
    av["name"] = dst
    return d, rec, av


def save(dst, d, rec, av):
    json.dump(av, open(os.path.join(d, "avatar.json"), "w"))
    json.dump(rec, open(os.path.join(REC, dst + ".json"), "w"), indent=2)


def zombie(src):
    dst = src + "_z"
    d, rec, av = copy(src, dst, "zombie " + src)
    seed = sum(map(ord, src))
    rng, r = np.random.default_rng(seed), random.Random(seed)
    green = rgb(GREENS[seed % len(GREENS)])
    p = os.path.join(d, "body.png")
    im = Image.open(p).convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    h, w = a.shape[:2]
    c = a[..., :3]
    skins = {rec["body_colors"][k] for k in rec["body_colors"]}
    m = np.zeros((h, w), bool)
    for s in skins:
        m |= np.sqrt(((c - rgb(s)) ** 2).sum(-1)) < 42
    blot = noise(w, h, 40, rng) * 0.6 + noise(w, h, 14, rng) * 0.4
    skin = green * (0.72 + 0.4 * blot)[..., None]
    grime = np.clip((noise(w, h, 90, rng) * 0.6 + noise(w, h, 22, rng) * 0.4 - 0.42) * 2.6, 0, 1)[..., None]
    cloth = c * 0.78 * (1 - 0.6 * grime) + np.array([58, 48, 34], np.float32) * 0.6 * grime
    # rips: jagged slits on the clothes, skin inside, dark frayed edge
    rip = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(rip)
    for _ in range(26):
        x, y, L, t = r.uniform(0, w), r.uniform(0, h * 0.62), r.uniform(40, 120), r.uniform(8, 22)
        dx = 1 if r.random() < 0.7 else 0.2
        up, lo = [], []
        for k in range(8):
            u = k / 7
            b = t * (1 - abs(2 * u - 1)) * r.uniform(0.6, 1.3)
            px, py = x + L * u * dx, y + L * u * (0.35 if dx == 1 else 1)
            up.append((px, py - b)); lo.append((px + 3, py + b))
        dr.polygon(up + lo[::-1], fill=255)
    edge = np.asarray(rip.filter(ImageFilter.MaxFilter(9))) > 0
    inside = np.asarray(rip) > 0
    out = np.where(m[..., None], skin, cloth)
    out = np.where((edge & ~m)[..., None], out * 0.35, out)
    out = np.where((inside & ~m)[..., None], skin * 0.85, out)
    a[..., :3] = np.clip(out, 0, 255)
    Image.fromarray(a.astype(np.uint8), "RGBA").save(p)
    for f in os.listdir(d):
        if f.startswith("acc_") and f.endswith(".png"):
            q = np.asarray(Image.open(os.path.join(d, f)).convert("RGBA")).astype(np.float32)
            g = q[..., :3].mean(-1, keepdims=True)
            q[..., :3] = np.clip((q[..., :3] * 0.6 + g * 0.4) * 0.72, 0, 255)
            Image.fromarray(q.astype(np.uint8), "RGBA").save(os.path.join(d, f))
    av["parts"]["Head"]["color"] = [float(v) / 255 for v in green * 0.95]
    hexg = "#%02X%02X%02X" % tuple(int(v) for v in green)
    rec["body_colors"] = {k: hexg for k in rec["body_colors"]}
    save(dst, d, rec, av)
    print("made", dst)


def bite(src, dst, arm="Right Arm"):
    """an old bite: two arcs of tooth dots on the front of the forearm, with greenish veins fading out."""
    d, rec, av = copy(src, dst, src + " with a bite on one arm")
    p = os.path.join(d, "body.png")
    im = Image.open(p).convert("RGBA")
    w, h = im.size
    P = av["parts"][arm]
    V, N, U = np.array(P["verts"]), np.array(P["normals"]), np.array(P["uvs"])
    # all four sides of the arm get it (a pose can turn any side to the lens)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bruise, veins = lay.copy(), lay.copy()
    dr = ImageDraw.Draw(lay)
    r = random.Random(4)
    for ax, sg in ((2, 1), (2, -1), (0, 1), (0, -1)):
        sel = N[:, ax] * sg > 0.9
        if sel.sum() < 4:
            continue
        v, u = V[sel], U[sel]
        A = np.c_[v[:, 1], v[:, 2 - ax], np.ones(len(v))]
        cu, *_ = np.linalg.lstsq(A, u, rcond=None)
        mid = v[:, 2 - ax].mean()

        def px(y, s):
            q = np.array([y, mid + s, 1.0]) @ cu
            return q[0] * w, (1 - q[1]) * h if UVFLIP else q[1] * h
        y0 = -0.38
        c = [px(y0 + .26 * np.sin(q), .33 * np.cos(q)) for q in np.linspace(0, 6.283, 24)]
        ImageDraw.Draw(bruise).polygon(c, fill=(96, 112, 60, 190))
        for k in range(5):                       # thin veins creeping UP the arm from the bite
            yy, ss = y0 + 0.2, -0.24 + 0.12 * k
            for _ in range(5):
                ny, ns = yy + r.uniform(.05, .1), ss + r.uniform(-.05, .05)
                ImageDraw.Draw(veins).line([px(yy, ss), px(ny, ns)], fill=(70, 104, 62, 190), width=4)
                yy, ss = ny, ns
        for sgn in (1, -1):                      # two jaws: separate tooth marks
            for k in range(7):
                an = 0.12 + k / 6 * (3.1416 - 0.24)
                x, y = px(y0 + sgn * (0.035 + 0.15 * np.sin(an)), 0.27 * np.cos(an))
                q = 8 if k in (1, 5) else 6
                dr.ellipse([x - q, y - q, x + q, y + q], fill=(98, 26, 34, 255))
    im.alpha_composite(bruise.filter(ImageFilter.GaussianBlur(16)))
    im.alpha_composite(veins.filter(ImageFilter.GaussianBlur(1.6))); im.alpha_composite(lay)
    im.save(p)
    save(dst, d, rec, av)
    print("made", dst)


UVFLIP = False


def bandage(who, arm="Right Arm"):
    """a dirty cloth bandage around the forearm (hides the bite until the reveal)."""
    p = os.path.join(AV, who, "body.png")
    im = Image.open(p).convert("RGBA")
    P = json.load(open(os.path.join(AV, who, "avatar.json")))["parts"][arm]
    V, N, U = np.array(P["verts"]), np.array(P["normals"]), np.array(P["uvs"])
    dr, r = ImageDraw.Draw(im), random.Random(3)
    for ax, sg in ((2, 1), (2, -1), (0, 1), (0, -1)):
        sel = N[:, ax] * sg > 0.9
        v, u = V[sel], U[sel]
        cu, *_ = np.linalg.lstsq(np.c_[v[:, 1], v[:, 2 - ax], np.ones(len(v))], u, rcond=None)
        for k in range(5):
            y0, t = -0.72 + k * 0.13, 0.05
            q = [np.array(c + (1.0,)) @ cu for c in ((y0, -.52), (y0 + t, .52), (y0 + t + .14, .52), (y0 + .14, -.52))]
            c = r.choice(((226, 220, 204), (214, 206, 188), (234, 229, 216)))
            dr.polygon([(a[0] * im.width, a[1] * im.height) for a in q], fill=c + (255,), outline=(168, 158, 138, 255))
    im.save(p)
    print("bandaged", who)


if __name__ == "__main__":
    if sys.argv[1] == "--bandage":
        bandage(sys.argv[2])
    elif sys.argv[1] == "--bite":
        bite(sys.argv[2], sys.argv[3])
    else:
        for n in sys.argv[1:]:
            zombie(n)
