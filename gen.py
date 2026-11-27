#!/usr/bin/env python3
"""news-image-20261126, entry b15, layout V13. Renders entry.png (1024x1024).
Build-time only; main.py (stdlib-only) copies the PNG at grade time."""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(d, text, font, max_w, max_lines, what):
    lines = wrap(d, text, font, max_w)
    assert len(lines) <= max_lines, "%s overflow: %d lines: %r" % (what, len(lines), text)
    for ln in lines:
        assert d.textlength(ln, font=font) <= max_w, "%s wide: %r" % (what, ln)
    return lines


def draw_lines(d, lines, x, y, font, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


PAPER = (247, 243, 234)
INK = (18, 18, 18)
NAVY = (16, 34, 64)
RED = (178, 34, 34)
TEAL = (14, 90, 90)
GOLD = (176, 124, 18)

HEROES = [
    {
        "tag": "HERO 1  [C]",
        "num": "100TH",
        "head": "Macy's 100th Thanksgiving parade postponed in storm",
        "deck": "First weather postponement ever. Gusts to 60 mph shut the balloons down.",
        "why": "WHY IT MATTERS: America's most-watched parade, on its centenary, was beaten by the weather itself.",
        "stat": "RESCHEDULED SAT 28 NOV \u00b7 08:30 ET \u00b7 NYC",
        "art": "macys",
    },
    {
        "tag": "HERO 2  [CL]",
        "num": "2M",
        "head": "Iran claims two tankers hit by mines in Hormuz",
        "deck": "IRGC says a supertanker with 2 million barrels was struck near Khasab.",
        "why": "WHY IT MATTERS: The claim, if true, puts the world's busiest oil chokepoint back in the firing line.",
        "stat": "BRENT $93.8 (+0.9%) \u00b7 UKMTO BLAST 50 NM OFF DUBAI",
        "art": "hormuz",
    },
    {
        "tag": "HERO 3  [R]",
        "num": "+1.6%",
        "head": "Markets rebound as Trump's tariff salvo looks softer",
        "deck": "STOXX 600 up 1.6% as the new levies will not stack on July's tariffs.",
        "why": "WHY IT MATTERS: Investors read the 14-partner plan as tough talk, not a trade-war shock.",
        "stat": "14 PARTNERS \u00b7 CHINA 20% \u00b7 EU 15% \u00b7 WALL ST SHUT",
        "art": "tariff",
    },
]

CARDS = [
    ("1", "[C]", "GAZA", "Israel kills Hamas education chief in strike",
     "Khaled Abu Nada and his wife die in Deir al-Balah. 9 killed overnight.",
     "3RD NIGHT OF STRIKES", "gaza"),
    ("2", "[C]", "KYIV", "Russian missile hits mall; 7 wounded",
     "Ballistic strike on Desnianskyi mall; 7 hurt as 113 drones hit overnight.",
     "7 HURT \u00b7 113 DRONES", "kyiv"),
    ("3", "[C]", "BOGOR", "Illegal gold mine floods; 13 dead, 13 missing",
     "Miners trapped 100 metres down after heavy rain in Indonesia.",
     "RESCUE RACE UNDER WAY", "bogor"),
    ("4", "[R]", "JERUSALEM", "Judge urges drop of Netanyahu bribery case",
     "Case 4000 is the PM's only bribery charge. Prosecutors must decide.",
     "TRIAL RESHAPED", "court"),
    ("5", "[R]", "PYONGYANG", "Kim tours nuclear plant, pushes tactical nukes",
     "North Korea's leader calls for wider use of tactical nuclear arms.",
     "STATE MEDIA, THU", "atom"),
    ("6", "[C]", "WASHINGTON", "FCC clears SpaceX plan for 1m satellites",
     "First US approval for orbital data centres. Approved 25 Nov.",
     "STARMINDS IN ORBIT", "space"),
    ("7", "[C]", "LONDON", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS figures show.",
     "YEAR TO JUNE 2026", "chart"),
    ("8", "[C]", "MOSCOW", "Russia approves record post-Soviet military budget",
     "Biggest defence budget since the Soviet era.",
     "PARLIAMENT VOTE, THU", "tank"),
    ("9", "[C]", "BANGKOK", "Oil depot blast injures 7",
     "Explosion at a Bangkok oil depot. Fire controlled in 30 minutes.",
     "EVACUATION WARNING", "fire"),
    ("10", "[C]", "COLOGNE", "Two held over plot to attack synagogue",
     "Iraqi suspects arrested in Cologne and Heidelberg. Raids follow.",
     "PLOT AIMED AT MARCH", "shield"),
]

ALSO = [
    ("Eisenkot seals first Israel coalition deal", "[C]"),
    ("Merz: Russia's ambitions go beyond Ukraine", "[R]"),
    ("UK on alert over drone threat to air bases", "[R]"),
    ("Norse Atlantic suspends all flights", "[C]"),
    ("Poundland in administration; 11,000 jobs at risk", "[C]"),
    ("Malaysia sues Google for $146m", "[C]"),
    ("Kenya court halts US-backed Ebola facility", "[C]"),
    ("Belarus offers to fly Zelensky; he declines", "[R]"),
    ("Kushner calls Putin a 'grandmaster of politics'", "[R]"),
    ("Estonia decides to close its border", "[C]"),
    ("Copernicus: longest stretch above 2\u00b0C warming", "[C]"),
    ("Nvidia halts AI server shipments to 4 states", "[R]"),
    ("US Bitcoin funds hit record $4.94bn", "[C]"),
    ("Brent $93.8, up 0.9% on Thursday", "[C]"),
    ("Gold $3,572/oz, down 8% in a month", "[C]"),
    ("Wall Street shut; S&P futures up 0.5%", "[C]"),
    ("Iran war reaches day 272", "[R]"),
    ("Philadelphia parade also cancelled", "[C]"),
    ("Balloons deflated Wed; no second inflation", "[C]"),
    ("UKMTO: blast 50 nm off Dubai, crew safe", "[C]"),
    ("Saudi defences down 2 missiles for Riyadh", "[R]"),
    ("OPEC+ meets 29 Nov on 2027 output", "[C]"),
    ("UN's Turk warns of atrocity crimes in Gaza", "[R]"),
    ("Third senior Hamas official killed since Tue", "[C]"),
    ("Couple, 37 and 38, killed in Kharkiv flat", "[C]"),
    ("18 wounded in Kryvyi Rih strike", "[C]"),
    ("Ukraine drone hits pump station 1,300 km in", "[R]"),
    ("Mayor Mamdani to miss Sat parade", "[C]"),
    ("NBC airs 2025 parade Thu, live one Sat", "[C]"),
    ("NYC bars balloons over 23 mph sustained wind", "[C]"),
    ("NYC wind warning from 10:00 Thu", "[C]"),
    ("July duties stay put as new rates arrive separately", "[R]"),
    ("China 20%, EU 15%, Vietnam 20%/35%", "[C]"),
    ("Tariff rollout likely Feb/Mar", "[R]"),
    ("Dollar flat at 103.71", "[C]"),
    ("WTI +0.2% to $83.32 on Thursday", "[C]"),
    ("MSCI global index up 0.4%", "[C]"),
]

DATE_IN = ("IN \u2014 26 NOV: Macy's 100th postponed \u00b7 Hormuz mine claim \u00b7 tariff rebound \u00b7 "
           "Gaza \u00b7 Kyiv \u00b7 Bogor 13 dead \u00b7 UK 77,000")
DATE_OUT = ("OUT \u2014 NOT 26 NOV: COP31 failed 22 Nov \u00b7 Shenzhou-24 25 Nov \u00b7 Cairo tanker 25 Nov \u00b7 "
            "Cartagena hostages 25 Nov \u00b7 Huawei 24 Nov")
TIMELINE = ("10:00 NYC wind warning \u00b7 THU Hormuz claim \u00b7 THU STOXX +1.6% \u00b7 "
            "SAT 08:30 ET parade returns \u00b7 29 NOV OPEC+ meets")
FOOTER = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 NPR \u00b7 UKMTO \u00b7 ONS \u00b7 KCNA \u00b7 "
          "Xinhua \u00b7 All events Thursday 26 November 2026 \u00b7 [C] confirmed \u00b7 [R] reported \u00b7 [CL] claim")


