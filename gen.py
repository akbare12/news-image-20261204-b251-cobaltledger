#!/usr/bin/env python3
"""Render the Friday 4 December 2026 front page (cobalt ledger edition)."""
from PIL import Image, ImageDraw, ImageFont
import math, textwrap

W = H = 1024
NAVY = (13, 27, 62); COBALT = (23, 64, 140); RED = (192, 32, 38)
CREAM = (248, 243, 231); PAPER = (252, 249, 240); INK = (24, 24, 28)
GOLD = (214, 154, 44); TEAL = (18, 110, 108); GREY = (96, 100, 108)
FD = "/usr/share/fonts/truetype/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF = "noto/NotoSerif-Bold.ttf"; SANS = "noto/NotoSans-Regular.ttf"
SANSB = "noto/NotoSans-Bold.ttf"
img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)

def txt(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)
def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def block(x, y, s, font, width, fill=INK, lead=None, maxlines=3):
    lead = lead or int(font.size * 1.18)
    for i, ln in enumerate(wrap(s, font, width)[:maxlines]):
        txt(x, y + i * lead, ln, font, fill)
    return y + min(len(wrap(s, font, width)), maxlines) * lead
def pill(x, y, s, bg):
    f = F(SANSB, 9); w = d.textlength(s, font=f) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], 7, fill=bg)
    txt(x + w / 2, y + 2, s, f, (255, 255, 255), "ma"); return x + w
def numbadge(x, y, n):
    d.ellipse([x, y, x + 26, y + 26], fill=RED, outline=(255, 255, 255), width=2)
    txt(x + 13, y + 4, str(n), F(SANSB, 14), (255, 255, 255), "ma")

# ---------- masthead ----------
d.rectangle([0, 0, W, 112], fill=NAVY)
d.rectangle([0, 112, W, 118], fill=GOLD)
txt(28, 14, "WORLD NEWS IN ONE PAGE  ·  ALL TIMES UTC  ·  DRAWINGS ARE ILLUSTRATIONS, NOT PHOTOS",
    F(SANSB, 11), (190, 205, 235))
txt(26, 34, "Friday 4 December 2026", F(SERIF, 52), CREAM)
txt(996, 30, "32 STORIES", F(SANSB, 21), GOLD, "ra")
txt(996, 58, "13 pictured scenes", F(SANS, 14), CREAM, "ra")
txt(996, 80, "every story dated Friday", F(SANS, 12), (190, 205, 235), "ra")
# ticker
d.rectangle([0, 118, W, 146], fill=RED)
txt(28, 124, "LEADS  Kyiv mourns  ·  Papua toll 62 announced  ·  Hormuz tanker claim  ·  "
    "US jobs -6,000  ·  India raises rates to 6.00%", F(SANSB, 13.5), (255, 255, 255))
# KPI strip
kpis = [("700 MW", "Kyiv power of 1,600 needed", "1"), ("62", "Papua deaths announced Fri", "2"),
        ("3 tankers", "Hormuz mines — CLAIM", "3"), ("-6,000", "US November payrolls", "4"),
        ("6.00%", "India repo rate, +50 bp", "5"), ("$51,100", "Bitcoin Friday snapshot", "6")]
for i, (big, small, n) in enumerate(kpis):
    x = 16 + i * 166
    d.rounded_rectangle([x, 154, x + 156, 208], 8, fill=(255, 255, 255), outline=(205, 200, 185))
    txt(x + 10, 160, big, F(SERIF, 24), NAVY)
    txt(x + 146, 160, n, F(SANSB, 11), RED, "ra")
    block(x + 10, 188, small, F(SANS, 10), 140, GREY, 12, 2)

# ---------- scenes ----------
def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 48, 84))
    for i, bh in enumerate([52, 78, 44, 66, 58, 82, 48]):
        bx = x + 12 + i * (w - 24) // 7
        d.rectangle([bx, y + h - bh, bx + 34, y + h], fill=(16, 22, 44))
        for wy in range(y + h - bh + 8, y + h - 8, 14):
            if (i + wy) % 3: d.rectangle([bx + 6, wy, bx + 13, wy + 7], fill=(240, 196, 90))
    d.ellipse([x + w - 74, y + 12, x + w - 34, y + 52], fill=(238, 232, 210))
    d.polygon([(x + 30, y + h), (x + 74, y + 34), (x + 118, y + h)], fill=(10, 14, 30))
    txt(x + 74, y + 58, "700 / 1,600 MW", F(SANSB, 13), GOLD, "ma")
