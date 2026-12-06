"""Saturday world news, rendered as a single editorial poster."""

from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont


STORIES = ({'id': 'L1',
  'headline': 'Highway tunnel fire in China kills 26, state media report',
  'summary': 'A heavy semi-trailer caught fire around midnight between Friday and Saturday inside the '
             'Jikeng Tunnel on the Shenyang–Haikou Expressway in Fujian Province, trapping 58 vehicles '
             "including a passenger bus. The death toll reported Saturday reached 26 (Xinhua's first "
             'Saturday report gave 22); five people including the bus and truck drivers were held by '
             'police.',
  'source': 'BBC News, 5 Dec 2026 06:05 GMT; Xinhua, 2026-12-05 10:30 Beijing',
  'region': 'East Asia',
  'field': 'disaster',
  'tag': 'REPORTED',
  'place': 'Fuding, Fujian',
  'lat': 27.2,
  'lon': 120.2},
 {'id': 'L2',
  'headline': "Eight killed as militants seize hostages at Pakistan's Reko Diq mine",
  'summary': 'Militants attacked the Reko Diq copper-gold mining project in Chagai, Balochistan, run by '
             "Canada's Barrick. Eight people were killed — five Pakistanis and three foreign nationals "
             '— 14 were wounded, and about two dozen to 30 hostages were seized; seven attackers were '
             'killed during the rescue operation.',
  'source': 'BBC, Sat 5 Dec 2026 (07:13 and 17:18 GMT); Al Jazeera analysis, 5 Dec 2026',
  'region': 'South Asia',
  'field': 'conflict/security',
  'tag': 'REPORTED',
  'place': 'Reko Diq, Balochistan',
  'lat': 28.9,
  'lon': 62.4},
 {'id': 'L3',
  'headline': 'Russian strikes kill at least 12 in Ukraine; Kaniv dam hit',
  'summary': 'Russia launched 123 long-range drones and 25 cruise missiles overnight and on Saturday '
             'morning; ballistic missiles hit Kyiv and Kaniv, where the Dnipro hydroelectric dam — the '
             "town's only roadway across the river — was hit and closed. President Zelenskyy's morning "
             "post put the dead at 4; local officials raised the day's toll to at least 12 by evening.",
  'source': 'Reuters, KYIV, Dec 5; The Hindu, Dec 5, 21:53 IST',
  'region': 'Europe',
  'field': 'war',
  'tag': 'REPORTED',
  'place': 'Kyiv',
  'lat': 50.5,
  'lon': 30.5},
 {'id': 'L4',
  'headline': 'US military executes Fort Hood attacker by firing squad',
  'summary': 'Former Army major Nidal Hasan, who killed 13 people at Fort Hood, Texas, in 2009, was '
             'executed by a US military firing squad on Saturday after the Supreme Court refused a '
             'delay — the first execution carried out by the US military since 1961. He was executed at '
             '13:08 local time and pronounced dead at 13:17.',
  'source': 'BBC News, 5 Dec 2026 20:56 GMT; Al Jazeera, Dec 5, 2026',
  'region': 'North America',
  'field': 'justice',
  'tag': 'REPORTED',
  'place': 'Fort Hood, Texas',
  'lat': 31.1,
  'lon': -97.8},
 {'id': 'L5',
  'headline': "Iran's IRGC says five oil tankers caught fire in the Strait of Hormuz",
  'summary': "Iran's Revolutionary Guards navy said five oil tankers caught fire after explosions in "
             'the Strait of Hormuz, saying the vessels were transporting crude oil illicitly and using '
             "unauthorised routes. Tehran's claim had no independent confirmation in Saturday's wires; "
             'an earlier report spoke of three tankers hit by mines.',
  'source': 'Al Jazeera, Dec 5, 2026; DW index, Saturday Dec 5',
  'region': 'Middle East',
  'field': 'conflict/energy',
  'tag': 'CLAIM',
  'place': 'Strait of Hormuz',
  'lat': 26.6,
  'lon': 56.3},
 {'id': 'L6',
  'headline': 'Doha Forum opens with nearly 7,000 delegates from 126 countries',
  'summary': "The 24th Doha Forum (Dec 5–6) opened under the theme of rebuilding global trust. Qatar's "
             'PM called for dialogue and said Qatar and Pakistan were trying everything to advance '
             'US–Iran mediation; MI6 chief Blaise Metreweli warned in a surprise speech that Russia is '
             'waging sabotage and cyber attacks across Europe and that leaders must "act now" on AI '
             'risks.',
  'source': 'Al Jazeera, Dec 5, 2026; AP photo caption, Sat 5 Dec 2026 14:28 GMT',
  'region': 'Middle East',
  'field': 'diplomacy',
  'tag': 'REPORTED',
  'place': 'Doha',
  'lat': 25.3,
  'lon': 51.5},
 {'id': 'C1',
  'headline': 'Polls close in The Gambia as Barrow seeks a third term',
  'summary': 'Gambians voted Saturday in a one-round presidential election, President Adama Barrow '
             'seeking a third term against six challengers; the electoral commission said voting was '
             'peaceful, with official results due Sunday.',
  'source': 'Al Jazeera, Dec 5, 2026; DW, Saturday Dec 5',
  'region': 'West Africa',
  'field': 'politics/election',
  'tag': 'REPORTED',
  'place': 'Banjul',
  'lat': 13.5,
  'lon': -16.6},
 {'id': 'C2',
  'headline': "Hezbollah chief vows political campaign to defend group's existence",
  'summary': 'Hezbollah leader Naim Qassem said Saturday the group was launching an indefinite '
             'political campaign of protests and civil action against the Lebanese government, after 13 '
             'people were sent to trial in a weapons-smuggling case.',
  'source': 'Reuters, 2026-12-05; BBC, 5 Dec 2026 18:55 GMT',
  'region': 'Middle East',
  'field': 'politics',
  'tag': 'REPORTED',
  'place': 'Beirut',
  'lat': 33.9,
  'lon': 35.5},
 {'id': 'C3',
  'headline': 'Greece takes tax portal offline after cyber-attack',
  'summary': 'Greece temporarily shut down its tax portal on Saturday in response to a cyber-attack on '
             "the government's core digital systems; the site was offline for nearly three hours while "
             'authorities investigated.',
  'source': 'BBC News, 5 Dec 2026 20:16 GMT',
  'region': 'Europe',
  'field': 'cyber/security',
  'tag': 'REPORTED',
  'place': 'Athens',
  'lat': 38.0,
  'lon': 23.7},
 {'id': 'C4',
  'headline': "Ghana 7-0 and South Africa 3-0 edge closer to Women's World Cup spot",
  'summary': 'Ghana and South Africa finished top of the inter-confederation playoff preliminary phase '
             'in Morocco, both on nine points: Ghana beat Papua New Guinea 7-0 with five goals from '
             'Ajegipina Zakaria, and South Africa beat Uzbekistan 3-0 without conceding in the stage.',
  'source': 'Reuters, Sat 5 Dec 2026 19:15 GMT',
  'region': 'Africa',
  'field': 'sport',
  'tag': 'REPORTED',
  'place': 'Morocco',
  'lat': 31.8,
  'lon': -7.1},
 {'id': 'C5',
  'headline': 'Cuba condemns leaflet plane over Havana as airspace violation',
  'summary': 'Cuba condemned a small plane that dropped leaflets over Havana urging "independence", '
             'calling it a violation of its airspace; the pilot was reported to be Canadian.',
  'source': 'BBC News, 5 Dec 2026 15:55 GMT',
  'region': 'Caribbean',
  'field': 'politics',
  'tag': 'REPORTED',
  'place': 'Havana',
  'lat': 23.1,
  'lon': -82.4},
 {'id': 'C6',
  'headline': 'China and France pledge deeper economic and financial cooperation',
  'summary': 'Chinese Vice Premier He Lifeng held videolink talks Saturday with French Economy and '
             'Finance Minister Roland Lescure, saying China stands ready to strengthen economic and '
             'financial cooperation and provide stability for China–France and China–EU trade.',
  'source': 'Xinhua, BEIJING, Dec. 5, 21:39 Beijing time',
  'region': 'East Asia / Europe',
  'field': 'economy/diplomacy',
  'tag': 'OFFICIAL',
  'place': 'Beijing',
  'lat': 39.9,
  'lon': 116.4},
 {'id': 'C7',
  'headline': 'Trump names Mike Waltz as White House press secretary',
  'summary': 'President Trump named UN ambassador Mike Waltz as his new White House press secretary, to '
             'start January 1 — the third of his second term — after Katie Zacharia resigned after just '
             'five days in the role.',
  'source': 'BBC News, 5 Dec 2026 05:25 GMT; Al Jazeera, Dec 5',
  'region': 'North America',
  'field': 'politics',
  'tag': 'REPORTED',
  'place': 'Washington DC',
  'lat': 38.9,
  'lon': -77.0},
 {'id': 'C8',
  'headline': 'Trump posthumously pardons jazz legend Billie Holiday',
  'summary': 'Trump issued a posthumous pardon for jazz singer Billie Holiday, who died in 1959, over '
             'her 1947 narcotics-possession conviction — part of a batch of more than 60 pardons and '
             'commutations issued Saturday.',
  'source': 'BBC World, Dec 5, 2026, 06:55; Al Jazeera, Dec 5',
  'region': 'North America',
  'field': 'politics/culture',
  'tag': 'REPORTED',
  'place': 'Washington DC, nudged',
  'lat': 38.0,
  'lon': -78.5},
 {'id': 'C9',
  'headline': "Mangione's lawyers ask for a 25-year maximum sentence",
  'summary': 'Lawyers for Luigi Mangione, 28, who pleaded guilty in August to federal charges for the '
             '2024 murder of UnitedHealthcare CEO Brian Thompson, asked a federal judge to sentence him '
             'to no more than 25 years; Mangione said he is "not a hero".',
  'source': 'BBC News, 5 Dec 2026 20:46 GMT',
  'region': 'North America',
  'field': 'justice',
  'tag': 'REPORTED',
  'place': 'New York',
  'lat': 40.7,
  'lon': -74.0})


