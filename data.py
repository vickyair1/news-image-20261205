# Saturday 5 December 2026 — story data for the front page.
#
# Saturday developments lead the page. Kyiv took ballistic
# missiles on Friday evening: 2 dead, 11+ wounded (Reuters,
# Sat 01:33 UTC), after 24 dead Wed and 5 Thu. The Army's
# firing-squad execution of Nidal Hasan is set for today
# 1pm CT at Fort Hood, the first US military execution since
# 1961, the Supreme Court having refused Fri to stop it
# (CBS/AP). Gonzalez and Machado attend today's Coromoto
# pilgrimage in Guanare, his first days home after 817 days
# exiled (EFE/AP/Reuters). Bitcoin printed $44,610 early
# Sat UTC amid AI/quantum encryption fears (Reuters/Fool).
# Papua: 64 dead in total, 1,900 reinforcements due in by
# today (Polri). Sydney cools today, fire ban lifted
# (BOM/NSW RFS). Chess rests: Sindarov 5.5-3.5 Gukesh.
# Friday results sit in ALSO, fenced by DATE CHECK.


def hero(num, region, kicker, badge, chip, source, scene, headline, body, why):
    return {"num": num, "region": region, "kicker": kicker, "badge": badge,
            "chip": chip, "source": source, "scene": scene,
            "headline": headline, "body": body, "why": why}


def card(num, region, scene, kicker, chip, source, label, headline, body):
    return {"num": num, "region": region, "scene": scene, "kicker": kicker,
            "chip": chip, "source": source, "label": label,
            "headline": headline, "body": body}


DECK = ("Kyiv hit again · Fort Hood execution today · Venezuela pilgrimage · "
        "Bitcoin under $48k · Papua toll 64 · Sydney cools")

HEROES = [
    hero(1, "Europe", "1 · EUROPE · KYIV — WAR", "2 DEAD · 11 HURT", "CONFIRMED",
         "REUTERS · AP · AFP", "kyivnight",
         "Kyiv struck again: ballistic missiles kill 2",
         "Fri-evening attack wounded 11+; debris hit central Kyiv. Wed killed 24, Thu 5 — a fourth night.",
         "Interceptors are running short."),
    hero(2, "North America", "2 · N. AMERICA · FORT HOOD, TEXAS — JUSTICE", "TODAY 1PM CT", "CONFIRMED",
         "CBS · AP · ARMY", "forthood",
         "First US military execution since 1961 set today",
         "Nidal Hasan faces a firing squad Sat 1pm CT; Supreme Court refused Fri to halt it. He killed 13 in 2009.",
         "First firing squad since 1945."),
    hero(3, "Latin America", "3 · LATIN AMERICA · GUANARE — POLITICS", "PILGRIMAGE TODAY", "CONFIRMED",
         "EFE · AP · REUTERS", "pilgrim",
         "Gonzalez, Machado lead Coromoto pilgrimage",
         "Sat's shrine pilgrimage is Gonzalez's first test home after 817 days exiled; Machado urges turnout.",
         "A show of strength for 2027."),
]