def scene_papua(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 220, 196))
    d.polygon([(x, y + h), (x + w * .34, y + 18), (x + w * .62, y + h)], fill=(52, 110, 72))
    d.polygon([(x + w * .38, y + h), (x + w * .72, y + 30), (x + w, y + h)], fill=(34, 84, 58))
    for i in range(5):
        hx, hy = x + 26 + i * 58, y + h - 34 - (i % 2) * 12
        d.polygon([(hx - 18, hy), (hx, hy - 20), (hx + 18, hy)], fill=(120, 72, 40))
        d.rectangle([hx - 13, hy, hx + 13, hy + 16], fill=(232, 214, 180))
    d.ellipse([x + w - 62, y + 10, x + w - 22, y + 50], fill=(246, 198, 84))
def scene_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 205, 224))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(28, 92, 132))
    for i in range(6):
        d.arc([x + 8 + i * 52, y + h - 30, x + 44 + i * 52, y + h - 8], 180, 360, fill=(190, 225, 240), width=3)
    d.polygon([(x + 34, y + h - 40), (x + w - 40, y + h - 40), (x + w - 66, y + h - 18),
               (x + 58, y + h - 18)], fill=(40, 44, 54))
    d.rectangle([x + 70, y + h - 66, x + w - 110, y + h - 40], fill=(150, 52, 44))
    d.rectangle([x + w - 96, y + h - 84, x + w - 62, y + h - 40], fill=(238, 238, 232))
    for fx, fh in [(120, 44), (150, 62), (182, 38)]:
        d.polygon([(x + fx, y + h - 62), (x + fx + 12, y + h - 62 - fh), (x + fx + 24, y + h - 62)],
                  fill=(238, 116, 32))
    d.ellipse([x + 18, y + h - 26, x + 40, y + h - 4], fill=(20, 20, 24))
    for a in range(0, 360, 45):
        d.line([x + 29, y + h - 15, x + 29 + 15 * math.cos(math.radians(a)),
                y + h - 15 + 15 * math.sin(math.radians(a))], fill=(20, 20, 24), width=3)
def scene_chart(x, y, w, h, down=True, col=RED):
    d.rectangle([x, y, x + w, y + h], fill=(244, 240, 228))
    for i in range(4):
        gy = y + 10 + i * (h - 20) // 3
        d.line([x + 8, gy, x + w - 8, gy], fill=(205, 200, 185))
    pts = [(x + 12 + i * (w - 24) // 6, y + (14 + i * (h - 34) // 6 if down else h - 16 - i * (h - 34) // 6)
            + (8 if i % 2 else -4)) for i in range(7)]
    d.line(pts, fill=col, width=4)
    for px, py in pts: d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=col)
def scene_bank(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 234, 222))
    d.polygon([(x + 16, y + 16), (x + w / 2, y + 3), (x + w - 16, y + 16)], fill=TEAL)
    for i in range(5):
        cx = x + 26 + i * (w - 52) // 4
        d.rectangle([cx - 6, y + 19, cx + 6, y + h - 9], fill=(250, 250, 246))
    d.rectangle([x + 12, y + h - 8, x + w - 12, y + h - 3], fill=TEAL)
    txt(x + w / 2, y + 17, "%", F(SERIF, 20), GOLD, "ma")
def scene_factory(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 208, 196))
    d.rectangle([x + 16, y + h - 26, x + w - 16, y + h - 6], fill=(110, 104, 96))
    for i, cx in enumerate([x + 34, x + 74, x + w - 48]):
        d.rectangle([cx, y + 12 + i * 4, cx + 18, y + h - 24], fill=(84, 80, 76))
        d.ellipse([cx - 4, y + 2 + i * 4, cx + 26, y + 15 + i * 4], fill=(170, 168, 160))
    d.polygon([(x + w / 2 - 12, y + h - 26), (x + w / 2, y + 14), (x + w / 2 + 12, y + h - 26)],
              fill=(238, 116, 32))