SUPPORT = (
    "58 vehicles trapped in the Jikeng Tunnel",
    "14 wounded in the Balochistan attack",
    "123 drones and 25 cruise missiles launched",
    "Nidal Hasan executed at 19:08 UTC",
    "No independent confirmation in Saturday wires",
    "24th forum focuses on rebuilding global trust",
    "Official results due Sunday",
    "Qassem calls for protests and civil action",
    "Site offline for nearly three hours",
    "Five goals for Ajegipina Zakaria",
    "Small plane dropped leaflets over Havana",
    "He Lifeng and Roland Lescure held talks",
    "UN ambassador due to start January 1",
    "Part of a batch of 60+ pardons and commutations",
    "Lawyers ask a federal judge to cap the term",
)

SOURCES = (
    "BBC News · 06:05 GMT", "BBC · 07:13 / 17:18 GMT",
    "Reuters · Dec 5", "BBC News · 20:56 GMT",
    "Al Jazeera · Dec 5", "Al Jazeera · Dec 5",
    "Al Jazeera · Dec 5", "BBC · 18:55 GMT", "BBC News · 20:16 GMT",
    "Reuters · 19:15 GMT", "BBC News · 15:55 GMT",
    "Xinhua · 21:39 Beijing", "BBC News · 05:25 GMT",
    "BBC World · Dec 5", "BBC News · 20:46 GMT",
)

