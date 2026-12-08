"""Reels EXPLICATIVOS minimalistas (Yuri, 04/12/2026).
Abre com a imagem real do livro + gancho a escrever-se; depois páginas brancas/papel onde o texto se escreve
(com som de teclado subtil) e é ANOTADO como num livro: sublinhar, marcador, círculo à mão. Fecha com a capa.
Sem cara de IA: traços à mão (irregulares), poucas cores (tinta azul Nostos, marcador amarelo, caneta vermelha).

Uso: python3 engine/explica.py spec.json
spec = {"out": "posts/AAAA-MM-DD", "name": "reel_meio", "music": "sons/som_06_11_livros.m4a", "music_start": 0,
  "scenes": [
    {"kind": "photo", "src": "fotos/livros/x_anuncio.jpg", "crop": [x0,y0,x1,y1], "dur": 3.5,
     "hook": "Você diz sim a tudo.\\nE não faz nada bem."},
    {"kind": "clip", "src": "fotos/videos/x.mp4", "start": 2, "dur": 3.5, "hook": "..."},
    {"kind": "note", "dur": 5.5, "kicker": "1.", "text": "Menos, porém melhor.", "size": 96,
     "marks": [{"words": ["melhor."], "type": "circle"}, {"words": ["Menos,"], "type": "underline"}],
     "sub": "texto pequeno opcional"},
    {"kind": "cover", "slug": "essencialismo", "dur": 4.5, "title": "Essencialismo", "author": "Greg McKeown",
     "cta": "Leia. Regresse a si.", "question": "Diz sim a tudo? SIM ou NÃO"}
  ]}
"""
import json, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(R, "engine", "fonts")
W, H, FPS = 1080, 1920, 30
PAPER = (250, 247, 240)
INK = (16, 22, 44)
BLUE = (12, 24, 64)       # caneta azul muito escuro
RED = (12, 24, 64)        # (sem vermelho/laranja – Yuri 04/12) caneta azul muito escura
MARK = (247, 222, 92)     # marcador amarelo
GREY = (70, 72, 80)
_FONT = {"name": "courier"}
from functools import lru_cache
@lru_cache(maxsize=64)
def _mont(size, var):
    f = ImageFont.truetype(os.path.join(FD, "Montserrat-VF.ttf"), size); f.set_variation_by_name(var); return f
def TB(s):
    if _FONT["name"] == "montserrat": return _mont(s, "Bold")
    return ImageFont.truetype(os.path.join(FD, "CourierPrime-Bold.ttf"), s)
def TR(s):
    if _FONT["name"] == "montserrat": return _mont(s, "Medium")
    return ImageFont.truetype(os.path.join(FD, "CourierPrime-Regular.ttf"), s)
CPS = 17
WPS = 3.2   # palavras/s no modo "words"
M = 96


def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def layout(d, text, f, width):
    """Devolve linhas como listas de (palavra, x, y_rel) e a altura de linha."""
    lines, y, lh = [], 0, int(f.size * 1.28)
    sp = d.textlength(" ", font=f)
    for para in text.split("\n"):
        x, cur = 0, []
        for w in para.split():
            tw = d.textlength(w, font=f)
            if cur and x + tw > width:
                lines.append(cur); cur, x = [], 0; y += lh
            cur.append((w, x, y, tw)); x += tw + sp
        lines.append(cur); y += lh
    return [w for ln in lines for w in ln], y


def wobble(seed, n=6):
    r = random.Random(seed)
    ph = [r.uniform(0, 6.28) for _ in range(n)]
    return lambda u, amp: amp * sum(math.sin(u * (k + 1) * 3.1 + ph[k]) / (k + 1) for k in range(n)) / 2


