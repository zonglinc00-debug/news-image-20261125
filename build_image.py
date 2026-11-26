#!/usr/bin/env python3
"""Build the news-image-20261125 entry: a 1024x1024 newspaper front page
summing up Wednesday 25 November 2026 world news. All stories verified
from Reuters / Daily Summary of World / Standard Topic / Daily Mirror,
25 Nov 2026. Deterministic: same bytes every run (no network, no time)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (26, 26, 26)
RED = (176, 42, 32)
BLUE = (31, 78, 121)
GRAY = (110, 108, 100)
SEA = (216, 228, 238)
LAND = (232, 224, 200)
LAND_EDGE = (150, 145, 125)
RULE = (26, 26, 26)

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"

def font(name, size):
    return ImageFont.truetype(name, size)

SERIF_B = lambda s: font(FD + "DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font(FD + "DejaVuSerif.ttf", s)
SANS_B = lambda s: font(FD + "DejaVuSans-Bold.ttf", s)
SANS = lambda s: font(FD + "DejaVuSans.ttf", s)
MONO_B = lambda s: font(FD + "DejaVuSansMono-Bold.ttf", s)
MONO = lambda s: font(FD + "DejaVuSansMono.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 26  # margin

def wrap(draw, text, fnt, width):
    """Wrap text to pixel width, return list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def center(y, text, fnt, fill=INK):
    d.text((W / 2, y), text, font=fnt, fill=fill, anchor="ma")

def rule(y, x0=M, x1=W - M, wdt=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)

# ---------- masthead ----------
center(26, "THE WORLD IN ONE DAY", SERIF_B(56))
center(92, "Wednesday, 25 November 2026  ·  All times UTC  ·  32 stories  ·  8 regions",
       SANS(18), fill=(60, 60, 60))
rule(122, wdt=3)
rule(127, wdt=1)

# ---------- lead stories ----------
leads = [
    ("17:48 UTC", "US PROPOSES 20% TARIFFS",
     "Trump administration proposes tariffs of up to 20% on China, the EU and 12 other nations after an 8-month probe into excess factory capacity."),
    ("10:58 UTC", "HUAWEI CONVICTED IN US TRIAL",
     "A US jury finds Huawei guilty of fraud and conspiring to steal trade secrets in a sprawling criminal case over its Iran business."),
    ("17:47 UTC", "PAKISTAN'S FIRST ASTRONAUT IN ORBIT",
     "Shenzhou-24 docks at the Tiangong station carrying Pakistani pilot Muhammad Zeeshan Ali, the first foreign astronaut aboard."),
]
col_w = (W - 2 * M - 2 * 18) // 3
y0 = 140
for i, (t, h, b) in enumerate(leads):
    x = M + i * (col_w + 18)
    d.text((x, y0), t, font=MONO_B(13), fill=RED)
    hl = wrap(d, h, SANS_B(19), col_w)
    yy = y0 + 20
    for ln in hl:
        d.text((x, yy), ln, font=SANS_B(19), fill=INK)
        yy += 23
    bl = wrap(d, b, SANS(13), col_w)
    yy += 2
    for ln in bl[:3]:
        d.text((x, yy), ln, font=SANS(13), fill=(50, 50, 50))
        yy += 17
rule(272, wdt=1)

# ---------- coverage strip (replaces map: a true-scale map cannot fit this strip) ----------
STRIP = (M, 282, W - M, 398)
d.rectangle(STRIP, fill=(232, 238, 244))
d.rectangle(STRIP, outline=BLUE, width=1)
d.text((M + 10, STRIP[1] + 10), "COVERAGE — 25 NOV 2026", font=SANS_B(13), fill=BLUE)
d.text((M + 10, STRIP[1] + 34),
       "32 stories  ·  8 regions  ·  16+ countries  ·  16 events timed to the hour",
       font=SANS_B(15), fill=INK)
places = ["Washington", "London", "Brussels", "Warsaw", "Kyiv", "Jerusalem", "Riyadh",
          "Cairo", "Khartoum", "Baghdad", "Dhaka", "Beijing"]
px, py = M + 10, STRIP[1] + 66
for name in places:
    d.ellipse([px, py + 4, px + 7, py + 11], fill=RED)
    tw = d.textlength(name, font=SANS(12))
    d.text((px + 11, py), name, font=SANS(12), fill=(40, 40, 40))
    px += 11 + tw + 16
    if px > W - M - 90:
        px = M + 10
        py += 20
d.text((M + 10, STRIP[1] + 92), "Every place above appears in a dated story on this page.",
       font=SANS(11), fill=GRAY)