DATE_CHECK = (
    "03 DEC  Sarov blast · Africa CDC Ebola count",
    "04 DEC  US F-16 downed · US measles count",
    "04 DEC  Bolton sentence · Papua toll · market closes",
    "02 DEC  Record El Niño / WMO outlook",
    "06 DEC  BOJ rate preview · Azores flash floods",
)

TIMELINE = (
    ("~16:00*", "01  Fujian fire starts"),
    ("05:25", "13  Waltz named"),
    ("06:05", "01  Fujian toll hits 26"),
    ("07:13", "02  Reko Diq reported"),
    ("AM Kyiv", "03  Ukraine strike update"),
    ("13:39", "12  China–France talks"),
    ("14:28", "06  Doha speech"),
    ("15:11", "07  Gambia vote report"),
    ("15:55", "11  Cuba condemns flight"),
    ("17:18", "02  Mine toll update"),
    ("18:55", "08  Hezbollah campaign"),
    ("19:08", "04  Hasan executed"),
    ("19:15", "10  Playoff results"),
    ("20:16", "09  Greece portal report"),
)

# Simplified coastlines, drawn on a geographic grid.
COASTS = (
    ((-168,66),(-160,60),(-149,60),(-139,58),(-131,54),(-128,49),(-124,42),
     (-117,32),(-110,23),(-105,21),(-97,17),(-90,15),(-84,10),(-78,8),
     (-82,15),(-87,21),(-97,25),(-90,30),(-83,29),(-80,25),(-80,33),
     (-74,40),(-66,45),(-59,48),(-55,52),(-62,59),(-73,62),(-84,57),
     (-89,65),(-104,70),(-119,70),(-140,69),(-155,72)),
    ((-81,10),(-72,12),(-60,9),(-50,3),(-35,-6),(-39,-16),(-48,-25),
     (-56,-37),(-66,-55),(-73,-51),(-75,-37),(-71,-22),(-77,-11),(-81,-3)),
    ((-73,77),(-60,83),(-28,83),(-15,75),(-24,66),(-43,59),(-54,65)),
    ((-17,15),(-17,23),(-10,30),(0,36),(13,37),(24,32),(32,31),(43,12),
     (51,11),(46,1),(40,-9),(35,-22),(29,-33),(18,-35),(12,-26),(12,-15),
     (8,-5),(9,4),(0,5),(-10,6)),
    ((-10,36),(-9,44),(-3,49),(8,54),(12,57),(7,61),(16,69),(29,71),
     (39,65),(52,69),(68,73),(91,76),(109,73),(123,73),(140,71),(157,74),
     (178,70),(167,61),(158,61),(161,54),(147,59),(140,50),(132,42),
     (125,39),(122,31),(114,22),(108,22),(109,13),(104,8),(102,1),
     (98,7),(97,16),(88,22),(80,14),(77,7),(73,15),(69,23),(63,25),
     (56,25),(51,15),(44,12),(42,19),(35,29),(32,36),(26,40),(20,39),
     (15,43),(14,38),(8,44),(2,43),(-1,36)),
    ((113,-22),(120,-17),(130,-12),(138,-16),(144,-11),(150,-20),
     (154,-28),(150,-37),(140,-39),(131,-32),(117,-35),(114,-29)),
    ((-11,50),(-6,58),(-2,57),(2,51)), ((43,-13),(50,-12),(47,-25),(43,-26)),
    ((95,6),(105,-4),(115,-9),(105,-8),(99,-3)),
    ((109,2),(116,8),(119,5),(117,-4),(110,-3)),
    ((130,-2),(142,-2),(152,-7),(148,-10),(140,-7)),
    ((130,32),(137,36),(142,44),(146,43),(142,37),(135,33)),
    ((166,-47),(174,-37),(178,-36),(174,-43),(170,-47)),
)