def draw_mark(layer_under, layer_over, kind, box, p, seed, color=None):
    """box = (x0,y0,x1,y1) da palavra; p = progresso 0..1."""
    if p <= 0: return
    x0, y0, x1, y1 = box
    wb = wobble(seed)
    if kind == "highlight":
        d = ImageDraw.Draw(layer_under, "RGBA")
        xe = x0 - 8 + (x1 - x0 + 16) * ease(p)
        top, bot = y0 + (y1 - y0) * 0.18, y1 + 4
        pts = [(x0 - 8, top + wb(0, 4))]
        steps = 24
        for k in range(steps + 1):
            u = k / steps; x = x0 - 8 + (xe - x0 + 8) * u
            pts.append((x, top + wb(u, 5)))
        for k in range(steps, -1, -1):
            u = k / steps; x = x0 - 8 + (xe - x0 + 8) * u
            pts.append((x, bot + wb(u + 3, 5)))
        d.polygon(pts, fill=(color or MARK) + (150,))
    elif kind == "underline":
        d = ImageDraw.Draw(layer_over, "RGBA")
        n = 40; pts = []
        for k in range(int(n * ease(p)) + 1):
            u = k / n
            pts.append((x0 - 6 + (x1 - x0 + 18) * u, y1 + 10 + wb(u, 6) + 4 * u))
        if len(pts) > 1: d.line(pts, fill=(color or BLUE) + (235,), width=7, joint="curve")
    elif kind == "double":
        for j, off in enumerate((10, 24)):
            pj = max(0, min(1, p * 2 - j))
            d = ImageDraw.Draw(layer_over, "RGBA"); n = 40; pts = []
            for k in range(int(n * ease(pj)) + 1):
                u = k / n
                pts.append((x0 - 4 + (x1 - x0 + 10) * u, y1 + off + wobble(seed + j)(u, 5)))
            if len(pts) > 1: d.line(pts, fill=(color or BLUE) + (230,), width=6, joint="curve")
    elif kind == "circle":
        d = ImageDraw.Draw(layer_over, "RGBA")
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 4
        rx, ry = (x1 - x0) / 2 + 30, (y1 - y0) / 2 + 22
        a0 = -2.4; turn = 2 * math.pi * 1.08
        n = 70; pts = []
        for k in range(int(n * ease(p)) + 1):
            u = k / n; a = a0 + turn * u
            j = 1 + wb(u, 0.06) + 0.05 * u
            pts.append((cx + rx * j * math.cos(a), cy + ry * j * math.sin(a)))
        if len(pts) > 1: d.line(pts, fill=(color or RED) + (230,), width=7, joint="curve")
    elif kind == "box":
        d = ImageDraw.Draw(layer_over, "RGBA")
        corners = [(x0 - 18, y0 - 6), (x1 + 18, y0 - 10), (x1 + 22, y1 + 12), (x0 - 14, y1 + 16), (x0 - 18, y0 - 2)]
        tot = len(corners) - 1; q = ease(p) * tot; pts = [corners[0]]
        for i in range(tot):
            if q <= i: break
            f = min(1, q - i); a, b = corners[i], corners[i + 1]
            pts.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
        if len(pts) > 1: d.line(pts, fill=(color or RED) + (225,), width=6, joint="curve")


class Clicks(list):
    pass