CARDS = [
    card(4, "World", "btcsat", "4 · WORLD · MARKETS — CRYPTO", "CONFIRMED", "REUTERS · FOOL",
         "$44,610", "Bitcoin sinks under $48k on encryption fears",
         "$44,610 early Sat UTC, -15.5%; NSA crypto warning spooked holders."),
    card(5, "Oceania", "papuasat", "5 · OCEANIA · WAMENA, PAPUA — UNREST", "OFFICIAL", "POLRI · AP · REUTERS",
         "64 DEAD", "Papua toll 64; 1,900 troops due in today",
         "62 dead in Papua + 2 Kendari; 11,111 displaced. Reinforcements staged in by Sat."),
    card(6, "Europe", "chessrest", "6 · EUROPE · GENEVA — SPORT", "CONFIRMED", "TWIC · FIDE",
         "5.5-3.5", "Chess rests Sat: Sindarov leads 5.5-3.5",
         "Rest day today; Game 10 Sunday. Champion Gukesh winless, needs 4 from 5 to retain."),
    card(7, "Oceania", "sydneycool", "7 · OCEANIA · SYDNEY — WEATHER", "OFFICIAL", "BOM · NSW RFS",
         "HIGH DANGER", "Sydney cools Sat after 41C; fire ban lifted",
         "Coastal mid-to-high 20s today; HIGH danger stays, no total ban Sat. West stays hot."),
    card(8, "Middle East", "beirut", "8 · MIDDLE EAST · BEIRUT — UNREST", "CONFIRMED", "AL JAZEERA · ARMY",
         "3 WOUNDED", "Grenade wounds 3 soldiers amid Hezbollah protests",
         "Airport-road patrol hit Thu night, army confirmed Fri; 'Friday of Rage' followed."),
    card(9, "Europe", "sarov", "9 · EUROPE · SAROV, RUSSIA — ACCIDENT", "OFFICIAL", "AP · CNN · TASS",
         "5 DEAD", "Blast kills 5 at Russia's nuclear arms centre",
         "Powder charge detonated Thu at conventional shop; radiation normal, officials say."),
    card(10, "Middle East", "gazastorm", "10 · MIDDLE EAST · GAZA — HUMANITARIAN", "REPORTED", "REUTERS · CIVIL DEFENCE",
         "22,500 TENTS", "Storm still floods Gaza: 22,500 tents hit",
         "Low pressure since Wed; boy, 5, drowned; 5,000+ families hit, 67 sites flooded."),
    card(11, "Middle East", "gulfchannel", "11 · MIDDLE EAST · WASHINGTON — DIPLOMACY", "CONFIRMED", "AXIOS · REUTERS",
         "7 CONDITIONS", "Vance aligns Gulf channels; Tehran holds Hormuz",
         "Qatar/UAE envoys met Thu; Rezaei Fri: strait stays shut till 7 conditions met."),
    card(12, "South Asia", "cricketfinal", "12 · SOUTH ASIA · NAGPUR — SPORT", "CONFIRMED", "CRICBUZZ · BCCI",
         "FINAL SUN", "Baroda v Andhra set Sunday's T20 final",
         "Andhra chased 204 v Punjab Fri; Baroda beat Vidarbha. Final Sun 11:00 GMT."),
    card(13, "South Asia", "delhi", "13 · SOUTH ASIA · NEW DELHI — POLITICS", "CONFIRMED", "JAGRAN · PRESS",
         "177-65", "Parliament passes women's quota, delimitation",
         "Rajya Sabha cleared 33% reservation bills 177-65; both Houses approve reforms."),
    card(14, "North America", "huang", "14 · N. AMERICA · WASHINGTON — TECH", "CONFIRMED", "AP · REUTERS",
         "TRUMP BACKS", "Trump defends Huang after smuggling admission",
         "Nvidia chief told Senate Thu chips were smuggled; Trump stood by him Fri."),
    card(15, "Africa", "hornappeal", "15 · AFRICA · HORN OF AFRICA — AID", "OFFICIAL", "UN · REUTERS",
         "$2.8BN", "UN seeks $2.8bn against Horn hunger",
         "Appeal targets famine risk across the Horn; El Nino drought deepens need."),
]

ALSO = [
    (16, "Bolton jailed 6 months, $2.25m fine (Fri)", "AP/NBC"),
    (17, "US jobs -6,000 in Nov vs +90k seen (Fri)", "BLS"),
    (18, "RBI hikes repo 50bp to 6.00% (Fri)", "RBI"),
    (19, "Kim Jong Un home at dawn from China (Fri)", "Reuters"),
    (20, "KOSPI -5.01% to 5,241.55 as AI falls (Fri)", "KRX"),
    (21, "Woolworths hack: ~14M records accessed (Fri)", "AAP"),
    (22, "Italy general strike halts trains (Fri)", "Reuters"),
    (23, "Hong Kong: Abby Choi killers jailed for life (Fri)", "Court"),
    (24, "King Charles, tech chiefs unveil AI-risk principles", "Press"),
    (25, "US sets new Okinawa off-base rules after murder case", "USFJ"),
    (26, "Pezeshkian: Iran ready for dialogue with US (Fri)", "Press"),
    (27, "Macron urges firms not to cut youth hiring for AI", "AFP"),
    (28, "ADB approves $350m Bangladesh education package", "ADB"),
    (29, "Amarinder Singh returns to Congress, Punjab vow", "TOI"),
    (30, "Rain, snowfall end Kashmir's long dry spell", "Press"),
    (31, "Russell Brand appeals rape conviction, sentence", "Press"),
]

NUMBERS = [
    ("2+11", "Kyiv dead + wounded"),
    ("1961", "last military execution"),
    ("817", "days Gonzalez exiled"),
    ("$44,610", "Bitcoin, early Sat UTC"),
    ("64", "dead, Papua + Kendari"),
    ("5.5–3.5", "Sindarov leads Gukesh"),
]

DATE_CHECK = (
    "EARLIER, NOT 5 DEC — Kyiv Wed 24 / Thu 5 dead precede Fri night's 2 · Sarov blast Thu, toll Fri · "
    "Beirut grenade Thu night · Gaza storm since Wed · Bolton, jobs, RBI, Kim, KOSPI all Friday results."
)

FOOTER = (
    "All stories Sat 5 Dec 2026 unless date-noted Fri/Thu/Wed. OFFICIAL authority · CONFIRMED 2+ outlets · "
    "REPORTED one outlet · CLAIM one side, unverified. Scenes drawn, not photos."
)

PINS = {
    1: (0.615, 0.19),
    2: (0.235, 0.36),
    3: (0.240, 0.56),
    5: (0.865, 0.58),
    6: (0.455, 0.20),
    7: (0.880, 0.77),
    8: (0.545, 0.43),
    9: (0.640, 0.16),
    10: (0.543, 0.47),
    11: (0.650, 0.48),
    12: (0.700, 0.59),
    13: (0.690, 0.55),
    14: (0.265, 0.31),
    15: (0.565, 0.60),
}
