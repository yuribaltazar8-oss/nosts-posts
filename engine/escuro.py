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


def title(d, text, y, size=118, width=W - 2 * M, lh_k=0.95):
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
    lh = int(size * lh_k)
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
    bgc = tuple(s.get("bg", BG))
    img = Image.new("RGBA", (W, H), bgc + (255,))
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
    dark = Image.new("RGBA", (W, H), bgc + (255,))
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
    if s.get("pill"):
        pill(d, s["pill"])
    watermark(img)
    return img


def slide(s, n, total):
    img = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(img)
    y = 150
    if s.get("title"):
        y = title(d, s["title"], y, s.get("title_size", 118), lh_k=s.get("title_lh", 0.95)) + 92
    if s.get("big"):
        d.text((M - 6, y - 40), s["big"], font=ANTON(300), fill=GOLD)
        y += 370
    if s.get("quote"):
        y = quote(d, s["quote"], s.get("quote_by"), y) + 20
    for p in s.get("body", []):
        y = rich(d, p, y, s.get("body_size", 46)) + 26
    if s.get("book"):
        # capa de frente recortada (fotos/livros/capas/*.png) com sombra suave
        from PIL import ImageFilter
        bk = Image.open(s["book"]).convert("RGBA")
        bh = s.get("book_h", 520)
        bk = bk.resize((int(bk.width * bh / bk.height), bh), Image.LANCZOS)
        bx = s.get("book_x", (W - bk.width) // 2)
        by = s.get("book_y", y + 10)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((bx + 14, by + 22, bx + bk.width + 14, by + bh + 22), fill=(0, 0, 0, 170))
        sh = sh.filter(ImageFilter.GaussianBlur(22))
        img.alpha_composite(sh)
        img.alpha_composite(bk, (bx, by))
        d = ImageDraw.Draw(img)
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





# ---------- Variante "clara" (Yuri, 02/12/2026): só a capa é escura (preto); restantes em papel claro,
# letra de máquina de escrever (Special Elite) em azul quase preto, sem pílulas nem rodapés.
PAPER = (246, 239, 224)
INK = (14, 20, 42)
MARK = (214, 178, 96)
# Letra de máquina LISA (Yuri 02/12: a Special Elite parecia "falhada"); Special Elite só se o spec pedir "worn": true
TYPE = lambda s: F("CourierPrime-Bold.ttf", s)
TYPE_R = lambda s: F("CourierPrime-Regular.ttf", s)


def typed(d, text, y, size, lh_k=1.32, width=W - 2 * M, under=None):
    """Texto em máquina de escrever; **palavras** ficam sublinhadas com marcador dourado."""
    parts = text.split("**")
    toks = []
    for i, p in enumerate(parts):
        for w in p.split(" "):
            if w:
                toks.append((w, i % 2 == 1))
    f = TYPE(size); lh = int(size * lh_k); x = M; sp = d.textlength(" ", font=f)
    marks = []
    for w, b in toks:
        tw = d.textlength(w, font=f)
        if x > M and x + tw > M + width:
            x = M; y += lh
        if b:
            r = (x - 4, y + int(size * 0.62), x + tw + 4, y + int(size * 0.98))
            if marks and marks[-1][1] == r[1] and marks[-1][2] >= x - sp - 8:
                marks[-1] = (marks[-1][0], r[1], r[2], r[3])
            else:
                marks.append(r)
        d.text((x, y), w, font=f, fill=INK)
        x += tw + sp
    return y + lh, marks


def ImageChops_offset(im, dy):
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.paste(im, (0, dy)); return out


def book_page(img, s, n):
    """Aspecto de página de livro: grão subtil, sombra da lombada, cabeçalho corrido e nº de página."""
    import random
    rnd = random.Random(n)
    g = Image.effect_noise((W // 2, H // 2), 9).resize((W, H)).convert("L")
    grain = Image.merge("RGBA", (g, g, g, Image.new("L", (W, H), 10)))
    img.alpha_composite(grain)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    left = n % 2 == 0  # páginas pares: lombada à direita
    for i in range(70):
        a = int(40 * (1 - i / 70) ** 2)
        x = W - 1 - i if left else i
        sd.line((x, 0, x, H), fill=(60, 45, 20, a))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)
    head = s.get("running", "")
    if head:
        d.text((W // 2, 92), head.upper(), font=TYPE_R(26), fill=(110, 104, 92), anchor="mm")
    d.text((W // 2, H - 80), str(s.get("page_no", 100 + n)), font=TYPE_R(30), fill=(110, 104, 92), anchor="mm")


def light_slide(s, n, total):
    img = Image.new("RGBA", (W, H), PAPER + (255,))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tmp)
    allm = []
    y = s.get("top", 190)
    if s.get("title"):
        y, m = typed(td, s["title"], y, s.get("title_size", 96), 1.16); allm += m; y += 64
    if s.get("big"):
        td.text((M - 4, y - 20), s["big"], font=TYPE(300), fill=INK); y += 330
    if s.get("quote"):
        y, m = typed(td, "“" + s["quote"] + "”", y, 62, 1.3, W - 2 * M - 40); allm += m
        if s.get("quote_by"):
            td.text((M, y + 6), "— " + s["quote_by"], font=TYPE(32), fill=(90, 96, 112)); y += 60
        y += 44
    for p in s.get("body", []):
        y, m = typed(td, p, y, s.get("body_size", 54)); allm += m; y += 38
    if s.get("book"):  # capa plana (fotos/livros/capas/*.png) com sombra suave, centrada por baixo do texto
        from PIL import ImageFilter
        bk = Image.open(s["book"]).convert("RGBA")
        bh = s.get("book_h", 420); bk = bk.resize((int(bk.width * bh / bk.height), bh), Image.LANCZOS)
        bx = (W - bk.width) // 2; by = y + 10
        shd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(shd).rectangle((bx + 10, by + 16, bx + bk.width + 10, by + bh + 16), fill=(40, 30, 10, 90))
        tmp.alpha_composite(shd.filter(ImageFilter.GaussianBlur(14)))
        tmp.paste(bk, (bx, by), bk); y = by + bh
    for r in allm:
        ld.rectangle(r, fill=MARK + (120,))
    bb = tmp.getbbox()
    if bb:
        dy = (H - 60 - (bb[3] - bb[1])) // 2 - bb[1]
        lay = ImageChops_offset(lay, dy); tmp = ImageChops_offset(tmp, dy)
    img.alpha_composite(lay); img.alpha_composite(tmp)
    if s.get("book_page"):
        book_page(img, s, n)
    else:
        w = Image.new("RGBA", (W, H), (0, 0, 0, 0)); wd = ImageDraw.Draw(w)
        wd.text((W // 2, H - 70), "Nostos Livraria", font=TYPE_R(28), fill=INK + (70,), anchor="mm")
        img.alpha_composite(w)
    return img


def main_light(path):
    spec = json.load(open(path)); out = spec["out"]; os.makedirs(out, exist_ok=True)
    sl = spec["slides"]; files = []
    for i, s in enumerate(sl, 1):
        if s.get("photo_full"):
            img = ImageOps.fit(Image.open(s["photo_full"]).convert("RGB"), (W, H), centering=tuple(s.get("center", (0.5, 0.5)))).convert("RGBA")
        elif s.get("photo"):
            s = dict(s); s.pop("pill", None)
            img = cover(s)
        else:
            img = light_slide(s, i, len(sl))
        fn = os.path.join(out, f"{spec['name']}_{i}.jpg"); img.convert("RGB").save(fn, quality=94); files.append(fn)
    print(json.dumps(files))


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    (main_light if spec.get("light") else main)(sys.argv[1])
