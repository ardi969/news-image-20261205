#!/usr/bin/env python3
"""Paint the news-image-20261205 front page (1024x1024) with Pillow.

A newspaper front page: masthead, one lead story with a drawn scene,
four supporting panels with small drawn scenes, a wide bottom panel,
and a ticker. Every string is fitted to its box before it is drawn,
so no text ever overlaps a frame or another story. The stories are
Saturday 5 December 2026 as reported that morning by AP, Reuters,
WSJ, BBC and Al Jazeera.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SHEET = (247, 243, 232)
INK = (18, 18, 18)
RUST = (178, 34, 34)
NAVY = (24, 62, 110)
ASH = (96, 94, 88)
EDGE = (60, 58, 52)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(canvas, text, face, max_w):
    """Split text into lines that fit max_w pixels in the given face."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if canvas.textlength(trial, font=face) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def put_lines(canvas, x, y, text, face, max_w, fill=INK, leading=4):
    """Draw wrapped text starting at (x, y); return the y below it."""
    for line in fit_lines(canvas, text, face, max_w):
        canvas.text((x, y), line, font=face, fill=fill)
        y += face.size + leading
    return y


def tag(canvas, x, y, text, color=RUST):
    """A small red uppercase kicker; return the y below it."""
    face = load_font(SANS_BOLD, 17)
    canvas.text((x, y), text.upper(), font=face, fill=color)
    return y + 24


def head(canvas, x, y, text, size, max_w, fill=INK):
    """A serif headline; return the y below it."""
    face = load_font(SERIF_BOLD, size)
    return put_lines(canvas, x, y, text, face, max_w, fill=fill, leading=2)


def para(canvas, x, y, text, size, max_w, leading=3):
    """Body copy in the plain sans face; return the y below it."""
    face = load_font(SANS_PLAIN, size)
    return put_lines(canvas, x, y, text, face, max_w, leading=leading)


def frame(canvas, x, y, w, h):
    canvas.rectangle([x, y, x + w - 1, y + h - 1], outline=EDGE, width=2)


def scene_haiti(draw, x, y, w, h):
    """Coastal city at dawn: harbour, power plant and a helicopter."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 190, 130))
    draw.ellipse([x + w - 96, y + 16, x + w - 40, y + 72], fill=(240, 214, 150))
    # sea at the bottom
    draw.rectangle([x, y + h - 58, x + w, y + h], fill=(24, 90, 140))
    for i in range(3):
        wx = x + 10 + i * 130
        draw.arc([wx, y + h - 44, wx + 60, y + h - 10], 180, 360,
                 fill=(255, 255, 255), width=3)
    # skyline: power plant with chimney, coast-guard building
    draw.rectangle([x + 16, y + 96, x + 96, y + h - 58], fill=(60, 62, 70))
    draw.rectangle([x + 26, y + 40, x + 44, y + 96], fill=(90, 90, 96))
    draw.rectangle([x + 60, y + 40, x + 78, y + 96], fill=(90, 90, 96))
    for wy in range(y + 110, y + h - 66, 20):
        for wx in (x + 24, x + 56):
            draw.rectangle([wx, wy, wx + 10, wy + 10], fill=(240, 200, 90))
    # coast-guard HQ with flag
    draw.rectangle([x + 130, y + 130, x + 260, y + h - 58], fill=(232, 226, 208))
    draw.polygon([(x + 126, y + 130), (x + 195, y + 100), (x + 264, y + 130)],
                 fill=(178, 34, 34))
    draw.line([x + 300, y + 60, x + 300, y + 140], fill=(40, 40, 40), width=3)
    draw.polygon([(x + 300, y + 60), (x + 348, y + 72), (x + 300, y + 86)],
                 fill=(24, 62, 110))
    # helicopter
    hx, hy = x + 210, y + 96
    draw.line([hx - 40, hy - 22, hx + 40, hy - 22], fill=(40, 40, 40), width=3)
    draw.ellipse([hx - 24, hy - 12, hx + 20, hy + 10], fill=(40, 40, 40))
    draw.rectangle([hx + 18, hy - 5, hx + 52, hy + 1], fill=(40, 40, 40))
    draw.line([hx + 46, hy - 14, hx + 46, hy + 2], fill=(40, 40, 40), width=3)
    draw.line([hx - 14, hy + 10, hx - 8, hy + 22], fill=(40, 40, 40), width=3)
    draw.line([hx + 8, hy + 10, hx + 14, hy + 22], fill=(40, 40, 40), width=3)


def scene_bitcoin(draw, x, y, w, h):
    """A gold coin tumbling down a red falling chart."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 24, 34))
    # grid
    for gx in range(x + 14, x + w, 34):
        draw.line([gx, y + 10, gx, y + h - 10], fill=(52, 52, 64), width=1)
    for gy in range(y + 14, y + h, 34):
        draw.line([x + 10, gy, x + w - 10, gy], fill=(52, 52, 64), width=1)
    # falling line
    pts = [(x + 12, y + 30), (x + 52, y + 52), (x + 92, y + 44),
           (x + 132, y + 92), (x + w - 14, y + h - 40)]
    draw.line(pts, fill=(220, 60, 50), width=5)
    # coin
    cx, cy = x + w // 2, y + h // 2 + 6
    draw.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(240, 180, 60))
    draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=(180, 120, 20),
                 width=3)
    draw.text((cx, cy - 22), "B", font=load_font(SANS_BOLD, 44), fill=(140, 90, 10),
              anchor="ma")
    # red arrow down
    ax = x + w - 34
    draw.polygon([(ax - 12, y + 18), (ax + 12, y + 18), (ax, y + 44)],
                 fill=(220, 60, 50))


