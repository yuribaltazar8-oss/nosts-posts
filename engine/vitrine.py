"""Carrossel "VITRINE" – 8 a 10 livros disponíveis com fotos reais (Yuri, 22/12/2026).
Modelo: o anúncio "Quem Pensa Enriquece" do Yuri, mas SEM PREÇO.
- Imagem 1: hook chamativo em cor viva (amarelo, preto, branco).
- Imagens 2..N: a foto real do livro tal como está (só recortada a 4:5); por cima só uma frase sobre o que o livro
  fala (letra de máquina, canto superior esquerdo), uma seta ondulada à mão a apontar para o livro e, em baixo,
  "Nostos Livraria" + WhatsApp. Nada de preço, caixas, sombras de fumo ou outros efeitos.
- Última imagem: CTA (amarelo/preto) – pedir pelo WhatsApp, "Leia. Regresse a si."

Uso: python3 engine/vitrine.py spec.json
spec = {"out": "posts/AAAA-MM-DD", "name": "feed",
  "hook": {"kicker": "8 livros", "title": "que mudam a forma como você pensa", "sub": "Deslize →"},
  "books": [{"photo": "fotos/livros/vitrine/x.jpg", "text": "Ele não era pobre de dinheiro.\\nEra pobre de ideias.",
             "center": [0.5, 0.5], "arrow_to": [0.38, 0.47]}],
  "cta": {"title": "Qual destes leva para casa?", "sub": "Peça pelo WhatsApp 87 943 1217"}}
"""
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(R, "engine", "fonts")
W, H = 1080, 1350
YELLOW = (255, 212, 0)
BLACK = (12, 12, 14)
WHITE = (255, 255, 255)
F = lambda n, s: ImageFont.truetype(os.path.join(FD, n), s)


def wrap(d, text, f, width):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split():
            t = (line + " " + w).strip()
            if d.textlength(t, font=f) > width and line:
                out.append(line); line = w
            else:
                line = t
        out.append(line)
    return out


def tone(img, box):
    x0, y0, x1, y1 = [int(max(0, v)) for v in box]
    g = np.asarray(img.convert("L").crop((x0, y0, min(x1, W), min(y1, H))), dtype=np.uint8)
    return BLACK if g.size and np.percentile(g, 70) > 165 else WHITE


def arrow(d, start, end, col, seed=3):
    rnd = random.Random(seed)
    (x0, y0), (x3, y3) = start, end
    ctrl = (x0 - 60, (y0 + y3) / 2 + 120)
    base = []
    for i in range(240):
        t = i / 239
        base.append(((1 - t) ** 2 * x0 + 2 * (1 - t) * t * ctrl[0] + t * t * x3,
                     (1 - t) ** 2 * y0 + 2 * (1 - t) * t * ctrl[1] + t * t * y3, t))
    pts = []
    for i, (bx, by, t) in enumerate(base):
        j, k = min(i + 1, len(base) - 1), max(i - 1, 0)
        dx, dy = base[j][0] - base[k][0], base[j][1] - base[k][1]; L = math.hypot(dx, dy) or 1
        amp = 30 * math.sin(math.pi * min(t, 0.85) / 0.85)
        off = amp * math.sin(t * 2 * math.pi * 1.6 + rnd.uniform(0, 0.5))
        pts.append((bx - dy / L * off, by + dx / L * off))
    d.line(pts, fill=col, width=7, joint="curve")
    ex, ey = pts[-1]; px, py = pts[-14]; a = math.atan2(ey - py, ex - px)
    for da in (2.55, -2.55):
        d.line([(ex, ey), (ex + 38 * math.cos(a + da), ey + 38 * math.sin(a + da))], fill=col, width=7)


def footer(d, img, halo=False):
    col = tone(img, (300, 1180, 780, 1320))
    sk = dict(stroke_width=3, stroke_fill=(WHITE if col == BLACK else BLACK)) if halo else {}
    f1, f2 = F("Inter-ExtraBold.otf", 50), F("Inter-Medium.otf", 44)
    t = "Nostos Livraria"
    d.text((W / 2, 1205), t, font=f1, fill=col, anchor="mm", **sk)
    num = "87 943 1217"
    nw = d.textlength(num, font=f2); x = W / 2 - (nw + 56) / 2
    # ícone telefone simples (círculo + auscultador)
    d.ellipse((x, 1245, x + 42, 1287), outline=col, width=4)
    d.arc((x + 11, 1255, x + 31, 1277), 120, 330, fill=col, width=4)
    d.text((x + 56, 1266), num, font=f2, fill=col, anchor="lm", **sk)


