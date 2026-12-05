"""The household's everyday money: the busy layer of small rows a real year has.

The bills, the traps, the company and the first grocery layer (`build.py`) give
about 48 rows a month across four accounts, which reads like a household that
only ever pays bills and shops on Fridays. A family in Espoo with a four-year-old
leaves three or four rows a day: lunches on workdays, coffee, a bus ticket, a
top-up shop on the way home, a takeaway on Friday, a car-share on Saturday, a
small transfer between the partners, the odd cash withdrawal.

**This is a layer on top, with its own random stream.** It is called last in
`build()`, after every other row, so it cannot move a bill, a trap, a row id or
an archive id that existed before it: the new rows take the next sequence
numbers of their day. Remove the call and the old fixture comes back byte for
byte (apart from two Kuusikko opening balances, see `M.EVERYDAY_OPENING_TOP_UP`).

## The shape of the year

- **Weekdays and weekends**: Noora's lunches and coffee are Monday to Friday and
  stop in her holidays; takeaway is a Friday and Sunday thing; the wine shop is
  closed on Sundays; the family café and the car-share are weekend things.
- **Christmas**: toys and online orders in the first three weeks of December, a
  big shop on the 21st-23rd, the wine shop before Christmas and New Year, shops
  shut on Christmas Day and New Year's Day; a thin January.
- **Summer**: Noora's four weeks off from the last days of June, a rented car
  and a week at a cottage in Puumala in July (fuel, the village shop, the summer
  café), ice cream from May to August, Midsummer's Eve at the wine shop.
- **Daniel's trip to the UK** in September 2026: card rows in GBP, the reason
  the October phone bill has roaming on it.
- **Hobbies**: Aino's gymnastics term fee in January and September, a swimming
  course in spring.

## What keeps it a household that adds up

New money comes in as well: the child benefit every month, Noora's holiday
bonus in June and a tax refund in August, a monthly food-money transfer from
Noora to the joint account, and small transfers from Noora to Daniel. `build()`
still refuses a fixture where any account goes below zero.

Every shop, app, wallet and benefit office below is invented (the house rule in
the README: real shapes, no real brands). The people paid by wallet are made up.
"""

from __future__ import annotations

import random
from datetime import date, timedelta

from . import model as M

JOINT, NOORA, DANIEL = "kuusikko-joint", "kuusikko-noora", "saarni-daniel"
CARD = {JOINT: "Kortti **** 0193", NOORA: "Kortti **** 2208", DANIEL: "Card **** 7740"}

FI_MONTHS = ["tammikuu", "helmikuu", "maaliskuu", "huhtikuu", "toukokuu",
             "kesäkuu", "heinäkuu", "elokuu", "syyskuu", "lokakuu",
             "marraskuu", "joulukuu"]

# Shops shut: Christmas Day, New Year's Day, Midsummer Day.
CLOSED = {"2025-12-25", "2026-01-01", "2026-06-20"}
# Public holidays (no work lunch, a Sunday rhythm).
HOLIDAYS = CLOSED | {"2025-12-06", "2025-12-24", "2025-12-26", "2026-01-06", "2026-04-03",
                     "2026-04-06", "2026-05-01", "2026-05-14", "2026-06-19"}
NOORA_OFF = [("2025-12-22", "2026-01-06"), ("2026-02-23", "2026-02-27"),
             ("2026-06-29", "2026-07-26")]
COTTAGE = ("2026-07-11", "2026-07-18")
UK_TRIP = ("2026-09-19", "2026-09-24")

# ------------------------------------------------------------------ the shops

TOPUP = [("EDULLA MATINKYLA", 5, 34), ("PIKKU-LAHI KAARNATIE", 2.5, 19),
         ("LEIPOMO JUURI TAPIOLA", 3.5, 13), ("EDULLA LEPPAVAARA", 7, 38)]
