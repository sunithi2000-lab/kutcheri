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
