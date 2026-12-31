"""Build the Margazhi 2026-27 concert repository from the raw schedule transcriptions.

Only 2026-27 season data published on official organiser websites is used.
Outputs: data/concerts.json, data/concerts.csv, data/organisations.json
"""
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "data"
OUT.mkdir(exist_ok=True)
FETCHED = "2026-10-12"

ACCOMP = {"violin", "viola", "mridangam", "ghatam", "kanjira", "moharsing", "morsing", "thavil"}
TITLE = re.compile(r"Sangita Kalanidhi\s+")

def slot(start):
    h = int(start[:2])
    return "Morning" if h < 12 else ("Afternoon" if h < 16 else "Evening")

def classify(main_instr):
    i = main_instr.lower()
    duet = "duet" in i or "&" in i
    if "vocal" in i:
        return ("Vocal duet" if duet else "Vocal"), "Vocal"
    base = i.replace("duet", "").strip()
    inst = "Nagaswaram" if "nagaswaram" in base else base.title()
    return ("Instrumental duet" if duet else "Instrumental"), inst

def split_people(s):
    # "Name (Instr), Name (Instr)" -> [(name, instr)]
    return [(n.strip(), ins.strip()) for n, ins in re.findall(r"([^,()][^()]*?)\s*\(([^)]*)\)", s)]

