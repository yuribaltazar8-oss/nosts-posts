"""Reel homenagem Warren Buffett – sem voz, textos a escrever-se, animações simples (Yuri 02/12)."""
import subprocess, math, os, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

R = "/home/claude/nosts-posts"
FD = R + "/engine/fonts"
W, H, FPS = 1080, 1920, 30
PAPER = (246, 239, 224); INK = (14, 20, 42); GOLD = (205, 163, 74); CREAM = (244, 240, 231); BLACK = (6, 6, 8)
TB = lambda s: ImageFont.truetype(FD + "/CourierPrime-Bold.ttf", s)
TR = lambda s: ImageFont.truetype(FD + "/CourierPrime-Regular.ttf", s)
ANTON = lambda s: ImageFont.truetype(FD + "/Anton-Regular.ttf", s)

photo = Image.open(R + "/posts/2026-12-02/buffett_foto.jpg").convert("L").convert("RGB")
broll = sorted(glob.glob("/tmp/bv/f_*.jpg"))
logo = Image.open(R + "/engine/logo_marca.png").convert("RGBA")
la = np.array(logo); la[..., :3] = INK; logo_ink = Image.fromarray(la)
la2 = np.array(logo); la2[..., :3] = CREAM; logo_cream = Image.fromarray(la2)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
CPS = 22  # caracteres por segundo a escrever
clicks = []  # tempos dos cliques de máquina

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

def typed(img, text, t, start, y, size=78, color=INK, font=TB, align="left", x=90, width=W - 180, cursor=True, lh=1.25):
    """Escreve o texto letra a letra a partir de 'start'. Devolve o y final."""
    d = ImageDraw.Draw(img); f = font(size)
    lines = wrap(d, text, f, width)
    n = int(max(0, t - start) * CPS)
    shown = 0
    for i, ln in enumerate(lines):
        k = max(0, min(len(ln), n - shown)); shown += len(ln)
        s = ln[:k]
        lx = x if align == "left" else (W - d.textlength(ln, font=f)) / 2
        if s:
            d.text((lx, y), s, font=f, fill=color)
        if cursor and 0 < n - (shown - len(ln)) <= len(ln) and int(t * 2.2) % 2 == 0:
            cx = lx + d.textlength(s, font=f) + 4
            d.rectangle((cx, y + size * 0.1, cx + size * 0.08, y + size * 1.0), fill=color)
        y += int(size * lh)
    return y

def total_chars(text): return len(text.replace("\n", ""))

def paper(t):
    img = Image.new("RGB", (W, H), PAPER)
    # grão subtil
    return img

def fade_in(img, t, start, dur=0.5, base=PAPER):
    a = ease((t - start) / dur)
    if a >= 1: return img
    return Image.blend(Image.new("RGB", (W, H), base), img, a)

# ---------------- cenas (início, duração, função) ----------------
S = []
def scene(dur):
    def deco(fn): S.append((dur, fn)); return fn
    return deco

