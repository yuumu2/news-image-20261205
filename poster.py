"""Render the supplied 5 December 2026 news pool as a square front page."""

from dataclasses import dataclass
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont


@dataclass(frozen=True)
class Story:
    headline: str
    summary: str
    source: str
    region: str
    field: str
    trust: str
    place: str
    lat: float
    lon: float
    credit: str
    support: str = ""


STORIES = (
    Story(
        "Highway tunnel fire in China kills 26, state media report",
        "A heavy semi-trailer caught fire around midnight between Friday and Saturday inside the Jikeng Tunnel on the Shenyang–Haikou Expressway in Fujian Province, trapping 58 vehicles including a passenger bus. The death toll reported Saturday reached 26 (Xinhua's first Saturday report gave 22); five people including the bus and truck drivers were held by police.",
        "BBC News, 5 Dec 2026 06:05 GMT; Xinhua, 2026-12-05 10:30 Beijing",
        "East Asia", "disaster", "REPORTED", "Fuding, Fujian", 27.2, 120.2, "BBC News / Xinhua",
        "58 vehicles trapped in the Jikeng Tunnel.",
    ),
    Story(
        "Eight killed as militants seize hostages at Pakistan's Reko Diq mine",
        "Militants attacked the Reko Diq copper-gold mining project in Chagai, Balochistan, run by Canada's Barrick. Eight people were killed — five Pakistanis and three foreign nationals — 14 were wounded, and about two dozen to 30 hostages were seized; seven attackers were killed during the rescue operation.",
        "BBC, Sat 5 Dec 2026 (07:13 and 17:18 GMT); Al Jazeera analysis, 5 Dec 2026",
        "South Asia", "conflict/security", "REPORTED", "Reko Diq, Balochistan", 28.9, 62.4, "BBC / Al Jazeera",
        "14 wounded and seven attackers killed.",
    ),
    Story(
        "Russian strikes kill at least 12 in Ukraine; Kaniv dam hit",
        "Russia launched 123 long-range drones and 25 cruise missiles overnight and on Saturday morning; ballistic missiles hit Kyiv and Kaniv, where the Dnipro hydroelectric dam — the town's only roadway across the river — was hit and closed. President Zelenskyy's morning post put the dead at 4; local officials raised the day's toll to at least 12 by evening.",
        "Reuters, KYIV, Dec 5; The Hindu, Dec 5, 21:53 IST",
        "Europe", "war", "REPORTED", "Kyiv", 50.5, 30.5, "Reuters / The Hindu",
        "Russia also launched 25 cruise missiles.",
    ),
    Story(
        "US military executes Fort Hood attacker by firing squad",
        "Former Army major Nidal Hasan, who killed 13 people at Fort Hood, Texas, in 2009, was executed by a US military firing squad on Saturday after the Supreme Court refused a delay — the first execution carried out by the US military since 1961. He was executed at 13:08 local time and pronounced dead at 13:17.",
        "BBC News, 5 Dec 2026 20:56 GMT; Al Jazeera, Dec 5, 2026",
        "North America", "justice", "REPORTED", "Fort Hood, Texas", 31.1, -97.8, "BBC News / Al Jazeera",
        "The Supreme Court refused a delay.",
    ),
    Story(
        "Iran's IRGC says five oil tankers caught fire in the Strait of Hormuz",
        "Iran's Revolutionary Guards navy said five oil tankers caught fire after explosions in the Strait of Hormuz, saying the vessels were transporting crude oil illicitly and using unauthorised routes. Tehran's claim had no independent confirmation in Saturday's wires; an earlier report spoke of three tankers hit by mines.",
        "Al Jazeera, Dec 5, 2026; DW index, Saturday Dec 5",
        "Middle East", "conflict/energy", "CLAIM", "Strait of Hormuz", 26.6, 56.3, "Al Jazeera / DW",
        "No independent confirmation in the wires.",
    ),
    Story(
        "Doha Forum opens with nearly 7,000 delegates from 126 countries",
        'The 24th Doha Forum (Dec 5–6) opened under the theme of rebuilding global trust. Qatar\'s PM called for dialogue and said Qatar and Pakistan were trying everything to advance US–Iran mediation; MI6 chief Blaise Metreweli warned in a surprise speech that Russia is waging sabotage and cyber attacks across Europe and that leaders must "act now" on AI risks.',
        "Al Jazeera, Dec 5, 2026; AP photo caption, Sat 5 Dec 2026 14:28 GMT",
        "Middle East", "diplomacy", "REPORTED", "Doha", 25.3, 51.5, "Al Jazeera / AP",
        "Qatar’s prime minister called for dialogue.",
    ),
    Story(
        "Polls close in The Gambia as Barrow seeks a third term",
        "Gambians voted Saturday in a one-round presidential election, President Adama Barrow seeking a third term against six challengers; the electoral commission said voting was peaceful, with official results due Sunday.",
        "Al Jazeera, Dec 5, 2026; DW, Saturday Dec 5",
        "West Africa", "politics/election", "REPORTED", "Banjul", 13.5, -16.6, "Al Jazeera / DW",
    ),
    Story(
        "Hezbollah chief vows political campaign to defend group's existence",
        "Hezbollah leader Naim Qassem said Saturday the group was launching an indefinite political campaign of protests and civil action against the Lebanese government, after 13 people were sent to trial in a weapons-smuggling case.",
        "Reuters, 2026-12-05; BBC, 5 Dec 2026 18:55 GMT",
        "Middle East", "politics", "REPORTED", "Beirut", 33.9, 35.5, "Reuters / BBC",
    ),
    Story(
        "Greece takes tax portal offline after cyber-attack",
        "Greece temporarily shut down its tax portal on Saturday in response to a cyber-attack on the government's core digital systems; the site was offline for nearly three hours while authorities investigated.",
        "BBC News, 5 Dec 2026 20:16 GMT",
        "Europe", "cyber/security", "REPORTED", "Athens", 38.0, 23.7, "BBC News",
    ),
    Story(
        "Ghana 7-0 and South Africa 3-0 edge closer to Women's World Cup spot",
        "Ghana and South Africa finished top of the inter-confederation playoff preliminary phase in Morocco, both on nine points: Ghana beat Papua New Guinea 7-0 with five goals from Ajegipina Zakaria, and South Africa beat Uzbekistan 3-0 without conceding in the stage.",
        "Reuters, Sat 5 Dec 2026 19:15 GMT",
        "Africa", "sport", "REPORTED", "Morocco", 31.8, -7.1, "Reuters",
    ),
    Story(
        "Cuba condemns leaflet plane over Havana as airspace violation",
        'Cuba condemned a small plane that dropped leaflets over Havana urging "independence", calling it a violation of its airspace; the pilot was reported to be Canadian.',
        "BBC News, 5 Dec 2026 15:55 GMT",
        "Caribbean", "politics", "REPORTED", "Havana", 23.1, -82.4, "BBC News",
    ),
    Story(
        "China and France pledge deeper economic and financial cooperation",
        "Chinese Vice Premier He Lifeng held videolink talks Saturday with French Economy and Finance Minister Roland Lescure, saying China stands ready to strengthen economic and financial cooperation and provide stability for China–France and China–EU trade.",
        "Xinhua, BEIJING, Dec. 5, 21:39 Beijing time",
        "East Asia / Europe", "economy/diplomacy", "OFFICIAL", "Beijing", 39.9, 116.4, "Xinhua",
    ),
    Story(
        "Trump names Mike Waltz as White House press secretary",
        "President Trump named UN ambassador Mike Waltz as his new White House press secretary, to start January 1 — the third of his second term — after Katie Zacharia resigned after just five days in the role.",
        "BBC News, 5 Dec 2026 05:25 GMT; Al Jazeera, Dec 5",
        "North America", "politics", "REPORTED", "Washington DC", 38.9, -77.0, "BBC News / Al Jazeera",
    ),
    Story(
        "Trump posthumously pardons jazz legend Billie Holiday",
        "Trump issued a posthumous pardon for jazz singer Billie Holiday, who died in 1959, over her 1947 narcotics-possession conviction — part of a batch of more than 60 pardons and commutations issued Saturday.",
        "BBC World, Dec 5, 2026, 06:55; Al Jazeera, Dec 5",
        "North America", "politics/culture", "REPORTED", "Washington DC, nudged", 38.0, -78.5, "BBC World / Al Jazeera",
    ),
    Story(
        "Mangione's lawyers ask for a 25-year maximum sentence",
        'Lawyers for Luigi Mangione, 28, who pleaded guilty in August to federal charges for the 2024 murder of UnitedHealthcare CEO Brian Thompson, asked a federal judge to sentence him to no more than 25 years; Mangione said he is "not a hero".',
        "BBC News, 5 Dec 2026 20:46 GMT",
        "North America", "justice", "REPORTED", "New York", 40.7, -74.0, "BBC News",
    ),
)

