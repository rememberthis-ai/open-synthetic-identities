#!/usr/bin/env python3
"""Alex Carter's life as the Remember This iPhone app receives it from a Mac.

Writes `fixtures/rememberthis/phone-life/`:

  pieces/<slug>.json   one piece of the life as the daemon answers `GET /life/pieces` + `/back`:
                       `{"front": …, "back": …}` (core-lib `daemon/life_pieces.rs`). Photos are named by an
                       invented UUID; `photos.json` says which library picture each one is.
  photos.json          photo UUID -> a picture in `generate/photos/library/alex-carter/`, relative to this folder.
  people.json          the people of the life, as `GET /life/people` lists them (`life_map::Person`), for People.
  Registry/alex-carter/questions/q-*.md
                       the questions a Mac asked about the life, answered on the phone.

The app's screenshot fixtures (`ScreenshotFixtures`, DEBUG + Simulator only) read these at runtime and build the
phone's copies with the app's own encoder, so nothing here is a copy format.

Everything is invented: the people, the places' stories and the photos (AI-generated, `generate/photos/`).
Deterministic: run it again and nothing changes.

    python3 generate/gen_phone_life.py
"""

import json
import pathlib
import uuid

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "fixtures" / "rememberthis" / "phone-life"
LIB = ROOT / "generate" / "photos" / "library" / "alex-carter"
NS = uuid.UUID("6f1c0c4e-2b7e-4d55-9a3e-5b1d1f0a2c71")

PHOTOS: dict[str, str] = {}


def photo(rel: str) -> str:
    """The UUID of a library picture (`<era>/<file>.jpg`), stable across runs."""
    path = LIB / rel
    if not path.exists():
        raise SystemExit(f"no such picture: {path}")
    u = str(uuid.uuid5(NS, rel)).upper()
    PHOTOS[u] = "../../../generate/photos/library/alex-carter/" + rel
    return u


def piece(slug, kind, label, start, end, status="archive", title=None, photos=(), people=(), excerpt=None,
          counts=(0, 0), rel=None):
    return {
        "slug": slug, "kind": kind, "label": label, "title": title, "start": start, "end": end, "status": status,
        "written_at": "2026-11-29T03:12:00Z" if status in ("drafted", "edited") else None,
        "photos": list(photos),
        "people": [{"name": n, "slug": None, "role": r, "child": c} for n, r, c in people],
        "excerpt": excerpt, "counts": {"photos": counts[0], "memos": counts[1]},
        "path": None, "rel": rel,
    }


def back(trails, rows_title, rows, since=(), questions=()):
    return {
        "written_at": "2026-11-29T03:12:00Z", "based_on": True,
        "trails": [{"key": k, "label": l, "count": c, "used": u} for k, l, c, u in trails],
        "since": [{"what": w, "touches": None} for w in since],
        "rows": [{"label": l, "detail": d, "slug": s} for l, d, s in rows],
        "rows_title": rows_title, "working": [],
        "questions": [{"question": q, "status": s} for q, s in questions],
        "not_connected": [],
    }


def front(p, story, trail, parent, children):
    return {"piece": p, "story": story, "working": [], "trail": [{"slug": s, "label": l} for s, l in trail],
            "parent": parent, "children": children}


SAM = ("Sam Okafor", "your partner", False)
MIRA = ("Mira", "your daughter", True)
JONAS = ("Jonas Weber", "climbing partner since university", False)
ROSA = ("Rosa Carter", "your mother, in Manchester", False)
PRIYA = ("Priya Sharma", "Northlight, the studio's biggest client", False)

