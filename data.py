# Editorial data for the Saturday 5 December 2026 front page (push v2).
# Every claim names its outlet(s). Saturday outcomes still pending at build
# time live in OUTCOME below so the parent can flip them before submitting.

MASTHEAD_LEFT = "THE WORLD IN ONE DAY"
MASTHEAD_RIGHT = "35 SOURCED STORIES \u00b7 13 DRAWN \u00b7 6 CONTINENTS \u00b7 ALL TIMES UTC"
TITLE = "Saturday 5 December 2026"
DECK = ("Gambia count under way \u00b7 Riyadh missile downed \u00b7 F-16 down, pilot saved \u00b7 "
        "Fort Hood killer executed \u00b7 Ukraine all-day cuts")

# Six numbers, each tied to a drawn story by its superscript.
NUMBERS = [
    ("1.15M", "1", "Gambia voters cast ballots"),
    ("3RD NIGHT", "2", "Riyadh targeted again"),
    ("65 YRS", "3", "first US execution since 1961"),
    ("$43,931", "7", "Bitcoin at 02:10 UTC"),
    ("3\u20134", "8", "hostages held at Reko Diq"),
    ("6,750", "6", "Doha Forum delegates"),
]

TIMELINE = [
    ("00:29", "Riyadh missile downed"),
    ("02:00", "Reko Diq rescue under way"),
    ("02:10", "Bitcoin $43,931"),
    ("08:00", "Gambia polls open"),
    ("17:00", "Gambia polls close"),
    ("19:17", "Hasan pronounced dead"),
]

# UPDATE POINTS for the parent's Sunday-morning flip (before submit).
# Flip "done" to True and replace the line/badge with the confirmed outcome;
# never flip on a single unconfirmed report.
OUTCOME = {
    "fort_hood": {  # 19:00 UTC Sat 5 Dec (02:00 WIB Sun 6 Dec) — EXECUTED, pronounced dead 1:17pm CT (AP + CNN, verified 6 Dec ~03:15 WIB)
        "done": True,
        "badge_pending": "TODAY 19:00 UTC",
        "badge_done": "EXECUTED SAT",
        "line_pending": "Nidal Hasan faces a firing squad at 1pm CT today; the Supreme Court refused Friday to stop it.",
        "line_done": "Executed by firing squad Saturday, pronounced dead 1:17pm CT; final stay refused.",
    },
    "gambia": {  # polls closed 17:00 GMT Sat; no winner confirmed at 20:11 UTC Sat — count under way, official result due Sunday (AP + Al Jazeera)
        "done": True,
        "badge_pending": "1.15M VOTERS",
        "badge_done": "RESULT DUE SUN",
        "line_pending": "President Barrow seeks a third term; 1.15m voters, marble ballots, polls 08:00\u201317:00, seven candidates.",
        "line_done": "President Barrow sought a third term; 1.15m voters cast marble ballots, polls closed 17:00, count under way, result due Sunday.",
    },
    "venezuela": {  # Coromoto pilgrimage HELD Sat 5 Dec: packed Guanare Mass, both leaders attended (AP + DWS live footage; EFE convoy attack en route). No verified turnout figure — qualitative "packed" only.
        "done": True,
        "badge_pending": "PILGRIMAGE TODAY",
        "badge_done": "PILGRIMAGE HELD",
        "line_pending": "Gonzalez, home after 817 days exiled, joins Machado at Guanare's shrine; turnout is the test.",
        "line_done": "Gonzalez, home after 817 days exiled, joined Machado at a packed Guanare Mass; bishop urged free elections.",
    },
}