def scene_tents(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(188, 204, 214))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(70, 120, 150))
    for i in range(4):
        tx, ty = x + 22 + i * (w - 44) // 3, y + h - 24
        d.polygon([(tx - 26, ty), (tx, ty - 40), (tx + 26, ty)], fill=(238, 236, 228))
        d.polygon([(tx - 8, ty), (tx, ty - 22), (tx + 8, ty)], fill=(90, 96, 104))
def scene_sub(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 70, 110))
    d.rounded_rectangle([x + 16, y + h // 2 - 14, x + w - 16, y + h // 2 + 14], 14, fill=(24, 28, 36))
    d.rectangle([x + w // 2 - 16, y + h // 2 - 34, x + w // 2 + 16, y + h // 2 - 12], fill=(24, 28, 36))
    d.polygon([(x + w - 18, y + h // 2), (x + w - 2, y + h // 2 - 20), (x + w - 2, y + h // 2 + 20)],
              fill=(24, 28, 36))
    for i in range(5):
        d.ellipse([x + 34 + i * 30, y + h // 2 - 4, x + 42 + i * 30, y + h // 2 + 4], fill=(240, 220, 150))
def scene_shield(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 52, 84))
    d.polygon([(x + w / 2, y + 8), (x + w - 34, y + 22), (x + w - 40, y + h - 26),
               (x + w / 2, y + h - 6), (x + 40, y + h - 26), (x + 34, y + 22)], fill=(70, 130, 170))
    d.line([x + 18, y + h - 12, x + w - 30, y + 16], fill=GOLD, width=4)
    d.ellipse([x + w - 44, y + 6, x + w - 22, y + 28], fill=(238, 116, 32))
def scene_table(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    d.ellipse([x + 22, y + h - 24, x + w - 22, y + h - 4], fill=(140, 96, 58))
    for i, fx in enumerate([0.2, 0.38, 0.56, 0.74]):
        cx = x + w * fx
        d.ellipse([cx - 9, y + 4, cx + 9, y + 22], fill=(226, 184, 150))
        d.rectangle([cx - 12, y + 22, cx + 12, y + h - 18], fill=[NAVY, RED, TEAL, GOLD][i])
def scene_chip(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 34, 52))
    d.rounded_rectangle([x + w / 2 - 34, y + 8, x + w / 2 + 34, y + h - 8], 6,
                        fill=(52, 140, 120))
    for i in range(6):
        px = x + w / 2 - 28 + i * 12
        d.line([px, y + 8, px, y + 2], fill=GOLD, width=3)
        d.line([px, y + h - 8, px, y + h - 2], fill=GOLD, width=3)
    txt(x + w / 2, y + h / 2 - 11, "AI", F(SANSB, 20), (255, 255, 255), "ma")
def scene_court(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 230, 212))
    d.polygon([(x + 14, y + 15), (x + w / 2, y + 3), (x + w - 14, y + 15)], fill=(120, 84, 52))
    for i in range(4):
        cx = x + 30 + i * (w - 60) // 3
        d.rectangle([cx - 7, y + 18, cx + 7, y + h - 8], fill=(252, 250, 244))
    d.rectangle([x + 10, y + h - 7, x + w - 10, y + h - 3], fill=(120, 84, 52))
    txt(x + w / 2, y + 18, "30 > 23", F(SANSB, 15), RED, "ma")

# ---------- heroes ----------
heroes = [
 dict(n=1, scene=scene_kyiv, kick="UKRAINE · KYIV", chip="DAY OF MOURNING",
      head="Kyiv mourns as power runs at 700 of 1,600 MW",
      deck="Mayor declared Friday a day of mourning; under half the power needed.",
      why="WHY IT MATTERS: winter blackouts hit civilians.",
      src="Reuters · SRN News", status="REPORTED", bg=COBALT),
 dict(n=2, scene=scene_papua, kick="INDONESIA · PAPUA", chip="62 DEAD",
      head="Papua toll put at 62 as 11,111 flee",
      deck="Announced Friday: 62 dead in Papua, 2 in Kendari, 69 hurt. Unrest mainly 1-2 Dec; Wamena 39 dead.",
      why="WHY IT MATTERS: Indonesia's deadliest unrest in years.",
      src="Reuters · AP", status="OFFICIAL", bg=TEAL),
 dict(n=3, scene=scene_tanker, kick="IRAN · STRAIT OF HORMUZ", chip="CLAIM",
      head="Iran says 3 tankers hit mines and burned",
      deck="IRGC claimed Friday 3 tankers struck mines near Khasab and Musandam. Unverified; no casualties named.",
      why="WHY IT MATTERS: a fifth of world oil passes Hormuz.",
      src="AP · Arab News", status="CLAIM", bg=RED),
]
for i, s in enumerate(heroes):
    x, y, w, h = 16 + i * 334, 216, 324, 252
    d.rounded_rectangle([x, y, x + w, y + h], 10, fill=(255, 255, 255), outline=(205, 200, 185))
    s["scene"](x + 8, y + 8, w - 16, 104); numbadge(x + 14, y + 14, s["n"])
    cw = d.textlength(s["chip"], font=F(SANSB, 11)) + 16
    d.rounded_rectangle([x + w - cw - 14, y + 14, x + w - 14, y + 36], 6, fill=RED)
    txt(x + w - cw / 2 - 14, y + 18, s["chip"], F(SANSB, 11), (255, 255, 255), "ma")
    txt(x + 12, y + 118, s["kick"], F(SANSB, 11), RED)
    yy = block(x + 12, y + 134, s["head"], F(SERIF, 19), w - 24, INK, 23, 2)
    yy = block(x + 12, yy + 2, s["deck"], F(SANS, 11.5), w - 24, (52, 54, 60), 15, 2)
    block(x + 12, y + h - 40, s["why"], F(SANSB, 10), w - 24, NAVY, 13, 1)
    txt(x + 12, y + h - 18, s["src"], F(SANS, 10), GREY)
    pill(x + w - 92, y + h - 20, s["status"], s["bg"])

# ---------- ten pictured cards ----------
cards = [
 dict(n=4, scene=lambda x, y, w, h: scene_chart(x, y, w, h, True), kick="UNITED STATES · JOBS",
      head="US payrolls fall 6,000 in November",
      deck="Far below +90,000 forecast; jobless rate 4.1% to 4.0% as workforce shrank. October revised +144,000.",
      src="Reuters · BLS", status="OFFICIAL", bg=TEAL),
 dict(n=5, scene=scene_bank, kick="INDIA · RATES", head="India raises repo rate to 6.00%",
      deck="RBI lifted 50 bp from 5.50%, vote 5-1, as October inflation hit 6.09%, above the 6% ceiling.",
      src="RBI · Reuters", status="OFFICIAL", bg=TEAL),
 dict(n=6, scene=scene_chip, kick="TECH · OPENAI / MARKETS", head="OpenAI revenue flat near $50bn",
      deck="WSJ: annualised revenue flat two months, ~20% under Q4 target; AI shares fell, Nvidia ~4% early.",
      src="WSJ · Investopedia", status="REPORTED", bg=COBALT),
 dict(n=7, scene=scene_court, kick="SOUTH KOREA · COURTS", head="Yoon sentence cut 30 to 23 years",
      deck="Seoul appeal court cut ex-president Yoon's term over the North Korea drone plot; Kim also 23 years.",
      src="Reuters · Yonhap", status="CONFIRMED", bg=NAVY),
 dict(n=8, scene=scene_factory, kick="RUSSIA · SAROV", head="5 die at Sarov weapons centre",
      deck="Disclosed Friday: powder charge exploded Thu night at conventional site; radiation normal, no public threat.",
      src="Reuters · AP", status="OFFICIAL", bg=TEAL),
 dict(n=9, scene=scene_tents, kick="GAZA · AID", head="Gaza camps called disaster zones",
      deck="Winter committee Friday urged moving displaced families to higher ground as floods swamp shelters.",
      src="Anadolu · ANTARA", status="REPORTED", bg=COBALT),
 dict(n=10, scene=scene_table, kick="RUSSIA · UK / FRANCE", head="Transcript row deepens",
      deck="UK envoy in Moscow called Burnham-Macron transcript fake Friday; Paris summoned a senior Russian official.",
      src="Reuters · AP", status="CONFIRMED", bg=NAVY),
 dict(n=11, scene=scene_sub, kick="NORTH KOREA · SUBMARINE", head="Nuclear sub hull nearing completion",
      deck="Seoul intelligence disclosed Friday: 8,700-ton boat's exterior in final stage; reactor status unclear.",
      src="Reuters · Yonhap", status="REPORTED", bg=COBALT),
 dict(n=12, scene=scene_shield, kick="SAUDI ARABIA · HOUTHI", head="Saudi intercepts Houthi missile",
      deck="Air defences downed a cruise missile toward Riyadh Friday, second night running.",
      src="Al Jazeera · SPA", status="REPORTED", bg=COBALT),
 dict(n=13, scene=scene_table, kick="SOUTH AMERICA · MERCOSUR", head="Mercosur leaders meet in tension",
      deck="Presidents gathered in Montevideo Friday amid Milei-Lula friction over trade talks, joint or solo.",
      src="Reuters · CNA", status="REPORTED", bg=COBALT),
]
for i, s in enumerate(cards):
    x = 16 + (i % 5) * 200; y = 476 + (i // 5) * 168; w, h = 192, 160
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=(255, 255, 255), outline=(205, 200, 185))
    s["scene"](x + 6, y + 6, w - 12, 44); numbadge(x + 10, y + 10, s["n"])
    txt(x + 9, y + 54, s["kick"], F(SANSB, 9), RED)
    yy = block(x + 9, y + 67, s["head"], F(SERIF, 14.5), w - 18, INK, 17, 2)
    block(x + 9, yy + 1, s["deck"], F(SANS, 9.8), w - 18, (52, 54, 60), 12.5, 3)
    txt(x + 9, y + h - 16, s["src"], F(SANS, 8.5), GREY)
    pill(x + w - 78, y + h - 18, s["status"], s["bg"])

# ---------- map + ALSO ----------
my, mh = 812, 138
d.rounded_rectangle([16, my, 438, my + mh], 10, fill=(214, 232, 240), outline=(170, 195, 205))
txt(28, my + 7, "WHERE IT HAPPENED — pins match card numbers", F(SANSB, 10.5), NAVY)
def mx(lon): return 28 + (lon + 170) / 340 * 398
def myy(lat): return my + 28 + (78 - lat) / 135 * 100
north = [(-168, 66), (-140, 70), (-110, 68), (-85, 66), (-78, 58), (-65, 45), (-70, 42),
         (-76, 35), (-81, 26), (-84, 30), (-90, 21), (-97, 16), (-92, 15), (-105, 22),
         (-114, 30), (-122, 38), (-124, 47), (-132, 56), (-152, 60), (-168, 66)]
d.polygon([(mx(a), myy(b)) for a, b in north], fill=(168, 198, 158))
south = [(-78, 7), (-72, 11), (-62, 10), (-52, 5), (-44, -3), (-35, -8), (-40, -20),
         (-48, -26), (-56, -35), (-62, -41), (-66, -50), (-70, -54), (-74, -48),
         (-72, -32), (-70, -18), (-76, -14), (-80, -4), (-78, 7)]
d.polygon([(mx(a), myy(b)) for a, b in south], fill=(160, 194, 152))
eurasia = [(-10, 37), (-9, 44), (-2, 49), (5, 58), (18, 56), (24, 59), (30, 70), (55, 68), (85, 73),
           (120, 73), (155, 70), (178, 66), (162, 58), (142, 52), (140, 40), (129, 33), (122, 30),
           (110, 20), (108, 12), (100, 6), (98, 14), (92, 16), (88, 22), (80, 13), (76, 8), (72, 20),
           (66, 25), (57, 27), (52, 26), (48, 30), (43, 12), (39, 21), (35, 29), (36, 36), (27, 37),
           (22, 37), (15, 38), (10, 44), (3, 43), (-2, 37), (-10, 37)]
d.polygon([(mx(a), myy(b)) for a, b in eurasia], fill=(172, 202, 160))
africa = [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 24), (40, 15), (48, 11), (51, 12), (46, 4),
          (40, -8), (36, -20), (32, -28), (20, -35), (14, -24), (12, -16), (9, -2), (-8, 5),
          (-14, 9), (-17, 15), (-16, 24), (-10, 31), (-6, 35)]
d.polygon([(mx(a), myy(b)) for a, b in africa], fill=(196, 204, 152))
aus = [(113, -22), (122, -17), (132, -11), (142, -11), (146, -19), (150, -23), (153, -28),
       (150, -37), (144, -38), (138, -35), (133, -32), (124, -33), (115, -34), (113, -26), (113, -22)]
d.polygon([(mx(a), myy(b)) for a, b in aus], fill=(200, 196, 150))
pins = {1: (31, 50), 2: (138, -4), 3: (56, 26), 4: (-98, 39), 5: (78, 21), 6: (-122, 37),
        7: (127, 37), 8: (43, 55), 9: (34, 31), 10: (37, 56), 11: (128, 40), 12: (45, 24), 13: (-56, -35)}
for n, (lon, lat) in pins.items():
    px, py = mx(lon), myy(lat)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED if n <= 3 else NAVY,
              outline=(255, 255, 255), width=1)
    txt(px, py - 6, str(n), F(SANSB, 9), (255, 255, 255), "ma")

also = [
 "OECD: world growth 3.2% in 2026 — Reuters",
 "EU duties: China tyres ~24% — Reuters",
 "Abby Choi killers jailed for life — AP · BBC",
 "Ethiopia constitution in force 8 Dec — Fana",
 "Paris shadow-fleet talks, ~40 nations — Reuters",
 "Estonia: may close Baltic to Russia — DW",
 "4 Syrian officers' bodies in Damascus — SANA",
 "Trump: Putin unlikely at G20 — AP",
 "Bolton sentencing hearing Friday — Reuters",
 "Japan weighs ¥70tn defence plan — Reuters",
 "France backs Tesla driving tech — Reuters",
 "EU banks plan €500m defence funds — Reuters",
 "Tesla ships China driving upgrade — Reuters",
 "Kioxia US listing, 25% buyback — Reuters",
 "AirAsia carbon fee RM2-15 — Reuters · AFP",
 "Sensex +0.52% to 83,796.94 — BusinessLine",
 "STOXX -0.25%; Brent ~$93 — Reuters",
 "Verstappen fastest FP1 1:26.381 — BBC",
 "Valverde extends to 2031 — Reuters",
]
ax = 448
d.rounded_rectangle([ax, my, 1008, my + mh], 10, fill=(238, 232, 214), outline=GOLD)
txt(ax + 14, my + 7, "ALSO ON FRIDAY 14-32", F(SANSB, 12), RED)
for i, s in enumerate(also):
    cx = ax + 14 + (i // 10) * 282; cy = my + 28 + (i % 10) * 11
    txt(cx, cy, f"{14 + i}.", F(SANSB, 9.5), RED)
    txt(cx + 24, cy, s, F(SANS, 9.3), INK)

# date check + footer
dy = 958
d.rounded_rectangle([16, dy, 1008, dy + 36], 8, fill=(255, 244, 214), outline=GOLD)
txt(28, dy + 5, "DATE CHECK — NOT Friday news, excluded: Huang Senate testimony, Kim Jong Un's return from China, "
    "González to Caracas,", F(SANSB, 11), (110, 74, 10))
txt(28, dy + 20, "Nepal 3,915 declared dead, Kyiv mall strike — all Thursday 3 Dec. Papua unrest 1-2 Dec; Sarov blast Thu night.",
    F(SANS, 11), (110, 74, 10))
txt(16, 1000, "Status: OFFICIAL = authority stated it · CONFIRMED = two sources agree · REPORTED = one side/media · "
    "CLAIM = unverified assertion. Sources on every card.", F(SANS, 10.5), GREY)
txt(1008, 1000, "cobalt ledger", F(SANS, 10.5), GREY, "ra")
img.save("entry.png", optimize=True)
print("wrote entry.png")
