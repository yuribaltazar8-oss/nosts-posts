"""Carrossel estilo "escuro" (aprovado pelo Yuri, 02/12/2026 – referência Warren Buffett).
Fundo azul quase preto, títulos em Anton (maiúsculas, palavra com ^ = dourado), corpo em Inter
(**negrito** = branco forte), citação em Garamond itálico com barra dourada, botão-pílula em baixo.
Marca "NOSTOS LIVRARIA" discreta (semi-transparente).
Uso: python3 engine/escuro.py spec.json
spec: {"out":..., "name":..., "slides":[{"photo":..., "kicker":..., "title":..., "big":..., "sub":...,
       "body":[...], "quote":..., "quote_by":..., "pill":...}]}
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "fonts")
W, H = 1080, 1350
BG = (7, 12, 28)          # azul quase preto
GOLD = (205, 163, 74)
CREAM = (244, 240, 231)
SOFT = (196, 199, 210)
WHITE = (255, 255, 255)
M = 74

def F(name, s): return ImageFont.truetype(os.path.join(FD, name), s)
ANTON = lambda s: F("Anton-Regular.ttf", s)
INTER = lambda s: F("Inter-Medium.otf", s)
INTERB = lambda s: F("Inter-ExtraBold.otf", s)
SERIFI = lambda s: F("EBGi.ttf", s)


def watermark(img, n=None, total=None):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = INTER(26)
    x = M - 8
    for ch in "NOSTOS LIVRARIA":
        d.text((x, 50), ch, font=f, fill=GOLD + (95,))
        x += d.textlength(ch, font=f) + 5
    if n:
        t = f"{n}/{total}"
        d.text((W - M - d.textlength(t, font=f), 50), t, font=f, fill=SOFT + (110,))
    img.alpha_composite(lay)


def title(d, text, y, size=118, width=W - 2 * M):
    f = ANTON(size)
    words = text.split()
    line, lines = [], []
    for w in words:
        test = " ".join(x.lstrip("^") for x in line + [w])
        if line and d.textlength(test.upper(), font=f) > width:
            lines.append(line); line = [w]
        else:
            line.append(w)
    lines.append(line)
    lh = int(size * 0.95)
    for ln in lines:
        x = M
        for w in ln:
            gold = w.startswith("^")
            w = w.lstrip("^").upper()
            d.text((x, y), w, font=f, fill=GOLD if gold else CREAM)
            x += d.textlength(w + " ", font=f)
        y += lh
    return y


def rich(d, text, y, size=44, width=W - 2 * M, color=SOFT):
    """Texto com **negrito** (branco)."""
    parts = text.split("**")
    toks = []
    for i, p in enumerate(parts):
        for w in p.split(" "):
            if w:
                toks.append((w, i % 2 == 1))
    fn, fb = INTER(size), INTERB(size)
    lh = int(size * 1.42)
    x = M
    sp = d.textlength(" ", font=fn)
    for w, b in toks:
        f = fb if b else fn
        tw = d.textlength(w, font=f)
        if x > M and x + tw > M + width:
            x = M; y += lh
        d.text((x, y), w, font=f, fill=WHITE if b else color)
        x += tw + sp
    return y + lh


def quote(d, text, by, y, size=64):
    f = SERIFI(size)
    words, lines, line = text.split(), [], ""
    for w in words:
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) > W - 2 * M - 50:
            lines.append(line); line = w
        else:
            line = t
    lines.append(line)
    lh = int(size * 1.18)
    y0 = y
    for ln in lines:
        d.text((M + 46, y), ln, font=f, fill=CREAM); y += lh
    d.rectangle((M, y0 + 8, M + 6, y + 4), fill=GOLD)
    if by:
        d.text((M + 46, y + 14), "— " + by, font=INTER(30), fill=(150, 154, 168))
        y += 60
    return y + 20


def pill(d, text):
    y0, y1 = 1188, 1286
    d.rounded_rectangle((M, y0, W - M, y1), radius=49, outline=GOLD, width=3)
    f = INTERB(36)
    d.text((M + 44, (y0 + y1) // 2), text, font=f, fill=CREAM, anchor="lm")
    ax, ay = W - M - 62, (y0 + y1) // 2
    d.line((ax - 26, ay, ax + 14, ay), fill=GOLD, width=5)
    d.line((ax, ay - 15, ax + 15, ay), fill=GOLD, width=5)
    d.line((ax, ay + 15, ax + 15, ay), fill=GOLD, width=5)


def cover(s):
    img = Image.new("RGBA", (W, H), BG + (255,))
    ph = Image.open(s["photo"]).convert("RGB")
    pw = s.get("photo_w", W)
    ph = ph.resize((pw, int(pw * ph.height / ph.width)))
    ph = ImageOps.grayscale(ph).convert("RGB")
    img.paste(ph, (s.get("photo_x", 120), s.get("photo_y", -20)))
    # escurecer em baixo e à esquerda para o texto
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for yy in range(H):
        a = int(255 * max(0, min(1, (yy - 520) / 520)) ** 1.1)
        gd.line((0, yy, W, yy), fill=a)
    dark = Image.new("RGBA", (W, H), BG + (255,))
    img = Image.composite(dark, img, g)
    # vinheta lateral
    v = Image.new("L", (W, H), 0); vd = ImageDraw.Draw(v)
    for xx in range(260):
        vd.line((xx, 0, xx, H), fill=int(200 * (1 - xx / 260)))
    img = Image.composite(dark, img, v)
    d = ImageDraw.Draw(img)
    y = 540
    d.text((M, y), s["kicker"].upper(), font=ANTON(112), fill=GOLD); y += 112
    for ln in s["title_lines"]:
        d.text((M, y), ln.upper(), font=ANTON(176), fill=CREAM); y += 168
    d.text((M, y + 58), s["sub"], font=INTER(42), fill=SOFT)
    pill(d, s["pill"])
    watermark(img)
    return img


def slide(s, n, total):
    img = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(img)
    y = 150
    if s.get("title"):
        y = title(d, s["title"], y, s.get("title_size", 118)) + 92
    if s.get("big"):
        d.text((M - 6, y - 40), s["big"], font=ANTON(300), fill=GOLD)
        y += 370
    if s.get("quote"):
        y = quote(d, s["quote"], s.get("quote_by"), y) + 20
    for p in s.get("body", []):
        y = rich(d, p, y, s.get("body_size", 46)) + 26
    if s.get("pill"):
        pill(d, s["pill"])
    watermark(img, n, total)
    return img


def main(path):
    spec = json.load(open(path))
    out = spec["out"]; os.makedirs(out, exist_ok=True)
    sl = spec["slides"]; files = []
    for i, s in enumerate(sl, 1):
        img = cover(s) if s.get("photo") else slide(s, i, len(sl))
        fn = os.path.join(out, f"{spec['name']}_{i}.jpg")
        img.convert("RGB").save(fn, quality=94)
        files.append(fn)
    print(json.dumps(files))


if __name__ == "__main__":
    main(sys.argv[1])