ORG = {
    "music-academy": dict(
        name="The Music Academy, Madras", festival="100th Annual Conference & Concerts",
        venue="Music Academy Auditorium, New No. 168, T.T.K. Road, Chennai 600014", area="Alwarpet / TTK Road",
        url="https://musicacademymadras.in/100th-annual-concerts-2026/"),
    "bharat-kalachar": dict(
        name="Bharat Kalachar", festival="38th Marghazhi Mahotsav",
        venue="Sri YGP Auditorium, No. 17, Thirumalai Road, T. Nagar, Chennai 600017", area="T. Nagar",
        url="https://www.bharatkalachar.com/38-bharat-kalachar.html"),
    "sri-krishna-gana-sabha": dict(
        name="Sri Krishna Gana Sabha", festival="70th Margazhi Mela",
        venue="Dr. Nalli Gana Vihar, Sri Krishna Gana Sabha, 20 Maharajapuram Santhanam Salai, T. Nagar, Chennai 600017",
        area="T. Nagar",
        url="https://krishnaganasabha.com/assets/images/nkc/margazhimela2026/MM_schedule(2026).pdf"),
    "charsur": dict(
        name="Charsur Arts Foundation", festival="DVAYAM – Sounds of Duality (December Season Music Festival 2026)",
        venue="My Bungalow, 40 Eldams Road, Teynampet, Chennai 600018", area="Teynampet",
        url="https://mdnd.in/ViewEvents/Carnatic?ci=101&c=3659&eMode=All&Date=All&mc=8&mcName=Carnatic"),
    # 2026-10-27: the sabha's own MDnD festival page now lists the programme and prints the venue
    "sri-parthasarathy-swami-sabha": dict(
        name="Sri Parthasarathy Swami Sabha", festival="126th Year Isai Vizha (December Music Festival)",
        venue="Vidya Bharathi Kalyana Mandapam, Bheemasena Garden Road, Mylapore", area="Mylapore",
        url="https://mdnd.in/SeasonTickets/OrganizerLandingPage?ci=101&r_id=2304"),
    # 2026-11-12: Kartik Fine Arts' programme (2–12 Dec) on MDnD's Chennai Carnatic listing; held at Narada Gana Sabha
    # 2026-11-26: replaced by the society's own schedule PDF (1 Dec – 3 Jan; Narada Gana Sabha and Bharatiya Vidya Bhavan halls)
    "kartik-fine-arts": dict(
        name="Kartik Fine Arts", festival="52nd Year Art Festival 2026",
        venue="Narada Gana Sabha, 314 TTK Road, Alwarpet", area="Alwarpet / TTK Road",
        url="https://season.mylaporetimes.com/schedules-2026/Kartik-Fine-Arts.pdf"),
    # 2026-11-12: Narada Gana Sabha's programme (13 Dec – 1 Jan) on its own MDnD organiser page
    "narada-gana-sabha": dict(
        name="Narada Gana Sabha", festival="Isai Natya Nataka Vizha 2026",
        venue="Narada Gana Sabha, 314 TTK Road, Alwarpet", area="Alwarpet / TTK Road",
        url="https://mdnd.in/SeasonTickets/OrganizerLandingPage?ci=101&r_id=2400"),
    # 2026-11-17: Global Heritage Music & Arts Fest 2026 (Carnatica with Sri Parthasarathy Swami Sabha), 11–22 Dec, on MDnD
    "carnatica": dict(
        name="Carnatica", festival="Global Heritage Music & Arts Fest 2026 (with Sri Parthasarathy Swami Sabha)",
        venue="Sri Sankara Vidhyashramam Mat. Hr. Sec. School Auditorium, Thiruvanmiyur", area="Thiruvanmiyur",
        url="https://mdnd.in/ViewEvents/Carnatic?ci=101&c=3659&eMode=All&Date=All&mc=8&mcName=Carnatic"),
    # 2026-11-18: Bhavan's Margazhi Mahotsav 2026 (20 Nov – 12 Dec), the Kendra's programme schedule PDF
    "bharatiya-vidya-bhavan": dict(
        name="Bharatiya Vidya Bhavan, Chennai Kendra", festival="Bhavan's Margazhi Mahotsav 2026",
        venue="Bharatiya Vidya Bhavan – Pottipati Gnanamba Obul Reddy Auditorium, East Mada Street, Mylapore", area="Mylapore",
        url="https://www.bhavanschennai.org/assets/images/event/14112026_BHAVANS_Margazhi_Cultural_2026ProgrammeSchedule.pdf"),
    # 2026-11-18: Anujan Broadcasts and Sri Dayaa Trust, 15–31 Dec, NatyaNetwork listing (bookings on MDnD r_id=44564)
    "anujan": dict(
        name="Anujan Broadcast & Sreedaya Trust", festival="December season concerts",
        venue="Sri Ramanujar Millennium Hall, Mylapore", area="Mylapore",
        url="https://natyanetwork.com/margazhi"),
    # 2026-11-20: The Mylapore Fine Arts Club's 75th Year Art Festival (17 Dec – 16 Jan) on its own MDnD organiser page
    "mylapore-fine-arts-club": dict(
        name="Mylapore Fine Arts Club", festival="75th Year Art Festival",
        venue="The Mylapore Fine Arts Club, 45 Musiri Subramaniam Road, Mylapore", area="Mylapore",
        url="https://mdnd.in/SeasonTickets/OrganizerLandingPage?ci=101&r_id=2293"),
    # 2026-11-21: Nada Sudha's 28th Annual Music Festival (24 Dec – 13 Jan so far) at the Ashram hall, from chennaievent.com's season listing
    "nada-sudha": dict(
        name="Nada Sudha", festival="28th Annual Music Festival",
        venue="Sri Ganapathi Sachchidananda Ashram Hall, Seshadripuram, Baby Nagar, Velachery", area="Velachery",
        url="https://chennaievent.com/index_search.php?q=Kamarajar"),
    # 2026-11-24: The Indian Fine Arts Society's Annual Music Festival programme (18–29 Dec so far) on NatyaNetwork's Margazhi 2026 listing
    "indian-fine-arts-society": dict(
        name="The Indian Fine Arts Society", festival="Annual Music Festival 2026–27",
        venue="Ethiraja Kalyana Nilayam, TTK Road, Alwarpet", area="Alwarpet / TTK Road",
        url="https://natyanetwork.com/margazhi?day=all&type=music"),
    # 2026-11-26: Naada Inbam's pre-music-festival programme (1–10 Dec) at Ragasudha Hall, its own schedule PDF on season.mylaporetimes.com
    "naada-inbam": dict(
        name="Naada Inbam", festival="Pre-music festival 2026",
        venue="Ragasudha Hall, 85/2 Luz Avenue, Mylapore", area="Mylapore",
        url="https://season.mylaporetimes.com/schedules-2026/Naada-Inbam-Pre-music-festival.pdf"),
    # 2026-11-27: Sri Thyaga Brahma Gana Sabha's 6.30 pm concerts at Vani Mahal, 10 Dec – 9 Jan, now with the sabha named as organiser on MDnD
    "sri-thyaga-brahma-gana-sabha": dict(
        name="Sri Thyaga Brahma Gana Sabha", festival="December Music Festival 2026–27",
        venue="Vani Mahal, G.N. Road, T. Nagar", area="T. Nagar",
        url="https://mdnd.in/ViewEvents/Carnatic?ci=101&c=3659&eMode=All&Date=All&mc=8&mcName=Carnatic"),
    # 2026-11-27: Psiog's Srothovaham festival (3rd edition), 5–13 Dec, at Srinivasa Sastri Hall, from chennaievent.com's season listing
    "psiog": dict(
        name="Psiog", festival="Srothovaham Music Festival 2026 (3rd edition)",
        venue="Srinivasa Sastri Hall, Luz Church Road, Mylapore", area="Mylapore",
        url="https://chennaievent.com/index_search.php?q=Kamarajar"),
    # 2026-11-28: Naada Inbam's main December Music Festival (11 Dec – 10 Jan), its own schedule PDF on season.mylaporetimes.com
    "naada-inbam-december": dict(
        name="Naada Inbam", festival="December Music Festival 2026",
        venue="Ragasudha Hall, 85/2 Luz Avenue, Mylapore", area="Mylapore",
        url="https://season.mylaporetimes.com/schedules-2026/Naada-Inbam.pdf"),
    # 2026-11-28: Hamsadhwani's Margazhi Maha Utsavam Series (1–11 Dec) at the Youth Hostel, Indira Nagar, from chennaievent.com's season listing
    "hamsadhwani": dict(
        name="Hamsadhwani", festival="Margazhi Maha Utsavam 2026",
        venue="Youth Hostel Auditorium, Indira Nagar, Adyar", area="Adyar",
        url="https://chennaievent.com/index_search.php?q=Kamarajar"),
    # 2026-11-29: Brahma Gana Sabha's December festival (10–31 Dec) on MDnD's Chennai Carnatic listing; venue from artists' pages (Rasika Ranjani Sabha)
    "brahma-gana-sabha": dict(
        name="Brahma Gana Sabha", festival="Brahma Gana Sabha December festival",
        venue="Rasika Ranjani Sabha, Mylapore", area="Mylapore",
        url="https://mdnd.in/ViewEvents/Carnatic?ci=101&c=3659&eMode=All&Date=All&mc=8&mcName=Carnatic"),
    # 2026-11-30: four schedule PDFs on season.mylaporetimes.com read for the first time (full line-ups: raw line date|start|end|entry|mains|accompanists|note)
    "paddhathi": dict(
        name="Carnatica", festival="Paddhathi Music Fest 2026–27 (with Sri Parthasarathy Swami Sabha)",
        venue="Desiga Vidya Bhavanam, 27 Venkatesa Agraharam Road, Mylapore", area="Mylapore",
        url="https://season.mylaporetimes.com/schedules-2026/Paddhathi-music-fest.pdf"),
    "spss-sanskrit-college": dict(
        name="Sri Parthasarathy Swami Sabha", festival="126th Year December Music Festival (Madras Sanskrit College)",
        venue="The Madras Sanskrit College, 84 Royapettah High Road, Mylapore", area="Mylapore",
        url="https://season.mylaporetimes.com/schedules-2026/Sri-Parthasarathi-Swami-Sabha.pdf"),
    "narada-gana-sabha-preseason": dict(
        name="Narada Gana Sabha", festival="Pre-Season Concerts 2026",
        venue="Narada Gana Sabha Mini Hall, 314 TTK Road, Alwarpet", area="Alwarpet / TTK Road",
        url="https://season.mylaporetimes.com/schedules-2026/Narada-Gana-Sabha.pdf"),
    "brahma-gana-sabha-mornings": dict(
        name="Brahma Gana Sabha", festival="December Art Festival 2026–27 (morning concerts)",
        venue="Rasika Ranjani Sabha, Mylapore", area="Mylapore",
        url="https://season.mylaporetimes.com/schedules-2026/Brahma-Gana-Sabha.pdf"),
    # 2026-12-01: Madhuradhwani's Season Concert Series (7–31 Dec) at the Arkay Convention Center, from its own concerts page
    "madhuradhwani": dict(
        name="Madhuradhwani", festival="Madhuradhwani's Season Concert Series 2026",
        venue="Arkay Convention Center, Luz, Mylapore", area="Mylapore",
        url="https://madhuradhwani.in/public/concerts.php"),
    # 2026-12-01: Sri Parthasarathy Swami Sabha's 10 am / 12.30 pm / 2 pm slots and opening day at Vidya Bharathi (own schedule PDF, full line-ups)
    "spss-vidya-bharathi": dict(
        name="Sri Parthasarathy Swami Sabha", festival="126th Year Isai Vizha (December Music Festival)",
        venue="Vidya Bharathi Kalyana Mandapam, 55 Bheemasena Garden Road, Mylapore", area="Mylapore",
        url="https://season.mylaporetimes.com/schedules-2026/Sri-Parthasarathi-Swami-Sabha.pdf"),
    # 2026-12-01: Narada Gana Sabha's 9.30 am concerts in the Isai Natya Nataka Vizha (own schedule PDF; slot from column order)
    "narada-gana-sabha-mornings": dict(
        name="Narada Gana Sabha", festival="Isai Natya Nataka Vizha 2026",
        venue="Narada Gana Sabha, 314 TTK Road, Alwarpet", area="Alwarpet / TTK Road",
        url="https://season.mylaporetimes.com/schedules-2026/Narada-Gana-Sabha.pdf"),
    # 2026-12-02: Sunaadalahari's December presentations (5–13 Dec, 6.30 pm) on MDnD's Chennai Carnatic listing; venue from its own schedule page
    "sunaadalahari": dict(
        name="Sunaadalahari", festival="Sunaadalahari December season 2026 (\"Lamp-Lit Silhouette\")",
        venue="Sunaadalahari garden, 52 C.P. Ramaswamy Road, Abhiramapuram", area="Abhiramapuram",
        url="https://mdnd.in/ViewEvents/Carnatic?ci=101&c=3659&eMode=All&Date=All&mc=8&mcName=Carnatic"),
    # 2026-12-02: Sri Thyaga Brahma Gana Sabha's free daytime concerts at Sri P. Obul Reddy Hall (own programme booklet, full line-ups)
    "stbgs-obul-reddy": dict(
        name="Sri Thyaga Brahma Gana Sabha", festival="47th Iyal Isai Nataka Vizha 2026–27",
        venue="Sri P. Obul Reddy Hall, Vani Mahal, 103 G.N. Road, T. Nagar", area="T. Nagar",
        url="https://vanimahal.com/47th-Iyal-Isai-Nataka-Vizha-2026-27-Prog-Booklet.pdf"),
}

concerts = []

