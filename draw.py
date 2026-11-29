#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up the world news
of Saturday 28 November 2026. Flat vector-style art, drawn with PIL only."""
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1024, 1024
BG = (248, 244, 233)
NAVY = (20, 33, 61)
RED = (185, 28, 28)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
TEAL = (14, 116, 144)
GREEN = (34, 120, 70)

F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w, draw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, color=INK, leading=19):
    for line in wrap(text, fnt, max_w, draw):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline_panel(draw, x, y, w, h, kicker, kcolor, title, body, art):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=PANEL,
                           outline=(200, 190, 170), width=1)
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=6, fill=kcolor)
    draw.rectangle([x, y + 15, x + w, y + 30], fill=kcolor)
    draw.text((x + 12, y + 6), kicker, font=font(FB, 15), fill=WHITE)
    art(draw, x + 10, y + 38, w - 20, 84)
    ty = y + 128
    ty = para(draw, x + 12, ty, title, font(FB, 20), w - 24, NAVY, 24)
    para(draw, x + 12, ty + 4, body, font(F, 13), w - 24, INK, 17)


def star4(draw, cx, cy, r, color):
    draw.polygon([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28),
                  (cx + r, cy), (cx + r * 0.28, cy + r * 0.28),
                  (cx, cy + r), (cx - r * 0.28, cy + r * 0.28),
                  (cx - r, cy), (cx - r * 0.28, cy - r * 0.28)],
                 fill=color)


def art_ballot(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(226, 236, 245))
    # two gold pennant flags on poles
    for cx in (x + 24, x + 276):
        draw.line([(cx, y + 14), (cx, y + 88)], fill=GREY, width=3)
        draw.polygon([(cx, y + 14), (cx + 26, y + 22), (cx, y + 30)],
                     fill=GOLD)
    star4(draw, x + 62, y + 20, 7, GOLD)
    star4(draw, x + 246, y + 30, 6, GOLD)
    # ballot box with red lid and slot
    draw.rectangle([x + 100, y + 42, x + 200, y + 84], fill=NAVY)
    draw.rectangle([x + 100, y + 42, x + 200, y + 54], fill=RED)
    draw.rectangle([x + 128, y + 46, x + 172, y + 50], fill=WHITE)
    # ballot paper sliding in, tilted, with a red tick
    draw.polygon([(x + 132, y + 14), (x + 170, y + 10), (x + 170, y + 44),
                  (x + 132, y + 48)], fill=WHITE, outline=GREY)
    draw.line([(x + 140, y + 34), (x + 148, y + 42), (x + 164, y + 20)],
              fill=RED, width=4)
    # pencil leaning on the box
    draw.line([(x + 216, y + 48), (x + 236, y + 82)], fill=(240, 190, 40),
              width=6)
    draw.polygon([(x + 236, y + 82), (x + 242, y + 88), (x + 232, y + 88)],
                 fill=(60, 60, 60))


def draw_jet(draw, x, y, s=1.0, color=(52, 52, 62)):
    """Fighter jet, top view, nose pointing right. s scales the shape."""
    pts = [(x + 38 * s, y + 6 * s), (x + 22 * s, y + 2 * s),
           (x + 11 * s, y + 0 * s), (x + 15 * s, y + 5 * s),
           (x + 3 * s, y + 3 * s), (x + 0 * s, y + 6 * s),
           (x + 3 * s, y + 9 * s), (x + 15 * s, y + 7 * s),
           (x + 11 * s, y + 12 * s), (x + 22 * s, y + 10 * s)]
    draw.polygon(pts, fill=color)
    draw.ellipse([x + 25 * s, y + 4.5 * s, x + 31 * s, y + 7.5 * s],
                 fill=(130, 170, 210))
    # twin contrails behind the tail
    draw.line([(x - 2 * s, y + 4 * s), (x - 16 * s, y + 3 * s)],
              fill=(150, 160, 170), width=2)
    draw.line([(x - 2 * s, y + 8 * s), (x - 16 * s, y + 9 * s)],
              fill=(150, 160, 170), width=2)


def art_taiwan(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(205, 232, 240))
    # sea waves bottom-right
    for wy, wl in ((y + 76, 26), (y + 82, 18)):
        draw.arc([x + 218, wy, x + 218 + wl, wy + 10], 180, 360,
                 fill=(90, 150, 180), width=2)
    # Taiwan island: long leaf shape, wide north, tapering south
    island = [(x + 138, y + 6), (x + 156, y + 8), (x + 168, y + 22),
              (x + 174, y + 40), (x + 166, y + 58), (x + 154, y + 76),
              (x + 144, y + 80), (x + 138, y + 62), (x + 130, y + 42),
              (x + 128, y + 20)]
    draw.polygon(island, fill=GREEN, outline=(20, 80, 45))
    # Taipei marker + label
    draw.ellipse([x + 145, y + 12, x + 153, y + 20], fill=GOLD,
                 outline=(150, 110, 0))
    draw.text((x + 166, y + 8), "TAIPEI", font=font(FB, 11), fill=NAVY)
    # fighter jets overhead
    draw_jet(draw, x + 22, y + 12, 0.9)
    draw_jet(draw, x + 218, y + 30, 0.9)
    # warship bottom-right
    draw.polygon([(x + 208, y + 66), (x + 288, y + 66), (x + 280, y + 80),
                  (x + 216, y + 80)], fill=(70, 70, 80))
    draw.rectangle([x + 236, y + 56, x + 256, y + 66], fill=(70, 70, 80))
    draw.line([(x + 246, y + 56), (x + 246, y + 46)], fill=(70, 70, 80),
              width=2)
    draw.polygon([(x + 246, y + 46), (x + 258, y + 49), (x + 246, y + 52)],
                 fill=RED)
    # ballot slip bottom-left
    draw.rectangle([x + 14, y + 56, x + 74, y + 86], fill=WHITE,
                   outline=GREY)
    draw.line([(x + 22, y + 78), (x + 30, y + 84), (x + 48, y + 64)],
              fill=RED, width=4)


def art_blast(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(245, 226, 200))
    # ground strip
    draw.rectangle([x, y + 80, x + w, y + h], fill=(222, 196, 160))
    # school building with roof, windows and door
    draw.rectangle([x + 56, y + 54, x + 186, y + 88], fill=(146, 94, 52))
    draw.polygon([(x + 48, y + 56), (x + 121, y + 38), (x + 194, y + 56)],
                 fill=(120, 60, 40))
    for wx in (x + 68, x + 102, x + 140, x + 168):
        draw.rectangle([wx, y + 64, wx + 14, y + 78], fill=(255, 240, 180))
    draw.rectangle([x + 114, y + 70, x + 128, y + 88], fill=(70, 40, 20))
    # depot shed beside the school
    draw.rectangle([x + 200, y + 64, x + 252, y + 88], fill=(120, 110, 95))
    draw.polygon([(x + 196, y + 66), (x + 226, y + 54), (x + 256, y + 66)],
                 fill=(80, 70, 60))
    draw.rectangle([x + 220, y + 72, x + 232, y + 88], fill=(60, 50, 40))
    # explosion: layered cloud bursting above the roof apex
    cx, cy = x + 121, y + 26
    draw.ellipse([cx - 42, cy - 20, cx + 42, cy + 20], fill=(180, 40, 20))
    draw.ellipse([cx - 30, cy - 14, cx + 30, cy + 14], fill=(234, 88, 12))
    draw.ellipse([cx - 17, cy - 9, cx + 17, cy + 9], fill=(251, 191, 36))
    # grey smoke puffs rising
    for sx, sy, sr in ((cx - 30, cy - 26, 9), (cx + 4, cy - 30, 11),
                       (cx + 32, cy - 24, 8)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(130, 125, 118))
    # debris specks
    for dx, dy in ((cx - 52, cy + 6), (cx + 56, cy - 2), (cx - 44, cy - 14),
                   (cx + 48, cy + 12), (cx + 62, cy - 18)):
        draw.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=(90, 60, 40))


def region_box(draw, x, y, w, h, title, color, items):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=PANEL,
                           outline=(200, 190, 170), width=1)
    draw.rounded_rectangle([x, y, x + w, y + 28], radius=6, fill=color)
    draw.rectangle([x, y + 14, x + w, y + 28], fill=color)
    draw.text((x + 12, y + 5), title, font=font(FB, 16), fill=WHITE)
    cy = y + 36
    bf, rf = font(FB, 14), font(F, 14)
    for lead, rest in items:
        text = lead + rest
        lines = wrap(text, rf, w - 26, draw)
        for i, line in enumerate(lines):
            if i == 0:
                draw.text((x + 12, cy), "\u2022", font=bf, fill=color)
                draw.text((x + 26, cy), line, font=rf, fill=INK)
            else:
                draw.text((x + 26, cy), line, font=rf, fill=INK)
            cy += 17
        cy += 2
    return cy


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # Masthead
    d.rectangle([0, 0, W, 64], fill=NAVY)
    d.ellipse([22, 12, 54, 44], outline=GOLD, width=3)
    d.ellipse([30, 20, 46, 36], fill=TEAL)
    d.text((70, 10), "THE WORLD IN ONE DAY", font=font(FB, 42), fill=WHITE)
    d.text((830, 22), "ONE PAGE \u2022 ONE DAY", font=font(FB, 14), fill=GOLD)
    # Date banner
    d.rectangle([0, 64, W, 106], fill=RED)
    d.text((512, 71), "SATURDAY 28 NOVEMBER 2026",
           font=font(FB, 30), fill=WHITE, anchor="ma")
    d.rectangle([0, 106, W, 110], fill=GOLD)

    headline_panel(d, 10, 118, 320, 254, "AUSTRALIA \u2014 VICTORIA VOTES",
                   NAVY, "CONSERVATIVES WIN IN A LANDSLIDE",
                   "Ending 12 years of Labor rule. Jess Wilson to become "
                   "the first popularly elected female premier.",
                   art_ballot)
    headline_panel(d, 352, 118, 320, 254, "TAIWAN VOTES", TEAL,
                   "ELECTION DAY UNDER CHINESE PRESSURE",
                   "Local polls in 22 cities and counties plus a "
                   "nuclear-power referendum, as China sends 33 warplanes "
                   "and 8 warships around the island. DPP wins 10 of 22 "
                   "races.", art_taiwan)
    headline_panel(d, 694, 118, 320, 254, "AFGHANISTAN \u2014 KUNAR BLAST",
                   RED, "7 STUDENTS KILLED IN DEPOT BLAST",
                   "Explosion at a mining-explosives depot beside a middle "
                   "school in Asadabad kills 7 and injures up to 99. "
                   "Officials blame negligence.", art_blast)

    region_box(d, 10, 380, 497, 252, "ASIA", TEAL, [
        ("Myanmar: ", "school airstrike kills at least 30 (reported Sat "
         "28 Nov; the strike was Thu)."),
        ("Thailand: ", "to ban exports of chemicals used in Myanmar "
         "rare-earth mining from Mon."),
        ("India: ", "police use water cannon on a protest outside Meta "
         "offices."),
        ("Cricket: ", "NZ 356 (Blundell 89, Akash Deep 5/99); India 116/6 "
         "at stumps, day 2 of the 2nd Test."),
        ("Indonesia: ", "weighs first subsidised fuel price hike in five "
         "years (Reuters)."),
        ("Kamchatka: ", "magnitude 6.7 quake strikes deep off Russia's "
         "Pacific coast."),
    ])
    region_box(d, 517, 380, 497, 252, "EUROPE", NAVY, [
        ("Albania: ", "protest turns violent in Tirana on Independence "
         "Day \u2014 tear gas, water cannon; thousands demand PM Rama "
         "resign."),
        ("Spain: ", "votes Sun in a snap election; final polls put the "
         "People's Party ahead."),
        ("F1 Qatar GP: ", "Russell on pole (1:21.695); Mercedes lock out "
         "the front row."),
        ("Davis Cup: ", "Italy reach the final \u2014 Musetti wins "
         "singles and doubles."),
        ("Sport: ", "Ireland beat Australia in rugby; Man Utd lose 0\u20134 "
         "to Brentford."),
        ("Falklands: ", "court rejects Argentina's bid to stop UK oil "
         "activity."),
    ])
    region_box(d, 10, 640, 497, 252, "MIDDLE EAST", (122, 62, 20), [
        ("Saudi Arabia: ", "air defences intercept a Houthi cruise "
         "missile aimed at Riyadh."),
        ("Sanaa: ", "Saudi strikes wound at least 15."),
        ("Gaza: ", "Israeli strike kills two MSF staff outside a Gaza "
         "City clinic (reported Sat 28 Nov; strike late Fri)."),
        ("Libya: ", "Zelenskyy says Ukraine sank a Russian warship at a "
         "Libyan naval base."),
        ("Iran: ", "US rejects Tehran's claims on seized tankers and USS "
         "Abraham Lincoln near Hormuz."),
        ("Kuwait: ", "Italy says drone that killed 2 Italians was made "
         "in Iran; Tehran denies it."),
    ])
    region_box(d, 517, 640, 497, 252, "NORTH AMERICA", (90, 40, 110), [
        ("Macy's Parade: ", "100th Thanksgiving Parade marches Sat after "
         "its first-ever weather postponement."),
        ("Storm: ", "hundreds of thousands still without power Sat after "
         "the Thanksgiving storm."),
        ("Trump case: ", "US appeals court orders a fresh look at moving "
         "the hush-money case to federal court."),
        ("Cyber: ", "hackers breach the US Air Force's Cloud One "
         "platform."),
        ("NBA: ", "Spurs edge Lakers into the NBA Cup knockout stage."),
        ("Black Friday: ", "US online sales to cross $13bn, Adobe says."),
        ("Canada: ", "Supreme Court upholds Quebec's religious-symbols "
         "ban."),
    ])

    # Bottom row: Latin America + Africa (left), unverified claim (right)
    region_box(d, 10, 900, 497, 114, "LATIN AMERICA & AFRICA", GREEN, [
        ("Peru: ", "Air Force helicopter crashes in the VRAEM valley on a "
         "rescue mission \u2014 8 killed, pilot sole survivor."),
        ("Uganda: ", "begins Africa's first trial of an mRNA vaccine "
         "against Bundibugyo Ebola."),
    ])
    d.rounded_rectangle([517, 900, 1014, 1014], radius=6, fill=(255, 248, 220),
                        outline=(200, 160, 60), width=2)
    d.rounded_rectangle([517, 900, 1014, 928], radius=6, fill=(150, 100, 0))
    d.rectangle([517, 914, 1014, 928], fill=(150, 100, 0))
    d.text((529, 905), "CLAIM \u2014 UNVERIFIED", font=font(FB, 16),
           fill=WHITE)
    para(d, 529, 934,
         "Russia claims its defences shot down 1,246 Ukrainian drones "
         "overnight, 400+ headed for Moscow \u2014 a record claim that "
         "could not be verified. Kyiv proposes a Black Sea ceasefire.",
         font(F, 14), 473, INK, 18)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