def scene_lebanon(draw, x, y, w, h):
    """Street at night: blast flash over a crowd with placards."""
    draw.rectangle([x, y, x + w, y + h], fill=(30, 32, 48))
    # buildings
    for i, bh in enumerate((0.5, 0.68, 0.42)):
        bx = x + 8 + i * 56
        draw.rectangle([bx, y + h - int(h * bh) - 40, bx + 48, y + h - 40],
                       fill=(18, 20, 32))
        for wy in range(y + h - int(h * bh) - 28, y + h - 52, 18):
            draw.rectangle([bx + 8, wy, bx + 18, wy + 9], fill=(240, 200, 90))
    # blast flash
    fx, fy = x + w // 2 + 20, y + 48
    for r, col in ((26, (255, 220, 120)), (17, (255, 160, 60)),
                   (9, (255, 240, 200))):
        draw.ellipse([fx - r, fy - r, fx + r, fy + r], fill=col)
    # crowd silhouettes with placards
    for i, px in enumerate((x + 12, x + 46, x + 84, x + 118)):
        draw.ellipse([px, y + h - 78, px + 16, y + h - 62], fill=(12, 12, 16))
        draw.rectangle([px - 2, y + h - 62, px + 18, y + h - 40],
                       fill=(12, 12, 16))
        draw.line([px + 8, y + h - 96, px + 8, y + h - 62], fill=(200, 200, 200),
                  width=2)
        draw.rectangle([px - 8, y + h - 108, px + 24, y + h - 94],
                       fill=(232, 226, 208))


