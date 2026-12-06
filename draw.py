"""Draw the 6 December 2026 broadsheet: THE DAILY GLOBE, 1024x1024.

All artwork is code-drawn with Pillow. No external images, no network,
no randomness, no clock reads: the same run always writes the same bytes.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

PAPER = (247, 243, 234)
INK = (18, 18, 18)
BLACK = (0, 0, 0)
RED = (178, 34, 28)
BLUE = (28, 62, 120)
GOLD = (198, 148, 42)
GREY = (96, 92, 84)
RULE = (180, 172, 156)
LAND = (206, 196, 168)
SEA = (214, 228, 232)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit within width px."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left", width=None):
    """Draw lines; returns y just below the last line."""
    if leading is None:
        leading = fnt.size + 3
    for line in lines:
        if align == "center" and width is not None:
            draw.text((x + (width - draw.textlength(line, font=fnt)) / 2, y), line,
                      font=fnt, fill=fill)
        else:
            draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, color=RULE, width=1):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- icons
def icon(draw, cx, cy, kind, color=RED):
    """Small 22x22 glyph centred at (cx, cy)."""
    s = 10
    if kind == "flame":
        draw.polygon([(cx, cy - s), (cx + 6, cy - 1), (cx + 8, cy + 5),
                      (cx + 3, cy + s), (cx - 3, cy + s), (cx - 8, cy + 5),
                      (cx - 6, cy - 1)], fill=color)
        draw.ellipse([cx - 3, cy - 1, cx + 3, cy + 6], fill=GOLD)
    elif kind == "crosshair":
        draw.ellipse([cx - s, cy - s, cx + s, cy + s], outline=color, width=2)
        draw.line([(cx - s - 3, cy), (cx + s + 3, cy)], fill=color, width=2)
        draw.line([(cx, cy - s - 3), (cx, cy + s + 3)], fill=color, width=2)
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=color)
    elif kind == "eye":
        draw.ellipse([cx - s, cy - 5, cx + s, cy + 5], outline=color, width=2)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)
    elif kind == "rocket":
        draw.polygon([(cx, cy - s), (cx + 5, cy + 2), (cx + 3, cy + s),
                      (cx - 3, cy + s), (cx - 5, cy + 2)], fill=color)
        draw.polygon([(cx - 4, cy + 4), (cx - 8, cy + s), (cx - 2, cy + 6)], fill=color)
        draw.polygon([(cx + 4, cy + 4), (cx + 8, cy + s), (cx + 2, cy + 6)], fill=color)
        draw.polygon([(cx - 2, cy + s), (cx, cy + s + 5), (cx + 2, cy + s)], fill=GOLD)
    elif kind == "ship":
        draw.polygon([(cx - s, cy + 2), (cx + s, cy + 2), (cx + 6, cy + s),
                      (cx - 6, cy + s)], fill=color)
        draw.line([(cx, cy - s), (cx, cy + 2)], fill=color, width=2)
        draw.polygon([(cx, cy - s), (cx + 7, cy - 2), (cx, cy - 2)], fill=BLUE)
    elif kind == "plane":
        draw.polygon([(cx - s, cy), (cx - 2, cy - 3), (cx + s, cy - 1),
                      (cx + 2, cy + 2), (cx - 4, cy + 4)], fill=color)
        draw.polygon([(cx - 2, cy - 3), (cx + 1, cy - s), (cx + 4, cy - 2)], fill=color)
    elif kind == "tanker":
        draw.polygon([(cx - s, cy), (cx + s, cy), (cx + s, cy + 4),
                      (cx - s, cy + 4)], fill=color)
        draw.rectangle([cx - 6, cy - 7, cx - 2, cy], fill=color)
        draw.ellipse([cx - 3, cy + 6, cx + 3, cy + 9], fill=INK)
    elif kind == "megaphone":
        draw.polygon([(cx - s, cy - 3), (cx + 2, cy - 7), (cx + 2, cy + 7),
                      (cx - s, cy + 3)], fill=color)
        draw.polygon([(cx + 2, cy - 7), (cx + s, cy - 10), (cx + s, cy + 10),
                      (cx + 2, cy + 7)], fill=color)
    elif kind == "atom":
        for r in (8, 8, 8):
            pass
        draw.ellipse([cx - 8, cy - 4, cx + 8, cy + 4], outline=color, width=2)
        draw.ellipse([cx - 4, cy - 8, cx + 4, cy + 8], outline=color, width=2)
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=color)
    elif kind == "bolt":
        draw.polygon([(cx + 2, cy - s), (cx - 5, cy + 1), (cx - 1, cy + 1),
                      (cx - 2, cy + s), (cx + 5, cy - 1), (cx + 1, cy - 1)],
                     fill=color)
    elif kind == "drone":
        draw.rectangle([cx - 5, cy - 4, cx + 5, cy + 4], fill=color)
        for dx, dy in ((-8, -6), (8, -6), (-8, 6), (8, 6)):
            draw.ellipse([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3],
                         outline=color, width=2)
    elif kind == "shield":
        draw.polygon([(cx, cy - s), (cx + 8, cy - 6), (cx + 8, cy + 2),
                      (cx, cy + s), (cx - 8, cy + 2), (cx - 8, cy - 6)],
                     outline=color, width=2)
        draw.line([(cx - 4, cy), (cx - 1, cy + 4), (cx + 5, cy - 4)], fill=color, width=2)
    elif kind == "house":
        draw.polygon([(cx - s, cy), (cx, cy - s), (cx + s, cy)], fill=color)
        draw.rectangle([cx - 7, cy, cx + 7, cy + s], outline=color, width=2)
    elif kind == "ballot":
        draw.rectangle([cx - s, cy - 7, cx + s, cy + s], outline=color, width=2)
        draw.line([(cx - 6, cy + 1), (cx - 2, cy + 5), (cx + 7, cy - 5)],
                  fill=color, width=2)
    elif kind == "gavel":
        draw.line([(cx - 8, cy + 8), (cx + 8, cy - 8)], fill=color, width=3)
        draw.rectangle([cx - 4, cy - 9, cx + 6, cy - 3], fill=color)
        draw.line([(cx - 8, cy + 8), (cx - 2, cy + 8)], fill=color, width=3)
    elif kind == "flag":
        draw.line([(cx - 6, cy - s), (cx - 6, cy + s)], fill=color, width=2)
        draw.polygon([(cx - 6, cy - s), (cx + 8, cy - s + 3), (cx - 6, cy - s + 6)],
                     fill=color)
    elif kind == "crown":
        draw.polygon([(cx - 8, cy + 6), (cx - 8, cy - 4), (cx - 4, cy),
                      (cx, cy - 7), (cx + 4, cy), (cx + 8, cy - 4),
                      (cx + 8, cy + 6)], fill=color)
    elif kind == "trophy":
        draw.polygon([(cx - 5, cy - s), (cx + 5, cy - s), (cx + 3, cy + 2),
                      (cx - 3, cy + 2)], fill=color)
        draw.line([(cx, cy + 2), (cx, cy + 7)], fill=color, width=2)
        draw.line([(cx - 4, cy + 7), (cx + 4, cy + 7)], fill=color, width=2)
    elif kind == "star":
        pts = []
        import math
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            r = s if i % 2 == 0 else 4
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        draw.polygon(pts, fill=color)
    else:  # dot
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)


# ---------------------------------------------------------------- lead art
def lead_fort(draw, x, y, w, h):
    """Dawn over a fort: firing-squad story."""
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(a + (b - a) * t) for a, b in zip((252, 214, 150), (214, 120, 70)))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)
    draw.ellipse([x + w - 62, y + 8, x + w - 22, y + 48], fill=(255, 236, 180))
    # fort wall + towers
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(58, 48, 40))
    for tx in (x + 8, x + w // 2 - 16, x + w - 40):
        draw.rectangle([tx, y + h - 46, tx + 32, y + h - 30], fill=(58, 48, 40))
        for k in range(3):
            draw.rectangle([tx + 2 + k * 11, y + h - 53, tx + 9 + k * 11, y + h - 46],
                           fill=(58, 48, 40))
    # flag
    draw.line([(x + w // 2 - 2, y + 10), (x + w // 2 - 2, y + h - 46)],
              fill=(40, 32, 26), width=3)
    for i in range(7):
        draw.line([(x + w // 2, y + 12 + i * 4), (x + w // 2 + 34, y + 12 + i * 4)],
                  fill=(178, 34, 28) if i % 2 == 0 else (247, 243, 234), width=4)
    draw.rectangle([x + w // 2, y + 12, x + w // 2 + 14, y + 26], fill=BLUE)
    # three rifle silhouettes
    for rx in (x + 40, x + 62, x + 84):
        draw.line([(rx, y + h - 56), (rx + 8, y + h - 30)], fill=(20, 18, 16), width=3)


def lead_mine(draw, x, y, w, h):
    """Desert mountains, mine headframe, truck: Pakistan mine attack."""
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(a + (b - a) * t) for a, b in zip((250, 226, 178), (226, 190, 130)))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)
    draw.ellipse([x + 18, y + 8, x + 52, y + 42], fill=(255, 244, 200))
    draw.polygon([(x, y + h - 40), (x + 70, y + 22), (x + 150, y + h - 40)],
                 fill=(176, 138, 92))
    draw.polygon([(x + 120, y + h - 40), (x + 220, y + 8), (x + w, y + h - 40)],
                 fill=(150, 114, 74))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 92, 58))
    # headframe
    hx = x + w - 78
    draw.line([(hx, y + h - 26), (hx + 16, y + 30)], fill=(40, 34, 28), width=4)
    draw.line([(hx + 34, y + h - 26), (hx + 18, y + 30)], fill=(40, 34, 28), width=4)
    draw.line([(hx + 2, y + 52), (hx + 32, y + 52)], fill=(40, 34, 28), width=3)
    draw.ellipse([hx + 8, y + 18, hx + 26, y + 36], outline=(40, 34, 28), width=3)
    draw.line([(hx + 17, y + 27), (hx + 17, y + h - 26)], fill=(40, 34, 28), width=2)
    draw.rectangle([hx + 10, y + h - 38, hx + 24, y + h - 26], fill=(30, 26, 22))
    # truck
    draw.rectangle([x + 24, y + h - 46, x + 84, y + h - 26], fill=(178, 34, 28))
    draw.rectangle([x + 84, y + h - 42, x + 104, y + h - 26], fill=(120, 28, 22))
    draw.ellipse([x + 36, y + h - 30, x + 48, y + h - 18], fill=(20, 18, 16))
    draw.ellipse([x + 66, y + h - 30, x + 78, y + h - 18], fill=(20, 18, 16))
    draw.ellipse([x + 92, y + h - 30, x + 102, y + h - 20], fill=(20, 18, 16))


def lead_tunnel(draw, x, y, w, h):
    """Expressway tunnel mouth, flame and smoke: China tunnel fire."""
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(a + (b - a) * t) for a, b in zip((232, 222, 200), (190, 178, 150)))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)
    # hillside
    draw.polygon([(x, y + h), (x, y + 40), (x + w, y + 30), (x + w, y + h)],
                 fill=(104, 112, 78))
    # tunnel mouth
    draw.pieslice([x + w // 2 - 78, y + 34, x + w // 2 + 78, y + h - 8],
                  180, 360, fill=(24, 22, 20))
    draw.arc([x + w // 2 - 78, y + 34, x + w // 2 + 78, y + h - 8],
             180, 360, fill=(240, 236, 224), width=5)
    # flame inside
    fx, fy = x + w // 2, y + h - 30
    draw.polygon([(fx, fy - 26), (fx + 14, fy - 6), (fx + 18, fy + 8),
                  (fx + 8, fy + 14), (fx - 8, fy + 14), (fx - 18, fy + 8),
                  (fx - 14, fy - 6)], fill=(226, 110, 30))
    draw.polygon([(fx, fy - 12), (fx + 8, fy + 2), (fx + 4, fy + 12),
                  (fx - 4, fy + 12), (fx - 8, fy + 2)], fill=(250, 210, 60))
    # smoke (kept inside the art box)
    for sx, sy, r in [(fx - 24, fy - 30, 10), (fx + 4, fy - 38, 12),
                      (fx + 28, fy - 32, 9), (fx + 8, fy - 36, 10)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 118, 112))
    # road
    draw.polygon([(x + w // 2 - 44, y + h), (x + w // 2 - 20, y + h - 30),
                  (x + w // 2 + 20, y + h - 30), (x + w // 2 + 44, y + h)],
                 fill=(70, 70, 70))
    draw.line([(x + w // 2, y + h - 28), (x + w // 2, y + h - 2)],
              fill=(250, 220, 80), width=3)


# ---------------------------------------------------------------- world map
CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-110, 73), (-95, 80),
     (-85, 79), (-78, 72), (-70, 62), (-65, 60), (-60, 52), (-55, 47),
     (-60, 44), (-70, 42), (-75, 35), (-80, 26), (-84, 30), (-90, 21),
     (-92, 15), (-83, 9), (-80, 8), (-85, 11), (-90, 14), (-95, 16),
     (-97, 19), (-105, 20), (-110, 24), (-114, 28), (-120, 34), (-124, 42),
     (-124, 49), (-130, 55), (-140, 60), (-152, 58), (-162, 58), (-168, 66)],
    # Greenland
    [(-58, 64), (-52, 60), (-43, 60), (-40, 68), (-50, 74), (-58, 76), (-62, 70)],
    # South America
    [(-79, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-38, -15), (-40, -22), (-48, -27), (-55, -34), (-62, -41),
     (-65, -45), (-68, -50), (-71, -54), (-73, -45), (-73, -35), (-71, -25),
     (-70, -18), (-77, -12), (-80, -5), (-81, 1), (-79, 9)],
    # Africa
    [(-17, 15), (-16, 20), (-10, 30), (-6, 34), (0, 36), (10, 37), (15, 32),
     (20, 32), (30, 31), (32, 31), (34, 28), (37, 22), (39, 18), (43, 12),
     (48, 11), (51, 10), (51, 2), (46, -3), (40, -10), (36, -18), (33, -26),
     (28, -32), (20, -35), (17, -30), (14, -22), (12, -15), (12, -6),
     (9, 4), (4, 6), (-4, 5), (-8, 5), (-13, 8), (-17, 15)],
    # Europe
    [(-10, 36), (-9, 43), (-4, 44), (-2, 48), (0, 50), (2, 51), (5, 53),
     (8, 57), (8, 59), (12, 58), (18, 56), (21, 55), (24, 58), (28, 60),
     (30, 62), (30, 70), (25, 71), (18, 69), (14, 67), (10, 64), (5, 58),
     (3, 55), (0, 52), (-3, 49), (-5, 46), (-9, 43), (-9, 38), (-10, 36)],
    # Asia
    [(30, 62), (32, 68), (40, 68), (50, 69), (60, 69), (68, 73), (75, 73),
     (85, 75), (100, 77), (110, 74), (125, 73), (140, 72), (155, 70),
     (170, 67), (178, 65), (170, 60), (162, 60), (158, 53), (150, 59),
     (142, 50), (140, 40), (135, 43), (130, 42), (127, 40), (126, 35),
     (122, 32), (120, 28), (118, 25), (110, 21), (108, 18), (105, 10),
     (103, 8), (100, 7), (98, 10), (94, 16), (91, 22), (88, 22), (84, 19),
     (80, 13), (77, 8), (75, 10), (73, 16), (72, 20), (68, 22), (66, 25),
     (61, 25), (57, 26), (54, 26), (51, 28), (48, 30), (44, 29), (40, 31),
     (36, 36), (33, 36), (30, 36), (28, 41), (30, 46), (32, 52), (30, 58),
     (30, 62)],
    # Australia
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33), (129, -32),
     (132, -32), (136, -35), (140, -38), (145, -38), (150, -37), (153, -30),
     (153, -27), (150, -23), (146, -19), (142, -11), (141, -13), (136, -12),
     (132, -11), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
    # SE Asia islands (dots)
    [(95, 5), (100, -2), (105, -6), (112, -7), (118, -9), (125, -9), (131, -6),
     (135, -4), (140, -8)],
]

# story number -> (lon, lat)
PINS = {
    1: (-97.8, 31.1), 2: (66.0, 32.0), 3: (118.0, 26.0), 4: (20.0, 54.0),
    5: (40.0, 13.0), 6: (45.0, 24.0), 7: (-77.0, 38.9), 8: (55.0, 21.0),
    9: (58.0, 30.0), 10: (63.0, 20.0), 11: (30.0, 36.0), 12: (38.0, 28.0),
    13: (26.0, 46.0), 14: (34.0, 42.0), 15: (44.0, 50.0), 16: (38.0, 60.0),
    17: (4.4, 50.9), 18: (9.0, 9.9), 19: (51.0, 30.0), 20: (-16.6, 13.5),
}


def draw_map(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=SEA)
    def px(lon, lat):
        return (x0 + (lon + 180.0) / 360.0 * (x1 - x0),
                y0 + (75.0 - lat) / 130.0 * (y1 - y0))
    for poly in CONTINENTS[:-1]:
        pts = [px(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=(150, 138, 112))
    for lon, lat in CONTINENTS[-1]:
        cx, cy = px(lon, lat)
        draw.ellipse([cx - 5, cy - 3, cx + 5, cy + 3], fill=LAND,
                     outline=(150, 138, 112))
    fnt = font(SANS_B, 9)
    for num, (lon, lat) in PINS.items():
        cx, cy = px(lon, lat)
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED,
                     outline=(255, 255, 255), width=1)
        label = str(num)
        tw = draw.textlength(label, font=fnt)
        draw.text((cx - tw / 2, cy - 6), label, font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- content
LEADS = [
    dict(num=1, kicker="FORT HOOD, TEXAS", art="fort",
         head="Firing squad executes Fort Hood gunman",
         body="First US military execution since 1961. Hasan shot dead 13 at the Texas "
              "base in 2009.",
         src="BBC / AP"),
    dict(num=2, kicker="REKO DIQ, PAKISTAN", art="mine",
         head="Eight hostages killed in mine attack",
         body="Gunmen storm Barrick's mine in Balochistan; all seven attackers die. "
              "Eight hostages are killed.",
         src="AP / SCMP"),
    dict(num=3, kicker="FUJIAN, CHINA", art="tunnel",
         head="Tunnel fire kills 26 on expressway",
         body="A truck catches fire in a Fujian tunnel. Twenty-six people are trapped "
              "by the blaze and killed.",
         src="AP / BBC / Xinhua"),
]

GRID = [
    (4, "spy", "MI6: 600,000 Russians killed",
     "Spy chief puts Russian dead in Ukraine above 600,000 since the invasion.", "BBC / AP"),
    (5, "rocket", "Coalition hits Houthi launchers",
     "Saudi-led strikes hit two ballistic missile launchers in Sanaa and Dhamar.", "AP"),
    (6, "flag", "Houthis threaten Riyadh",
     "Group vows strikes on Riyadh as coalition promises a \u201cdecisive response\u201d.", "AP"),
    (7, "gavel", "Democrats press Iran-war leverage",
     "Party seeks curbs on Trump's Iran war in talks ahead of a funding deadline.", "AP"),
    (8, "ship", "Hormuz could reopen, says UN chief",
     "Guterres: the strait reopens if the US accepts Iran's enrichment rights.", "Ming Pao"),
    (9, "plane", "US probes friendly fire in F-16 loss",
     "Investigators ask if a US jet was downed by its own side near Iran.", "Wall Street Journal"),
    (10, "tanker", "Iran claims five tankers exploded",
     "Tehran says five oil tankers have exploded, in its latest Hormuz claim.", "AP"),
    (11, "megaphone", "Hezbollah launches movement",
     "Group turns political as 80+ are hurt in protests across Beirut.", "BBC"),
    (12, "crosshair", "Israeli raid kills teenager, 18",
     "Forces shoot dead an 18-year-old in Beit Fajjar, south of Bethlehem.", "Palestinian Health Ministry"),
    (13, "atom", "Ceasefire agreed around Zaporizhzhia",
     "IAEA reports a local ceasefire at the nuclear plant agreed by both sides.", "IAEA"),
    (14, "bolt", "Zaporizhzhia power restored",
     "External power returns after ten days running on backup diesel.", "Daily Baku"),
    (15, "bolt", "80,000 lose power in Luhansk",
     "Energy infrastructure attack cuts supply across seven districts.", "Daily Baku"),
    (16, "drone", "17 drones downed over Moscow",
     "Defences intercept the drones; Vnukovo airport suspends all flights.", "Daily Baku"),
    (17, "shield", "Ukraine war at most dangerous stage",
     "NATO official: the war is at its most dangerous point in 42 years.", "Daily Baku"),
    (18, "house", "30 killed in Nigeria village raids",
     "Armed attacks on villages in Plateau state leave at least 30 dead.", "Daily Baku"),
    (19, "ship", "Iran seizes US drone vessel",
     "Revolutionary Guards take an unmanned US surface vessel in Hormuz.", "Daily Baku"),
    (20, "ballot", "Gambia votes for president",
     "Polls close in the presidential election in Banjul.", "AP"),
]

ALSO = [
    (21, "Greece tax portal down after cyberattack", "BBC"),
    (22, "Trump renames California forest after John Wayne", "BBC"),
    (23, "Man shot by ICE in San Antonio is critical", "PBS"),
    (24, "Mangione: \u201cnot a hero\u201d; lawyers seek 25-year cap", "BBC / SCMP"),
    (25, "AI labs' find prompted US encryption warning", "BBC"),
    (26, "AI investor warns of \u201chuman extinction\u201d risk", "BBC"),
    (27, "Trump warns of 300% tariffs for firms abroad", "UDN"),
    (28, "Foreign firms' China worries grow, US warns", "AP"),
    (29, "Machado convoy stoned in Venezuela", "tafs.uz"),
    (30, "King and Queen unveil 2026 Christmas card", "BBC"),
    (31, "Icebreaker Leningrad launched in St Petersburg", "tafs.uz"),
    (32, "Modi at police chiefs' conference in Tirupati", "The Daily Jagran"),
    (33, "Henna joins UNESCO heritage list", "The Daily Jagran"),
    (34, "Indonesia pitches $194bn pipeline in Bali", "The Daily Jagran"),
    (35, "India and Angola sign seven pacts", "The Daily Jagran"),
    (36, "Taiwan premier blocks spending, 11th time", "Liberty Times"),
    (37, "Trump to face Wu in UK snooker final", "BBC Sport"),
    (38, "England women book 2027 World Cup place", "BBC Sport"),
    (39, "Hadjar takes Abu Dhabi pole", "BBC Sport"),
    (40, "Man Utd fans block team leaving training", "BBC Sport"),
    (41, "Liverpool struggle under Iraola", "BBC Sport"),
    (42, "Gukesh draws game eight at chess worlds", "The Daily Jagran"),
    (43, "KL Rahul named India ODI vice-captain", "The Daily Jagran"),
]

STATS = [
    ("600,000+", "RUSSIAN TROOPS KILLED IN UKRAINE, PER MI6  (4)"),
    ("26", "KILLED IN THE CHINA TUNNEL FIRE  (3)"),
    ("8", "HOSTAGES KILLED IN THE PAKISTAN MINE ATTACK  (2)"),
    ("80,000+", "WITHOUT POWER IN LUHANSK  (15)"),
    ("17", "DRONES DOWNED HEADING FOR MOSCOW  (16)"),
]


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_mast = font(SERIF_B, 46)
    f_date = font(SANS_B, 25)
    f_stat_n = font(SERIF_B, 30)
    f_stat_l = font(SANS_B, 9)
    f_kick = font(SANS_B, 10)
    f_head = font(SERIF_B, 17)
    f_body = font(SANS, 11)
    f_src = font(SANS_I, 9)
    f_sec = font(SANS_B, 13)
    f_ghead = font(SANS_B, 13)
    f_gsum = font(SANS, 10)
    f_micro = font(SANS, 11)
    f_note = font(SANS, 10)

    # ---- masthead
    title = "THE DAILY GLOBE"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 6), title, font=f_mast, fill=INK)
    rule(d, 12, 60, W - 12, color=INK, width=2)

    # ---- black date band
    d.rectangle([12, 66, W - 12, 98], fill=BLACK)
    d.text((24, 73), "SUNDAY 6 DECEMBER 2026", font=f_date, fill=(255, 255, 255))
    right = "THE WORLD IN ONE PAGE"
    d.text((W - 24 - d.textlength(right, font=f_date), 73), right,
           font=f_date, fill=GOLD)

    # ---- stat strip
    y = 104
    cell_w = (W - 24) / 5
    for i, (num, label) in enumerate(STATS):
        x = 12 + i * cell_w
        nw = d.textlength(num, font=f_stat_n)
        d.text((x + (cell_w - nw) / 2, y), num, font=f_stat_n, fill=RED)
        lines = wrap(d, label, f_stat_l, cell_w - 12)
        text_block(d, x + 6, y + 36, lines, f_stat_l, fill=GREY, leading=11,
                   align="center", width=cell_w - 12)
        if i:
            d.line([(x, y + 2), (x, y + 58)], fill=RULE, width=1)
    rule(d, 12, 166, W - 12, color=INK, width=2)

    # ---- three lead panels
    y0 = 174
    pw = (W - 24 - 16) / 3
    ph = 162
    for i, lead in enumerate(LEADS):
        x = 12 + i * (pw + 8)
        d.rectangle([x, y0, x + pw, y0 + ph], outline=INK, width=1)
        art_h = 70
        if lead["art"] == "fort":
            lead_fort(d, x + 1, y0 + 1, pw - 2, art_h)
        elif lead["art"] == "mine":
            lead_mine(d, x + 1, y0 + 1, pw - 2, art_h)
        else:
            lead_tunnel(d, x + 1, y0 + 1, pw - 2, art_h)
        ty = y0 + art_h + 5
        d.text((x + 8, ty), "%d \u00b7 %s" % (lead["num"], lead["kicker"]),
               font=f_kick, fill=RED)
        ty += 13
        ty = text_block(d, x + 8, ty, wrap(d, lead["head"], f_head, pw - 16)[:2],
                        f_head, leading=18)
        ty = text_block(d, x + 8, ty + 2,
                        wrap(d, lead["body"], f_body, pw - 16)[:2], f_body, leading=12)
        d.text((x + 8, y0 + ph - 12), "Source: " + lead["src"], font=f_src, fill=GREY)
    rule(d, 12, y0 + ph + 8, W - 12, color=INK, width=2)

    # ---- map + date check
    my = y0 + ph + 18
    d.text((12, my), "WHERE IT HAPPENED \u2014 6 DECEMBER 2026",
           font=f_sec, fill=INK)
    map_x0, map_y0, map_x1, map_y1 = 12, my + 20, 640, my + 148
    draw_map(d, map_x0, map_y0, map_x1, map_y1)
    d.text((12, map_y1 + 4), "Pins are numbered to match the stories below.",
           font=f_src, fill=GREY)
    # date check box
    bx0, bx1 = 656, W - 12
    d.rectangle([bx0, my, bx1, map_y1], outline=INK, width=2)
    d.rectangle([bx0, my, bx1, my + 22], fill=BLACK)
    d.text((bx0 + 8, my + 5), "DATE CHECK", font=f_sec, fill=(255, 255, 255))
    notes = [
        "Wires read up to 00:30 UTC, 6 Dec 2026.",
        "Every story was first reported on 6 Dec",
        "2026, in at least one time zone.",
        "NOT in this edition (other days):",
        "Spain vote \u2014 30 Nov \u00b7 Kim\u2013Xi \u2014 2 Dec",
        "Bolton jailed \u2014 2 Dec \u00b7 MLB lockout \u2014 3 Dec",
        "TSMC fab \u2014 4 Dec \u00b7 F-16 downed \u2014 5 Dec",
        "Waltz named press secretary \u2014 4 Dec",
        "43 stories. Every story names its source.",
    ]
    text_block(d, bx0 + 8, my + 30, notes, f_note, leading=13)

    # ---- story grid
    gy = map_y1 + 20
    d.text((12, gy), "THE DAY'S NEWS", font=f_sec, fill=INK)
    rule(d, 12, gy + 18, W - 12, color=INK, width=2)
    row_h = 28
    col_w = (W - 24) / 2
    left = GRID[:9]
    right = GRID[9:]
    for col, items in enumerate((left, right)):
        x = 12 + col * col_w
        for j, (num, kind, head, summ, src) in enumerate(items):
            yy = gy + 24 + j * row_h
            icon(d, x + 12, yy + 10, kind)
            d.text((x + 28, yy), "%d. %s" % (num, head), font=f_ghead, fill=INK)
            d.text((x + 28, yy + 14), "%s  \u2014 %s" % (summ, src),
                   font=f_gsum, fill=GREY)
    gy_end = gy + 24 + 9 * row_h
    rule(d, 12, gy_end + 2, W - 12, color=INK, width=2)

    # ---- also on sunday
    ay = gy_end + 8
    d.text((12, ay), "ALSO ON SUNDAY", font=f_sec, fill=INK)
    rule(d, 12, ay + 18, W - 12, color=INK, width=1)
    micro_h = 15
    half = (len(ALSO) + 1) // 2
    for col, items in enumerate((ALSO[:half], ALSO[half:])):
        x = 12 + col * col_w
        for j, (num, head, src) in enumerate(items):
            yy = ay + 24 + j * micro_h
            d.text((x, yy), "%d. %s \u2014 %s" % (num, head, src), font=f_micro, fill=INK)
    ay_end = ay + 24 + half * micro_h

    # ---- footer
    f_foot = font(SANS, 8)
    foot = ("THE DAILY GLOBE \u00b7 SUNDAY 6 DECEMBER 2026 \u00b7 Sources: BBC, AP, Reuters, "
            "Wall Street Journal, PBS, SCMP, Xinhua, IAEA, Ming Pao, Liberty Times, Daily Baku")
    d.text((12, ay_end + 5), foot, font=f_foot, fill=GREY)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = render()
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