# --- scene art: every scene is drawn on its own layer, sized to its box,
# --- then pasted, so no art can ever spill over text or a neighbour box.
def art_layer(w, h, kind):
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if kind == "macys":
        d.rectangle([0, 0, w, h], fill=(58, 90, 140, 255))
        for i in range(5):
            x = 8 + i * 30
            d.line([x, 0, x - 12, h], fill=(200, 220, 245, 255), width=2)
        d.ellipse([w // 2 - 52, 6, w // 2 + 52, 52], fill=(178, 34, 34, 255))
        d.ellipse([w // 2 - 30, 30, w // 2 + 30, 62], fill=(240, 200, 60, 255))
        d.polygon([(w // 2 - 52, 40), (w // 2 + 52, 40), (w // 2, 66)],
                  fill=(120, 30, 30, 255))
        for i, bh in enumerate([34, 52, 40, 58, 30]):
            x0 = 6 + i * (w // 10)
            d.rectangle([x0, h - bh, x0 + w // 12, h], fill=(24, 30, 48, 255))
    elif kind == "hormuz":
        d.rectangle([0, 0, w, h], fill=(96, 60, 40, 255))
        d.rectangle([0, h - 26, w, h], fill=(30, 70, 110, 255))
        d.rectangle([w // 2 - 66, h - 58, w // 2 + 66, h - 26],
                    fill=(40, 40, 44, 255))
        d.rectangle([w // 2 - 40, h - 74, w // 2 + 40, h - 58],
                    fill=(60, 60, 66, 255))
        d.ellipse([w // 2 - 18, 4, w // 2 + 6, 28], fill=(240, 140, 30, 255))
        d.ellipse([w // 2 + 2, 12, w // 2 + 26, 34], fill=(250, 200, 60, 255))
        d.ellipse([w // 2 - 34, 2, w // 2 - 8, 22], fill=(90, 90, 95, 255))
        d.ellipse([w // 2 + 14, 0, w // 2 + 40, 18], fill=(70, 70, 75, 255))
    elif kind == "tariff":
        d.rectangle([0, 0, w, h], fill=(16, 60, 60, 255))
        bars = [18, 26, 22, 34, 44, 56]
        bw = w // 8
        for i, bh in enumerate(bars):
            x0 = 14 + i * (bw + 6)
            d.rectangle([x0, h - 10 - bh, x0 + bw, h - 10],
                        fill=(240, 200, 60, 255))
        d.line([(10, h - 16), (w - 10, 12)], fill=(120, 220, 160, 255), width=4)
        d.polygon([(w - 22, 8), (w - 8, 8), (w - 10, 22)], fill=(120, 220, 160, 255))
    elif kind == "gaza":
        d.rectangle([0, 0, w, h], fill=(70, 70, 78, 255))
        d.rectangle([8, h - 12, w - 8, h - 8], fill=(30, 30, 34, 255))
        d.polygon([(w // 2, 2), (w // 2 + 8, 12), (w // 2, 22), (w // 2 - 8, 12)],
                  fill=(250, 200, 60, 255))
        d.ellipse([w // 2 - 5, 8, w // 2 + 5, 18], fill=(240, 120, 30, 255))
    elif kind == "kyiv":
        d.rectangle([0, 0, w, h], fill=(40, 60, 110, 255))
        d.line([(6, 4), (w - 6, h - 6)], fill=(250, 200, 60, 255), width=3)
        d.rectangle([w // 2 - 14, h - 14, w // 2 + 14, h - 4],
                    fill=(24, 30, 48, 255))
    elif kind == "bogor":
        d.rectangle([0, 0, w, h], fill=(60, 90, 70, 255))
        for i in range(3):
            y = 6 + i * 7
            d.arc([4, y, w - 4, y + 10], 0, 180, fill=(180, 220, 230, 255), width=2)
    elif kind == "court":
        d.rectangle([0, 0, w, h], fill=(90, 70, 50, 255))
        d.rectangle([w // 2 - 2, 4, w // 2 + 2, 16], fill=(240, 200, 60, 255))
        d.rectangle([w // 2 - 12, 16, w // 2 + 12, 19], fill=(240, 200, 60, 255))
    elif kind == "atom":
        d.rectangle([0, 0, w, h], fill=(30, 50, 80, 255))
        cx, cy = w // 2, h // 2
        for k in range(3):
            d.ellipse([cx - 12, cy - 6, cx + 12, cy + 6],
                      outline=(120, 200, 220, 255), width=2)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(250, 200, 60, 255))
    elif kind == "space":
        d.rectangle([0, 0, w, h], fill=(12, 16, 34, 255))
        for sx, sy in [(10, 5), (w - 12, 8), (w // 2, 4), (20, h - 6), (w - 20, h - 8)]:
            d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255, 255))
        d.ellipse([w // 2 - 8, h // 2 - 5, w // 2 + 8, h // 2 + 5],
                  fill=(120, 200, 220, 255))
        d.line([(w // 2 - 14, h // 2), (w // 2 + 14, h // 2)],
               fill=(240, 200, 60, 255), width=2)
    elif kind == "chart":
        d.rectangle([0, 0, w, h], fill=(16, 60, 60, 255))
        d.line([(6, 6), (w // 2, h // 2), (w - 6, h - 8)],
               fill=(250, 120, 80, 255), width=3)
    elif kind == "tank":
        d.rectangle([0, 0, w, h], fill=(70, 80, 60, 255))
        d.rectangle([8, h - 12, w - 8, h - 6], fill=(40, 44, 36, 255))
        d.rectangle([w // 2 - 10, h - 18, w // 2 + 10, h - 12],
                    fill=(50, 54, 44, 255))
    elif kind == "fire":
        d.rectangle([0, 0, w, h], fill=(60, 30, 30, 255))
        d.ellipse([w // 2 - 10, 4, w // 2 + 10, 20], fill=(250, 140, 30, 255))
        d.ellipse([w // 2 - 5, 10, w // 2 + 5, 20], fill=(250, 210, 60, 255))
    elif kind == "shield":
        d.rectangle([0, 0, w, h], fill=(40, 50, 90, 255))
        d.polygon([(w // 2, 3), (w // 2 + 10, 7), (w // 2 + 10, 14),
                   (w // 2, 21), (w // 2 - 10, 14), (w // 2 - 10, 7)],
                  fill=(240, 200, 60, 255))
    else:
        d.rectangle([0, 0, w, h], fill=(120, 120, 120, 255))
    return lay


def badge_circle(d, cx, cy, r, text, font):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255))
    tw = d.textlength(text, font=font)
    d.text((cx - tw / 2, cy - r + 2), text, font=font, fill=(255, 255, 255))


def draw_hero(img, d, x, y, w, h, hero):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=(255, 255, 255))
    art_h = 86
    img.paste(art_layer(w - 4, art_h, hero["art"]), (x + 2, y + 2))
    num_f = f(FB, 17)
    tw = d.textlength(hero["num"], font=num_f)
    d.rectangle([x + w - tw - 18, y + 8, x + w - 6, y + 30], fill=RED)
    d.text((x + w - tw - 12, y + 9), hero["num"], font=num_f, fill=(255, 255, 255))
    cy = y + art_h + 14
    tag_f = f(FB, 12)
    d.text((x + 10, cy), hero["tag"], font=tag_f, fill=RED)
    cy += 20
    head_f = f(FB, 19)
    lines = fit(d, hero["head"], head_f, w - 20, 2, "hero head")
    cy = draw_lines(d, lines, x + 10, cy, head_f, INK, 22)
    cy += 2
    deck_f = f(FD, 12)
    lines = fit(d, hero["deck"], deck_f, w - 20, 2, "hero deck")
    cy = draw_lines(d, lines, x + 10, cy, deck_f, (40, 40, 40), 15)
    cy += 4
    why_f = f(FD, 11)
    lines = fit(d, hero["why"], why_f, w - 20, 2, "hero why")
    cy = draw_lines(d, lines, x + 10, cy, why_f, TEAL, 14)
    cy += 6
    stat_f = f(FB, 11)
    lines = fit(d, hero["stat"], stat_f, w - 20, 1, "hero stat")
    d.text((x + 10, y + h - 20), lines[0], font=stat_f, fill=NAVY)
    assert cy <= y + h - 22, "hero text overflows stat strip"


def draw_card(img, d, x, y, w, h, card):
    num, tag, place, head, deck, stat, kind = card
    d.rectangle([x, y, x + w, y + h], outline=(90, 90, 90), width=1, fill=(255, 255, 255))
    art_h = 24
    img.paste(art_layer(w - 2, art_h, kind), (x + 1, y + 1))
    badge_circle(d, x + 13, y + 13, 10, num, f(FB, 10))
    cy = y + art_h + 3
    head_f = f(FB, 11)
    lines = fit(d, place + " " + tag + " \u2014 " + head, head_f, w - 10, 2, "card head " + num)
    cy = draw_lines(d, lines, x + 5, cy, head_f, INK, 13)
    deck_f = f(FD, 9)
    lines = fit(d, deck, deck_f, w - 10, 2, "card deck " + num)
    cy = draw_lines(d, lines, x + 5, cy, deck_f, (50, 50, 50), 11)
    stat_f = f(FB, 8)
    lines = fit(d, stat, stat_f, w - 10, 1, "card stat " + num)
    d.text((x + 5, y + h - 11), lines[0], font=stat_f, fill=NAVY)
    assert cy <= y + h - 12, "card text overflows stat line " + num


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=(188, 214, 232))
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    md = ImageDraw.Draw(lay)
    md.polygon([(28, 8), (138, 8), (150, 34), (120, 62), (60, 58), (30, 30)],
               fill=(157, 185, 138, 255))
    md.polygon([(150, 58), (188, 58), (196, 88), (168, 92), (152, 74)],
               fill=(157, 185, 138, 255))
    md.polygon([(238, 8), (282, 8), (288, 28), (262, 34), (238, 24)],
               fill=(157, 185, 138, 255))
    md.polygon([(244, 36), (292, 36), (298, 74), (268, 82), (246, 60)],
               fill=(157, 185, 138, 255))
    md.polygon([(292, 8), (470, 8), (486, 44), (430, 58), (330, 56), (292, 30)],
               fill=(157, 185, 138, 255))
    md.polygon([(404, 70), (452, 70), (458, 84), (410, 86)], fill=(157, 185, 138, 255))
    pins = [("M", 150, 22), ("H", 332, 40), ("1", 286, 38), ("2", 282, 16),
            ("3", 398, 60), ("4", 304, 26), ("5", 425, 27), ("6", 134, 38),
            ("7", 238, 32), ("8", 312, 18), ("9", 390, 45), ("10", 264, 22)]
    pin_f = f(FB, 9)
    for label, px, py in pins:
        md.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                   outline=(255, 255, 255))
        tw = md.textlength(label, font=pin_f)
        md.text((px - tw / 2, py - 6), label, font=pin_f, fill=(255, 255, 255))
    return lay, pins


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead: title text only, no art touches the letters
    d.rectangle([0, 0, W, 70], fill=NAVY)
    title_f = f(FS, 36)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    assert tw <= W - 40, "masthead title too wide"
    d.text(((W - tw) / 2, 6), title, font=title_f, fill=(255, 255, 255))
    sub_f = f(FB, 14)
    sub = "THURSDAY, 26 NOVEMBER 2026  \u00b7  50 STORIES  \u00b7  15+ REGIONS"
    tw = d.textlength(sub, font=sub_f)
    d.text(((W - tw) / 2, 46), sub, font=sub_f, fill=(240, 200, 60))
    # DATE CHECK band, two lines
    d.rectangle([0, 74, W, 126], fill=(240, 232, 210))
    d.rectangle([0, 74, W, 126], outline=INK, width=1)
    lab_f = f(FB, 12)
    d.text((12, 78), "DATE CHECK", font=lab_f, fill=RED)
    dc_f = f(FD, 11)
    fit(d, DATE_IN, dc_f, W - 130, 1, "date check in")
    fit(d, DATE_OUT, dc_f, W - 130, 1, "date check out")
    d.text((130, 78), DATE_IN, font=dc_f, fill=INK)
    d.text((130, 100), DATE_OUT, font=dc_f, fill=INK)
    # left column: three heroes stacked
    hx, hw, hh = 12, 488, 260
    for i, hero in enumerate(HEROES):
        draw_hero(img, d, hx, 132 + i * (hh + 8), hw, hh, hero)
    # right column: 10 cards, 2 x 5
    cx0, cw, chh = 512, 246, 88
    for i, card in enumerate(CARDS):
        cx = cx0 + (i % 2) * (cw + 8)
        cy = 132 + (i // 2) * (chh + 7)
        draw_card(img, d, cx, cy, cw, chh, card)
    # map: legend as a solid band along the bottom, inside the map box
    mx, my, mw, mh = 512, 604, 500, 96
    map_lay, _pins = draw_map(d, mx, my, mw, mh)
    img.paste(map_lay, (mx, my), map_lay)
    d.rectangle([mx, my + mh - 14, mx + mw, my + mh], fill=NAVY)
    d.text((mx + 4, my + mh - 12),
           "WHERE IT HAPPENED  \u00b7  M MACY'S \u00b7 H HORMUZ \u00b7 1\u201310 = CARD NUMBERS",
           font=f(FB, 9), fill=(255, 255, 255))
    # ALSO, two columns, one line each
    ax, ay = 512, 706
    d.rectangle([ax, ay, ax + 500, ay + 16], fill=NAVY)
    d.text((ax + 6, ay + 2), "ALSO ON 26 NOVEMBER  \u00b7  37 MORE STORIES",
           font=f(FB, 11), fill=(255, 255, 255))
    also_f = f(FD, 9)
    row_h = 10
    for i, (text, tag) in enumerate(ALSO):
        col = i // 19
        row = i % 19
        tx = ax + col * 250
        ty = ay + 20 + row * row_h
        full = tag + " " + text
        # NEVER truncate ALSO items: the old trunc() silently hid over-wide
        # items behind "..." (Belarus 255.0px, NYC 248.3px vs 246px column)
        # with no assertion on the full string at all. Measure the FULL
        # string with the real render font (also_f, 9pt DejaVuSans) against
        # the real column width and fail loudly instead.
        w_full = d.textlength(full, font=also_f)
        assert w_full <= 246, "also %d too wide: %.1fpx > 246px: %r" % (i, w_full, full)
        assert not full.endswith("\u2026"), "also %d ends with ellipsis" % i
        d.text((tx, ty), full, font=also_f, fill=INK)
    # timeline strip above footer
    tl_f = f(FB, 11)
    fit(d, TIMELINE, tl_f, W - 24, 1, "timeline")
    d.rectangle([0, 934, W, 958], fill=(240, 232, 210))
    d.text((12, 939), TIMELINE, font=tl_f, fill=NAVY)
    # footer sources, two lines
    ft_f = f(FD, 10)
    lines = fit(d, FOOTER, ft_f, W - 24, 2, "footer")
    draw_lines(d, lines, 12, 964, ft_f, (60, 60, 60), 13)
    img.save(OUT, "PNG", optimize=True)
    data = open(OUT, "rb").read()
    assert len(data) <= 1048576, "entry.png over 1 MiB: %d" % len(data)
    assert img.size == (1024, 1024)
    print("OK stories=%d heroes=%d cards=%d also=%d bytes=%d sha256=%s"
          % (3 + 10 + len(ALSO), len(HEROES), len(CARDS), len(ALSO),
             len(data), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