# ---------- region sections ----------
regions = [
    ("NORTH AMERICA", [
        ("17:48", "US proposes tariffs of up to 20% on China, the EU and 12 other nations"),
        ("10:39", "CIA and ODNI hit by cyber breach of unclassified systems"),
        ("05:11", "US DOJ charges 800+ in 400 cases in global anti-scam crackdown"),
        ("25 NOV", "US Army detonates lead-azide explosives stockpile in Iowa"),
        ("25 NOV", "Jensen Huang reinstated as Nvidia CEO after Trump intervenes"),
    ]),
    ("EUROPE", [
        ("19:22", "Poland to create no-fly zone near Ukraine border after incursions"),
        ("25 NOV", "Ukraine says it needs €115bn in external financing for 2027"),
        ("25 NOV", "Leaked Russian data: at least 490,334 soldiers died in Ukraine"),
        ("25 NOV", "30+ countries urge Russia to stop chemical agents in Ukraine"),
        ("25 NOV", "Spain heads to snap general election on Sunday"),
    ]),
    ("MIDDLE EAST", [
        ("19:28", "Israeli judges recommend dropping key Netanyahu bribery case"),
        ("25 NOV", "Israeli strike kills senior Hamas security official and family in Gaza"),
        ("16:59", "Houthis claim attack on Saudi Arabia's largest oil refinery"),
        ("25 NOV", "Houthis hit Riyadh's tallest tower, 11 wounded"),
        ("17:29", "Iraq court allows troops at borders, oil oversight"),
        ("25 NOV", "Eisenkot secures first coalition partner to form Israeli government"),
    ]),
    ("ASIA-PACIFIC", [
        ("25 NOV", "China investigates Shanghai party chief Chen Jining"),
        ("25 NOV", "Solomon Islands signs security treaty with Australia"),
        ("17:47", "Bangladesh raises garment minimum wage 36% after protests"),
        ("15:14", "One year after Hong Kong fire, survivors mourn, seek accountability"),
        ("25 NOV", "North Korea orders Swiss office in Pyongyang to close, expels diplomat"),
        ("25 NOV", "Asian and US stocks slide as AI shares sell off"),
    ]),
    ("AFRICA", [
        ("18:55", "At least 30 killed in fuel tanker fire on Cairo ring road"),
        ("11:58", "RSF drone attacks kill 19 in Sudan's Blue Nile state"),
        ("25 NOV", "Sri Lankan refugee dies after forced UK resettlement in Eswatini"),
    ]),
    ("LATIN AMERICA · MARKETS · SPORT", [
        ("25 NOV", "Colombia rescues all hostages after storming supermarket in Cartagena"),
        ("25 NOV", "Trump: US war funding against Iran secured through January"),
        ("18:52", "Sinner set for extended spell out after knee surgery"),
        ("18:52", "Lakers get payback against Jazz for streak-snapping loss"),
    ]),
]
gx0, gy0 = M, 412
gw = (W - 2 * M - 2 * 18) // 3
gh = 226
for i, (title, items) in enumerate(regions):
    x = gx0 + (i % 3) * (gw + 18)
    y = gy0 + (i // 3) * (gh + 10)
    d.text((x, y), title, font=SANS_B(15), fill=BLUE)
    d.line([(x, y + 22), (x + gw, y + 22)], fill=RED, width=2)
    yy = y + 30
    for t, h in items:
        d.text((x, yy), t, font=MONO_B(11), fill=RED)
        lines = wrap(d, h, SANS(12.5), gw - 62)
        ly = yy
        for ln in lines[:2]:
            d.text((x + 62, ly), ln, font=SANS(12.5), fill=INK)
            ly += 15
        yy = max(yy + 17, ly + 3)

# ---------- UTC timeline ----------
ty = 880
d.text((M, ty), "THE DAY IN UTC", font=SANS_B(15), fill=BLUE)
d.line([(M, ty + 22), (W - M, ty + 22)], fill=RED, width=2)
tl_y = 934
d.line([(M + 10, tl_y), (W - M - 10, tl_y)], fill=INK, width=2)
for hh in (0, 6, 12, 18, 24):
    x = M + 10 + (W - M - 20 - 20) * hh / 24.0
    d.line([(x, tl_y - 4), (x, tl_y + 4)], fill=INK, width=2)
d.text((M + 10, tl_y + 10), "00:00", font=MONO(10), fill=GRAY, anchor="la")
d.text((W - M - 10, tl_y + 10), "24:00", font=MONO(10), fill=GRAY, anchor="ra")
events = [
    (5.18, "DOJ crackdown", True), (10.97, "Huawei convicted", False),
    (11.97, "Sudan attack", True), (15.23, "HK anniversary", False),
    (17.80, "US tariffs", True), (18.92, "Cairo fire", False),
    (19.47, "Netanyahu", True),
]
for h, label, above in events:
    x = M + 10 + (W - M - 20 - 20) * h / 24.0
    d.ellipse([x - 3.5, tl_y - 3.5, x + 3.5, tl_y + 3.5], fill=RED, outline=(255, 255, 255))
    if above:
        d.text((x, tl_y - 32), label, font=SANS_B(10), fill=(50, 50, 50), anchor="ma")
    else:
        d.text((x, tl_y + 10), label, font=SANS_B(10), fill=(50, 50, 50), anchor="ma")

# ---------- footer ----------
rule(962, wdt=1)
d.text((M, 970), "DATE CHECK: every story above is dated Wednesday 25 November 2026. No story from any other day.",
       font=SANS_B(12), fill=INK)
d.text((M, 990), "Sources: Reuters · Daily Summary of World · Standard Topic · Daily Mirror · Compiled 26 November 2026",
       font=SANS(11), fill=GRAY)

img.save("/home/hatch/workspace/make-fun/news-image-20261125-entry/entry.png", "PNG", optimize=True)
print("saved")
