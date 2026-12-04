#!/usr/bin/env python3
"""Draw the front page for Friday 4 December 2026.

One 1024x1024 newspaper image: masthead + stat strip + region chips +
14 featured cards + world-map panel + UTC timeline + 25 one-liners.
All 39 stories were verified against reporting dated 4 Dec 2026.
Deterministic: fixed data, no network, no randomness, no timestamps.
Run: python3 generate.py  -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 24
CONTENT_W = W - 2 * MARGIN  # 976

PAPER = (250, 246, 238)
INK = (26, 26, 26)
MUTED = (110, 105, 95)
CARD_BG = (255, 255, 255)
CARD_EDGE = (210, 204, 192)
OCEAN = (214, 230, 240)
LAND = (178, 196, 172)
LAND_EDGE = (120, 140, 122)
DOT = (178, 52, 36)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


REGION_COLORS = {
    "MIDDLE EAST": (179, 64, 42),
    "EUROPE": (31, 78, 121),
    "AMERICAS": (46, 107, 58),
    "ASIA": (122, 74, 158),
    "AFRICA": (176, 122, 31),
    "TECH & MARKETS": (15, 118, 110),
    "CLIMATE": (14, 116, 144),
    "SPORT": (194, 65, 12),
}

# 14 featured stories: number, region, place, headline (one line),
# summary (at most two lines), UTC time label.
FEATURED = [
    dict(n=1, region="MIDDLE EAST", place="Strait of Hormuz",
         headline="IRAN VOWS TO BREAK HORMUZ BLOCKADE",
         summary="Tehran vows to break the US naval blockade on its oil exports "
                 "as the Hormuz standoff grinds on. Brent crude holds near $93 "
                 "with tankers still at risk.",
         time="04 Dec UTC"),
    dict(n=2, region="TECH & MARKETS", place="Washington, US",
         headline="HUANG: NVIDIA CHIPS SMUGGLED TO CHINA",
         summary="Nvidia chief Jensen Huang tells the Senate computers with his "
                 "chips are being smuggled into China. The panel subpoenas "
                 "Commerce chief Lutnick.",
         time="04 Dec UTC"),
    dict(n=3, region="EUROPE", place="Kyiv, Ukraine",
         headline="KYIV MALL STRIKE KILLS FOUR",
         summary="Russian strikes hit a Kyiv shopping mall, killing four, as "
                 "Moscow claims 900 Ukrainian drones downed. Germany promises "
                 "more IRIS-T missiles.",
         time="Morning UTC"),
    dict(n=4, region="AMERICAS", place="Washington, US",
         headline="RUBIO: RUSSIA 'NOT SERIOUS' ON PEACE",
         summary="Secretary of State Rubio tells NATO counterparts Russia is "
                 "'not really serious' about ending the Ukraine war, the Wall "
                 "Street Journal reports.",
         time="04 Dec UTC"),
    dict(n=5, region="MIDDLE EAST", place="Gaza",
         headline="US TO SEND 500 TROOPS TO GAZA IN 60 DAYS",
         summary="The US-led force will deploy up to 500 international troops to "
                 "Gaza within 60 days, its commander says, as winter storms "
                 "flood 20,000 tents.",
         time="03 Dec UTC"),
    dict(n=6, region="TECH & MARKETS", place="New York, US",
         headline="BITCOIN SINKS TO TWO-YEAR LOW",
         summary="Bitcoin falls below $52,000, extending a 9% overnight plunge "
                 "to a two-year low, as a quantum-encryption warning rattles "
                 "crypto. Ether slides too.",
         time="02:23 UTC"),
    dict(n=7, region="ASIA", place="Pyongyang",
         headline="KIM RETURNS HOME AFTER CHINA VISIT",
         summary="North Korea's Kim Jong Un returns home by special train after "
                 "his China visit, where Xi pledged 'steadfast support' and "
                 "talks skipped denuclearization.",
         time="Early UTC"),
    dict(n=8, region="EUROPE", place="Tallinn, Estonia",
         headline="ESTONIA SHUTS BORDER WITH RUSSIA",
         summary="Estonia closes its border with Russia over alleged sabotage "
                 "and arson plots, hardening its frontier against Moscow's "
                 "hybrid pressure.",
         time="04 Dec UTC"),
    dict(n=9, region="ASIA", place="The Hague",
         headline="RESSA TESTIFIES AT DUTERTE TRIAL",
         summary="Nobel laureate Maria Ressa testifies in days 3 and 4 of former "
                 "Philippine president Rodrigo Duterte's crimes-against-humanity "
                 "trial at the ICC.",
         time="04 Dec UTC"),
    dict(n=10, region="ASIA", place="New Delhi, India",
         headline="INDIA PASSES WOMEN'S RESERVATION BILLS",
         summary="Parliament passes the Constitution (132nd Amendment) Bill and "
                 "delimitation bills, clearing the way for women's reservation "
                 "in legislative bodies.",
         time="04 Dec UTC"),
    dict(n=11, region="TECH & MARKETS", place="Washington, US",
         headline="FED HIKE ALL BUT LOCKED IN FOR DEC 8-9",
         summary="Markets price a quarter-point Fed hike as near-certain after "
                 "jobless claims hit a 57-year low. The dollar reaches a "
                 "21-month high.",
         time="04 Dec UTC"),
    dict(n=12, region="SPORT", place="Geneva",
         headline="SINDAROV LEADS GUKESH 5-3 AFTER DRAW",
         summary="Game 8 of the World Chess Championship ends in a 42-move draw. "
                 "Challenger Javokhir Sindarov leads defending champion D Gukesh "
                 "5-3 with six games to go.",
         time="04 Dec UTC"),
    dict(n=13, region="SPORT", place="Australia",
         headline="MARSH TON SEALS AUSTRALIA T20I WIN",
         summary="Mitchell Marsh smashes 105 off 58 balls as Australia beat "
                 "England by 33 runs in the fifth T20I, closing the series "
                 "with the hosts on top.",
         time="04 Dec UTC"),
    dict(n=14, region="AMERICAS", place="Los Angeles, US",
         headline="CHIEFS EDGE RAMS 17-10 ON THURSDAY NIGHT",
         summary="Kansas City beat the Los Angeles Rams 17-10 at SoFi Stadium "
                 "in Thursday Night Football, the Week 13 opener.",
         time="01:15 UTC"),
]

# 25 one-liners, each short enough to fit one line in a column.
ONE_LINERS = [
    "US jobless claims fall to 181,000, lowest since May 1969.",
    "Fed seen hiking 25bp on Dec 8-9; markets price 90bp of tightening.",
    "AMD jumps 7% as Nvidia slides after Huang's Senate grilling.",
    "OpenAI falls behind internal Q4 revenue targets, WSJ reports.",
    "SentinelOne jumps 14% after hours on a strong outlook.",
    "Yen nears 161 per dollar as Tokyo watches for intervention.",
    "Brent crude holds near $93 as Gulf tanker fears linger.",
    "Germany pledges more IRIS-T missiles for Ukraine's air defence.",
    "UN seeks $2.8bn to fight hunger in the Horn of Africa.",
    "Magnitude 5.5 earthquake strikes Turkey's Corum province.",
    "Nepal unveils its Kathmandu Valley Vision 2040 plan.",
    "Rockefeller Center's giant Christmas tree lights up in New York.",
    "Abhishek Sharma's 52-ball 140 powers Punjab to a record 326/7.",
    "Tiger Woods' Hero World Challenge return turns sour.",
    "IPL 2027 auction set for Dec 16 with 282 players in the pool.",
    "Asian Para Games end in Nagoya; India signs off with 114 medals.",
    "Delhi Royals win the Super 90 League opener in Nairobi.",
    "RBI policy decision due today; rupee near 92.74 on hike hopes.",
    "Eisenkot gains ground as six MPs break with Bennett's party.",
    "US nonfarm payrolls due today; economists expect +90,000 jobs.",
    "Ether slides to $1,607 as crypto's encryption fears deepen.",
    "Kospi jumps 2.7% on chipmakers before reversing on AI jitters.",
    "Nikkei hits a one-month top, up 5.6% for the week.",
    "South Africa beat Bangladesh by 6 wickets in the first ODI.",
    "US services PMI rises to 55.8; new orders hit a five-year high.",
]

# Stat strip: big number + label (label wraps to at most 2 lines).
STATS = [
    ("181,000", "US jobless claims — lowest since 1969"),
    ("$51,835", "Bitcoin's two-year low on quantum fears"),
    ("500", "international troops bound for Gaza"),
    ("105.16", "dollar index at a 21-month high"),
    ("5.5", "magnitude of the quake in Turkey's Corum"),
]

# UTC timeline: (time, text) — times verified from reporting.
TIMELINE = [
    ("01:15", "Chiefs beat Rams 17-10 in Thursday Night Football"),
    ("02:23", "Asian shares rise as Bitcoin extends its fall"),
    ("Early", "Kim returns to North Korea after China visit"),
    ("Morning", "Kyiv mall strike kills four in morning raid"),
    ("Morning", "India passes women's reservation bills"),
    ("Midday", "Estonia closes its border with Russia"),
    ("Midday", "Dollar hits a 21-month high on Fed hike bets"),
]

# Featured-story map dots: (lon, lat) per story number.
DOTS = {
    1: (56, 27), 2: (-79, 40), 3: (30, 50), 4: (-75, 37), 5: (34, 31),
    6: (-74, 41), 7: (126, 39), 8: (25, 59), 9: (4, 52), 10: (77, 29),
    11: (-77, 39), 12: (6, 46), 13: (151, -34), 14: (-118, 34),
}

# Simplified continent outlines (lon, lat), equirectangular projection.
NORTH_AMERICA = [(-168, 66), (-150, 70), (-130, 71), (-115, 68),
                 (-100, 69), (-90, 68), (-80, 72), (-65, 60), (-55, 47),
                 (-65, 43), (-75, 35), (-81, 25), (-86, 20), (-92, 15),
                 (-97, 16), (-105, 22), (-114, 29), (-124, 40),
                 (-124, 48), (-140, 60), (-158, 58), (-168, 62)]
GREENLAND = [(-55, 60), (-40, 64), (-30, 68), (-40, 76), (-58, 74)]
SOUTH_AMERICA = [(-79, 9), (-70, 12), (-60, 9), (-51, 4), (-44, -3),
                 (-35, -8), (-39, -17), (-48, -27), (-57, -38),
                 (-65, -45), (-70, -52), (-73, -37), (-71, -20),
                 (-80, -6), (-81, 3)]
EURASIA = [(-9, 37), (-9, 43), (-2, 48), (-4, 50), (3, 51), (7, 54),
           (10, 57), (18, 56), (21, 55), (28, 60), (30, 65), (35, 68),
           (45, 68), (55, 69), (65, 71), (75, 73), (85, 74), (95, 76),
           (105, 77), (115, 74), (125, 73), (135, 72), (145, 72),
           (155, 70), (165, 66), (178, 65), (170, 60), (162, 58),
           (158, 52), (150, 59), (142, 55), (141, 48), (138, 42),
           (132, 38), (127, 35), (122, 31), (118, 25), (112, 21),
           (108, 18), (105, 9), (101, 6), (97, 10), (94, 16), (91, 22),
           (87, 21), (83, 18), (80, 14), (77, 8), (74, 12), (71, 21),
           (67, 25), (62, 25), (57, 26), (52, 28), (49, 30), (45, 30),
           (41, 31), (38, 33), (35, 36), (30, 36), (26, 38), (22, 37),
           (19, 41), (15, 44), (11, 44), (7, 44), (3, 43), (0, 39),
           (-2, 37), (-6, 36)]
AFRICA = [(-6, 35), (-10, 31), (-16, 27), (-17, 20), (-17, 14),
          (-14, 11), (-11, 7), (-7, 5), (0, 6), (6, 4), (9, 4), (12, 0),
          (9, -2), (13, -8), (12, -15), (13, -20), (15, -27), (19, -33),
          (26, -34), (32, -28), (36, -22), (40, -15), (40, -10),
          (43, -5), (48, -1), (51, 3), (51, 10), (46, 11), (42, 13),
          (39, 17), (37, 21), (34, 27), (31, 31), (25, 32), (19, 32),
          (13, 33), (10, 37), (4, 37), (-1, 36)]
AUSTRALIA = [(114, -22), (114, -31), (116, -35), (122, -34), (129, -32),
             (134, -33), (139, -37), (146, -39), (150, -37), (153, -31),
             (153, -26), (150, -22), (146, -19), (142, -14), (142, -11),
             (137, -12), (132, -11), (127, -14), (122, -17), (117, -20)]
CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, EURASIA, AFRICA,
              AUSTRALIA]


# ---------------------------------------------------------------- helpers

def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap_lines(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(d):
    y = 0
    d.rectangle([0, y, W, y + 4], fill=INK)
    # Title, left.
    title_f = font(SERIF_B, 44)
    d.text((MARGIN, 14), "THE WORLD IN ONE DAY", font=title_f, fill=INK)
    # Date block, right.
    day_f = font(SANS_B, 21)
    date_f = font(SANS_B, 15)
    d.text((W - MARGIN - text_w(d, "FRIDAY", day_f), 16),
           "FRIDAY", font=day_f, fill=INK)
    d.text((W - MARGIN - text_w(d, "4 DECEMBER 2026", date_f), 42),
           "4 DECEMBER 2026", font=date_f, fill=(179, 64, 42))
    # Strapline.
    strap_f = font(SANS_B, 12)
    strap = "39 STORIES  ·  ONE PAGE  ·  THE DAY'S WORLD NEWS, FROM EVERY REGION"
    d.text((MARGIN, 70), strap, font=strap_f, fill=MUTED)
    right_f = font(SANS, 11)
    right = "DRAWN IN CODE  ·  1024 × 1024"
    d.text((W - MARGIN - text_w(d, right, right_f), 71), right,
           font=right_f, fill=MUTED)
    d.rectangle([MARGIN, 92, W - MARGIN, 95], fill=INK)


def draw_stats(d):
    y0, y1 = 100, 154
    n = len(STATS)
    gap = 6
    bw = (CONTENT_W - gap * (n - 1)) // n
    num_f = font(SANS_B, 22)
    lab_f = font(SANS, 10)
    for i, (num, label) in enumerate(STATS):
        x0 = MARGIN + i * (bw + gap)
        x1 = x0 + bw
        d.rectangle([x0, y0, x1, y1], outline=CARD_EDGE, width=1,
                    fill=CARD_BG)
        d.text((x0 + 10, y0 + 4), num, font=num_f, fill=INK)
        lines = wrap_lines(d, label, lab_f, bw - 20)
        assert len(lines) <= 2, f"stat label too long: {label}"
        ly = y0 + 30
        for line in lines:
            d.text((x0 + 10, ly), line, font=lab_f, fill=MUTED)
            ly += 12


def draw_chips(d):
    y0 = 160
    chip_f = font(SANS_B, 10)
    x = MARGIN
    for region in REGION_COLORS:
        col = REGION_COLORS[region]
        tw = text_w(d, region, chip_f)
        pad = 8
        cw = tw + 2 * pad
        d.rounded_rectangle([x, y0, x + cw, y0 + 20], radius=10,
                            outline=col, width=1)
        d.text((x + pad, y0 + 4), region, font=chip_f, fill=col)
        x += cw + 6
    d.line([MARGIN, y0 + 26, W - MARGIN, y0 + 26], fill=CARD_EDGE, width=1)
    return y0 + 26  # bottom of chips section


def draw_cards(d, y_top):
    card_h = 60
    gap_y = 2
    col_w = (CONTENT_W - 20) // 2  # 478
    tag_f = font(SANS_B, 9)
    time_f = font(SANS, 9)
    head_f = font(SANS_B, 13)
    sum_f = font(SANS, 11)
    for idx, s in enumerate(FEATURED):
        col = idx % 2
        row = idx // 2
        x0 = MARGIN + col * (col_w + 20)
        y0 = y_top + row * (card_h + gap_y)
        y1 = y0 + card_h
        col_rgb = REGION_COLORS[s["region"]]
        d.rectangle([x0, y0, x0 + col_w, y1], outline=CARD_EDGE, width=1,
                    fill=CARD_BG)
        d.rectangle([x0, y0, x0 + 4, y1], fill=col_rgb)
        tx = x0 + 12
        tw = col_w - 20
        # Tag line: number + region + place, time right.
        tag = f"{s['n']} · {s['region']} — {s['place']}"
        d.text((tx, y0 + 3), tag, font=tag_f, fill=col_rgb)
        d.text((x0 + col_w - 8 - text_w(d, s['time'], time_f), y0 + 3),
               s['time'], font=time_f, fill=MUTED)
        # Headline: exactly one line.
        hl = wrap_lines(d, s["headline"], head_f, tw)
        assert len(hl) == 1, f"headline wraps: {s['headline']}"
        d.text((tx, y0 + 16), hl[0], font=head_f, fill=INK)
        # Summary: at most two lines.
        sl = wrap_lines(d, s["summary"], sum_f, tw)
        assert len(sl) <= 2, f"summary too long: {s['summary']}"
        ly = y0 + 32
        for line in sl:
            d.text((tx, ly), line, font=sum_f, fill=(60, 58, 52))
            ly += 12.5
    return y_top + 7 * card_h + 6 * gap_y


def draw_map_panel(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], outline=CARD_EDGE, width=1, fill=OCEAN)
    head_f = font(SANS_B, 11)
    d.text((x0 + 10, y0 + 6), "WHERE IT HAPPENED — 14 STORIES ON THE MAP",
           font=head_f, fill=INK)
    # Map area below the header.
    mx0, my0 = x0 + 8, y0 + 26
    mx1, my1 = x1 - 8, y1 - 8
    mw, mh = mx1 - mx0, my1 - my0
    lon0, lon1 = -170.0, 190.0
    lat0, lat1 = 78.0, -58.0

    def proj(lon, lat):
        px = mx0 + (lon - lon0) / (lon1 - lon0) * mw
        py = my0 + (lat0 - lat) / (lat0 - lat1) * mh
        return (px, py)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    # Numbered dots for the featured stories.
    dot_f = font(SANS_B, 9)
    for s in FEATURED:
        lon, lat = DOTS[s["n"]]
        px, py = proj(lon, lat)
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=DOT,
                  outline=(255, 255, 255), width=1)
        num = str(s["n"])
        d.text((px - text_w(d, num, dot_f) / 2, py - 6), num,
               font=dot_f, fill=(255, 255, 255))


def draw_timeline_panel(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], outline=CARD_EDGE, width=1,
                fill=CARD_BG)
    head_f = font(SANS_B, 11)
    d.text((x0 + 10, y0 + 6), "THE DAY IN UTC", font=head_f, fill=INK)
    d.line([x0 + 10, y0 + 24, x1 - 10, y0 + 24], fill=CARD_EDGE, width=1)
    time_f = font(SANS_B, 11)
    text_f = font(SANS, 11)
    # Time column sized to the widest time label ("Morning") plus padding.
    time_col = max(text_w(d, t, time_f) for t, _ in TIMELINE) + 8
    ly = y0 + 28
    for t, text in TIMELINE:
        d.text((x0 + 10, ly), t, font=time_f, fill=(179, 64, 42))
        tx = x0 + 10 + time_col
        lines = wrap_lines(d, text, text_f, (x1 - 10) - tx)
        assert len(lines) == 1, f"timeline text wraps: {text}"
        d.text((tx, ly), lines[0], font=text_f, fill=INK)
        ly += 16
    # Footer note inside the panel.
    note_f = font(SANS, 9)
    note = "Times as reported; words mark an approximate hour."
    d.text((x0 + 10, y1 - 16), note, font=note_f, fill=MUTED)


def draw_one_liners(d, y_top):
    head_f = font(SANS_B, 12)
    d.text((MARGIN, y_top), "25 MORE — IN BRIEF", font=head_f, fill=INK)
    d.line([MARGIN, y_top + 18, W - MARGIN, y_top + 18], fill=INK, width=1)
    item_f = font(SANS, 11)
    bullet_f = font(SANS_B, 11)
    col_w = (CONTENT_W - 20) // 2
    left = ONE_LINERS[:13]
    right = ONE_LINERS[13:]
    ly = y_top + 24
    for col_idx, items in enumerate((left, right)):
        x0 = MARGIN + col_idx * (col_w + 20)
        y = ly
        for text in items:
            lines = wrap_lines(d, text, item_f, col_w - 14)
            assert len(lines) == 1, f"one-liner wraps: {text}"
            d.text((x0, y), "•", font=bullet_f, fill=(179, 64, 42))
            d.text((x0 + 12, y), lines[0], font=item_f, fill=INK)
            y += 13.2
    return ly + 13 * 13.2


def draw_footer(d, y_top):
    foot_f = font(SANS, 9)
    d.line([MARGIN, y_top, W - MARGIN, y_top], fill=CARD_EDGE, width=1)
    line = ("Sources: Reuters · AP · BBC · Al Jazeera — all stories first "
            "reported Fri 4 Dec 2026. Drawn in code with PIL; no network, "
            "no randomness.")
    d.text((MARGIN, y_top + 5), line, font=foot_f, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_stats(d)
    chips_bottom = draw_chips(d)
    cards_bottom = draw_cards(d, chips_bottom + 8)
    # Map (left) + timeline (right) panels.
    panel_y0 = cards_bottom + 10
    panel_y1 = panel_y0 + 158
    map_x1 = MARGIN + 592
    draw_map_panel(d, MARGIN, panel_y0, map_x1, panel_y1)
    draw_timeline_panel(d, map_x1 + 12, panel_y0, W - MARGIN, panel_y1)
    # One-liners + footer.
    list_bottom = draw_one_liners(d, panel_y1 + 8)
    assert list_bottom <= 1000, f"one-liners overflow: {list_bottom}"
    draw_footer(d, 1006)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG")
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