@scene(5.0)
def s1(t):
    img = Image.new("RGB", (W, H), BLACK)
    z = 1.0 + 0.06 * t / 5
    pw = int(W * 1.25 * z); ph = photo.resize((pw, int(pw * photo.height / photo.width)))
    blur = 18 * (1 - ease(t / 1.6))
    if blur > 0.3: ph = ph.filter(ImageFilter.GaussianBlur(blur))
    ph = ImageEnhance.Brightness(ph).enhance(0.25 + 0.75 * ease(t / 1.2))
    img.paste(ph, ((W - pw) // 2, 120))
    g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
    for yy in range(H): gd.line((0, yy, W, yy), fill=int(255 * max(0, min(1, (yy - 1000) / 450))))
    img = Image.composite(Image.new("RGB", (W, H), BLACK), img, g)
    d = ImageDraw.Draw(img)
    if True:
        a = ease((t + 0.3) / 0.4)
        d.text((90, 1290), "MORREU", font=ANTON(120), fill=tuple(int(c * a) for c in GOLD))
    typed(img, "WARREN\nBUFFETT", t, 0.5, 1420, 124, CREAM, TB, cursor=True, lh=1.05)
    if t > 1.6:
        a = ease((t - 1.6) / 0.6)
        d.text((92, 1700), "1930 – 2026", font=TR(58), fill=tuple(int(c * a) for c in (190, 190, 196)))
    return img

def paper_scene(text, size=92, y=None, extra=None, start=0.35):
    def fn(t):
        img = paper(t)
        d = ImageDraw.Draw(img); f = TB(size)
        lines = wrap(d, text, f, W - 180)
        yy = y if y is not None else (H - len(lines) * int(size * 1.25)) // 2 - 60
        # ligeiro movimento de subida
        yy += int(30 * (1 - ease(t / 1.2)))
        typed(img, text, t, start, yy, size)
        if extra: extra(img, t, yy + len(lines) * int(size * 1.25))
        return fade_in(img, t, 0, 0.35)
    return fn

S.append((4.2, paper_scene("Foi um dos homens mais ricos do planeta.")))
S.append((4.6, paper_scene("Mas o seu maior segredo não estava no banco.")))

@scene(4.0)
def s4(t):
    i = min(len(broll) - 1, int(t * FPS))
    img = Image.open(broll[i]).convert("RGB")
    img = ImageEnhance.Brightness(img).enhance(0.45)
    img = fade_in(img, t, 0, 0.4, BLACK)
    typed(img, "Estava nos livros.", t, 0.4, 860, 96, CREAM, TB, align="center", width=W - 120)
    return img

@scene(4.6)
def s5(t):
    img = paper(t); d = ImageDraw.Draw(img)
    v = int(80 * ease((t - 0.2) / 1.6))
    d.text((W // 2, 760), f"{v}%", font=ANTON(330), fill=INK, anchor="mm")
    typed(img, "do dia a ler.", t, 1.6, 990, 82, INK, TB, align="center")
    if t > 2.6:
        a = ease((t - 2.6) / 0.6)
        d.text((W // 2, 1150), "Era o que ele próprio calculava.", font=TR(48), anchor="mm",
               fill=tuple(int(PAPER[k] + (90 - PAPER[k]) * a) for k in range(3)))
    return fade_in(img, t, 0, 0.35)

@scene(5.4)
def s6(t):
    img = paper(t); d = ImageDraw.Draw(img)
    y = typed(img, "O conhecimento acumula-se como juros.", t, 0.3, 400, 90)
    # curva de juros compostos a desenhar-se
    x0, y0, x1, y1 = 140, 1480, 940, 900
    p = ease((t - 1.6) / 2.4)
    pts = []
    for k in range(0, 101):
        u = k / 100
        if u > p: break
        pts.append((x0 + (x1 - x0) * u, y0 - (y0 - y1) * (math.exp(3.2 * u) - 1) / (math.exp(3.2) - 1)))
    d.line((x0, y0, x1 + 20, y0), fill=(190, 180, 160), width=4)
    d.line((x0, y0, x0, y1 - 40), fill=(190, 180, 160), width=4)
    if len(pts) > 1: d.line(pts, fill=GOLD, width=12, joint="curve")
    if pts: d.ellipse((pts[-1][0] - 14, pts[-1][1] - 14, pts[-1][0] + 14, pts[-1][1] + 14), fill=INK)
    if t > 2.0:
        a = ease((t - 2.0) / 0.5)
        col = tuple(int(PAPER[k] + (70 - PAPER[k]) * a) for k in range(3))
        d.text((x0, y0 + 30), "hoje", font=TR(44), fill=col)
        d.text((x1 - 170, y0 + 30), "10 anos", font=TR(44), fill=col)
    return fade_in(img, t, 0, 0.35)

S.append((4.6, paper_scene("Aos 19 anos, um único livro mudou o seu caminho.")))

@scene(4.6)
def s8(t):
    img = Image.new("RGB", (W, H), BLACK)
    pw = int(W * 1.1); ph = photo.resize((pw, int(pw * photo.height / photo.width)))
    ph = ImageEnhance.Brightness(ph).enhance(0.22 * ease(t / 1.0))
    m = Image.new("L", ph.size, 0); md = ImageDraw.Draw(m)
    for yy in range(ph.height):
        e = min(yy / 260, (ph.height - yy) / 260, 1); md.line((0, yy, ph.width, yy), fill=int(255 * max(0, e)))
    img.paste(ph, ((W - pw) // 2, 300 - int(30 * t / 4.6)), m)
    typed(img, "Ele partiu.", t, 0.5, 820, 92, CREAM, TB, align="center", width=W - 120)
    typed(img, "Mas a lição fica.", t, 1.6, 960, 92, GOLD, TB, align="center", width=W - 120)
    return img

@scene(5.0)
def s9(t):
    img = paper(t)
    y = typed(img, "Todos conseguem ler um pouco por dia.", t, 0.3, 680, 92)
    typed(img, "Poucos o fazem.", t, 2.4, y + 60, 110)
    return fade_in(img, t, 0, 0.35)

@scene(5.6)
def s10(t):
    img = paper(t); d = ImageDraw.Draw(img)
    typed(img, "Comece hoje.", t, 0.3, 560, 104, INK, TB, align="center")
    if t > 1.2:
        a = ease((t - 1.2) / 0.6)
        lw = 520; lg = logo_ink.resize((lw, int(lw * logo.height / logo.width)))
        al = lg.split()[3].point(lambda v: int(v * a)); lg.putalpha(al)
        img.paste(lg, ((W - lw) // 2, 780), lg)
    typed(img, "Leia. Regresse a si.", t, 2.0, 1230, 70, INK, TB, align="center")
    if t > 3.2:
        a = ease((t - 3.2) / 0.6)
        col = tuple(int(PAPER[k] + (GOLD[k] - PAPER[k]) * a) for k in range(3))
        d.text((W // 2, 1420), "Concorda? SIM ou NÃO", font=TB(56), fill=col, anchor="mm")
    return img

def main():
    out = R + "/posts/2026-12-02/reel_buffett_video.mp4"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    T0 = 0; marks = []
    for dur, fn in S:
        n = int(dur * FPS)
        for k in range(n):
            p.stdin.write(fn(k / FPS).tobytes())
        marks.append(T0); T0 += dur
    p.stdin.close(); p.wait()
    print("dur", T0, "scenes", marks)
    if os.environ.get("FRAMES"):
        pass

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:  # pré-visualizar frames: python3 reel_buffett.py idx:t ...
        for a in sys.argv[1:]:
            i, tt = a.split(":"); S[int(i)][1](float(tt)).resize((540, 960)).save(f"/tmp/pv_{i}.jpg")
    else:
        main()