def book_slide(b, seed):
    """Foto real inteira na altura do quadro, encostada à direita; as margens são a própria foto desfocada
    (como os *_4x5 aprovados). O texto fica na coluna livre da esquerda – nunca por cima do livro."""
    from PIL import ImageFilter
    src = Image.open(os.path.join(R, b["photo"])).convert("RGB")
    src = ImageOps.exif_transpose(src)
    pw = int(H * src.width / src.height)
    if pw >= W * 0.97:   # foto já larga: recorte normal
        img = ImageOps.fit(src, (W, H), centering=tuple(b.get("center", (0.5, 0.5))))
        x0 = 0; pw = W
    else:
        bg = ImageOps.fit(src, (W, H)).filter(ImageFilter.GaussianBlur(28))
        img = bg
        ph = src.resize((pw, H))
        x0 = W - pw
        mask = Image.new("L", (pw, H), 255); md = ImageDraw.Draw(mask)
        for i in range(70):
            md.line((i, 0, i, H), fill=int(255 * i / 70))
        img.paste(ph, (x0, 0), mask)
    d = ImageDraw.Draw(img)
    colw = b["text_w"] if "text_w" in b else (max(330, x0 + int(pw * 0.18)) if x0 else 430)
    size = b.get("size", 54 if x0 else 58)
    f = F("SpecialElite-Regular.ttf", size)
    lines = wrap(d, b["text"], f, colw - 60)
    x, y = 46, b.get("text_y", 70); lh = int(f.size * 1.12)
    col = tone(img, (x, y, x + colw, y + lh * len(lines)))
    if b.get("text_shadow") and col == WHITE:   # sombra suave para ler sobre fundos claros
        sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
        for i, ln in enumerate(lines):
            sd.text((x + 2, y + i * lh + 3), ln, font=f, fill=200, stroke_width=4, stroke_fill=200)
        sh = sh.filter(ImageFilter.GaussianBlur(7))
        img.paste(Image.new("RGB", (W, H), BLACK), (0, 0), sh); d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=f, fill=col, stroke_width=1, stroke_fill=col)
    ya = y + lh * len(lines) + 40
    ax, ay = b.get("arrow_to", (None, None))
    tx = int(ax * W) if ax else x0 + int(pw * 0.24)
    ty = int(ay * H) if ay else int(H * 0.5)
    arrow(d, (130, ya), (tx, max(ty, ya + 160)), col, seed)
    footer(d, img, b.get("footer_halo", False))
    return img


def hook_slide(h):
    img = Image.new("RGB", (W, H), YELLOW)
    d = ImageDraw.Draw(img)
    # faixa preta com o número
    k = h.get("kicker", "")
    fk = F("Anton-Regular.ttf", 230)
    d.text((80, 150), k.upper(), font=fk, fill=BLACK)
    ft = F("Anton-Regular.ttf", 118)
    lines = wrap(d, h["title"].upper(), ft, W - 160)
    y = 450
    for ln in lines:
        tw = d.textlength(ln, font=ft)
        d.rectangle((70, y + 8, 70 + tw + 24, y + 128), fill=BLACK)
        d.text((82, y), ln, font=ft, fill=WHITE)
        y += 142
    if h.get("sub"):
        fsub = F("Inter-ExtraBold.otf", 52)
        for i, ln in enumerate(wrap(d, h["sub"], fsub, W - 164)):  # quebra de linha (02/01/2027)
            d.text((82, y + 50 + i * 66), ln, font=fsub, fill=BLACK)
    d.text((W / 2, H - 80), "Nostos Livraria", font=F("Inter-ExtraBold.otf", 40), fill=BLACK, anchor="mm")
    return img


def cta_slide(c):
    img = Image.new("RGB", (W, H), BLACK)
    d = ImageDraw.Draw(img)
    ft = F("Anton-Regular.ttf", 120)
    y = 380
    for ln in wrap(d, c["title"].upper(), ft, W - 160):
        d.text((80, y), ln, font=ft, fill=YELLOW); y += 140
    fs = F("Inter-ExtraBold.otf", 54)
    for ln in wrap(d, c.get("sub", ""), fs, W - 160):
        d.text((80, y + 40), ln, font=fs, fill=WHITE); y += 72
    d.text((80, H - 230), "Leia. Regresse a si.", font=F("SpecialElite-Regular.ttf", 60), fill=WHITE)
    d.text((80, H - 140), "Nostos Livraria", font=F("Inter-ExtraBold.otf", 44), fill=YELLOW)
    return img


def main(path):
    s = json.load(open(path))
    out = os.path.join(R, s["out"]); os.makedirs(out, exist_ok=True)
    imgs = [hook_slide(s["hook"])] + [book_slide(b, i) for i, b in enumerate(s["books"])]
    if s.get("cta"): imgs.append(cta_slide(s["cta"]))
    files = []
    for i, im in enumerate(imgs, 1):
        fn = os.path.join(out, f"{s['name']}_{i}.jpg"); im.save(fn, quality=93); files.append(fn)
    print(json.dumps(files))


if __name__ == "__main__":
    main(sys.argv[1])