# ── The chapters (eras), newest first, as the life lists them ────────────────────────────────────────────────────
ERAS = [
    piece("era-5", "era", "Back to the rock", "2025-01-01", "2026-12-31", "drafted", "Back to the rock",
          [photo("balance/2026-06-07-a-youth-climbing-competition-01.jpg")], [SAM, MIRA, JONAS],
          "The studio found its pace, Mira started school, and you and Jonas went back to the rock.", (412, 23)),
    piece("era-4", "era", "Carter Studio", "2022-01-01", "2024-12-31", "drafted", "Carter Studio",
          [photo("carter-studio/2022-02-14-werkraum-first-day-01.jpg")], [PRIYA, SAM, MIRA],
          "A desk at Werkraum, a first client in Amsterdam, and a studio with your name on the door.", (1184, 41)),
    piece("era-3", "era", "Mira arrives", "2019-01-01", "2021-12-31", "drafted", "Mira arrives",
          [photo("mira-arrives/2020-06-14-tempelhof-first-steps-01.jpg")], [SAM, MIRA, ROSA],
          "Three years measured in first things: first smile, first steps, first word (it was “more”).",
          (2306, 58)),
    piece("era-2", "era", "Berlin", "2016-07-01", "2018-12-31", "drafted", "Berlin",
          [photo("berlin-move/2016-09-05-kreuzberg-empty-flat-01.jpg")], [SAM, JONAS],
          "An empty flat by the canal, a city in a language you did not speak yet, and Sam.", (967, 12)),
    piece("era-1", "era", "Manchester", "2014-01-01", "2016-06-30", "drafted", "Manchester",
          [photo("manchester/2014-06-28-manchester-graduation-01.jpg")], [ROSA, JONAS],
          "A degree, a first job at an agency, and every weekend you could get on gritstone.", (734, 6)),
]

LIFE_STORY = """Twelve years, two cities, one small family. You left Manchester in 2016 with a design degree, a climbing rope and Jonas's number, and found a flat by the Landwehr Canal.

Sam came the next summer and Mira in the spring of 2019. In 2022 you went out on your own as Carter Studio, and last year you went back to the rock."""

# ── 2025, its months and the week in the Allgäu ─────────────────────────────────────────────────────────────────
KITE = photo("balance/2025-08-16-tempelhof-mira-kite-01.jpg")
TRAIL = photo("balance/2025-08-09-a-family-on-an-01.jpg")
WALL = photo("balance/2025-04-19-two-friends-at-a-01.jpg")

ALLGAEU = piece("2025-08-04..2025-08-10", "span", "4–10 August 2025", "2025-08-04", "2025-08-10", "edited",
                "A week in the Allgäu", [TRAIL], [SAM, MIRA],
                "Seven days at the hut above Oberstdorf, and the morning Mira walked the whole trail herself.",
                (96, 4), rel="Notes/life/events/2025/2025-08-04-2025-08-10.md")

MONTHS_2025 = [
    piece("2025-11", "month", "November 2025", "2025-11-01", "2025-11-30", "edited", "Flour on everything",
          [photo("balance/2025-11-30-berlin-home-baking-01.jpg")], [MIRA, SAM],
          "Advent started early: Mira wanted to bake every weekend, and so you did.", (88, 3)),
    piece("2025-09", "month", "September 2025", "2025-09-01", "2025-09-30", "edited", "Madrid, alone",
          [photo("balance/2025-09-22-madrid-conference-hall-01.jpg")], [PRIYA],
          "Four days in Madrid for the conference, and the first coffee in years nobody interrupted.", (54, 2)),
    piece("2025-08", "month", "August 2025", "2025-08-01", "2025-08-31", "edited", "Kites and mountains",
          [TRAIL], [SAM, MIRA, ROSA, JONAS],
          "The month started up a mountain and ended on Tempelhof with Rosa's kite.", (171, 6)),
    piece("2025-07", "month", "July 2025", "2025-07-01", "2025-07-31", "edited", "Frankenjura with Jonas",
          [photo("balance/2025-07-05-frankenjura-camp-evening-02.jpg")], [JONAS],
          "Three days of limestone, a borrowed van, and Jonas still belaying like it was 2014.", (63, 2)),
    piece("2025-05", "month", "May 2025", "2025-05-01", "2025-05-31", "edited", "Saturday breakfasts",
          [photo("balance/2025-05-17-berlin-home-breakfast-01.jpg")], [SAM, MIRA],
          "Mira decided Saturdays were for pancakes and long breakfasts, and nobody argued.", (49, 1)),
    piece("2025-04", "month", "April 2025", "2025-04-01", "2025-04-30", "edited", "Back on the wall",
          [WALL], [JONAS],
          "Jonas got you back to the bouldering wall after almost a year off.", (72, 2)),
    piece("2025-02", "month", "February 2025", "2025-02-01", "2025-02-28", "edited", "Candles on Oranienstraße",
          [photo("balance/2025-02-22-a-couple-at-a-01.jpg")], [SAM],
          "A night out for the two of you, the first since the autumn.", (31, 1)),
]