HEROES = [
    {
        "n": 1, "region": "GAMBIA \u00b7 AFRICA", "art": "gambia",
        "badge": OUTCOME["gambia"]["badge_done"],
        "head": "Gambia awaits third-term verdict",
        "body": OUTCOME["gambia"]["line_done"],
        "why": "No term limits in the constitution \u2014 a third term tests them.",
        "src": "Reuters \u00b7 AP", "chip": "CONFIRMED",
    },
    {
        "n": 2, "region": "RIYADH \u00b7 MIDDLE EAST", "art": "riyadh",
        "badge": "3RD NIGHT",
        "head": "Houthi missile downed over Riyadh",
        "body": "Third night in a row Riyadh is targeted: the coalition says the ballistic missile was downed early Saturday.",
        "why": "Iran war reaches the Saudi capital a third night.",
        "src": "Reuters \u00b7 AFP", "chip": "CONFIRMED",
    },
    {
        "n": 3, "region": "FORT HOOD \u00b7 UNITED STATES", "art": "forthood",
        "badge": OUTCOME["fort_hood"]["badge_done"],
        "head": "Nidal Hasan executed by firing squad",
        "body": OUTCOME["fort_hood"]["line_done"],
        "why": "First US military execution in 65 years.",
        "src": "CBS \u00b7 AP", "chip": "OFFICIAL",
    },
]

CARDS = [
    {"n": 4, "region": "HORMUZ \u00b7 MIDDLE EAST", "art": "f16", "badge": "PILOT SAVED",
     "head": "F-16 down, pilot rescued",
     "body": "Jet goes down over the Strait of Hormuz Fri; a drone boat pulls the pilot from the sea. Cause unclear.",
     "src": "Reuters \u00b7 AP", "chip": "REPORTED"},
    {"n": 5, "region": "UKRAINE \u00b7 EUROPE", "art": "ukraine", "badge": "ALL-DAY CUTS",
     "head": "Ukraine enforces all-day power cuts",
     "body": "Ukrenergo runs round-the-clock hourly outages in most regions today after grid strikes.",
     "src": "Ukrenergo \u00b7 IAEA", "chip": "OFFICIAL"},
    {"n": 6, "region": "DOHA \u00b7 QATAR", "art": "doha", "badge": "24TH FORUM",
     "head": "Doha Forum opens on 'Global Trust'",
     "body": "6,750 delegates from 126 countries open two days of talks under a US\u2013Iran shadow.",
     "src": "QNA \u00b7 Gulf Times", "chip": "CONFIRMED"},
    {"n": 7, "region": "MARKETS \u00b7 GLOBAL", "art": "bitcoin", "badge": "$43,931",
     "head": "Bitcoin sinks below $48,000",
     "body": "At $43,931 by 02:10 UTC \u2014 lowest since 2024 \u2014 as quantum fears hit crypto.",
     "src": "Reuters \u00b7 Fool", "chip": "CONFIRMED"},
    {"n": 8, "region": "REKO DIQ \u00b7 PAKISTAN", "art": "rekodiq", "badge": "RESCUE ON",
     "head": "Hostages seized at Barrick mine",
     "body": "Militants storm the Reko Diq camp; officials say 3\u20134 held, BLF claims 20+. Rescue under way.",
     "src": "Reuters \u00b7 CNN", "chip": "CONFIRMED"},
    {"n": 9, "region": "INDIA \u00b7 AVIATION", "art": "spicejet", "badge": "6-DAY HALT",
     "head": "SpiceJet halts scheduled flights",
     "body": "Cash-strapped carrier suspends schedules 5\u201310 Dec amid soaring jet-fuel costs; charters run.",
     "src": "Reuters \u00b7 PTI", "chip": "CONFIRMED"},
    {"n": 10, "region": "GUANARE \u00b7 VENEZUELA", "art": "coromoto", "badge": OUTCOME["venezuela"]["badge_done"],
     "head": "Packed Mass, chants at Coromoto",
     "body": OUTCOME["venezuela"]["line_done"],
     "src": "AP \u00b7 EFE", "chip": "CONFIRMED"},
    {"n": 11, "region": "SYDNEY \u00b7 OCEANIA", "art": "sydney", "badge": "HIGH DANGER",
     "head": "Sydney cools Sat; fire danger stays",
     "body": "Coastal mid-to-high 20s today; HIGH fire danger, no total fire ban Saturday. West stays hot.",
     "src": "BoM \u00b7 NSW RFS", "chip": "OFFICIAL"},
    {"n": 12, "region": "GENEVA \u00b7 SPORT", "art": "chess", "badge": "5.5\u20133.5",
     "head": "Chess rests Sat: Sindarov leads",
     "body": "Rest day today; Game 10 Sunday. Champion Gukesh winless, needs 4 from 5 to retain.",
     "src": "TWIC \u00b7 FIDE", "chip": "CONFIRMED"},
    {"n": 13, "region": "PAPUA \u00b7 OCEANIA", "art": "papua", "badge": "64 DEAD",
     "head": "Papua toll 64; 1,900 troops due",
     "body": "62 dead in Papua + 2 Kendari; 11,111 displaced. Reinforcements staged in by Saturday.",
     "src": "Polri \u00b7 AP", "chip": "OFFICIAL"},
]