# Music Academy: full line-ups
for line in (ROOT / "raw_music_academy_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, end, entry, musicians = line.split("|", 4)
    people = split_people(musicians)
    # main artist(s) = everyone before the first accompanist instrument
    mains, accs = [], []
    for n, ins in people:
        (accs if (accs or ins.lower() in ACCOMP) and mains else mains).append((n, ins))
    # nagaswaram ensembles: thavil players are accompanists, all nagaswaram players are main
    ctype, instrument = classify(mains[0][1])
    o = ORG["music-academy"]
    concerts.append(dict(
        id=f"ma-{date}-{start.replace(':','')}", date=date, start=start, end=end, slot=slot(start),
        main_artist=" & ".join(TITLE.sub("", n) for n, _ in mains),
        main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=TITLE.sub("", n), instrument=i, role="main") for n, i in mains] +
                   [dict(name=TITLE.sub("", n), instrument=i, role="accompanist") for n, i in accs],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
        source_url=o["url"], fetched=FETCHED))

# Bharat Kalachar: main artist only (page lists no accompanists or end times)
for line in (ROOT / "raw_bharat_kalachar_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, entry, artist, form = line.split("|")
    ctype, instrument = classify(form)
    o = ORG["bharat-kalachar"]
    concerts.append(dict(
        id=f"bk-{date}-{start.replace(':','')}-{re.sub(r'[^a-z]', '', artist.lower())[:10]}",
        date=date, start=start, end="", slot=slot(start),
        main_artist=artist, main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=artist, instrument=form, role="main")],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
        source_url=o["url"], fetched=FETCHED))

# Sri Krishna Gana Sabha: full line-ups, no end times (Music Academy pattern, plus a note column)
def is_acc(ins):
    return re.sub(r"\b(duet|trio)\b", "", ins.lower()).strip() in ACCOMP
for line in (ROOT / "raw_sri_krishna_gana_sabha_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, entry, musicians, note = line.split("|")
    people = split_people(musicians)
    mains, accs = [], []
    for n, ins in people:
        (accs if (accs or is_acc(ins)) and mains else mains).append((n, ins))
    first = mains[0][1]
    if "trio" in first.lower():
        ctype, instrument = "Instrumental ensemble", re.sub(r"(?i)\s*trio", "", first).strip().title()
    else:
        ctype, instrument = classify(first)
    if len(mains) == 2:
        ctype = "Vocal duet" if all(i.lower() == "vocal" for _, i in mains) else "Duet"
    elif len(mains) > 2:
        ctype = "Instrumental ensemble"
    o = ORG["sri-krishna-gana-sabha"]
    concerts.append(dict(
        id=f"skgs-{date}-{start.replace(':','')}", date=date, start=start, end="", slot=slot(start),
        main_artist=" & ".join(n for n, _ in mains), main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=n, instrument=i, role="main") for n, i in mains] +
                   [dict(name=n, instrument=i, role="accompanist") for n, i in accs],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
        source_url=o["url"], note=note, fetched="2026-10-16"))

# Charsur Arts Foundation (DVAYAM): main artist only, from the MDnD listing (Bharat Kalachar pattern + note column)
for line in (ROOT / "raw_charsur_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, entry, artist, form, note = line.split("|")
    if form == "Not stated":
        ctype, instrument = "Not stated", "Not stated"
    elif form == "Ensemble":
        ctype, instrument = "Instrumental ensemble", "Ensemble"
    else:
        ctype, instrument = classify(form)
    o = ORG["charsur"]
    concerts.append(dict(
        id=f"ch-{date}-{start.replace(':','')}",
        date=date, start=start, end="", slot=slot(start),
        main_artist=artist, main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=artist, instrument=form, role="main")],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
        source_url=o["url"], source_label="MDnD listing", note=note, fetched="2026-10-18"))

# Sri Parthasarathy Swami Sabha: main artist only, from the sabha's MDnD festival page (same pattern as Charsur)
VENUE_NOTE = "Venue as printed on the sabha's MDnD festival page (Vidya Bharathi Kalyana Mandapam); street address from the sabha's website."
for line in (ROOT / "raw_sri_parthasarathy_swami_sabha_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, entry, artist, form, note = line.split("|")
    ctype, instrument = classify(form)
    o = ORG["sri-parthasarathy-swami-sabha"]
    concerts.append(dict(
        id=f"spss-{date}-{start.replace(':','')}",
        date=date, start=start, end="", slot=slot(start),
        main_artist=artist, main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=artist, instrument=form, role="main")],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
        source_url=o["url"], source_label="MDnD listing", note=" ".join(x for x in (note, VENUE_NOTE) if x),
        fetched="2026-10-25"))

# Kartik Fine Arts and Narada Gana Sabha (2026-11-12): main artist only, from MDnD (Charsur pattern).
# Raw line: date|start|entry|artist|form|note ; form "Ensemble" = percussion/instrumental ensemble
def mdnd_main_only(raw, key, prefix, fetched, extra_note=""):
    for line in (ROOT / raw).read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        date, start, entry, artist, form, note = line.split("|")
        if form == "Ensemble":
            ctype, instrument = "Instrumental ensemble", "Ensemble"
        else:
            ctype, instrument = classify(form)
        o = ORG[key]
        concerts.append(dict(
            id=f"{prefix}-{date}-{start.replace(':','')}",
            date=date, start=start, end="", slot=slot(start),
            main_artist=artist, main_instrument=instrument, concert_type=ctype,
            performers=[dict(name=artist, instrument=form, role="main")],
            entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
            source_url=o["url"], source_label="MDnD listing",
            note=" ".join(x for x in (note, extra_note) if x), fetched=fetched))

# 2026-11-26: Kartik Fine Arts now from the society's own schedule PDF (1 Dec – 3 Jan), with a hall column:
# raw line date|start|entry|hall|artist|form|note ; hall NGS = Narada Gana Sabha main hall, BVB-M / BVB-m = Bharatiya Vidya Bhavan main / mini hall.
KFA_HALLS = {
    "NGS": ("Narada Gana Sabha Main Hall, 314 TTK Road, Alwarpet", "Alwarpet / TTK Road"),
    "BVB-M": ("Bharatiya Vidya Bhavan Main Hall, East Mada Street, Mylapore", "Mylapore"),
    "BVB-m": ("Bharatiya Vidya Bhavan Mini Hall, East Mada Street, Mylapore", "Mylapore"),
}
for line in (ROOT / "raw_kartik_fine_arts_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, entry, hall, artist, form, note = line.split("|")
    ctype, instrument = classify(form)
    venue, area = KFA_HALLS[hall]
    o = ORG["kartik-fine-arts"]
    concerts.append(dict(
        id=f"kfa-{date}-{start.replace(':','')}",  # same id format as before, so saved favourites keep working
        date=date, start=start, end="", slot=slot(start),
        main_artist=artist, main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=artist, instrument=form, role="main")],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=venue, area=area,
        source_url=o["url"], source_label="Organiser's schedule (PDF)", note=note, fetched="2026-11-26"))

mdnd_main_only("raw_narada_gana_sabha_2026.txt", "narada-gana-sabha", "ngs", "2026-11-12")
# 2026-11-20: Mylapore Fine Arts Club, 75th Year Art Festival (club's own MDnD page; artists and times only)
mdnd_main_only("raw_mylapore_fine_arts_club_2026.txt", "mylapore-fine-arts-club", "mfac", "2026-11-20",
               "Ticketed (tickets and season pass on MDnD; no prices printed). Accompanists not listed.")

# Carnatica – Global Heritage Music & Arts Fest 2026 (2026-11-17): main artist only, from MDnD (Charsur pattern).
# form "A & B" with two different instruments = a duet of two instruments (concert type "Duet", first instrument shown).
for line in (ROOT / "raw_carnatica_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, entry, artist, form, note = line.split("|")
    parts = [x.strip() for x in form.split("&")]
    if len(parts) == 2 and parts[0].lower() != parts[1].lower():
        ctype, instrument = "Duet", classify(parts[0])[1]
    else:
        ctype, instrument = classify(form)
    o = ORG["carnatica"]
    concerts.append(dict(
        id=f"cg-{date}-{start.replace(':','')}",
        date=date, start=start, end="", slot=slot(start),
        main_artist=artist, main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=artist, instrument=form, role="main")],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
        source_url=o["url"], source_label="MDnD listing",
        note=" ".join(x for x in (note, "Presented by Carnatica and Sri Parthasarathy Swami Sabha (MDnD listing); festival name and venue from indian-heritage.org's 2026–27 season page. Accompanists not listed.") if x),
        fetched="2026-11-17"))

