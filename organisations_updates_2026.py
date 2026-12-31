# Small updates to organisations.py's ORGS, run at the end of organisations.py (hook added 2026-12-11), so that file need not be rewritten.
# Uses ORGS, upd, PUB, ANN, AW from organisations.py.
# 2026-12-14: Rasika Ranjani Sabha (combined season with Brahma Gana Sabha, chennaidecemberseason.com) and a Brahma Gana Sabha note – block at the end.
# 2026-12-12: Abbas Cultural (Kalai Vizha 2027 programme on RagaFlow and Kalaverse), TTVV Trust (13th Margazhi Music & Dance Mela programme on RagaFlow),
#   Madhuradhwani (January evenings), Brahma Gana Sabha (schedule PDF now readable: Hall 3 at 2.30 pm, 16 Dec change), Asthika Samajam, Sumanasa Foundation.

def _note(who, old, new):
    i = next(i for i, r in enumerate(ORGS) if r[0] == who)
    r = ORGS[i]
    assert old in r[6], (who, old)
    ORGS[i] = r[:6] + (r[6].replace(old, new),) + r[7:]

def _append(who, text):
    i = next(i for i, r in enumerate(ORGS) if r[0] == who)
    r = ORGS[i]
    ORGS[i] = r[:6] + ((r[6] + " " + text).strip(),) + r[7:]

def _set(who, **k):
    i = next(i for i, r in enumerate(ORGS) if r[0] == who)
    f = dict(zip(("name", "group", "status", "area", "venue", "fest", "note", "url"), ORGS[i]))
    f.update(k)
    ORGS[i] = tuple(f.values())

_set("Abbas Cultural", status=PUB, fest="35th Kalai Vizha 2027 · 9–17 Jan 2027", venue="Kamarajar Arangam, 492 Anna Salai",
     url="https://ragaflow.com/season/2026/organizer/kalai-vizha")
_note("Abbas Cultural",
      "Trichur Brothers, 13 Jan 6.30 pm (from mridangist R. Akshay Ram's site). Sandeep Narayan's 16 Jan ensemble show (flute, keyboard, percussion) is not listed here. Full programme not seen.",
      "Programme published (RagaFlow's listing, read 12 Dec 2026; it credits The Hindu, 1 Dec, and the MDnD organiser page; Kalaverse agrees): three shows a day at Kamarajar Arangam, 2 pm (free), 4 pm and 7 pm (ticketed, BookMyShow and MDnD from 6 Dec), 9–17 Jan. The Carnatic concerts 11–17 Jan are listed (Trichur Brothers 13 Jan now 7 pm, ticketed); film-song, devotional, bhajan, fusion and tribute shows and a harikatha are not listed here – several singers appear in both kinds of show, so check the programme before going.")
_note("Abbas Cultural",
      "without an organiser or programme type, so they are not listed until a programme is published.",
      "without an organiser or programme type; Abbas Cultural's own programme (12 Dec 2026) now covers them.")
_set("TTVV Trust & Cleveland Thyagaraja Festival", status=PUB, fest="13th Annual Margazhi Music & Dance Mela · 23 Dec 2026 – 1 Jan 2027",
     venue="Tattvaloka Hall, 76 Eldams Road; Arkay Convention Center (1 Jan)", url="https://ragaflow.com/season/2026/organizer/ttvv",
     note="Two concerts a day, 5.15 pm and 7.15 pm, 23–27 Dec at Tattvaloka Hall, Teynampet, and two on 1 Jan (6.10 pm and 7.30 pm) at the Arkay Convention Center, with full line-ups, from RagaFlow's listing of the trust's programme (read 12 Dec 2026; it links a Facebook photo of it). Entry not printed (phone +91 99411 67862).")