BRIEFS_LEFT = [
    (14, "KYIV \u2014 Fri ballistic strike kills 2, wounds 11+", "Reuters"),
    (15, "SAROV \u2014 Thu blast kills 5 at nuclear arms centre", "AP"),
    (16, "BEIRUT \u2014 Thu grenade wounds 3 soldiers", "Al Jazeera"),
    (17, "GAZA \u2014 Storm floods 22,500 tents, 67 sites", "Reuters"),
    (18, "INDIA \u2014 Rajya Sabha clears women's quota 177-65", "Jagran"),
    (19, "CRICKET \u2014 SMAT final Sun: Baroda v Andhra", "Cricbuzz"),
    (20, "UN \u2014 $2.8bn appeal against Horn hunger", "UN"),
    (21, "WASHINGTON \u2014 Trump defends Huang Fri", "AP"),
    (22, "HORMUZ \u2014 Rezaei Fri: strait shut till 7 conditions", "Axios"),
    (23, "ZAPORIZHZHIA \u2014 28th blackout; 5 Dec truce proposed", "IAEA"),
    (24, "TECH \u2014 Nvidia cites material weaknesses; -7.8%", "WSJ"),
]
BRIEFS_RIGHT = [
    (25, "LONDON \u2014 King, tech chiefs set out AI principles", "BBC"),
    (26, "US \u2014 Bolton jailed 6 months, $2.25m fine (Fri)", "AP"),
    (27, "US JOBS \u2014 -6,000 Nov payrolls (Fri)", "BLS"),
    (28, "INDIA \u2014 RBI hikes repo to 6.00% (Fri)", "RBI"),
    (29, "KOREA \u2014 KOSPI +0.01% to 5,241 (Fri)", "KRX"),
    (30, "AUSTRALIA \u2014 Woolworths hack: ~14M records (Fri)", "AAP"),
    (31, "ITALY \u2014 General strike halts trains (Fri)", "Press"),
    (32, "FRANCE \u2014 Macron urges firms to keep youth hiring", "AFP"),
    (33, "BANGLADESH \u2014 ADB approves $350m for schools", "ADB"),
    (34, "PUNJAB \u2014 Amarinder Singh returns to Congress", "TOI"),
    (35, "CLIMATE \u2014 WMO: El Ni\u00f1o may run into 2027", "WMO"),
]

# Map pin positions as fractions of the map box (x, y), stories 1-13.
PINS = {
    1: (0.44, 0.48), 2: (0.62, 0.36), 3: (0.14, 0.28), 4: (0.65, 0.42),
    5: (0.56, 0.20), 6: (0.60, 0.44), 7: (0.36, 0.62), 8: (0.71, 0.30),
    9: (0.74, 0.40), 10: (0.22, 0.56), 11: (0.90, 0.76), 12: (0.50, 0.24),
    13: (0.86, 0.58),
}

DATE_CHECK = ("DATE CHECK \u2014 NOT 5 DEC, SO TAGGED: Kyiv Fri night \u00b7 Sarov Thu \u00b7 Beirut Thu \u00b7 "
              "Gaza storm since Wed \u00b7 Bolton, jobs, RBI all Friday results.")
FOOTNOTE = ("All 35 stories occurred or were first reported on Saturday 5 December 2026 (any time zone) "
            "unless tagged Fri/Thu. OFFICIAL = authority \u00b7 CONFIRMED = 2+ outlets \u00b7 REPORTED = one outlet. "
            "Scenes drawn, not photos.")