PAPER = "#f5f0e4"
INK = "#182c2e"
MUTED = "#415450"
DARK = "#132c30"
MINT = "#bcebd3"
ORANGE = "#ffb787"
RULE = "#a9b6aa"


@lru_cache(maxsize=None)
def font(size, bold=False):
    suffix = "-Bold" if bold else ""
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{suffix}.ttf", size)


def label(draw, x, y, value, size, color=INK, bold=False):
    draw.text((x, y), value, font=font(size, bold), fill=color, anchor="lt")


def wrap(value, face, width):
    lines = [""]
    for word in value.split():
        candidate = f"{lines[-1]} {word}".lstrip()
        if lines[-1] and face.getlength(candidate) > width:
            lines.append(word)
        else:
            lines[-1] = candidate
    return lines


def fitted(draw, x, y, value, size, width, color=INK, bold=False):
    while font(size, bold).getlength(value) > width:
        size -= 1
    label(draw, x, y, value, size, color, bold)


def card(draw, index, story, x, y, width, height, lead):
    draw.rectangle((x, y, x + width, y + height), fill="#fffaf0" if lead else "#eeeee1")
    draw.rectangle((x, y, x + 3, y + height), fill="#b04c2d" if story["tag"] == "CLAIM" else "#32745e")
    draw.rounded_rectangle((x + 9, y + 5, x + 36, y + 23), 4, fill=DARK)
    label(draw, x + 13, y + 8, f"{index:02}", 12, PAPER, True)
    fitted(draw, x + 43, y + 8, f'{story["region"]} · {story["field"]}'.upper(),
           12, width - 50, MUTED, True)
    headline_size = 17 if lead else 16
    max_lines = 3 if lead else 2
    lines = wrap(story["headline"], font(headline_size, True), width - 20)
    while len(lines) > max_lines:
        headline_size -= 1
        lines = wrap(story["headline"], font(headline_size, True), width - 20)
    for row, line in enumerate(lines):
        label(draw, x + 10, y + 24 + row * (headline_size + 1), line, headline_size, bold=True)
    fitted(draw, x + 10, y + height - (25 if lead else 23), SUPPORT[index - 1], 11, width - 20, MUTED)
    tag = story["tag"]
    chip = {"CLAIM": "#f8c29f", "OFFICIAL": "#abdec4", "REPORTED": "#d7e3de"}[tag]
    tag_width = int(font(10, True).getlength(tag)) + 12
    right = x + width - 8
    draw.rounded_rectangle((right - tag_width, y + height - 15, right, y + height - 2),
                           3, fill=chip)
    label(draw, right - tag_width + 6, y + height - 13, tag, 10, bold=True)
    fitted(draw, x + 10, y + height - 14, SOURCES[index - 1], 11,
           width - tag_width - 24, MUTED)