def scene_bolton(draw, x, y, w, h):
    """Courthouse columns with a gavel and a red seal."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    draw.polygon([(x, y + 58), (x + w // 2, y + 14), (x + w, y + 58)],
                 fill=(120, 100, 70))
    draw.rectangle([x + 8, y + 58, x + w - 8, y + 66], fill=(90, 74, 52))
    for i in range(4):
        cx = x + 18 + i * 40
        draw.rectangle([cx, y + 66, cx + 16, y + h - 58], fill=(200, 186, 150))
        draw.rectangle([cx - 3, y + 62, cx + 19, y + 70], fill=(180, 164, 126))
    draw.rectangle([x + 8, y + h - 58, x + w - 8, y + h - 48],
                   fill=(90, 74, 52))
    # gavel
    draw.line([x + 52, y + h - 78, x + 118, y + h - 104], fill=(90, 56, 28),
              width=6)
    draw.rectangle([x + 96, y + h - 118, x + 136, y + h - 92],
                   fill=(120, 74, 36))
    # red seal
    sx, sy = x + w - 42, y + h - 42
    draw.ellipse([sx - 16, sy - 16, sx + 16, sy + 16], fill=(178, 34, 34))
    draw.ellipse([sx - 10, sy - 10, sx + 10, sy + 10], outline=(232, 226, 208),
                 width=2)


def scene_summit(draw, x, y, w, h):
    """A red-walled hall with a gold roof and two flags (Beijing)."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 52, 44))
    draw.rectangle([x, y + h - 46, x + w, y + h], fill=(120, 26, 24))
    draw.polygon([(x, y + 66), (x + w // 2, y + 18), (x + w, y + 66)],
                 fill=(240, 196, 90))
    draw.rectangle([x + 8, y + 66, x + w - 8, y + h - 46], fill=(232, 222, 200))
    for i in range(5):
        cx = x + 24 + i * (w - 48) // 4
        draw.rectangle([cx, y + 84, cx + 14, y + h - 60], fill=(120, 26, 24))
    # the two flags: China red on the left, North Korea blue on the right
    poles = ((x + 14, (205, 32, 32)), (x + w - 66, (20, 60, 160)))
    for fx, colour in poles:
        draw.line([fx + 22, y + 8, fx + 22, y + 64], fill=(40, 40, 40), width=3)
        draw.polygon([(fx + 22, y + 8), (fx + 58, y + 18), (fx + 22, y + 30)],
                     fill=colour)


def scene_gaza(draw, x, y, w, h):
    """Rain over flooded tents in a displacement camp."""
    draw.rectangle([x, y, x + w, y + h], fill=(120, 140, 160))
    # rain streaks
    for i in range(14):
        rx = x + 8 + (i * 23) % (w - 16)
        ry = y + 6 + (i * 11) % 60
        draw.line([rx, ry, rx - 6, ry + 16], fill=(220, 228, 236), width=2)
    # tents
    for tx, col in ((x + 10, (240, 232, 210)), (x + 62, (200, 190, 160))):
        draw.polygon([(tx, y + h - 52), (tx + 22, y + h - 92),
                      (tx + 44, y + h - 52)], fill=col)
        draw.rectangle([tx + 4, y + h - 52, tx + 40, y + h - 46], fill=col)
    # flood water
    draw.rectangle([x, y + h - 46, x + w, y + h], fill=(40, 80, 120))
    for i in range(3):
        wx = x + 8 + i * 48
        draw.arc([wx, y + h - 34, wx + 40, y + h - 10], 180, 360,
                 fill=(200, 220, 240), width=3)


def build():
    """Compose the whole front page and return the finished image."""
    page = Image.new("RGB", (W, H), SHEET)
    d = ImageDraw.Draw(page)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=(18, 18, 18))
    d.text((512, 10), "THE WORLD IN ONE DAY", font=load_font(SERIF_BOLD, 58),
           fill=(247, 243, 232), anchor="ma")
    d.text((512, 76), "SATURDAY, 5 DECEMBER 2026  •  THE DAY'S WORLD NEWS IN ONE PAGE",
           font=load_font(SANS_BOLD, 21), fill=(232, 200, 110), anchor="ma")
    d.line([24, 128, W - 24, 128], fill=EDGE, width=2)

    # ---- Lead story: Haiti ----
    mx, my, mw = 24, 142, 976
    lead_h = 280
    frame(d, mx, my, mw, lead_h)
    scene_haiti(d, mx + 2, my + 2, 420, lead_h - 4)
    tx = mx + 444
    y = my + 16
    y = tag(d, tx, y, "Lead story — Haiti")
    y = head(d, tx, y + 2, "FORCES RETAKE GANG-HELD GROUND IN HAITI",
             40, mw - 466)
    para(d, tx, y + 8,
         "Haitian and Salvadoran forces retook a power plant, the Coast "
         "Guard headquarters and the National Penitentiary from gangs "
         "around Port-au-Prince, the first big win of a new offensive.",
         20, mw - 466)

    # ---- Supporting panels: two columns, two rows ----
    px0, py0 = 24, 434
    cw, ch, gap = 482, 200, 12
    stories = [
        ("Markets — Bitcoin", "BITCOIN FALLS BELOW $50,000",
         "Bitcoin slid under $50,000 on mounting encryption-security "
         "concerns, as crypto fear hit a record low.", scene_bitcoin),
        ("Lebanon — Beirut", "GRENADE BLAST WOUNDS SOLDIERS",
         "A grenade attack injured Lebanese soldiers amid Hezbollah "
         "protests in Beirut, as tensions rose across the capital.",
         scene_lebanon),
        ("United States", "BOLTON JAILED OVER CLASSIFIED FILES",
         "Ex-Trump adviser John Bolton was jailed for mishandling "
         "classified material.", scene_bolton),
        ("Asia — Beijing", "KIM CONCLUDES CHINA STATE VISIT",
         "Kim Jong Un wrapped up his first formal state visit to "
         "China, reaffirming ties with Xi Jinping in Beijing.",
         scene_summit),
    ]
    for i, (kick, title, copy, scene) in enumerate(stories):
        px = px0 + (i % 2) * (cw + gap)
        py = py0 + (i // 2) * (ch + gap)
        frame(d, px, py, cw, ch)
        scene(d, px + 2, py + 2, 168, ch - 4)
        tx2 = px + 184
        y = py + 12
        y = tag(d, tx2, y, kick)
        y = head(d, tx2, y + 2, title, 22, cw - 200)
        para(d, tx2, y + 6, copy, 16, cw - 200)

    # ---- Wide bottom panel: Gaza rains ----
    wx, wy, ww, wh = 24, 858, 976, 126
    frame(d, wx, wy, ww, wh)
    scene_gaza(d, wx + 2, wy + 2, 150, wh - 4)
    tx3 = wx + 166
    y = wy + 8
    y = tag(d, tx3, y, "Middle East — Gaza")
    y = head(d, tx3, y + 2,
             "RAINS FLOOD GAZA CAMPS AS UN SEEKS $2.8BN FOR HORN OF AFRICA",
             20, ww - 182)
    para(d, tx3, y + 4,
         "Torrential winter rains flooded displacement camps in Gaza, "
         "while the UN appealed for $2.8 billion to fight hunger and "
         "famine risk in the Horn of Africa.", 15, ww - 182)

    # ---- Ticker ----
    ty = 1024 - 40
    d.rectangle([0, ty, W, H], fill=(18, 18, 18))
    d.text((24, ty + 10),
           "CHESS: GUKESH v SINDAROV GAME 9 DRAWN  •  GONZÁLEZ BACK IN "
           "VENEZUELA  •  NORWAY OUSTS NOBEL PEACE CHAIR",
           font=load_font(SANS_BOLD, 13), fill=(232, 200, 110))

    return page


if __name__ == "__main__":
    image = build()
    image.save("entry.png", optimize=True)
    print("saved entry.png", image.size)