# ── 2026, the year the app opens on ──────────────────────────────────────────────────────────────────────────────
TABLE = photo("balance/2026-06-27-a-family-at-a-01.jpg")

MONTHS_2026 = [
    piece("2026-06", "month", "June 2026", "2026-06-01", "2026-06-30", "edited", "Lights in the garden",
          [TABLE], [SAM, MIRA, JONAS],
          "A climbing competition, a last day of school, and dinner outside until the lamps came on.", (143, 5)),
    piece("2026-05", "month", "May 2026", "2026-05-01", "2026-05-31", "edited", "The kite, again",
          [photo("balance/2026-05-16-a-family-flying-a-01.jpg")], [SAM, MIRA],
          "Rosa's kite came out of the cupboard for its second summer.", (92, 3)),
    piece("2026-04", "month", "April 2026", "2026-04-01", "2026-04-30", "edited", "Late nights with Jonas",
          [photo("balance/2026-04-11-two-friends-leaving-a-01.jpg")], [JONAS],
          "The wall closes at eleven, and most Saturdays you were the last two out.", (58, 2)),
    piece("2026-03", "month", "March 2026", "2026-03-01", "2026-03-31", "edited", "A quieter studio",
          [photo("balance/2026-03-11-werkraum-desk-01.jpg")], [SAM],
          "Fewer clients, longer mornings, and home before dinner.", (41, 2)),
    piece("2026-02", "month", "February 2026", "2026-02-01", "2026-02-28", "edited", "One big pitch",
          [photo("balance/2026-02-28-two-people-in-a-01.jpg")], [PRIYA],
          "Four weeks on one presentation, and a yes at the end of it.", (37, 2)),
    piece("2026-01", "month", "January 2026", "2026-01-01", "2026-01-31", "edited", "Snow in the park",
          [photo("balance/2026-01-17-a-family-walking-through-01.jpg")], [SAM, MIRA],
          "It snowed for a week, and Mira wanted to walk to everything.", (77, 3)),
]

THIS_YEAR_STORY = f"""It began with snow, and Mira wanting to walk to everything. You said no to two clients, and got your evenings back.

![Dinner outside, 27 June](photo:{TABLE})

By June the three of you were eating in the garden until the lamps came on."""

YEAR_STORY = f"""You started the year tired. The studio had three clients at once over the winter, and the only climbing was a promise to Jonas every few weeks.

April changed it. Jonas turned up at the door with two pairs of shoes and a day pass, and by the end of the afternoon you were already planning the Frankenjura.

![Back at the wall with Jonas, 19 April](photo:{WALL})

The rest of the year followed from that: a week in the mountains with Sam and Mira, Madrid on your own, and a December that smelled of cinnamon."""

AUGUST_STORY = f"""The month started up a mountain. Sam had booked the hut above Oberstdorf back in March, and for a week the three of you walked every morning and played cards every night. On the Thursday Mira did the whole trail on her own feet and told everyone at the hut about it.

![Above Oberstdorf, the morning Mira walked all of it](photo:{TRAIL})

Back in Berlin it was hot and slow. Sam's school started again on the 18th, so the last free Saturday went to Tempelhof with the kite Rosa had posted from Manchester. It went up on the third try and stayed up for an hour.

![Rosa's kite, Tempelhof, 16 August](photo:{KITE})

Jonas came for dinner twice: once to plan the Frankenjura weekend in October, and once just to eat."""

ALLGAEU_STORY = f"""Seven days at the hut above Oberstdorf. Sam had found it in March, on a night when nobody could sleep.

![The trail on the Thursday](photo:{TRAIL})

Mira walked the whole trail on the Thursday and slept for eleven hours."""