FIGURES = (
    ("26", "killed in Fujian tunnel fire"),
    ("123", "drones launched at Ukraine"),
    ("1961", "last prior US military execution"),
    ("~7,000", "delegates at Doha Forum"),
)

TIMELINE = (
    ("~16:00*", "Fujian tunnel fire begins"),
    ("05:25", "BBC reports Waltz appointment"),
    ("06:05", "BBC reports Fujian toll of 26"),
    ("07:13", "BBC reports mine hostage attack"),
    ("13:39", "Xinhua reports China–France talks"),
    ("14:28", "AP caption on MI6 chief in Doha"),
    ("15:11", "SCMP reports Gambia election"),
    ("15:55", "BBC reports Havana leaflet flight"),
    ("17:18", "BBC updates mine death toll"),
    ("18:55", "BBC reports Hezbollah campaign"),
    ("19:08", "Hasan executed at Fort Hood"),
    ("19:15", "Reuters reports playoff wins"),
    ("20:16", "BBC reports Greek portal outage"),
)

DATE_CHECK = (
    ("03 DEC", "Sarov blast, Ebola count, El Niño outlook"),
    ("04 DEC", "US F-16 downed near Hormuz"),
    ("04 DEC", "US measles count, Bolton sentence"),
    ("04 DEC", "Papua unrest toll, Friday market closes"),
    ("06 DEC", "Bank of Japan rate preview, Azores floods"),
)