_append("Madhuradhwani", "Added 12 Dec 2026 from RagaFlow's listing (111 programmes to 5 Jan): 6.30 pm concerts on 31 Dec (J.B. Keerthana), 2 Jan (Padmashree Srinivasan) and 4 Jan (Ashwath Narayanan), printed in the same slot as a lecture-demonstration – check the time; the 6.30 pm lecture-demonstrations (31 Dec – 5 Jan) are not listed here.")
_append("Brahma Gana Sabha", "Updated 12 Dec 2026: the sabha's own schedule PDF is now readable for 9–31 Dec – Hall 3's second afternoon concert is at 2.30 pm (not 2.40 pm; RagaFlow now agrees), and the 16 Dec 1 pm Hall 2 concert is Mridula Krishna. Its January pages list only the dance festival (1–8 Jan). Not listed here: the 24 Dec 6.15 pm piano–flute–narration programme, the 25 Dec 4 pm \"Sant Pravagam\", and the 27 and 28 Dec 6.15 pm narration and tribute programmes.")
_append("Asthika Samajam", "The Kanchi Mahaswamy Sangeetha Samarpanam (24–27 Dec) is listed at 5 pm daily (chennai2go.in, allevents.in, read 12 Dec 2026) – artists still not published.")
_append("Sumanasa Foundation", "Mylapore Times' e-paper (5 Dec 2026) dates the festival 5–11 Dec 2026.")

# 2026-12-14: Rasika Ranjani Sabha – chennaidecemberseason.com (post of 8 Dec 2026, read 14 Dec) announces a combined season of Brahma Gana Sabha's December Art
#   Festival and Rasika Ranjani Sabha's "Music in Perpetuity Festival" at R.R. Sabha's hall, Sundareswarar Street, Mylapore. Its schedule is an image (not readable);
#   the concerts at R.R. Sabha's halls are already listed under Brahma Gana Sabha.
_set("Rasika Ranjani Sabha", status=ANN, fest="Music in Perpetuity Festival 2026 (combined with Brahma Gana Sabha's December Art Festival)",
     venue="Rasika Ranjani Sabha, Sundareswarar Street, Mylapore",
     url="https://www.chennaidecemberseason.com/2026/12/brahma-gana-sabha-rasika-ranjani-sabha.html",
     note="chennaidecemberseason.com (8 Dec 2026, read 14 Dec 2026) announces a combined season of Brahma Gana Sabha's December Art Festival and Rasika Ranjani Sabha's \"Music in Perpetuity Festival\" at the R.R. Sabha hall, Mylapore: some concerts \"Open to all\" (free), others ticketed through Brahma Gana Sabha's events page. Its schedule is published only as an image that could not be read; the concerts in R.R. Sabha's halls (main hall, Halls 2 and 3) are listed under Brahma Gana Sabha. The sabha's home page shows a \"Download Program Schedule\" button whose file has not been readable.")
_append("Brahma Gana Sabha", "Note 14 Dec 2026: chennaidecemberseason.com (8 Dec 2026) presents the December Art Festival as a combined season with Rasika Ranjani Sabha's \"Music in Perpetuity Festival\" at the R.R. Sabha hall (schedule image only; tickets via brahmaganasabha.com/events?series=daf-2026-main).")

# 2026-12-16: VVS Foundation's Ekaantha Sangeetha Seva programme (RagaFlow), Madhuradhwani's January concerts (own page), Chennaiyil Sangeeth Utsav's full programme (RagaFlow).
_set("VVS Foundation & SaMaa Arts", status=PUB,
     fest="Ekaantha Sangeetha Seva · 16 Dec 2026 – 15 Jan 2027 (6 am daily); five festivals in all, 13 Dec 2026 – 15 Jan 2027",
     url="https://ragaflow.com/season/2026/organizer/vvs-foundation")
_note("VVS Foundation & SaMaa Arts", "No programme published; the concerts listed here come from artists' own pages and posters.",
      "Ekaantha Sangeetha Seva programme published (RagaFlow's listing of the foundation's Instagram programme, read 16 Dec 2026): a 6 am concert every day, 16 Dec – 15 Jan, at the Sri Srikara Anjaneya Raghavendra Swami Sannidhanam, Mylapore (enquiries on WhatsApp +91 88075 72576) – all listed except a 31 Dec bhajan and a 21 Dec item of unclear format. The other four festivals' programmes are not published; their concerts listed here come from artists' own pages and posters.")