def note_frame(sc, t, clicks, t0):
    img = Image.new("RGBA", (W, H), PAPER + (255,))
    under = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    size = sc.get("size", 92); f = TB(size)
    words, th = layout(d, sc["text"], f, W - 2 * M)
    kick_h = 0
    if sc.get("kicker"):
        kick_h = 130
    sub_h = 0
    if sc.get("sub"):
        sw, sh = layout(d, sc["sub"], TR(50), W - 2 * M); sub_h = sh + 50
    top = (H - (kick_h + th + sub_h)) // 2 - 40 + int(24 * (1 - ease(t / 0.8)))
    # kicker (número à mão)
    if sc.get("kicker"):
        a = ease((t - 0.05) / 0.3)
        d.text((M, top), sc["kicker"], font=TB(sc.get("kicker_size", 64)), fill=RED + (int(255 * a),))
    y0 = top + kick_h
    start = sc.get("type_start", 0.25)
    words_mode = sc.get("reveal", "type") == "words"
    n = int(max(0, t - start) * CPS)
    shown = 0; boxes = {}
    for i, (w, x, y, tw) in enumerate(words):
        if words_mode:
            a = ease((t - start - i / WPS) / 0.18)
            if a > 0:
                d.text((M + x, y0 + y + int(8 * (1 - a))), w, font=f, fill=INK + (int(255 * a),))
            boxes.setdefault(w, []).append((M + x, y0 + y + size * 0.08, M + x + tw, y0 + y + size * 0.98))
            continue
        k = max(0, min(len(w), n - shown)); shown += len(w) + 1
        if k:
            d.text((M + x, y0 + y), w[:k], font=f, fill=INK)
        boxes.setdefault(w, []).append((M + x, y0 + y + size * 0.08, M + x + tw, y0 + y + size * 0.98))
        if 0 < k < len(w) or (k == len(w) and n - shown == -1):
            pass
    total_chars = sum(len(w) + 1 for w, *_ in words)
    t_typed = start + (len(words) / WPS + 0.2 if words_mode else total_chars / CPS)
    # cursor
    if not words_mode and t < t_typed + 0.6 and int(t * 2.4) % 2 == 0:
        shown = 0; cx, cy = M, y0
        for (w, x, y, tw) in words:
            if n <= shown + len(w):
                k = max(0, n - shown); cx = M + x + d.textlength(w[:k], font=f) + 4; cy = y0 + y; break
            shown += len(w) + 1
            cx, cy = M + x + tw + 4, y0 + y
        d.rectangle((cx, cy + size * 0.12, cx + 6, cy + size), fill=INK)
    # subtítulo
    if sc.get("sub"):
        ts = t_typed + 0.2
        if t > ts:
            a = ease((t - ts) / 0.5)
            sw, _ = layout(d, sc["sub"], TR(50), W - 2 * M)
            for (w, x, y, tw) in sw:
                d.text((M + x, y0 + th + 40 + y), w, font=TR(50), fill=GREY + (int(255 * a),))
    # anotações depois de escrever
    tm = t_typed + 0.15
    for j, mk in enumerate(sc.get("marks", [])):
        dur = 0.7 if mk["type"] != "highlight" else 0.5
        p = (t - tm - j * 0.55) / dur
        for w in mk["words"]:
            for bx in boxes.get(w, [])[:1]:
                draw_mark(under, over, mk["type"], bx, p, hash(w) % 1000 + j, tuple(mk["color"]) if mk.get("color") else None)
    img.alpha_composite(under); img.alpha_composite(txt); img.alpha_composite(over)
    return img.convert("RGB"), start, (0 if words_mode else total_chars)


def type_white(img, text, t, start, y, size=84, shadow=True, align="center", mode="type"):
    d = ImageDraw.Draw(img); f = TB(size)
    words, th = layout(d, text, f, W - 2 * M)
    if mode == "words":
        rows = {}
        for (w, x, yy, tw) in words: rows[yy] = max(rows.get(yy, 0), x + tw)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for i, (w, x, yy, tw) in enumerate(words):
            a = ease((t - start - i / WPS) / 0.18)
            if a <= 0: continue
            ox = (W - rows[yy]) / 2 if align == "center" else M
            ld.text((ox + x + 3, y + yy + 3), w, font=f, fill=(0, 0, 0, int(200 * a)))
            ld.text((ox + x, y + yy), w, font=f, fill=(255, 255, 255, int(255 * a)))
        img.paste(lay, (0, 0), lay)
        return 0
    n = int(max(0, t - start) * CPS); shown = 0
    # largura por linha para centrar
    rows = {}
    for (w, x, yy, tw) in words: rows[yy] = max(rows.get(yy, 0), x + tw)
    for (w, x, yy, tw) in words:
        k = max(0, min(len(w), n - shown)); shown += len(w) + 1
        if not k: continue
        ox = (W - rows[yy]) / 2 if align == "center" else M
        if shadow:
            for dx, dy in ((3, 3), (2, 2)):
                d.text((ox + x + dx, y + yy + dy), w[:k], font=f, fill=(0, 0, 0))
        d.text((ox + x, y + yy), w[:k], font=f, fill=(255, 255, 255))
    return sum(len(w) + 1 for w, *_ in words)