PIECES = {
    "life": {
        "front": front(piece("life", "life", "Your life", "2014-01-01", "2026-12-31", "archive",
                             photos=[], people=[SAM, MIRA, JONAS, ROSA], counts=(5603, 140)),
                       LIFE_STORY, [], None,
                       ERAS + [
                           piece("2020s", "decade", "The 2020s", "2020-01-01", "2029-12-31", counts=(3402, 101)),
                           piece("2010s", "decade", "The 2010s", "2010-01-01", "2019-12-31", counts=(2201, 39)),
                       ]),
        "back": back([("photos", "Photos", 5603, 212), ("memos", "Voice memos", 140, 31), ("notes", "Notes", 86, 9)],
                     "Decade by decade",
                     [("The 2020s", "3,402 photos · 101 memos", "2020s"),
                      ("The 2010s", "2,201 photos · 39 memos", "2010s")]),
    },
    "2026": {
        "front": front(piece("2026", "year", "2026", "2026-01-01", "2026-12-31", "edited",
                             "The year you got your evenings back", [TABLE], [SAM, MIRA, JONAS, PRIYA],
                             "It began with snow.", (448, 17)),
                       THIS_YEAR_STORY, [("life", "Your life"), ("2020s", "The 2020s")], "2020s", MONTHS_2026),
        "back": back([("photos", "Photos", 448, 31), ("memos", "Voice memos", 17, 6), ("calendar", "Calendar", 164, 15)],
                     "Month by month",
                     [(m["label"], f"{m['counts']['photos']} photos · {m['counts']['memos']} memos", m["slug"])
                      for m in MONTHS_2026]),
    },
    "2025": {
        "front": front(piece("2025", "year", "2025", "2025-01-01", "2025-12-31", "edited",
                             "The year we went back to the rock", [WALL], [SAM, MIRA, JONAS, PRIYA],
                             "You started the year tired.", (618, 25)),
                       YEAR_STORY, [("life", "Your life"), ("2020s", "The 2020s")], "2020s",
                       [ALLGAEU] + MONTHS_2025),
        "back": back([("photos", "Photos", 618, 34), ("memos", "Voice memos", 25, 8), ("calendar", "Calendar", 212, 19)],
                     "Month by month",
                     [(m["label"], f"{m['counts']['photos']} photos · {m['counts']['memos']} memos", m["slug"])
                      for m in MONTHS_2025],
                     questions=[("You climbed again in April after almost a year off. What brought you back?", "open")]),
    },
    "2025-08": {
        "front": front(piece("2025-08", "month", "August 2025", "2025-08-01", "2025-08-31", "edited",
                             "Kites and mountains", [TRAIL, KITE], [SAM, MIRA, ROSA, JONAS],
                             "The month started up a mountain.", (171, 6)),
                       AUGUST_STORY, [("life", "Your life"), ("2020s", "The 2020s"), ("2025", "2025")], "2025",
                       [ALLGAEU]),
        "back": back([("photos", "Photos", 171, 14), ("memos", "Voice memos", 6, 2), ("calendar", "Calendar", 19, 4)],
                     "Day by day", [],
                     since=["12 photos from Sam's phone, 30 August"],
                     questions=[("What did Mira call the kite Rosa sent?", "open")]),
    },
    "2025-08-04..2025-08-10": {
        "front": front(ALLGAEU, ALLGAEU_STORY,
                       [("life", "Your life"), ("2020s", "The 2020s"), ("2025", "2025"), ("2025-08", "August 2025")],
                       "2025-08", []),
        "back": back([("photos", "Photos", 96, 9), ("memos", "Voice memos", 4, 1)], "Day by day", []),
    },
}

# ── The people of the life, as the archive knows them (People) ─────────────────────────────────────────────────
def person(name, relationship=None, role=None, photos=0, first=None, last=None, months=(), child=False, years=None):
    # `photos_by_year`: how close someone is now is read year by year (the app since Dec 2026).
    return {"photos_by_year": {str(y): n for y, n in (years or {}).items()}, "name": name, "slug": None, "relationship": relationship, "photo_count": photos, "first_seen": first,
            "last_seen": last, "best_photo": None, "months": list(months), "role": role, "child": child}