# Bharatiya Vidya Bhavan and Anujan (2026-11-18): main artist only (Charsur pattern), with their own source labels.
def main_only(raw, key, prefix, fetched, label, extra_note=""):
    for line in (ROOT / raw).read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        date, start, entry, artist, form, note = line.split("|")
        if form == "Ensemble":
            ctype, instrument = "Instrumental ensemble", "Ensemble"
        else:
            ctype, instrument = classify(form)
        o = ORG[key]
        concerts.append(dict(
            id=f"{prefix}-{date}-{start.replace(':','')}",
            date=date, start=start, end="", slot=slot(start),
            main_artist=artist, main_instrument=instrument, concert_type=ctype,
            performers=[dict(name=artist, instrument=form, role="main")],
            entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
            source_url=o["url"], source_label=label,
            note=" ".join(x for x in (note, extra_note) if x), fetched=fetched))

main_only("raw_bharatiya_vidya_bhavan_2026.txt", "bharatiya-vidya-bhavan", "bvb", "2026-11-18", "Organiser's schedule (PDF)",
          "\"All are welcome\" (free). Accompanists not printed.")
main_only("raw_anujan_2026.txt", "anujan", "abst", "2026-11-18", "NatyaNetwork listing",
          "Organiser listed as \"Anujan Broadcasts and Sri Dayaa Trust\"; tickets on MDnD. Accompanists not listed.")
main_only("raw_indian_fine_arts_society_2026.txt", "indian-fine-arts-society", "ifas", "2026-11-24", "NatyaNetwork listing",
          "Two ticketed concerts a day (4.30 pm and 7 pm) in the society's Annual Music Festival, from NatyaNetwork's Margazhi 2026 listing. Accompanists not listed.")
# 2026-11-26: Naada Inbam's pre-music festival, 1–10 Dec (its own schedule PDF on season.mylaporetimes.com)
main_only("raw_naada_inbam_2026.txt", "naada-inbam", "ni", "2026-11-26", "Organiser's schedule (PDF)",
          "Naada Inbam's pre-music festival at Ragasudha Hall, Luz Avenue (schedule PDF on season.mylaporetimes.com). Entry not printed.")

# Sri Thyaga Brahma Gana Sabha (2026-11-27): main artist only, from MDnD (Carnatica pattern for two-instrument duets).
# Ids use the raw_artist_sites formula (as-<date>-<hhmm>-<artist>) because most rows were moved from that file; saved favourites keep working.
for line in (ROOT / "raw_sri_thyaga_brahma_gana_sabha_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, entry, artist, form, note = line.split("|")
    parts = [x.strip() for x in form.split("&")]
    if len(parts) == 2 and parts[0].lower() != parts[1].lower():
        ctype, instrument = "Duet", classify(parts[0])[1]
    else:
        ctype, instrument = classify(form)
    o = ORG["sri-thyaga-brahma-gana-sabha"]
    concerts.append(dict(
        id=f"as-{date}-{start.replace(':','')}-{re.sub(r'[^a-z]', '', artist.lower())[:10]}",
        date=date, start=start, end="", slot=slot(start),
        main_artist=artist, main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=artist, instrument=form, role="main")],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
        source_url=o["url"], source_label="MDnD listing",
        note=" ".join(x for x in (note, "Organiser as printed on MDnD (\"| Sri Thyaga Brahma Gana Sabha\"). Accompanists not listed.") if x),
        fetched="2026-11-27"))

# 2026-11-28: Naada Inbam's December Music Festival, 11 Dec – 10 Jan (its own schedule PDF; same id prefix – dates do not overlap the pre-festival)
main_only("raw_naada_inbam_december_2026.txt", "naada-inbam-december", "ni", "2026-11-28", "Organiser's schedule (PDF)",
          "Naada Inbam's December Music Festival at Ragasudha Hall, Luz Avenue (schedule PDF on season.mylaporetimes.com): \"All Concerts are free for the public\"; donations welcome.")
# 2026-11-28: Hamsadhwani's Margazhi Maha Utsavam Series, 1–11 Dec (chennaievent.com's season listing; no organiser, instruments or accompanists printed)
main_only("raw_hamsadhwani_2026.txt", "hamsadhwani", "hd", "2026-11-28", "chennaievent.com listing",
          "Margazhi Maha Utsavam Series (Hamsadhwani's season festival) at the Youth Hostel Auditorium, Indira Nagar, from chennaievent.com's season listing (\"Seat 1st cum 1st\"). Organiser not printed on the listing. Accompanists not listed.")

# 2026-11-29: Brahma Gana Sabha's December festival, 10–31 Dec (MDnD's Chennai Carnatic listing; no venue, accompanists or end times printed)
main_only("raw_brahma_gana_sabha_2026.txt", "brahma-gana-sabha", "bgs", "2026-11-29", "MDnD listing",
          "Listed on MDnD under \"Brahma Gana Sabha\" (ticketed). Venue not printed there: the sabha's concerts are at Rasika Ranjani Sabha, Mylapore on the artists' own pages – check the hall before going. Accompanists not listed.")

# 2026-11-27: Psiog's Srothovaham festival, 5–13 Dec (chennaievent.com's season listing; performers printed without instruments)
main_only("raw_psiog_2026.txt", "psiog", "psg", "2026-11-27", "chennaievent.com listing",
          "Srothovaham festival (\"Celebrating Legacy & its Continuum\") at Srinivasa Sastri Hall, from chennaievent.com's season listing; organiser Psiog per indian-heritage.org's festival page. Entry not printed.")

# Nada Sudha (2026-11-21): main artist only (Charsur pattern), from chennaievent.com's listing. form "Not stated" = not printed;
# form "A & B" with two different instruments = a duet of two instruments (Carnatica pattern).
for line in (ROOT / "raw_nada_sudha_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, entry, artist, form, note = line.split("|")
    parts = [x.strip() for x in form.split("&")]
    if form == "Not stated":
        ctype, instrument = "Not stated", "Not stated"
    elif len(parts) == 2 and parts[0].lower() != parts[1].lower():
        ctype, instrument = "Duet", classify(parts[0])[1]
    else:
        ctype, instrument = classify(form)
    o = ORG["nada-sudha"]
    concerts.append(dict(
        id=f"nsu-{date}-{start.replace(':','')}",
        date=date, start=start, end="", slot=slot(start),
        main_artist=artist, main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=artist, instrument=form, role="main")],
        entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
        source_url=o["url"], source_label="chennaievent.com listing",
        note=" ".join(x for x in (note, "Organiser not printed on the listing; the festival is Nada Sudha's (artists' own sources name Nada Sudha for its 25 Dec, 3, 9 and 12 Jan concerts)." ) if x),
        fetched="2026-11-21"))