_append("Madhuradhwani", "Added 16 Dec 2026 from its own concerts page: 31 Dec 11.30 am, four concerts a day (10 am, 11.30 am, 1.30 pm, 3 pm) on 2–6 Jan, 3 and 4.30 pm on 7 Jan, and 12 Jan (4.30 pm Vishruthi Girish, 6.30 pm Kamalakiran Vinjamuri, violin); two of them (3 Jan Sreeranjane Kaushik, 12 Jan Vishruthi Girish) were listed before without an organiser. The 6.30 pm thematic presentations on 3 and 5 Jan are not listed; the page no longer shows the 2 and 4 Jan 6.30 pm concerts taken from RagaFlow – kept, check before going.")
_append("Chennaiyil Sangeeth Utsav", "RagaFlow's listing (16 Dec 2026; it credits the festival's flyers and MDnD page) now shows six programmes, 9–14 Jan, all 6.30 pm at AMRK Banquet Hall, ECR, Neelankarai (tickets on MDnD); a discourse (11 Jan) and a 14 Jan multi-singer programme printed without forms are not listed here.")

# 2026-12-17: Thumbai Centre for Arts (new – Spoorthi Rao's schedule sheet), Shakthi Sangita Sabha and Maha Periyava Anusham Trust (concerts found on violinist
#   Dr. Subhashree Sivaramakrishna's schedule sheet), Bharatiya Vidya Bhavan (second part appearing day by day), Anujan ("Arangam 360"), Kartik Fine Arts and Charsur (one-off dates).
ORGS += [
    ("Thumbai Centre for Arts", FEST, PUB, "Mylapore", "Srinivasa Sastri Hall, Luz Church Road",
     "Concert · 24 Jan 2027",
     "Spoorthi Rao's vocal concert, 24 Jan 2027, 4.15 pm, at Srinivasa Sastri Hall, from her season schedule sheet as listed on mychennaicity.in (17 Dec 2026). Full programme not seen.",
     "https://mychennaicity.in/chennai-local-events/spoorthi-rao-thumbai-srinivasa-sastri-hall-january-2027"),
]
_set("Shakthi Sangita Sabha", status=PUB, fest="Concert · 31 Dec 2026 (found so far)",
     note="Manasa Subramaniam's 31 Dec 4 pm concert with Dr. Subhashree Sivaramakrishna (violin), from the violinist's season schedule sheet as listed on mychennaicity.in (17 Dec 2026; printed \"Sakthi Sangeetha Sabha\"). Full programme not seen.",
     url="https://mychennaicity.in/chennai-local-events/subhashree-sivaramakrishna-sakthi-sangeetha-sabha-31-december-2026")
_set("Maha Periyava Anusham Trust", status=PUB, fest="Margazhi Sangeetha Upasana · 3 Jan 2027 (found so far)")
_append("Maha Periyava Anusham Trust", "Two early-morning concerts on 3 Jan 2027 (7.15 am Dr. V.K. Arun, 8 am Supriya Raja, both with Dr. Subhashree Sivaramakrishna on violin), printed \"Margazhi Sangeetha Upasana\" at Periyava Kovil, Mylapore, on the violinist's season schedule sheet (mychennaicity.in, 17 Dec 2026). Her 10 Jan 7.30 am concert there with Vishruthi Girish names no organiser and is listed without one. Full programme not seen.")
_append("Bharatiya Vidya Bhavan, Chennai Kendra", "Note 17 Dec 2026: the second part's concerts are appearing day by day on chennaievent.com – five on 16 Dec at the Bhavan Mini Hall (PAC Ramasamy Hall, 2nd floor), 9 am to 7.30 pm, now listed (entry not printed); later dates not yet published.")
_append("Anujan Broadcast & Sreedaya Trust", "Note 17 Dec 2026: allevents.in lists the same series at Sri Ramanujar Millennium Hall (15–31 Dec, tickets on BookMyShow) as \"Margazhi Utsavam 2026\" at \"Arangam 360\" – the \"Aragngam 360\" entry in Mylapore Times' sabha-schedules list is this festival.")
_append("Kartik Fine Arts", "Also 2 Jan 2027, 6.30 pm, Vishruthi Girish at GRT Grand, T. Nagar (\"Karthik Fine Arts, GRT Grand\" on violinist Dr. Subhashree Sivaramakrishna's schedule sheet, 17 Dec 2026 – not in the society's own PDF; check before going).")
_append("Charsur Arts Foundation", "Also 6 Jan 2027, 6 pm, Spoorthi Rao at My Bungalow (her season schedule sheet on mychennaicity.in, 17 Dec 2026).")