# Simplified coastline silhouettes in longitude/latitude. The dots sample
# these shapes and the pins use the same equirectangular projection.
LAND = (
    ((-168, 65), (-150, 72), (-128, 71), (-113, 74), (-94, 68), (-81, 73),
     (-62, 60), (-56, 49), (-69, 45), (-81, 27), (-89, 29), (-95, 18),
     (-84, 15), (-78, 8), (-84, 8), (-99, 19), (-114, 29), (-124, 42),
     (-131, 55), (-150, 59), (-162, 55)),
    ((-73, 78), (-54, 83), (-21, 79), (-21, 68), (-43, 59), (-57, 65)),
    ((-81, 9), (-73, 12), (-61, 9), (-49, 1), (-35, -7), (-40, -21),
     (-55, -34), (-65, -55), (-73, -51), (-75, -34), (-80, -14)),
    ((-18, 15), (-10, 32), (3, 37), (14, 33), (30, 32), (41, 14),
     (51, 11), (42, -11), (33, -25), (20, -35), (15, -29), (12, -16),
     (8, 4), (-6, 5)),
    ((-10, 36), (-10, 44), (0, 51), (12, 55), (21, 70), (41, 69),
     (57, 72), (79, 74), (109, 76), (138, 72), (161, 68), (178, 66),
     (163, 56), (144, 58), (135, 47), (129, 40), (121, 38), (121, 23),
     (109, 17), (106, 9), (103, 2), (96, 10), (91, 21), (83, 21),
     (77, 8), (69, 21), (61, 26), (56, 24), (51, 13), (43, 12),
     (35, 29), (26, 40), (17, 39), (12, 44), (5, 44), (0, 37)),
    ((112, -22), (122, -16), (131, -12), (142, -15), (146, -20),
     (154, -28), (149, -38), (137, -35), (126, -32), (115, -35)),
    ((95, 6), (107, 1), (120, 1), (136, -4), (151, -7), (148, -10),
     (134, -8), (119, -9), (106, -6)),
    ((167, -34), (179, -37), (173, -45), (166, -47)),
    ((47, -13), (51, -16), (47, -26), (43, -24)),
    ((130, 31), (142, 45), (146, 43), (137, 34)),
)