# 2026-11-30: full line-ups from organisers' schedule PDFs (mains and accompanists in separate columns)
def lineup(raw, key, prefix, fetched, label, extra_note=""):
    for line in (ROOT / raw).read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        date, start, end, entry, mains_s, accs_s, note = line.split("|")
        mains, accs = split_people(mains_s), split_people(accs_s)
        first = mains[0][1]
        if "trio" in first.lower():
            ctype, instrument = "Instrumental ensemble", re.sub(r"(?i)\s*trio", "", first).strip().title()
        else:
            ctype, instrument = classify(first)
        if len(mains) == 2:
            ctype = "Vocal duet" if all(i.lower() == "vocal" for _, i in mains) else ("Instrumental duet" if mains[0][1] == mains[1][1] else "Duet")
        elif len(mains) > 2:
            ctype = "Instrumental ensemble"
        o = ORG[key]
        concerts.append(dict(
            id=f"{prefix}-{date}-{start.replace(':','')}", date=date, start=start, end=end, slot=slot(start),
            main_artist=" & ".join(n for n, _ in mains), main_instrument=instrument, concert_type=ctype,
            performers=[dict(name=n, instrument=i, role="main") for n, i in mains] +
                       [dict(name=n, instrument=i, role="accompanist") for n, i in accs],
            entry=entry, organisation=o["name"], festival=o["festival"], venue=o["venue"], area=o["area"],
            source_url=o["url"], source_label=label, note=" ".join(x for x in (note, extra_note) if x), fetched=fetched))

lineup("raw_paddhathi_2026.txt", "paddhathi", "pmf", "2026-11-30", "Organiser's schedule (PDF)",
       "Paddhathi Music Fest 2026–27, presented by Carnatica and Sri Parthasarathy Swami Sabha in association with Sri Vedantha Desikar Devasthanam (schedule PDF on season.mylaporetimes.com): \"Admission is free.\"")
lineup("raw_spss_sanskrit_college_2026.txt", "spss-sanskrit-college", "spmsc", "2026-11-30", "Organiser's schedule (PDF)",
       "Sri Parthasarathy Swami Sabha's 126th Year December Music Festival at The Madras Sanskrit College (sabha's schedule PDF on season.mylaporetimes.com): \"All are Welcome\".")
lineup("raw_narada_gana_sabha_preseason_2026.txt", "narada-gana-sabha-preseason", "ngsp", "2026-11-30", "Organiser's schedule (PDF)",
       "Narada Gana Sabha's Pre-Season Concerts in the Mini Hall (sabha's schedule PDF on season.mylaporetimes.com). Entry not printed. Accompanists are printed but could not be matched to each concert.")
lineup("raw_brahma_gana_sabha_mornings_2026.txt", "brahma-gana-sabha-mornings", "bgsm", "2026-11-30", "Organiser's schedule (PDF)",
       "Free morning concert (\"Free – Open to all\") in Brahma Gana Sabha's December Art Festival, at RR Sabha (sabha's schedule PDF on season.mylaporetimes.com).")

# 2026-12-01: three more organiser schedules
main_only("raw_madhuradhwani_2026.txt", "madhuradhwani", "md", "2026-12-01", "Organiser's website",
          "Madhuradhwani's Season Concert Series 2026 at the Arkay Convention Center (Madhuradhwani's concerts page). Accompanists and entry not printed.")
lineup("raw_spss_vidya_bharathi_2026.txt", "spss-vidya-bharathi", "spss", "2026-12-01", "Organiser's schedule (PDF)",
       "Sri Parthasarathy Swami Sabha's 126th Year Isai Vizha at Vidya Bharathi (sabha's schedule PDF on season.mylaporetimes.com): \"Admission Free For: 8.30 a.m., 10.00 a.m., and 2.00 p.m.\"; other slots by daily donor pass (Rs 200–1,000 on MDnD, depending on programme).")
lineup("raw_narada_gana_sabha_mornings_2026.txt", "narada-gana-sabha-mornings", "ngsm", "2026-12-01", "Organiser's schedule (PDF)",
       "Narada Gana Sabha's Isai Natya Nataka Vizha 2026 (sabha's schedule PDF on season.mylaporetimes.com). The PDF text does not keep its table columns: slot taken from the order of the day's concerts – check the time and hall before going. Entry not printed.")

# 2026-12-02: Sunaadalahari (MDnD listing, main artist only) and Sri Thyaga Brahma Gana Sabha's free daytime concerts (own booklet, full line-ups)
main_only("raw_sunaadalahari_2026.txt", "sunaadalahari", "sun", "2026-12-02", "MDnD listing",
          "Listed on MDnD as \"A Presentation by … and Team – SUNAADALAHARI\" (6.30 pm, ticketed); venue from Sunaadalahari's own page (garden at 52 C.P. Ramaswamy Road; MDnD prints none). Accompanists not listed.")
lineup("raw_stbgs_obul_reddy_hall_2026.txt", "stbgs-obul-reddy", "stbgs", "2026-12-02", "Organiser's schedule (PDF)",
       "Free daytime concert (\"Admission Free for 10.00 am, 1.00 pm, 2.15 pm & 4.00 pm programmes at Sri P. Obul Reddy Hall\") in Sri Thyaga Brahma Gana Sabha's 47th Iyal Isai Nataka Vizha, from the sabha's own programme booklet (vanimahal.com).")

# 2026-12-07: programmes found on RagaFlow's December Season 2026 listing (ragaflow.com – compiled there from the sabhas' programmes and The Hindu's 1 Dec list) and
# on ohmargazhi.com. Full line-ups where printed, with a hall column: raw line date|start|end|entry|hall|mains|accompanists|note ; hall code "" = the only hall.
def lineup_halls(raw, org, festival, prefix, url, label, halls, extra_note="", fetched="2026-12-07"):
    for line in (ROOT / raw).read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        date, start, end, entry, hall, mains_s, accs_s, note = line.split("|")
        mains, accs = split_people(mains_s), split_people(accs_s)
        first = mains[0][1]
        ctype, instrument = ("Not stated", "Not stated") if first == "Not stated" else classify(first)
        if len(mains) == 2:
            ctype = "Vocal duet" if all(i.lower() == "vocal" for _, i in mains) else ("Instrumental duet" if mains[0][1] == mains[1][1] else "Duet")
        elif len(mains) > 2:
            ctype = "Vocal" if all(i.lower() == "vocal" for _, i in mains) else "Instrumental ensemble"
        venue, area = halls[hall]
        concerts.append(dict(
            id=f"{prefix}{hall.lower()}-{date}-{start.replace(':','')}", date=date, start=start, end=end, slot=slot(start),
            main_artist=" & ".join(n for n, _ in mains), main_instrument=instrument, concert_type=ctype,
            performers=[dict(name=n, instrument=i, role="main") for n, i in mains] +
                       [dict(name=n, instrument=i, role="accompanist") for n, i in accs],
            entry=entry, organisation=org, festival=festival, venue=venue, area=area,
            source_url=url, source_label=label, note=" ".join(x for x in (note, extra_note) if x), fetched=fetched))

RF, RFL = "https://ragaflow.com/season/2026/organizer/", "RagaFlow listing"
CHK = "Programme from RagaFlow's December Season 2026 listing (it credits The Hindu, 1 Dec) – check with the organiser before going."
TTK, MYL = "Alwarpet / TTK Road", "Mylapore"
lineup_halls("raw_brahma_gana_sabha_halls_2026.txt", "Brahma Gana Sabha", "December Art Festival 2026", "bgsh", RF + "brahma-gana-sabha", RFL,
             {"H1": ("Rasika Ranjani Sabha, Mylapore", MYL), "H2": ("Rasika Ranjani Sabha Hall 2, Mylapore", MYL), "H3": ("Rasika Ranjani Sabha Hall 3, Mylapore", MYL),
              "TAG": ("Dakshinamoorthy Auditorium (TAG Dakshinamurthy Hall), P.S. Higher Secondary School, R.K. Mutt Road, Mylapore", MYL)},
             "Programme from RagaFlow's December Season 2026 listing (it credits the sabha's website).")
lineup_halls("raw_narada_gana_sabha_daytime_2026.txt", "Narada Gana Sabha", "Isai Natya Nataka Vizha 2026", "ngsd", RF + "narada-gana-sabha", RFL,
             {"MAIN": ("Narada Gana Sabha, 314 TTK Road, Alwarpet", TTK), "MINI": ("Narada Gana Sabha Mini Hall, 314 TTK Road, Alwarpet", TTK)},
             "Artists as in the sabha's schedule PDF; time and hall from RagaFlow's listing. Entry not printed.")