# 2026-12-18: Bharatiya Vidya Bhavan (17 Dec concerts of the second part), VVS Foundation (Swagatham Festival evenings seen), Thumbai Centre for Arts (TAG Centre concert),
#   Tamil Cultural Academy (conflicting 19 Dec listing).
_append("Bharatiya Vidya Bhavan, Chennai Kendra", "Note 18 Dec 2026: four 17 Dec concerts of the second part (10 am, 11.30 am, 4.30 pm and 7.30 pm, Bhavan Mini Hall) added from chennaievent.com's listing; later dates still not printed.")
_append("VVS Foundation & SaMaa Arts", "Note 18 Dec 2026: chennaievent.com's listing shows the Swagatham Festival's evening concerts at the same Sannidhanam (16 Dec: 5 pm Lavanya Balasubramanian, 6.45 pm Sattur Krishna Ramarathinam – past, not listed); the Swagatham programme itself has not been seen.")
_append("Thumbai Centre for Arts", "Also held a Carnatic concert on 16 Dec 2026, 6.30 pm, at the TAG Centre, Alwarpet (S. Mahathi; chennaievent.com – past, not listed).")
_append("Tamil Cultural Academy", "Note 18 Dec 2026: for 19 Dec evening chennaievent.com prints Dr. Sudha Raghunathan (\"Mahakavi Padalkal\", 6.30 pm) while RagaFlow's listing from the academy's posters prints Nithyasree Mahadevan (7 pm) – check before going.")

# 2026-12-19: Bharatiya Vidya Bhavan (18 Dec concerts of the second part), VVS Foundation (two Swagatham Festival evenings listed), Tamil Cultural Academy (listings now agree).
_append("Bharatiya Vidya Bhavan, Chennai Kendra", "Note 19 Dec 2026: five 18 Dec concerts of the second part (10 am, 11.30 am, 4.30 pm, 6 pm and 7.30 pm, Bhavan Mini Hall) added from chennaievent.com's listing; later dates still not printed.")
_append("VVS Foundation & SaMaa Arts", "Note 19 Dec 2026: two Swagatham Festival evening concerts at the Sannidhanam (6.45 pm, 19 Dec Karthik Narayanan R., 20 Dec N.S. Kamakshi) added from chennaievent.com's listing, which prints no organiser – the festival is the foundation's (Mylapore Times); its full programme has still not been seen.")
_note("Tamil Cultural Academy", "for 19 Dec evening chennaievent.com prints Dr. Sudha Raghunathan (\"Mahakavi Padalkal\", 6.30 pm) while RagaFlow's listing from the academy's posters prints Nithyasree Mahadevan (7 pm) – check before going.",
      "for 19 Dec evening chennaievent.com printed Dr. Sudha Raghunathan (\"Mahakavi Padalkal\", 6.30 pm) while RagaFlow's listing from the academy's posters printed Nithyasree Mahadevan (7 pm); since 19 Dec 2026 chennaievent.com also prints Nithyashri Mahadevan, 7 pm, so the listings agree.")

# 2026-12-20: Bharat Kalachar – two 10.30 am slots swapped on the sabha's own page; note on the 26 Dec 4.30 pm concert.
_append("Bharat Kalachar", "Note 20 Dec 2026: the sabha's page now prints Athul Kumar (flute) on 20 Dec, 10.30 am, and Ritvik YV (vocal) on 16 Jan, 10.30 am (the two artists' dates were swapped, with new accompanists) – both rows changed. Its 26 Dec 4.30 pm Surya Gayatri concert is billed \"Devotional Songs\" on allevents.in – check before going.")