def photo_frame(sc, t, src_img):
    dur = sc["dur"]
    if sc.get("fit") == "contain":
        z = 1.0 + 0.05 * t / dur
        bg = src_img.resize((W, int(W * src_img.height / src_img.width)))
        bg = bg.resize((int(H * bg.width / bg.height), H)) if bg.height < H else bg
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
        img = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(28))).enhance(0.7)
        fw = int(W * 0.86 * z); fh = int(fw * src_img.height / src_img.width)
        if fh > H * 0.54 * z: fh = int(H * 0.54 * z); fw = int(fh * src_img.width / src_img.height)
        fg = src_img.resize((fw, fh))
        cx, cy = (W - fw) // 2, int(H * 0.6) - fh // 2
        shd = Image.new("L", (W, H), 0); ImageDraw.Draw(shd).rectangle((cx + 12, cy + 22, cx + fw + 12, cy + fh + 22), fill=120)
        img = Image.composite(Image.new("RGB", (W, H)), img, shd.filter(ImageFilter.GaussianBlur(24)))
        img.paste(fg, (cx, cy))
        n = type_white(img, sc.get("hook", ""), t, sc.get("type_start", -0.5), sc.get("hook_y", 200), sc.get("hook_size", 76), mode=sc.get("reveal", "type"))
        return img, 0.0, n
    z = 1.0 + 0.07 * t / dur
    iw = int(W * z); ih = int(iw * src_img.height / src_img.width)
    if ih < H * z:
        ih = int(H * z); iw = int(ih * src_img.width / src_img.height)
    im = src_img.resize((iw, ih))
    img = Image.new("RGB", (W, H))
    img.paste(im, ((W - iw) // 2, (H - ih) // 2))
    # escurecer o topo para o gancho
    g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
    for yy in range(760): gd.line((0, yy, W, yy), fill=int(170 * (1 - yy / 760) ** 1.3))
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, g)
    n = type_white(img, sc.get("hook", ""), t, 0.0, sc.get("hook_y", 230), sc.get("hook_size", 84))
    return img, 0.0, n


def cover_frame(sc, t):
    img = Image.new("RGBA", (W, H), PAPER + (255,))
    cv = Image.open(os.path.join(R, "fotos/livros/capas", sc["slug"] + ".png")).convert("RGBA")
    cw = 560; ch = int(cw * cv.height / cv.width)
    s = 0.92 + 0.08 * ease(t / 0.8)
    cw2, ch2 = int(cw * s), int(ch * s)
    cv2 = cv.resize((cw2, ch2))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    x, y = (W - cw2) // 2, 300 + (ch - ch2) // 2
    sd.rectangle((x + 14, y + 24, x + cw2 + 14, y + ch2 + 24), fill=(0, 0, 0, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    img.alpha_composite(sh); img.alpha_composite(cv2, (x, y))
    d = ImageDraw.Draw(img)
    yb = 300 + ch + 70
    n = 0
    tx = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tx)
    line = f'{sc.get("title","")} · {sc.get("author","")}'
    k = int(max(0, t - 0.5) * CPS); n = len(line)
    s1 = line[:k]
    fs = 48
    while fs > 32 and td.textlength(line, font=TB(fs)) > W - 2 * M + 60: fs -= 2
    td.text((W // 2 - td.textlength(line, font=TB(fs)) / 2, yb), s1, font=TB(fs), fill=INK)
    if t > 0.5 + n / CPS + 0.2:
        a = ease((t - 0.5 - n / CPS - 0.2) / 0.5)
        td.text((W // 2, yb + 120), sc.get("cta", "Leia. Regresse a si."), font=TB(60), fill=BLUE + (int(255 * a),), anchor="mm")
        if sc.get("question"):
            td.text((W // 2, yb + 220), sc["question"], font=TR(48), fill=INK + (int(255 * a),), anchor="mm")
    img.alpha_composite(tx)
    return img.convert("RGB"), 0.5, n


def click_bank(sr=44100):
    """Cliques de teclado subtis (ruído curto filtrado, variável)."""
    rnd = np.random.default_rng(7); bank = []
    for i in range(8):
        n = int(sr * 0.035)
        t = np.arange(n) / sr
        noise = rnd.normal(0, 1, n)
        env = np.exp(-t * rnd.uniform(160, 260))
        thump = np.sin(2 * np.pi * rnd.uniform(140, 220) * t) * np.exp(-t * 90) * 0.6
        x = (noise * env * 0.5 + thump)
        # passa-alto simples
        x = np.append(x[0], x[1:] - 0.85 * x[:-1])
        bank.append(x / (np.abs(x).max() + 1e-9))
    return bank


def main(path):
    spec = json.load(open(path))
    _FONT["name"] = spec.get("font", "courier")
    out = os.path.join(R, spec["out"]); os.makedirs(out, exist_ok=True)
    name = spec["name"]
    vtmp = os.path.join(out, name + "_v.mp4")
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", vtmp], stdin=subprocess.PIPE)
    T0 = 0.0; click_times = []; mark_times = []
    for sc in spec["scenes"]:
        if sc.get("dur", "auto") == "auto":
            chars = len(sc.get("text", sc.get("hook", ""))) + len(sc.get("sub", "")) * 0.3
            sc["dur"] = round(max(3.2, sc.get("type_start", 0.25) + chars / CPS + 0.55 * len(sc.get("marks", [])) + 2.0), 2)
        dur = sc["dur"]; nfr = int(dur * FPS)
        src = None
        if sc["kind"] == "photo":
            src = Image.open(os.path.join(R, sc["src"])).convert("RGB")
            if sc.get("crop"): src = src.crop(tuple(sc["crop"]))
        if sc.get("cover_png"):
            src = Image.open(os.path.join(R, "fotos/livros/capas", sc["cover_png"] + ".png")).convert("RGB")
            src = ImageEnhance.Contrast(src).enhance(1.05)
        frames_dir = None
        if sc["kind"] == "clip":
            frames_dir = f"/tmp/explica_clip_{abs(hash(sc['src']))}"
            os.makedirs(frames_dir, exist_ok=True)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(sc.get("start", 0)), "-t", str(dur),
                            "-i", os.path.join(R, sc["src"]), "-vf",
                            f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                            "-q:v", "3", f"{frames_dir}/f_%04d.jpg"], check=True)
        info = None
        for k in range(nfr):
            t = k / FPS
            if sc["kind"] == "note":
                fr, st, nch = note_frame(sc, t, None, T0)
            elif sc["kind"] == "photo":
                fr, st, nch = photo_frame(sc, t, src)
            elif sc["kind"] == "clip":
                fp = f"{frames_dir}/f_{min(k + 1, len(os.listdir(frames_dir))):04d}.jpg"
                im = ImageEnhance.Brightness(Image.open(fp).convert("RGB")).enhance(0.78)
                g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
                for yy in range(760): gd.line((0, yy, W, yy), fill=int(170 * (1 - yy / 760) ** 1.3))
                im = Image.composite(Image.new("RGB", (W, H)), im, g)
                nch = type_white(im, sc.get("hook", ""), t, 0.0, sc.get("hook_y", 230), sc.get("hook_size", 84)); st = 0.0
                fr = im
            else:
                fr, st, nch = cover_frame(sc, t)
            # fade curto de entrada
            if t < 0.18 and T0 > 0:
                fr = Image.blend(Image.new("RGB", (W, H), PAPER if sc["kind"] in ("note", "cover") else (0, 0, 0)), fr, t / 0.18)
            if T0 == 0 and k == 0: first_frame = fr.copy()
            last_frame = fr
            p.stdin.write(fr.tobytes())
            info = (st, nch)
        st, nch = info
        for c in range(nch):
            tc = T0 + st + c / CPS
            if tc < T0 + dur: click_times.append(tc)
        if sc["kind"] == "note":
            t_typed = sc.get("type_start", 0.25) + nch / CPS
            for j, mk in enumerate(sc.get("marks", [])):
                mark_times.append(T0 + t_typed + 0.15 + j * 0.55)
        T0 += dur
    if spec.get("loop"):
        # vídeo "infinito": o último frame dissolve-se no 1.º, para o recomeço não se notar
        LX = spec.get("loop_xfade", 0.6); nx = int(LX * FPS)
        for k in range(nx):
            p.stdin.write(Image.blend(last_frame, first_frame, ease((k + 1) / nx)).tobytes())
        T0 += nx / FPS
    p.stdin.close(); p.wait()
    # ---- áudio: música + (opcional) teclado REAL gravado (sons/sfx/teclado*.m4a) só durante a digitação.
    # Nada de cliques sintéticos nem "whoosh"/vento (Yuri 04/12: "parece cera… som não bate").
    import wave
    sr = 44100; N = int(T0 * sr) + sr
    fx = np.zeros(N)
    kb = spec.get("typing_sound")
    if kb and os.path.exists(os.path.join(R, kb)) and click_times:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(R, kb), "-f", "s16le", "-ac", "1",
                              "-ar", str(sr), "-"], capture_output=True, check=True).stdout
        kbs = np.frombuffer(raw, np.int16).astype(np.float32) / 32768 * spec.get("typing_vol", 0.6)
        # janelas contínuas de digitação
        wins = []; ct = sorted(click_times); s0 = ct[0]; prev = ct[0]
        for tc in ct[1:]:
            if tc - prev > 0.3: wins.append((s0, prev + 0.08)); s0 = tc
            prev = tc
        wins.append((s0, prev + 0.08))
        off = 0
        for (ws, we) in wins:
            n = int((we - ws) * sr); seg = np.resize(kbs[off:], n) if len(kbs) > off else np.resize(kbs, n)
            fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.03 * sr)); seg = seg * fade
            a0 = int(ws * sr); fx[a0:a0 + n] += seg[: max(0, N - a0)]
            off = (off + n) % max(1, len(kbs) - sr)
    fxw = os.path.join(out, name + "_fx.wav")
    with wave.open(fxw, "wb") as wv:
        wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr)
        wv.writeframes((np.clip(fx, -1, 1) * 32767).astype(np.int16).tobytes())
    mus = os.path.join(R, spec["music"])
    final = os.path.join(out, name + ".mp4")
    vol = spec.get("music_vol", 0.55)
    ms = spec.get("music_start", 0)
    if spec.get("loop"):
        # música: o fim cruza com o que vem ANTES do início, para o loop soar contínuo
        X = 0.8; ms = max(ms, X)
        rawm = subprocess.run(["ffmpeg", "-loglevel", "error", "-stream_loop", "-1", "-ss", str(ms - X), "-t", str(T0 + X),
                               "-i", mus, "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
        m = np.frombuffer(rawm, np.float32).reshape(-1, 2).copy()
        nX = int(X * sr); body = m[nX:nX + int(T0 * sr)].copy(); pre = m[:nX]
        if len(body) >= nX:
            ramp = np.linspace(0, 1, nX)[:, None]
            body[-nX:] = body[-nX:] * (1 - ramp) + pre * ramp
        body *= vol
        fxa = np.resize(fx, len(body))[:, None]
        mix = np.clip(body + fxa, -1, 1)
        aw = os.path.join(out, name + "_a.wav")
        with wave.open(aw, "wb") as wv:
            wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(sr)
            wv.writeframes((mix * 32767).astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", vtmp, "-i", aw, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final], check=True)
        os.remove(aw)
    else:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", vtmp, "-stream_loop", "-1", "-ss", str(ms),
                        "-i", mus, "-i", fxw, "-filter_complex",
                        f"[1:a]atrim=0:{T0},afade=t=in:d=0.8,afade=t=out:st={T0-2}:d=2,volume={vol}[m];"
                        f"[2:a]atrim=0:{T0},volume=1.0[f];[m][f]amix=inputs=2:normalize=0:duration=first[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", final], check=True)
    os.remove(vtmp); os.remove(fxw)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "1.2", "-i", final, "-frames:v", "1", "-q:v", "2",
                    os.path.join(out, name + "_capa.jpg")], check=True)
    print(json.dumps({"video": final, "dur": T0}))


if __name__ == "__main__":
    main(sys.argv[1])