lineup_halls("raw_chennai_fine_arts_2026.txt", "Chennai Fine Arts", "24th Annual Music Festival", "cfa", RF + "chennai-fine-arts", RFL,
             {"": ("Srinivasa Sastri Hall, Luz Church Road, Mylapore", MYL)}, "Programme from RagaFlow's listing (it credits Chennai Fine Arts' schedule banners): \"Free entry\".")
lineup_halls("raw_gayatri_fine_arts_2026.txt", "Gayatri Fine Arts Global", "8th Annual Music Festival", "gfa", RF + "gayatri-fine-arts", RFL,
             {"": ("Sri Krishna Saras Hall, 124-C P.S. Sivaswamy Salai, Mylapore", MYL)}, "Accompanists not listed. " + CHK)
lineup_halls("raw_gcma_2026.txt", "GCMA", "Carnataka Sangeethamum Kalyana Virundhum", "gcma", RF + "gcma", RFL,
             {"": ("Suvee Shankara Hall, 11 Lakeview Street, Parthasarathy Nagar, Adambakkam", "Adambakkam")}, "Accompanists not listed. " + CHK)
lineup_halls("raw_indian_fine_arts_society_daytime_2026.txt", "The Indian Fine Arts Society", "Annual Music Festival 2026–27", "ifasd", RF + "indian-fine-arts-society", RFL,
             {"": ("Ethiraja Kalyana Nilayam, TTK Road, Alwarpet", TTK)}, "Accompanists not listed. Daily donor passes at the office and on MDnD. " + CHK)
lineup_halls("raw_sciartsrus_2026.txt", "SciArtsRUs", "Margazhi Matram 2026", "sci", RF + "sciartsrus", RFL,
             {"BVB": ("Bharatiya Vidya Bhavan Mini Hall, East Mada Street, Mylapore", MYL), "RAN": ("Ranjani Hall, 15th Street, Nanganallur", "Nanganallur"),
              "SAI": ("Sri Sairam Hall, 24th Street, Thillai Ganga Nagar, Nanganallur", "Nanganallur"), "HAM": ("Youth Hostel Auditorium, Indira Nagar, Adyar", "Adyar")},
             "Accompanists not listed. Also on MDnD as part of a free multi-artist session. " + CHK)
lineup_halls("raw_mdnd_ipl_t20_2026.txt", "MDnD", "Carnatic IPL T-20", "ipl", RF + "mdnd", RFL,
             {"": ("MDnD Performance Centre, 149/1 Luz Church Road, Mylapore", MYL)}, CHK)
lineup_halls("raw_omr_margazhi_festival_2026.txt", "OMR Margazhi Festival", "OMR Margazhi Festival", "omr", RF + "omr-margazhi-festival", RFL,
             {"": ("Shri Umadri Mahal, 99 Rajiv Gandhi Salai (OMR), Sholinganallur", "Sholinganallur")}, CHK)
lineup_halls("raw_ohmargazhi_2026.txt", "Lasya – The Culture Hub", "OhMaRgazhi 2026", "ohm", "https://www.ohmargazhi.com/", "Organiser's website",
             {"": ("Janaki Ammal Auditorium, APL Global School, Thoraipakkam (OMR)", "Thoraipakkam")}, "From the festival's website; entry not printed.")
lineup_halls("raw_naadhabrahmam_2026.txt", "Naadhabrahmam", "Silver Jubilee Sangeetha Raga Mahothsavam", "nbm", RF + "naadhabrahmam", RFL,
             {"": ("Sri Krishna Premi Maharaj Auditorium, Chellammal Vidyalaya, Nanganallur", "Nanganallur")},
             "Programme from RagaFlow's December Season 2026 listing – check with the organiser before going.")
lineup_halls("raw_hamsadhwani_nri_2026.txt", "Hamsadhwani", "31st NRI Festival of Music & Dance", "hdn", RF + "hamsadhwani", RFL,
             {"": ("Youth Hostel Auditorium, Indira Nagar, Adyar", "Adyar")}, CHK)
NSH = {"": ("Sri Ganapathi Sachchidananda Ashram Hall, Seshadripuram, Baby Nagar, Velachery", "Velachery")}
lineup_halls("raw_nada_sudha_beyond_india_2026.txt", "Nada Sudha", "Music Beyond India Festival / morning concerts", "nsb", RF + "nada-sudha", RFL, NSH, CHK)
lineup_halls("raw_nada_sudha_more_2026.txt", "Nada Sudha", "28th Annual Music Festival", "nsm", RF + "nada-sudha", RFL, NSH, CHK)
lineup_halls("raw_sri_krishna_gana_sabha_kamakoti_2026.txt", "Sri Krishna Gana Sabha", "70th Margazhi Mela", "skgk", RF + "sri-krishna-gana-sabha", RFL,
             {"": ("Kamakoti Hall, Sri Krishna Gana Sabha, 20 Maharajapuram Santhanam Salai, T. Nagar", "T. Nagar")}, "Kamakoti Hall programmes: \"all are welcome\" (free). " + CHK)
lineup_halls("raw_chennaiyil_thiruvaiyaru_2026.txt", "Lakshman Sruthi", "Chennaiyil Thiruvaiyaru Season 16", "ct", RF + "chennaiyil-thiruvaiyaru", RFL,
             {"": ("Kamarajar Arangam, Anna Salai, Teynampet", "Teynampet")}, CHK)

# 2026-12-08: MSGI Kalotsav (NatyaNetwork) and Asthika Samajam's Margazhi Music Festival (chennaievent.com)
lineup_halls("raw_msgi_kalotsav_2026.txt", "Meenakshi Sundararajan Group of Institutions", "MSGI Kalotsav 2026", "msgi", "https://natyanetwork.com/margazhi?day=all&type=music", "NatyaNetwork listing",
             {"": ("Meenakshi College campus (Meenakshi Sundararajan Group of Institutions), Kodambakkam", "Kodambakkam")},
             "From NatyaNetwork's Margazhi 2026 listing (8 Dec 2026); festival name from Gayathri Venkataraghavan's site. Accompanists not listed.", "2026-12-08")
lineup_halls("raw_asthika_samajam_2026.txt", "Asthika Samajam", "Margazhi Music Festival", "asam", "https://chennaievent.com/index_search.php?q=Kamarajar", "chennaievent.com listing",
             {"": ("Asthika Samajam (Naimisaranya Mandapam), Venus Colony, Alwarpet", TTK)},
             "Margazhi Music Festival at Asthika Samajam, from chennaievent.com's season listing (read 8 Dec 2026). Organiser not printed separately (the samajam's own hall and festival). Co-artists printed without instruments – their usual ones given.", "2026-12-08")

# 2026-12-09: three programmes newly on RagaFlow's listing (SASTRA Satsangh, Kauvery Hospital, Kala RASA Mahotsavam), compiled there from the organisers' schedule images
lineup_halls("raw_sastra_satsangh_2026.txt", "SASTRA Satsangh", "Margazhi Mela 2026–27", "sas", RF + "sastra-satsangh", RFL,
             {"": ("SASTRA Chennai Campus, AVM Road, behind AVM Theatre, Vadapalani", "Vadapalani")},
             "Programme from RagaFlow's listing (it credits SASTRA Satsangh's own programme schedule) – check before going.", "2026-12-09")