# 2026-12-21: Sri Nandalala Religious Trust (new – its Margazhi Utsav & Music Festival programme on RagaFlow), Sruthi Laya Kendra (full programme on RagaFlow),
#   Gayatri Fine Arts Global, Anujan and Live4You (accompanists from RagaFlow), Bharatiya Vidya Bhavan (second part free; chennaievent.com unreachable).
ORGS += [
    ("Sri Nandalala Religious Trust", FEST, PUB, "Mylapore", "Nandalala Cultural Centre, 2 & 4 Dr. Ranga Road",
     "Margazhi Utsav & Music Festival · 28 Dec 2026 – 14 Jan 2027",
     "Thirteen evening programmes (6.15–6.45 pm), 28 Dec – 14 Jan, \"All Are Welcome\" (free), from RagaFlow's listing of the trust's programme (read 21 Dec 2026). The Carnatic concerts are listed (two of them – S.R. Eshwar 28 Dec, now 6.30 pm, and Sreeranjane Kaushik 3 Jan – were listed before without an organiser); four \"Devotional Songs\" evenings (29 Dec, 4, 9 and 13 Jan) and an 8 Jan group recital by a teacher's disciples are not listed here.",
     "https://ragaflow.com/season/2026/organizer/sri-nandalala-religious-trust"),
]
_set("Sruthi Laya Kendra", status=PUB, url="https://ragaflow.com/season/2026/organizer/sruthi-laya-kendra")
_append("Sruthi Laya Kendra", "Note 21 Dec 2026: RagaFlow's listing (it credits The Hindu, 1 Dec, and indian-heritage.org) prints the full five-concert programme, all free; it gives Shashank's recital at 10 am (his site: 11 am) – check the time.")
_append("Gayatri Fine Arts Global", "Updated 21 Dec 2026 from RagaFlow's listing: accompanists added for all concerts; B. Priyadarshini (veena) and Srikar Satish (flute) swapped slots (now 24 Dec 9 am and 28 Dec 3 pm), and a 27 Dec 9.15 am vocal concert (Dr. Sanjay Subramanian) added.")
_append("Anujan Broadcast & Sreedaya Trust", "Accompanists added 21 Dec 2026 from RagaFlow's listing of the series (21–31 Dec); a 28 Dec discourse and a 29 Dec lecture-demonstration are not listed here.")
_append("Live4You", "Accompanists added 21 Dec 2026 from RagaFlow's listing of Jyothirgamaya 2026 – Diya Dhvani (it prints every concert as ticketed through MDnD, incl. the 29 Dec 3.30 pm trio listed here as free – check).")
_append("Bharatiya Vidya Bhavan, Chennai Kendra", "Note 21 Dec 2026: Mylapore Times describes the second part (from 13 Dec, 19 days, to 1 Jan; 75 Carnatic concerts) as \"non-ticketed and open to all\"; chennaievent.com, the only source of its day-by-day artists, has been unreachable since 19 Dec, so no later dates are listed yet.")

# 2026-12-22: Bharatiya Vidya Bhavan (20–21 Dec concerts of the second part, from chennaievent.com, which is back online), Shakthi Sangita Sabha (Shakthi Palace
#   listings), Thumbai Centre for Arts (Srinivasa Sastri Hall concerts on 23–24 Jan printed without an organiser).
_append("Bharatiya Vidya Bhavan, Chennai Kendra", "Note 22 Dec 2026: chennaievent.com is back online; seven concerts of the second part on 20–21 Dec (Bhavan Mini Hall, PAC Ramasamy Hall) added, entry Free per Mylapore Times; the listing (watcher run of 20 Dec) shows no second-part concerts after 21 Dec yet.")
_append("Shakthi Sangita Sabha", "Note 22 Dec 2026: the sabha's hall is on the 2nd floor of Shakthi Palace, Anbu Nagar (sabha's website); chennaievent.com prints the 31 Dec concert and about a dozen other concerts (25 Dec – 1 Jan) at \"Shakthi Palace AC Kalyana Mandapam\" without an organiser – those are listed without one.")
_append("Thumbai Centre for Arts", "Note 22 Dec 2026: chennaievent.com prints Spoorthi Rao's 24 Jan concert (now with accompanists) as \"December Music Season – 2026\" at Sasthri Hall, with Sid Sriram at 6.30 pm the same day under the same title and two 23 Jan concerts (Keerthana Sreeram, Akkarai Sisters) as \"Music Season Concerts – 2026\" – no organiser printed, so those three are listed without one.")