def world_map(draw):
    def point(lat, lon):
        return 259 + lon * 1.31, 703 - lat * 1.06

    mask = Image.new("1", (1024, 1024))
    land = ImageDraw.Draw(mask)
    for coast in COASTS:
        land.polygon([point(lat, lon) for lon, lat in coast], fill=1)
    for y in range(614, 765, 4):
        for x in range(24, 496, 4):
            if mask.getpixel((x, y)):
                draw.rectangle((x, y, x + 1, y + 1), fill="#62958b")

    # Labels fan out around crowded coasts; leaders meet the actual pin coordinates.
    locations = (
        (432, 684), (351, 647), (309, 622), (112, 671), (370, 677),
        (320, 694), (232, 704), (337, 666), (271, 650), (243, 667),
        (149, 697), (425, 639), (137, 638), (161, 656), (185, 638),
    )
    for story, (x, y) in zip(STORIES, locations):
        px, py = point(story["lat"], story["lon"])
        draw.line((px, py, x, y), fill="#b4cfc0", width=1)
        draw.ellipse((px - 2, py - 2, px + 2, py + 2), fill=ORANGE)
    for number, (x, y) in enumerate(locations, 1):
        chip = ORANGE if STORIES[number - 1]["tag"] == "CLAIM" else MINT
        draw.rounded_rectangle((x - 10, y - 8, x + 10, y + 8), 4, fill=chip)
        draw.text((x, y), f"{number:02}", font=font(10, True), fill=DARK, anchor="mm")