lineup_halls("raw_kauvery_2026.txt", "Kauvery Hospital, Vadapalani", "Kauvery Margazhi Maha Utsavam (Edition 4)", "kmu", RF + "kauvery-hospital", RFL,
             {"": ("Kauvery Hospital – OPD & Speciality Block, 2nd floor, Vadapalani", "Vadapalani")},
             "Programme from RagaFlow's listing (it credits the hospital's posters); details 044-4000 6000. Accompanists not listed.", "2026-12-09")
lineup_halls("raw_kala_rasa_2026.txt", "RASA – Ramana Sunritya Aalaya", "27th Kala RASA Mahotsavam", "rasa", RF + "kala-rasa", RFL,
             {"": ("Bapalal Bhavan, 15/9 1st Seaward Road, Thiruvanmiyur", "Thiruvanmiyur")},
             "Programme from RagaFlow's listing (it credits the festival's programme schedule) – check before going. Accompanists not listed.", "2026-12-09")

# 2026-12-11: Tamil Isai Sangam's season programme and YADA's 7th Margazhi Yuva Utsav (RagaFlow listings, compiled there from the organisers' own schedules)
lineup_halls("raw_tamil_isai_sangam_2026.txt", "Tamil Isai Sangam", "December Season 2026–27", "tis", RF + "tamil-isai-sangam", RFL,
             {"": ("Raja Annamalai Mandram (Rajah Annamalai Chettiar Hall), Esplanade Road, George Town", "George Town")},
             "Programme from RagaFlow's listing (it credits the Sangam's season-ticket page and The Hindu, 10 Dec 2026); season ticket Rs 2,000 / Rs 1,500, tickets for selected 6.30 pm programmes at the hall, 11 am – 6 pm – check before going.", "2026-12-11")
lineup_halls("raw_yada_2026.txt", "YADA", "7th Margazhi Yuva Utsav", "yada", RF + "yada", RFL,
             {"STS": ("Sri Thiagaraja Sangeetha Vidwath Samajam, Thyagarajapuram, Mylapore", MYL),
              "SRS": ("Sri Ram Samaj, Ayodhya Mandapam, West Mambalam", "West Mambalam")},
             "YADA (Youth Artists Development Association) – programme from RagaFlow's listing of YADA's schedule PDF (yadatv.org); entry not printed – check before going.", "2026-12-11")

# 2026-12-16: VVS Foundation & SaMaa Arts' Ekaantha Sangeetha Seva (6 am daily, 16 Dec – 15 Jan), RagaFlow's listing of the foundation's Instagram programme
lineup_halls("raw_vvs_foundation_2026.txt", "VVS Foundation & SaMaa Arts", "Ekaantha Sangeetha Seva 2026–27", "vvs", RF + "vvs-foundation", RFL,
             {"": ("Sri Srikara Anjaneya Raghavendra Swami Sannidhanam, Mylapore", MYL)},
             "Ekaantha Sangeetha Seva: 6 am concert (Mylapore Times gives 6–7.30 am), programme from RagaFlow's listing (read 16 Dec 2026; it credits VVS Foundation's Instagram programme). Entry not printed (enquiries on WhatsApp +91 88075 72576) – check before going.", "2026-12-16")

# Artists' own websites / listings: concerts not in any organiser schedule
# 2026-12-10: raw_artist_sites_more_2026.txt holds later one-off finds in the same format (so the large file need not be rewritten for a few lines)
# 2026-12-27: raw_artist_sites_more2_2026.txt likewise (same format and parser)
ARTIST_SITES = "\n".join((ROOT / f).read_text() for f in ("raw_artist_sites_2026.txt", "raw_artist_sites_more_2026.txt", "raw_artist_sites_more2_2026.txt"))
for line in ARTIST_SITES.splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, end, entry, org, fest, venue, area, musicians, url, label, note = line.split("|")
    people = split_people(musicians)
    # the first person listed is always a main artist (so a violinist can lead a concert); later violin/percussion players are accompanists
    mains = people[:1] + [(n, i) for n, i in people[1:] if i.lower() not in ACCOMP]
    accs = [(n, i) for n, i in people[1:] if i.lower() in ACCOMP]
    ctype, instrument = classify(mains[0][1])
    if len(mains) > 1:
        ctype = "Instrumental duet" if instrument != "Vocal" else "Vocal duet"
    concerts.append(dict(
        id=f"as-{date}-{start.replace(':','')}-{re.sub(r'[^a-z]', '', mains[0][0].lower())[:10]}",
        date=date, start=start, end=end, slot=slot(start),
        main_artist=" & ".join(n for n, _ in mains), main_instrument=instrument, concert_type=ctype,
        performers=[dict(name=n, instrument=i, role="main") for n, i in mains] +
                   [dict(name=n, instrument=i, role="accompanist") for n, i in accs],
        entry=entry, organisation=org, festival=fest, venue=venue, area=area,
        source_url=url, source_label=label, note=note, fetched=FETCHED))

for c in concerts:
    c.setdefault("source_label", "Organiser's schedule")
    c.setdefault("note", "")