# 2026-12-23: Maarga (new – Grand Annual Music Festival 2026 on RagaFlow), Bharatiya Vidya Bhavan (second part 22 Dec – 1 Jan from the Kendra's own PDF, dated by RagaFlow).
ORGS += [
    ("Maarga", FEST, PUB, "Abhiramapuram", "Shri Sundara Panduranga Mandir, Dr. Ranga Road, Abhiramapuram",
     "Grand Annual Music Festival 2026 · 24–25 Dec 2026",
     "Seventeen free concerts (\"ALL ARE WELCOME\"), 8 or 9 am to 7.30 pm on 24 and 25 Dec, at the Shri Sundara Panduranga Mandir, Abhiramapuram, from RagaFlow's listing of Maarga's Instagram posters (read 23 Dec 2026). Instruments are printed only for some co-artists.",
     "https://ragaflow.com/season/2026/organizer/maarga"),
]
_append("Bharatiya Vidya Bhavan, Chennai Kendra", "Note 23 Dec 2026: the Kendra's own part-2 schedule PDF (bhavanschennai.org, \"Margazhi Cultural 2027 Programme Schedule\": 13 Dec – 1 Jan, PAC Hall, 2nd floor, no concerts on 26–27 Dec) is now dated on RagaFlow's listing: 28 concerts from 22 Dec to 1 Jan added (free, all are welcome; accompanists not printed) and Jayalakshmi Sekhar's 30 Dec veena concert, listed earlier without an organiser, is now under the Kendra. A 1 Jan 10 am Thevaram recital is not listed here.")

# 2026-12-24: Shakthi Sangita Sabha – three more Shakthi Palace evenings on chennaievent.com printed without an organiser.
_append("Shakthi Sangita Sabha", "Note 24 Dec 2026: chennaievent.com (watcher run of 22 Dec) prints three more \"Vocal Concert\" evenings at Shakthi Palace AC Kalyana Mandapam without an organiser – 23 Dec 6.15 pm Dr. Gayathri Girish, 24 Dec 4.15 pm Padmashree Srinivasan (theme G.N. Balasubramanian) and 6.15 pm Gokul Chandramouli – listed without one.")

# 2026-12-26: Nalina Nadha Sabha (new – a Kilpauk sabha on karnatikbuzz.com's season listing).
ORGS += [
    ("Nalina Nadha Sabha", OTHER, PUB, "Kilpauk", "Aura Central Banquet Hall, Kilpauk",
     "December festival (\"December Cultural …\") · from 25 Dec 2026 (found so far)",
     "Kilpauk sabha. karnatikbuzz.com's \"Chennai Music Season 2026-27\" listing (read 26 Dec 2026 through search-result text – the page loads its list by JavaScript) prints its 25 Dec programme at Aura Central Banquet Hall, Kilpauk: 4.30 pm inauguration (not listed here) and 6.30 pm veena duet by Mudikondan S.N. Ramesh and Sowmiya Ramesh (listed). Festival title cut off (\"December Cultural …\"); later dates, accompanists and entry not seen – check before going.",
     "https://karnatikbuzz.com/"),
]

# 2026-12-27: RagaFlow's organisers page grew to 64 organisers / 2,654 programmes (from 60 / 2,548): Rasika Fine Arts (23rd Annual Music Festival – programme published),
#   Shakthi Sangita Sabha (its own 8th Margazhi festival programme), Asthika Samajam (full programme to 15 Jan), Sat Sangam Sabha (37th festival, via Kalaverse) are new there;
#   Maarga's festival now runs to 31 Dec (TAG Auditorium) and Sunaadalahari's 25 Dec concerts are listed.
_set("Rasika Fine Arts", status=PUB, fest="23rd Annual Music Festival · 23 Dec 2026 – 1 Jan 2027",
     venue="Jaigopal Garodia Hindu Vidyalaya, Postal Colony 4th Street, West Mambalam", url="https://ragaflow.com/season/2026/organizer/rasika-fine-arts",
     note="Programme published (RagaFlow's listing, read 27 Dec 2026; it credits the sabha's and J.G. Hindu Vidyalaya's printed programme): 22 free concerts (\"Free – All Are Welcome\"), usually 4.30 pm and 6.30 pm (also some 10 am slots), 23 Dec – 1 Jan, at J.G. Hindu Vidyalaya, West Mambalam, with full line-ups – all listed (two of them, Nithyasree Mahadevan 24 Dec and Sikkil Gurucharan 30 Dec, were listed before without an organiser). Phone 044 2489 1713.")