PAPER = "#f5f1e8"
INK = "#172b2c"
MUTED = "#405858"
RULE = "#c6cdc0"
RED = "#ae3926"
WHITE = "#fffdf6"
TEAL = "#154245"
MINT = "#c7e7d8"
TRUST = {
    "REPORTED": ("#dbe7e2", "#234b4a"),
    "OFFICIAL": ("#dce7bf", "#384617"),
    "CLAIM": ("#f5d6aa", "#683a1e"),
}


@lru_cache(maxsize=None)
def font(size, face="regular"):
    filenames = {
        "regular": "DejaVuSans.ttf",
        "bold": "DejaVuSans-Bold.ttf",
        "mono": "DejaVuSansMono-Bold.ttf",
        "serif": "DejaVuSerif-Bold.ttf",
    }
    return ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/" + filenames[face], size
    )


def label(draw, x, y, value, size, color=INK, face="regular", anchor="lt"):
    draw.text((x, y), value, font=font(size, face), fill=color, anchor=anchor)


def wrap(value, width, size, face):
    lines = [""]
    for word in value.split():
        candidate = " ".join(filter(None, (lines[-1], word)))
        if lines[-1] and font(size, face).getlength(candidate) > width:
            lines.append(word)
        else:
            lines[-1] = candidate
    return lines


def draw_card(draw, number, story, x, y, lead):
    width = 312
    height = 116 if lead else 67
    draw.rectangle((x, y, x + width, y + height), fill=WHITE)
    draw.line((x, y, x + width, y), fill=RED if lead else RULE, width=2)
    draw.rectangle((x + 9, y + 8, x + 32, y + 25), fill=TEAL)
    label(draw, x + 20, y + 17, f"{number:02}", 11, WHITE, "mono", "mm")
    kicker = f"{story.region} · {story.field}".upper()
    label(draw, x + 39, y + 12, kicker, 10, MUTED, "mono")
    size = 19 if lead else 14
    face = "serif" if lead else "bold"
    lines = wrap(story.headline, width - 20, size, face)
    while not lead and len(lines) > 2:
        size -= 1
        lines = wrap(story.headline, width - 20, size, face)
    for row, line in enumerate(lines):
        label(draw, x + 10, y + (31 if lead else 24) + row * (size + 1),
              line, size, INK, face)
    if lead:
        label(draw, x + 10, y + 91, story.support, 11, MUTED)
    label(draw, x + 10, y + height - 12, story.credit, 9, MUTED, "mono")
    chip_bg, chip_ink = TRUST[story.trust]
    chip_width = round(font(9, "mono").getlength(story.trust)) + 12
    right = x + width - 9
    chip_top = y + height - (17 if lead else 13)
    draw.rectangle((right - chip_width, chip_top, right, y + height - 2),
                   fill=chip_bg)
    label(draw, right - 6, chip_top + (4 if lead else 2), story.trust, 9,
          chip_ink, "mono", "rt")


def draw_map(draw):
    x, y = 44, 754
    width, height = 350, 164

    def project(lon, lat):
        return round(x + (lon + 180) * width / 360), round(y + (83 - lat) * height / 150)

    mask = Image.new("1", (1024, 1024))
    land_draw = ImageDraw.Draw(mask)
    for coast in LAND:
        land_draw.polygon([project(lon, lat) for lon, lat in coast], fill=1)
    for dot_y in range(y, y + height, 4):
        for dot_x in range(x, x + width, 4):
            if mask.getpixel((dot_x, dot_y)):
                draw.ellipse((dot_x, dot_y, dot_x + 1, dot_y + 1), fill="#79a6a0")

    # Leader lines keep the clustered pins readable and retain their coordinates.
    offsets = (
        (15, 15), (18, 12), (4, -17), (-16, 14), (17, 27), (-2, 39),
        (-14, 12), (12, 12), (-14, -5), (-18, -3), (9, 23), (13, -13),
        (-17, -14), (-2, 13), (18, -12),
    )
    pins = []
    for number, (story, (dx, dy)) in enumerate(zip(STORIES, offsets), 1):
        px, py = project(story.lon, story.lat)
        bx, by = px + dx, py + dy
        draw.line((px, py, bx, by), fill=MINT)
        draw.ellipse((px - 1, py - 1, px + 1, py + 1), fill=WHITE)
        pins.append((number, bx, by))
    for number, bx, by in pins:
        draw.ellipse((bx - 8, by - 8, bx + 8, by + 8), fill=WHITE, outline=TEAL)
        label(draw, bx, by, str(number), 9, INK, "mono", "mm")