PEOPLE = {
    "me": "Alex Carter",
    "people": [
        person("Sam Okafor", "partner", photos=1240, first="2017-03-18", last="2026-11-28",
               months=["2025-02", "2025-05", "2025-08", "2025-11", "2026-01", "2026-03", "2026-05", "2026-06"],
               years={2017: 60, 2018: 140, 2019: 190, 2020: 130, 2021: 120, 2022: 130, 2023: 140, 2024: 120, 2025: 120, 2026: 90}),
        person("Mira", "daughter", photos=1630, first="2019-03-12", last="2026-11-29",
               months=["2025-05", "2025-08", "2025-11", "2026-01", "2026-05", "2026-06"], child=True,
               years={2019: 320, 2020: 300, 2021: 230, 2022: 190, 2023: 170, 2024: 160, 2025: 150, 2026: 110}),
        person("Rosa Carter", "mother", photos=212, first="2014-06-28", last="2026-10-12", months=["2025-08", "2026-05"],
               years={2014: 30, 2015: 28, 2016: 20, 2018: 16, 2019: 40, 2021: 22, 2023: 20, 2024: 14, 2025: 14, 2026: 8}),
        person("Jonas Weber", "friend", photos=388, first="2014-09-13", last="2026-06-07",
               months=["2025-04", "2025-07", "2025-08", "2026-04", "2026-06"],
               years={2014: 90, 2015: 80, 2016: 50, 2017: 30, 2018: 26, 2019: 12, 2021: 8, 2023: 10, 2024: 6, 2025: 46, 2026: 30}),
        person("Priya Sharma", role="client at Northlight", photos=64, first="2022-05-20", last="2026-06-14",
               months=["2025-09", "2026-02"],
               years={2022: 18, 2023: 16, 2024: 14, 2025: 9, 2026: 7}),
        person("Lena Hoffmann", "friend", photos=41, first="2018-04-21", last="2026-09-19", months=["2025-11"],
               years={2018: 12, 2019: 9, 2021: 6, 2023: 5, 2025: 5, 2026: 4}),
        person("Tomás Ruiz", "friend", photos=27, first="2016-09-25", last="2019-08-17",
               years={2016: 14, 2017: 8, 2018: 3, 2019: 2}),
        person("Elif Demir", role="neighbour upstairs", photos=18, first="2019-05-04", last="2026-08-02",
               years={2019: 4, 2021: 5, 2023: 5, 2025: 2, 2026: 2}),
        person("Ben Achterberg", role="desk neighbour at Werkraum, colleague", photos=22, first="2022-02-14",
               last="2026-11-20",
               years={2022: 6, 2023: 6, 2024: 4, 2025: 3, 2026: 3}),
        person("Kai", role="Mira's best friend from school, friend", photos=35, first="2024-07-06",
               last="2026-11-14",
               years={2024: 9, 2025: 14, 2026: 12}),
        person("Hannah Weber", "Jonas's partner", photos=19, first="2020-09-05", last="2026-06-07",
               years={2020: 6, 2022: 4, 2024: 2, 2025: 3, 2026: 4}),
        person("Jana Brandt", role="Mira's teacher", photos=3, first="2024-07-06", last="2026-06-24",
               years={2024: 1, 2025: 1, 2026: 1}),
    ],
}

# ── The questions the Mac asked about the life ─────────────────────────────────────────────────────────────────
QUESTIONS = [
    ("q-20261129-what-did-mira-call-the-kite", "2025-08", "What did Mira call the kite Rosa sent?",
     "She shouts a name in the voice memo from 16 August as it goes up, but the wind takes most of it.", ""),
    ("q-20261129-what-brought-you-back-to-climbing", "2025",
     "You climbed again in April after almost a year off. What brought you back?",
     "The photos start again on 19 April, at the wall with Jonas. Nothing before that says why.",
     "life-question"),
]


def question_md(slug, period, text, note, scenes):
    fm = [
        "---", "entity_type: question", f"slug: {slug}", f"question: {json.dumps(text, ensure_ascii=False)}",
        "status: open", 'asked_by: "dreamer:life"', 'asked_at: "2026-11-29T03:20:00Z"', f'period: "{period}"',
        f"note: {json.dumps(note, ensure_ascii=False)}",
    ]
    if scenes:
        fm.append(f"screenshot_scenes: {scenes}")
    fm += ["---", "", "# Question", "", text, "", "## Context", "", note, ""]
    return "\n".join(fm)


def write(path: pathlib.Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    for slug, doc in PIECES.items():
        write(OUT / "pieces" / (slug.replace("..", "--") + ".json"), json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    write(OUT / "photos.json", json.dumps(dict(sorted(PHOTOS.items())), indent=1) + "\n")
    write(OUT / "people.json", json.dumps(PEOPLE, ensure_ascii=False, indent=1) + "\n")
    for slug, period, text, note, scenes in QUESTIONS:
        write(OUT / "Registry" / "alex-carter" / "questions" / f"{slug}.md", question_md(slug, period, text, note, scenes))
    print(f"wrote {len(PIECES)} pieces, {len(PHOTOS)} photos, {len(PEOPLE['people'])} people, "
          f"{len(QUESTIONS)} questions to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