_set("Shakthi Sangita Sabha", fest="8th Annual Margazhi Festival of Music · 23 Dec 2026 – 1 Jan 2027",
     venue="Shakthi Palace (2nd floor), 64-65 Anbu Nagar 10th Street", url="https://ragaflow.com/season/2026/organizer/shakthi-sangita-sabha")
_append("Shakthi Sangita Sabha", "Update 27 Dec 2026: the sabha's own programme (8th Annual Margazhi Festival of Music, 23 Dec – 1 Jan, free) is now on RagaFlow's listing – 14 programmes at 4 or 4.15 pm and 6.15 or 6.30 pm; ten Shakthi Palace concerts listed earlier without an organiser are now under the sabha, and 25 Dec 4.15 pm (Y.G. Srilatha Nikshith, veena – earlier printed 12.30 pm) and 6.15 pm (T.V.S. Mahadevan) are added. A Thirumurai recital (26 Dec) and a namasankeerthanam (1 Jan) are not listed here. The 30–31 Dec Shakthi Palace concerts are not in its programme and stay without an organiser; Manasa Subramaniam's 31 Dec concert is kept from the violinist's schedule sheet.")
_set("Asthika Samajam", fest="Margazhi Music Festival · 2–15 Jan 2027", url="https://ragaflow.com/season/2026/organizer/asthika-samajam")
_append("Asthika Samajam", "Update 27 Dec 2026: the samajam's full programme (18 concerts, 2–15 Jan, \"Free, all are welcome\") is now on RagaFlow's listing – six concerts 9–15 Jan at 6.30 pm added (T.N.S. Krishna, Palghat R. Ramprasad, Delhi P. Sunder Rajan, Bharat Sundar, J.B. Sruthi Sagar, Delhi V. Muthukumar), entry set to Free throughout, and K.S. Vishnudev's 11 Jan accompanists added.")
_set("Maarga", fest="Grand Annual Music Festival 2026 · 24–31 Dec 2026", venue="Shri Sundara Panduranga Mandir, Abhiramapuram (24–25 Dec); TAG Auditorium, Ramakrishna Mission School, Burkit Road, T. Nagar (26–31 Dec)")
_append("Maarga", "Update 27 Dec 2026: RagaFlow's listing now shows 54 programmes – the festival continues 27–31 Dec at TAG Auditorium, T. Nagar (8 am or 9 am to 6.45 pm, free): 36 concerts added, and Sikkil Gurucharan's 31 Dec 6.30 pm concert there (listed before without an organiser) is Maarga's.")
_append("Sunaadalahari", "Update 27 Dec 2026: RagaFlow's listing (it credits the programme PDF, MDnD and Instagram) shows the second part on 25 Dec – a 5 pm masterclass concert (Pradha Manikantan) and a 6.30 pm tribute for Prof. T. Viswanathan's centenary (Tiruvarur S. Girish and Weslyan B. Balasubramanian) – both added (past); its only later item is a 31 Dec lecture-demonstration (not listed).")
_append("Kauvery Hospital, Vadapalani", "Also 4 Jan 2027, 5 pm: \"Kauvery Margazhi Isai Thiruvizha\" at Kauvery Hospital Alwarpet (7th floor auditorium, A Block), Spoorthi Rao, free with registration (044 4000 6000) – RagaFlow, read 1 Jan 2027.")
_append("SASTRA Satsangh", "Note 1 Jan 2027: the satsangh's site says \"All our events are free & non-ticketed\" – entry Free for all its concerts.")
_append("Sat Sangam Sabha", "Note 27 Dec 2026: RagaFlow lists the festival under \"Sree Sathsanga Papanasam Sivan Karnataka Sangeetha Sabha\" (from Kalaverse, not confirmed with the organiser), with accompanists – added for seven concerts; it marks the 4 Jan 4 pm, 6 Jan 5 pm and 8 Jan 5 pm concerts free.")