def draw_reference(draw):
    draw.rectangle((32, 716, 992, 978), fill=TEAL)
    for x in (410, 703):
        draw.line((x, 729, x, 964), fill="#688987")
    for x, title in ((45, "WORLD MAP"), (423, "SATURDAY IN UTC"), (716, "DATE CHECK")):
        label(draw, x, 731, title, 16, WHITE, "bold")
    draw_map(draw)
    label(draw, 45, 909, "PIN NUMBERS MATCH THE STORY CARDS", 10, MINT, "mono")
    draw.line((45, 926, 396, 926), fill="#688987")
    for x, key, meaning in (
        (45, "OFFICIAL", "Primary source"),
        (157, "REPORTED", "Established newsroom"),
        (283, "CLAIM", "Single-source or unverified"),
    ):
        bg, fg = TRUST[key]
        draw.rectangle((x, 936, x + 57, 950), fill=bg)
        label(draw, x + 5, 939, key, 9, fg, "mono")
        label(draw, x, 956, meaning, 9, WHITE)

    for row, (time, event) in enumerate(TIMELINE):
        y = 754 + row * 15
        label(draw, 423, y, time, 10, MINT, "mono")
        label(draw, 479, y, event, 11, WHITE)
    label(draw, 423, 955, "* Previous UTC day · Saturday in Fuding", 10, MINT)

    label(draw, 716, 754, "Items omitted from the Saturday edition", 11, MINT)
    for row, (date, event) in enumerate(DATE_CHECK):
        y = 778 + row * 36
        draw.line((716, y - 7, 979, y - 7), fill="#688987")
        label(draw, 716, y + 2, date, 10, MINT, "mono")
        for n, line in enumerate(wrap(event, 210, 12, "regular")):
            label(draw, 769, y + 2 + n * 14, line, 12, WHITE)


def render():
    """Return the finished 1024 × 1024 RGB image."""
    image = Image.new("RGB", (1024, 1024), PAPER)
    draw = ImageDraw.Draw(image)
    draw.rectangle((32, 25, 992, 28), fill=RED)
    label(draw, 32, 38, "WORLD NEWS  /  FULL-DAY EDITION", 13, RED, "mono")
    label(draw, 992, 38, "15 stories · 7 regions · 9 fields", 13, INK, "mono", "rt")
    masthead = "SATURDAY 5 DECEMBER 2026"
    size = 64
    while font(size, "serif").getlength(masthead) > 960:
        size -= 1
    label(draw, 32, 60, masthead, size, INK, "serif")
    label(draw, 32, 115,
          "A deadly tunnel fire in Fujian, new strikes on Ukraine and a call for dialogue in Doha.",
          17, INK)
    draw.rectangle((32, 142, 992, 216), fill=TEAL)
    for index, (figure, caption) in enumerate(FIGURES):
        x = 32 + index * 240
        if index:
            draw.line((x, 151, x, 207), fill="#688987")
        label(draw, x + 12, 149, figure, 38, WHITE, "serif")
        label(draw, x + 12, 195, caption, 12, MINT, "bold")
    label(draw, 32, 228, "THE LEAD STORIES", 13, RED, "mono")
    label(draw, 32, 485, "ALSO ON SATURDAY", 13, RED, "mono")
    for number, story in enumerate(STORIES, 1):
        lead = number <= 6
        row, col = divmod(number - (1 if lead else 7), 3)
        draw_card(draw, number, story, 32 + col * 324,
                  (244 + row * 120) if lead else (503 + row * 71), lead)
    draw_reference(draw)
    label(draw, 32, 990, "5 DECEMBER 2026  /  WORLD NEWS", 10, MUTED, "mono")
    label(draw, 992, 990, "MAKE.FUN  /  NEWS-IMAGE-20261205", 10, MUTED, "mono", "rt")
    return image