# 2026-12-07: fill in accompanists (and entry) from raw_accompanists_2026.txt – only where the concert's own source prints none
for line in (ROOT / "raw_accompanists_2026.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    # 2026-12-08: optional extra columns: where the details come from | source url | source label (url/label replace the row's source)
    date, start, org, main, accs_s, entry, src, url, label = (line.split("|") + [""] * 3)[:9]
    hits = [c for c in concerts if (c["date"], c["start"], c["organisation"]) == (date, start, org)]
    if len(hits) != 1:
        print("raw_accompanists: no single match for", line)
        continue
    c, accs = hits[0], split_people(accs_s)
    got = []
    if accs and not any(p["role"] == "accompanist" for p in c["performers"]):
        c["performers"] += [dict(name=n, instrument=i, role="accompanist") for n, i in accs]
        c["note"] = re.sub(r"\s*Accompanists? (?:and entry )?not (?:listed|printed)\.", "", c["note"]).replace(" Accompanists are printed but could not be matched to each concert.", "").strip()
        got.append("accompanists")
    if entry and c["entry"] == "Not stated":
        c["entry"] = entry
        got.append("entry")
    if got:
        c["note"] = (c["note"] + f" Details updated {src or '7 Dec 2026 from RagaFlow' + chr(39) + 's listing'} ({' and '.join(got)}).").strip()
    if url:  # the organiser's own page now covers this concert
        c["source_url"], c["source_label"] = url, label
        c["note"] = re.sub(r"(?:Listing \(re-read 22 Nov 2026\) prints \"Season Donor pass\"\. )?\bWith [^()]*\(instruments? not printed\)\.\s*", "", c["note"])
        c["note"] = re.sub(r"Organiser not printed on the listing; .*? 12 Jan concerts\)\.\s*", "", c["note"]).replace(CHK, "").replace("  ", " ").strip()

# 2026-12-11: corrections to single rows from raw_overrides_2026.txt (REMOVE a row, or SET fields), matched on date, start, organisation and main artist
# 2026-12-27: then raw_overrides_more_2026.txt (same format), applied after raw_overrides_2026.txt
OVERRIDES = "\n".join((ROOT / f).read_text() for f in ("raw_overrides_2026.txt", "raw_overrides_more_2026.txt"))
for line in OVERRIDES.splitlines():
    if not line or line.startswith("#"):
        continue
    date, start, org, main, action, changes, add_note = (line.split("|") + [""] * 2)[:7]
    hits = [c for c in concerts if (c["date"], c["start"], c["organisation"], c["main_artist"]) == (date, start, org, main)]
    if len(hits) != 1:
        print("raw_overrides: no single match for", line)
        continue
    c = hits[0]
    if action == "REMOVE":
        concerts.remove(c)
        continue
    for kv in filter(None, changes.split(";")):
        k, v = kv.split("=", 1)
        if k == "accompanists":
            if not any(p["role"] == "accompanist" for p in c["performers"]):
                c["performers"] += [dict(name=n, instrument=i, role="accompanist") for n, i in split_people(v)]
        elif k == "start":
            c["start"], c["slot"] = v, slot(v)
        else:
            c[k] = v
    if add_note:
        c["note"] = (c["note"] + " " + add_note).strip()

# 2027-01-01: SASTRA Satsangh's own site: "All our events are free & non-ticketed" – entry Free where its programme printed none
for c in concerts:
    if c["organisation"] == "SASTRA Satsangh" and c["entry"] == "Not stated":
        c["entry"] = "Free"
        c["note"] = (c["note"] + " Entry: the satsangh's own site says \"All our events are free & non-ticketed\" (read 1 Jan 2027).").strip()

# 2026-11-19 (owner's decision): the website shows December and January only. November rows stay in the raw files
# (for the record) but are left out of the published data.
SEASON_START, SEASON_END = "2026-12-01", "2027-01-31"
concerts = [c for c in concerts if SEASON_START <= c["date"] <= SEASON_END]

concerts.sort(key=lambda c: (c["date"], c["start"], c["organisation"]))

# Organisation directory: 2026-27 status only (no past-season dates)
orgs = [
    dict(name="The Music Academy, Madras", area="Alwarpet / TTK Road", venue=ORG["music-academy"]["venue"],
         status="Schedule published", festival_2026="100th Annual Concerts", dates_2026="15 Dec 2026 – 1 Jan 2027",
         note="Conference sessions daily 8–10 am, 16 Dec – 1 Jan. Dance festival 3–9 Jan 2027.",
         url="https://musicacademymadras.in/100th-annual-concerts-2026/"),
    dict(name="Bharat Kalachar", area="T. Nagar", venue=ORG["bharat-kalachar"]["venue"],
         status="Schedule published", festival_2026="38th Marghazhi Mahotsav", dates_2026="13 Dec 2026 – 17 Jan 2027",
         note="Advance booking at venue from 7 Dec 2026; ticketed shows also on BookMyShow.",
         url="https://www.bharatkalachar.com/38-bharat-kalachar.html"),
    dict(name="Kartik Fine Arts", area="Alwarpet / TTK Road", venue="Narada Gana Sabha, TTK Road",
         status="Dates announced", festival_2026="December Season festival", dates_2026="From 1 Dec 2026",
         note="Hosts the first part of the season at Narada Gana Sabha.",
         url="https://www.mylaporetimes.com/2026/10/december-season-2026-narada-gana-sabha-is-improving-its-audio-systems/"),
    dict(name="Narada Gana Sabha", area="Alwarpet / TTK Road", venue="TTK Road, Teynampet",
         status="Dates announced", festival_2026="December Season 2026", dates_2026="Concerts from 1 Dec 2026",
         note="Top-billed concerts to start by 3.30 pm and end by 8.30–8.45 pm; new audio system.",
         url="https://www.mylaporetimes.com/2026/10/december-season-2026-narada-gana-sabha-is-improving-its-audio-systems/"),
    dict(name="Sri Krishna Gana Sabha", area="T. Nagar", venue="No. 20, Maharajapuram Santhanam Salai, T. Nagar",
         status="Schedule published", festival_2026="70th Margazhi Mela", dates_2026="12 Dec 2026 – 3 Jan 2027",
         note="Natya Kala Conference (dance) 26–28 Dec 2026.",
         url="https://krishnaganasabha.com/assets/images/nkc/margazhimela2026/MM_schedule(2026).pdf"),
]
AWAIT = [
    ("Bharatiya Vidya Bhavan, Chennai Kendra", "Mylapore", "East Mada Street, Mylapore", "https://bhavanchennai.org/"),
    ("Sri Thyaga Brahma Gana Sabha", "T. Nagar", "Vani Mahal, G.N. Road, T. Nagar", ""),
    ("Mylapore Fine Arts Club", "Mylapore", "45, Musiri Subramaniam Road, Mylapore", ""),
    ("Sri Parthasarathy Swami Sabha", "Mylapore", "Vidya Bharathi, Bheemasena Garden Road, Mylapore", "https://parthasarathyswamisabha.com/"),
    ("The Indian Fine Arts Society", "Alwarpet / TTK Road", "Ethiraja Kalyana Nilayam, TTK Road, Alwarpet", ""),
    ("Brahma Gana Sabha", "Mylapore", "Sivagami Pethachi Auditorium, Mylapore", ""),
    ("Rasika Ranjani Sabha", "Mylapore", "Dakshinamoorthy Auditorium, Mylapore", "https://rrsabha.org/"),
    ("Naada Inbam", "Mylapore", "Ragasudha Hall, Luz Avenue, Mylapore", ""),
    ("Charsur Arts Foundation", "Mylapore", "Sri Ramanujar Millennium Hall, D'Silva Road, Mylapore", ""),
    ("Tamil Isai Sangam", "George Town", "Rajah Annamalai Mandram, Esplanade Road", ""),
    ("Nada Sudha", "Velachery", "Sri Ganapathy Sachchidananda Ashram, Velachery", ""),
    ("Sunaadalahari (Indira Ranganathan Trust)", "Abhiramapuram", "52, C.P. Ramaswamy Road, Abhiramapuram", ""),
    ("Carnatica / Paddhathi Music Fest", "Mylapore", "Desiga Vidya Bhavanam, Venkatesa Agraharam Road, Mylapore", "https://carnatica.net/"),
    ("MDnD Anandha Margazhi", "Mylapore", "MDnD Performance Centre, Luz Church Road, Mylapore", "https://www.mdnd.in/seasontickets"),
    ("Chennai Fine Arts", "", "", ""),
    ("Hamsadhwani", "Adyar", "", ""),
    ("Asthika Samajam", "Alwarpet", "Venus Colony, Alwarpet", ""),
    ("Madhuradhwani", "Mylapore", "Arkay Convention Centre, Mylapore", ""),
    ("Gayatri Fine Arts Global", "Mylapore", "Sri Krishna Saras Hall, Mylapore", ""),
    ("Shakthi Sangita Sabha", "Valasaravakkam", "Anbu Nagar, Valasaravakkam", ""),
    ("SASTRA Satsangh", "", "", ""),
    ("Sruthi Laya Kendra", "Mylapore", "Bharatiya Vidya Bhavan Mini Hall", ""),
]
for n, a, v, u in AWAIT:
    orgs.append(dict(name=n, area=a, venue=v, status="Awaiting 2026–27 schedule", festival_2026="",
                     dates_2026="", note="", url=u))

(OUT / "concerts.json").write_text(json.dumps(concerts, indent=1, ensure_ascii=False))
# moved to organisations.py: (OUT / "organisations.json").write_text(json.dumps(orgs, indent=1, ensure_ascii=False))
with open(OUT / "concerts.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["date", "start", "end", "slot", "main_artist", "main_instrument", "concert_type",
                "accompanists", "entry", "organisation", "festival", "area", "venue", "source_url", "fetched"])
    for c in concerts:
        acc = "; ".join(f"{p['name']} ({p['instrument']})" for p in c["performers"] if p["role"] == "accompanist")
        w.writerow([c["date"], c["start"], c["end"], c["slot"], c["main_artist"], c["main_instrument"],
                    c["concert_type"], acc, c["entry"], c["organisation"], c["festival"], c["area"], c["venue"],
                    c["source_url"], c["fetched"]])

print(len(concerts), "concerts;", len(orgs), "organisations")
from collections import Counter
print(Counter(c["concert_type"] for c in concerts))
print(Counter(c["main_instrument"] for c in concerts))
for c in concerts[:3] + [x for x in concerts if "Nagaswaram" in x["main_instrument"]][:1]:
    print(c["date"], c["start"], c["main_artist"], "|", c["main_instrument"], "|",
          [p["name"] for p in c["performers"] if p["role"] == "accompanist"])