def render():
    image = Image.new("RGB", (1024, 1024), PAPER)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1023, 120), fill=DARK)
    label(draw, 20, 10, "WORLD NEWS", 15, MINT, True)
    draw.text((1004, 10), "15 STORIES  ·  7 REGIONS  ·  9 FIELDS",
              font=font(14, True), fill=MINT, anchor="rt")
    fitted(draw, 18, 32, "SATURDAY 5 DECEMBER 2026", 68, 990, PAPER, True)
    label(draw, 22, 96, "Deadly strikes hit Ukraine, a tunnel fire kills 26 in Fujian, and Doha hosts a forum on global trust.",
          17, PAPER)

    numbers = (("26", "killed in Fujian tunnel fire"), ("123", "drones launched at Ukraine"),
               ("1961", "last prior US military execution"),
               ("~7,000", "delegates at Doha Forum"))
    for i, (number, caption) in enumerate(numbers):
        x = 20 + i * 249
        if i:
            draw.line((x - 10, 130, x - 10, 194), fill=RULE)
        label(draw, x, 126, number, 42, "#8b3822", True)
        fitted(draw, x, 175, caption, 14, 234, INK, True)

    for i, story in enumerate(STORIES):
        lead = i < 6
        row, col = divmod(i if lead else i - 6, 3)
        y = 203 + row * 110 if lead else 424 + row * 84
        card(draw, i + 1, story, 20 + col * 331, y, 322, 105 if lead else 79, lead)

    draw.rectangle((20, 683, 1004, 893), fill=DARK)
    label(draw, 32, 695, "WORLD MAP", 21, PAPER, True)
    label(draw, 188, 701, "PINS MATCH STORY NUMBERS", 11, MINT, True)
    # Draw the map in its own panel with the same coordinates used by the pin layout.
    atlas = Image.new("RGB", (512, 1024), DARK)
    world_map(ImageDraw.Draw(atlas))
    image.paste(atlas.crop((22, 612, 498, 767)), (27, 724))
    draw.line((513, 698, 513, 880), fill="#62958b")
    label(draw, 527, 695, "THE DAY IN UTC", 21, PAPER, True)
    for i, (time, event) in enumerate(TIMELINE):
        col, row = divmod(i, 7)
        x, y = 529 + 233 * col, 729 + 19 * row
        label(draw, x, y, time, 12, MINT, True)
        label(draw, x + 60, y, event, 12, PAPER)
    label(draw, 529, 868, "* Friday UTC, around midnight Saturday in Fujian.", 11, MINT)

    draw.rectangle((20, 901, 1004, 996), outline=RULE, width=2)
    label(draw, 32, 909, "DATE CHECK", 20, INK, True)
    label(draw, 32, 934, "Excluded by date", 13, MUTED)
    for i, value in enumerate(DATE_CHECK):
        col, row = divmod(i, 3)
        label(draw, 179 + col * 416, 911 + row * 19, value, 13, INK, True)
    label(draw, 32, 972, "TRUST", 13, INK, True)
    label(draw, 179, 972, "OFFICIAL  Primary source     ·     REPORTED  Established newsroom     ·     CLAIM  Single-source or unverified",
          13, MUTED, True)
    label(draw, 20, 1006, "ONE DAY IN 15 STORIES  /  SATURDAY WORLD EDITION", 11, INK, True)
    draw.text((1004, 1006), "make.fun  /  05.12.2026",
              font=font(11, True), fill=INK, anchor="rt")
    return image