HYPER = ("SUURTORI LEPPAVAARA", 58, 185)
TAKEAWAY = [("RUOKAKURIIRI VIUHKA", 21, 49), ("PIZZERIA KOLMIKULMA", 22, 41)]
WINE = ("VIINIPUOTI KUOHU TAPIOLA", 11, 52)
CARSHARE = ("YHTEISAUTO KIMPPU", 9, 58)
PARKING = ("PARKKITASKU", 1.20, 6.80)
FAMILY_CAFE = [("KAHVILA HUMALISTO", 7, 24), ("KAHVILA KAARNA", 6, 22),
               ("LEIKKIPUISTOKAHVILA LIITURI", 4, 14)]
ICE_CREAM = ("JAATELOKIOSKI PINGVIINI", 3.5, 13)
TOYS = ("LELUKAUPPA PALIKKA", 9, 64)
ONLINE = [("NETTIKAUPPA HYLLY", 19, 96), ("KIRJAKAUPPA SIVU", 12, 44)]
PHARMACY = ("KAARNAN APTEEKKI", 5, 31)
ATM = "AUTOMAATTI TAPIOLA"
WALLET = "TASKUMAKSU"
FRIENDS = ["VIRTANEN MAIJA", "LAAKSO JUHO", "NIEMI SANNA", "KOSKELA ANTTI",
           "MAKINEN OLLI", "RINNE HELI"]
WALLET_WHY_OUT = ["Synttärilahja", "Kirpputori", "Retki", "Lahja", "Kahvit", "Liput"]
WALLET_WHY_IN = ["Lounas", "Pizza", "Liput", "Kahvit", "Bensat"]

NOORA_LUNCH = [("LOUNASRAVINTOLA RUUTU", 11.9, 14.6), ("KAHVILA KEILARANTA", 9.5, 13.8)]
NOORA_COFFEE = ("KAHVIPAAHTIMO SIRU", 3.6, 6.8)
NOORA_SHOP = [("PIKKU-LAHI KEILANIEMI", 3.5, 24), ("EDULLA MATINKYLA", 8, 38)]
NOORA_TREAT = [("VAATEPUU LIPPAJARVI", 24, 89), ("KAUNEUSPUOTI SILKKI", 9, 48),
               ("KIRJAKAUPPA SIVU", 12, 34)]
HAIR = ("PARTURI-KAMPAAMO SAKSET", 62, 89)
GYM = ("KUNTOKESKUS VOIMALA", 44.90, 1)

DANIEL_COFFEE = [("KAHVILA HUMALISTO", 3.8, 9.5), ("KAHVIPAAHTIMO SIRU", 3.6, 7.2)]
DANIEL_LUNCH = ("LOUNASRAVINTOLA PAJA", 11.5, 14.8)
DANIEL_SHOP = [("EDULLA MATINKYLA", 6, 36), ("PIKKU-LAHI KAARNATIE", 3, 22)]
KIOSK = ("KIOSKI KULMA", 2.5, 9)
APPS = ("SOVELLUSTORI", 0.99, 6.99)
TICKET = "SEUTULIIKENNE KAARI"

SUBSCRIPTIONS = [  # (counterparty, amount, day, account)
    ("UUTISTUULI DIGI", 24.90, 7, JOINT),
    ("LASTENVIRTA", 7.99, 14, JOINT),
    ("PILVIARKISTO", 2.99, 18, DANIEL),
]

BENEFIT = ("PERHETUKIKESKUS", M.iban_fi("80100010255503"), 94.88, 26)
"""The child benefit for Aino, from an invented benefits office (the household
has one child). Paid into the joint account."""

FOOD_MONEY = (500.00, 28)
"""Noora's second monthly transfer to the joint account, for the everyday food,
the day after her payday, beside the `Kotitalous` one."""

UK_ROWS = [  # (day offset, counterparty, GBP)
    (0, "AIRPORT TRAIN EXPRESS", 22.50),
    (0, "CORNER CAFE PADDINGTON", 6.40),
    (1, "TOWN BOOKSHOP", 18.99),
    (1, "THE KINGS ARMS", 31.20),
    (2, "CORNER CAFE PADDINGTON", 5.10),
    (2, "SEASIDE FISH BAR", 14.80),
    (3, "FAMILY GROCER", 9.65),
    (3, "TOY EMPORIUM", 24.00),
    (4, "RAIL TICKET OFFICE", 38.40),
    (5, "AIRPORT NEWSAGENT", 7.35),
]
GBP_EUR = 1.17


def _days():
    d = M.d(M.WINDOW_START)
    end = M.d(M.WINDOW_END)
    while d <= end:
        yield d
        d += timedelta(days=1)


def _within(iso: str, span: tuple[str, str]) -> bool:
    return span[0] <= iso <= span[1]


def layer(add, seed: int) -> dict:
    """Add the everyday rows through `build()`'s own `add`. Returns a summary."""
    rng = random.Random(seed + 31)
    hair_next = M.d("2025-10-09")
    made = 0

    def buy(iso, acct, shop, lo, hi, category, kind="KORTTIOSTO", msg=None):
        nonlocal made
        t = add(iso, acct, -round(rng.uniform(lo, hi), 2), kind, shop,
                msg=CARD[acct] if msg is None else msg, category=category)
        made += bool(t)
        return t

    def move(iso, frm, to, amount, cp_out, cp_in, msg, kind="TILISIIRTO"):
        nonlocal made
        a = add(iso, frm, -amount, kind, cp_out, iban=M.ACCOUNTS[to]["iban"], msg=msg,
                category="Between accounts")
        b = add(iso, to, amount, kind, cp_in, iban=M.ACCOUNTS[frm]["iban"], msg=msg,
                category="Between accounts")
        made += bool(a) + bool(b)

    for day in _days():
        iso = day.isoformat()
        wd = day.weekday()  # 0 Monday .. 6 Sunday
        m = day.month
        weekend = wd >= 5 or iso in HOLIDAYS
        workday = not weekend
        noora_off = any(_within(iso, s) for s in NOORA_OFF)
        cottage = _within(iso, COTTAGE)
        uk = _within(iso, UK_TRIP)
        xmas = m == 12 and day.day <= 23
        january = m == 1
        summer = m in (6, 7, 8)
        spend = 0.8 if january else 1.0  # the thin month after Christmas

        # ------------------------------------------------------------ monthly
        if day.day == 1:
            add(iso, NOORA, -GYM[1], "KORTTIOSTO", GYM[0], msg=CARD[NOORA],
                category="Leisure")
            made += 1
        for cp, amt, dd, acct in SUBSCRIPTIONS:
            if day.day == dd:
                made += bool(add(iso, acct, -amt, "KORTTIOSTO", cp, msg=CARD[acct],
                                 category="Subscriptions"))
        if day.day == BENEFIT[3]:
            made += bool(add(iso, JOINT, BENEFIT[2], "TILISIIRTO", BENEFIT[0], iban=BENEFIT[1],
                             msg=f"Lapsilisä {FI_MONTHS[m - 1]} {day.year}, Aino",
                             category="Money in"))
        if day.day == FOOD_MONEY[1]:
            move(iso, NOORA, JOINT, FOOD_MONEY[0], "NOORA HEIKKILA", "NOORA HEIKKILA",
                 "Ruokaraha", kind="OMA SIIRTO")
        if day >= hair_next and workday and not noora_off:
            buy(iso, NOORA, *HAIR, "Personal care")
            hair_next = day + timedelta(days=rng.randint(42, 56))

        # Once a year.
        if iso == "2026-06-26":
            made += bool(add(iso, NOORA, 1688.20, "TILISIIRTO", M.EMPLOYER[0],
                             msg="Lomaraha 2026", category="Money in"))
        if iso == "2026-08-04":
            made += bool(add(iso, NOORA, 412.60, "TILISIIRTO", M.TAX["name"].upper(),
                             iban=M.TAX["iban"], msg="Veronpalautus 2025",
                             category="Money in"))
        if iso in ("2026-01-13", "2026-09-01"):
            made += bool(add(iso, JOINT, -145.00, "KORTTIOSTO", "LIIKUNTAKOULU HYPPY",
                             msg=CARD[JOINT], category="Children"))
        if iso == "2026-03-03":
            made += bool(add(iso, JOINT, -98.00, "KORTTIOSTO", "UIMAKOULU KUPLA",
                             msg=CARD[JOINT], category="Children"))
        if iso == "2026-07-10":
            made += bool(add(iso, JOINT, -389.00, "KORTTIOSTO", "AUTOVUOKRAAMO RENGAS",
                             msg=CARD[JOINT], category="Travel"))
        if iso == UK_TRIP[0]:
            for off, cp, gbp in UK_ROWS:
                d2 = (day + timedelta(days=off)).isoformat()
                eur = round(gbp * GBP_EUR + rng.uniform(0, 0.12), 2)
                made += bool(add(d2, DANIEL, -eur, "KORTTIOSTO", cp,
                                 msg=f"Card **** 7740, GBP {gbp:.2f}".replace(".", ","),
                                 category="Travel"))

        if iso in CLOSED:
            continue

        # ------------------------------------------------------------- joint
        if cottage:
            if rng.random() < 0.7:
                buy(iso, JOINT, "PIKKU-LAHI PUUMALA", 14, 78, "Groceries")
            if rng.random() < 0.45:
                buy(iso, JOINT, "KESAKAHVILA LAITURI", 6, 29, "Eating out")
            if iso in (COTTAGE[0], COTTAGE[1]) or rng.random() < 0.12:
                buy(iso, JOINT, "TANKKI-PISTE MIKKELI", 48, 76, "Transport")
        else:
            if rng.random() < (0.27 if weekend else 0.22) * spend:
                buy(iso, JOINT, *rng.choice(TOPUP), "Groceries")
            if wd == 5 and rng.random() < 0.16 * spend:
                buy(iso, JOINT, *HYPER, "Groceries")
            if wd == 6 and rng.random() < 0.16 * spend:
                buy(iso, JOINT, *rng.choice(TAKEAWAY), "Eating out")
            elif wd == 4 and rng.random() < 0.22 * spend:
                buy(iso, JOINT, *rng.choice(TAKEAWAY), "Eating out")
            elif rng.random() < 0.025:
                buy(iso, JOINT, *rng.choice(TAKEAWAY), "Eating out")
            if weekend and rng.random() < 0.25 * spend:
                buy(iso, JOINT, *rng.choice(FAMILY_CAFE), "Eating out")
            if weekend and rng.random() < 0.24 * spend:
                buy(iso, JOINT, *CARSHARE, "Transport")
                if rng.random() < 0.55:
                    buy(iso, JOINT, *PARKING, "Transport")
            elif rng.random() < 0.04:
                buy(iso, JOINT, *PARKING, "Transport")
        if wd != 6 and not cottage:
            p = {4: 0.14, 5: 0.12, 3: 0.04}.get(wd, 0.015)
            if iso in ("2025-12-23", "2025-12-31", "2026-04-30", "2026-06-19"):
                p = 1.0
            if rng.random() < p:
                lo, hi = (35, 88) if p == 1.0 else WINE[1:]
                buy(iso, JOINT, WINE[0], lo, hi, "Alcohol")
        if m in (5, 6, 7, 8) and (weekend or noora_off) and rng.random() < 0.30:
            buy(iso, JOINT, *ICE_CREAM, "Eating out")
        if "2025-12-21" <= iso <= "2025-12-23":
            buy(iso, JOINT, HYPER[0], 120, 265, "Groceries")
        if rng.random() < (0.13 if xmas else 0.018):
            buy(iso, JOINT, *TOYS, "Children")
        if rng.random() < (0.12 if xmas or iso == "2025-11-28" else 0.025):
            buy(iso, JOINT, *rng.choice(ONLINE), "Shopping")
        if rng.random() < (0.05 if m in (11, 12, 1, 2, 3) else 0.02):
            buy(iso, JOINT, *PHARMACY, "Health")
        if rng.random() < 0.022:
            amt = rng.choice((20.0, 40.0, 40.0, 60.0))
            made += bool(add(iso, JOINT, -amt, "KÄTEISNOSTO", ATM, msg=CARD[JOINT],
                             category="Cash"))
        if rng.random() < (0.09 if xmas else 0.045):
            who = rng.choice(FRIENDS)
            made += bool(add(iso, JOINT, -round(rng.uniform(5, 40)), "TILISIIRTO",
                             f"{WALLET} {who}", msg=rng.choice(WALLET_WHY_OUT),
                             category="Gifts"))

        # ------------------------------------------------------------- Noora
        if workday and not noora_off:
            if rng.random() < 0.55:
                buy(iso, NOORA, *rng.choice(NOORA_LUNCH), "Eating out")
            if rng.random() < 0.40:
                buy(iso, NOORA, *NOORA_COFFEE, "Eating out")
            if rng.random() < 0.10:
                buy(iso, NOORA, *rng.choice(NOORA_SHOP), "Groceries")
        elif rng.random() < 0.07 and not cottage:
            buy(iso, NOORA, *NOORA_COFFEE, "Eating out")
        if not cottage and rng.random() < (0.06 if xmas else 0.028) * spend:
            buy(iso, NOORA, *rng.choice(NOORA_TREAT), "Clothing and personal")
        if rng.random() < 0.11:
            amt = float(rng.choice((15, 20, 25, 30, 35, 40, 50, 60, 80, 120)))
            move(iso, NOORA, DANIEL, amt, "BROOKS DANIEL", "HEIKKILA NOORA",
                 rng.choice(["Ruokaostokset", "Puolet pizzasta", "Ainon kengät",
                             "Lahja äidille", "Bensat", "Kiitos!", "Lippu"]))

        # ------------------------------------------------------------ Daniel
        if uk or cottage:
            continue
        if workday:
            if rng.random() < 0.26:
                buy(iso, DANIEL, *rng.choice(DANIEL_COFFEE), "Eating out")
            if rng.random() < 0.12 * spend:
                buy(iso, DANIEL, *DANIEL_LUNCH, "Eating out")
            if rng.random() < 0.32:
                n = rng.choice((1, 1, 2))
                amt = rng.choice((3.20, 3.20, 3.20, 4.20))
                for _ in range(n):
                    made += bool(add(iso, DANIEL, -amt, "KORTTIOSTO", TICKET,
                                     msg=CARD[DANIEL], category="Transport"))
        if rng.random() < 0.06:
            buy(iso, DANIEL, *rng.choice(DANIEL_SHOP), "Groceries")
        if rng.random() < 0.08:
            buy(iso, DANIEL, *KIOSK, "Eating out")
        if wd in (4, 5) and rng.random() < 0.06:
            buy(iso, DANIEL, *WINE, "Alcohol")
        if rng.random() < 0.025:
            buy(iso, DANIEL, *APPS, "Subscriptions")
        if rng.random() < (0.06 if xmas else 0.02):
            buy(iso, DANIEL, *rng.choice(ONLINE), "Shopping")
        if rng.random() < 0.05:
            who = rng.choice(FRIENDS)
            made += bool(add(iso, DANIEL, round(rng.uniform(8, 32)), "TILISIIRTO",
                             f"{WALLET} {who}", msg=rng.choice(WALLET_WHY_IN),
                             category="Money in"))
        if rng.random() < 0.01:
            made += bool(add(iso, DANIEL, -rng.choice((20.0, 40.0)), "KÄTEISNOSTO", ATM,
                             msg=CARD[DANIEL], category="Cash"))

    return {"rows": made}
