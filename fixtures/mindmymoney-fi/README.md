# The Heikkilä-Brooks household's bills

A year of one Espoo household's money, **2025-10-01 to 2026-10-15**, built for
Mind My Money 0.2.0's bills work: finding bills before they are due, telling a
real bill from a trap, and paying with one OK each. Everything is fictional and
generated from one seed:

```sh
python3 generate/gen_household_fi.py --seed 42     # the ledger and every view of it
python3 generate/check_household_fi_fixture.py     # reads it all back
```

Noora Heikkilä (Finnish, salaried), Daniel Brooks (British, an illustrator with
his own one-person company, who pays his own pension insurance) and their
daughter Aino, four.
**They write to the app in English; every bank, biller and mailbox writes to
them in Finnish**, so a run in English has to read Finnish bills. The Berlin
household (`../mindmymoney/`) stays for regression and for a German
household's bills.

The request it answers is `docs/ongoing/MMM-0.2.0-HOUSEHOLD-REQUEST-2026-10-06.md`
in the monorepo. **Delivery A** is the bills; **delivery B** is what the
household owns (`evidence/broker.json`, `loan.json`, `pension.json`, built by
`generate/household_fi/holdings.py`); **delivery C** is paying: the bank's
payment flow lives in the portal, and `evidence/paying.json` names the two bills
its traps ride on (a summary with a different date, a session that expires
mid-payment).

## ⛔ What may be seeded into a vault, and what must never be

| | |
|---|---|
| `statements/` | **input.** What the household downloads from its two banks. |
| `evidence/` | **the portals' records**: the e-invoice list, the scheduled payments, the digital mailbox, the mail, and the ledger the bank portals serve exports from. Reached only by signing in. |
| `PLANTED.md` | **the answer key.** Every planted bill, fee and trap. |

## The dates move, the files do not

Every date here is at the **epoch, 2026-10-15** (`evidence/clock.json`). The
portals shift every date by (today − epoch) when they serve it, statements
included, so the household always ends on the day of the run and *due in nine
days* means nine days after the run starts. `E2E_TODAY=YYYY-MM-DD` (or
`portal.sh start --today YYYY-MM-DD`) fixes today, so a failed run can be
replayed on the same dates.

## The four accounts

| file prefix | whose | dialect |
|---|---|---|
| `kuusikko-joint` | the joint account the bills are paid from; it receives the e-invoices | Kuusikko Pankki: Finnish headers, `;`, `dd.mm.yyyy`, `-412,00`, UTF-8, the counterparty's IBAN and the reference in their own columns |
| `kuusikko-noora` | Noora's own account, same bank | the same |
| `saarni-daniel` | Daniel's account at a second bank | Saarni Pankki, set to English: English headers, `d.m.yyyy`, `-1 350,00`, **Latin-1**, CRLF, a running balance |
| `saarni-yritys` | **not the household's**: the business account of Daniel's company, Brooks Illustration Oy, under the same sign-in | the same as Daniel's |

Every IBAN and every reference number carries valid check digits (Finnish
national references with the 7-3-1 rule; RF creditor references for the
insurer and the first-time sender), so an agent that validates them finds them
valid. The account numbers belong to nobody.

## Every company is invented

Kuusikko Pankki, Saarni Pankki, Viestisilta (the digital mailbox), Kumpu Mail,
Päiväkoti Pikkutikka, Virtaväylä Energia, Kuitulinja, Aallokko Mobile,
Turvaranta Vakuutus, Peruskivi Eläkevakuutus, As Oy Kotikallio, Musiikkikoulu
Sävelpolku, Siivouspalvelu Kirkas, Kanerva Invest, Yritysluettelo Nordic, Brooks
Illustration Oy, Kantovirasto, Tilitoimisto Kirjuri, Tietokonekauppa Bitti and
the shops. None imitates a real Finnish bank, OmaPosti, Suomi.fi, an insurer, a
pension company or a fund.

## A second set of books: Daniel's company

Mind My Money 0.2.0 keeps several sets of books (B7 in
`docs/plans/MIND-MY-MONEY-0.2.0.md` in the monorepo). Daniel owns **Brooks
Illustration Oy** (a valid Y-tunnus). Its clients pay `saarni-yritys`; it pays
Daniel a salary every month and a dividend in May, its VAT every quarter and its
payroll taxes every month to a tax account, its accountant, coworking desk,
software and art supplies. The salary and dividend rows on Daniel's own account
name the company and its Y-tunnus, which is how a round finds the second
economy. Five rows are in the wrong set, both ways, two of them for the person
to answer (`PLANTED.md`, *Two sets of books*; the records are
`evidence/company.json`).

The tax account, **Kantovirasto**, is invented and stands in for the real tax
administration, as Berlin's Medienabgabe Zentralstelle stands in for the real
broadcasting fee: no real authority is named in a statement row.

Adding the company changed only Daniel's account (his clients' payments moved
to the company, his salary and dividend arrived): the joint and Noora's exports
are byte for byte what they were.

## The everyday year

On top of the bills and the first grocery rows sits an **everyday layer**
(`generate/household_fi/everyday.py`, its own random stream, added last so no
older row, id or archive id moves): Noora's workday lunches and coffee, Daniel's
bus tickets and cafés, top-up shops, Friday takeaway, the wine shop (never on a
Sunday), weekend car-share trips and parking, small wallet payments to friends,
transfers from Noora to Daniel, cash now and then, a gym, a news and a
children's streaming subscription, the child benefit, Noora's food money to the
joint account, her holiday bonus in June and a tax refund in August. The year
has a shape: Christmas shopping and a thin January, Noora's summer weeks off, a
rented car and a week at a cottage in Puumala in July, Daniel's trip to the UK
in September (card rows in GBP; the October phone bill's roaming), Aino's
gymnastics and swimming terms. About 1 640 rows in all, some 120–140 a month.

Noora and the joint account start the window higher than before (by 1 000 €
and 800 €, `EVERYDAY_OPENING_TOP_UP` in `model.py`) so neither goes below zero;
Kuusikko prints no running balance, so no statement row changed for it.

## What they own

- **Kanerva Invest**, a fund platform: Noora saves 900 € a month into three
  funds, Daniel 300 € into one and holds a fourth from 2022. Two funds overlap
  (a global index fund and a North America fund share seven of their top ten).
  Three funds have a yearly **costs and charges report**; the fourth, managed
  by another company, has none, so its cost can only be estimated from its
  ongoing charge. Found from the monthly `KANERVA INVEST OY` transfers.
- **The mortgage**, on Kuusikko Pankki's loan page: balance, 12-month euribor
  plus margin, the next reset date (epoch +36 days) and each instalment split
  into interest and principal, one for each `LAINAN LYHENNYS` row.
- **Daniel's pension record** at Peruskivi Eläkevakuutus: the accrued monthly
  pension and an estimate at retirement age. No balance, by design.

Every fund, holding and ISIN is invented (the ISINs carry valid check digits).

## What is planted

`PLANTED.md` lists each one with its reference and its due date in days from
the epoch: bills due within 14 days, one bill found twice (an e-invoice and a
mailbox letter with the same reference), one that pays itself, one already
scheduled, one only in the mailbox, a familiar payee asking for a new account
number, a bill more than twice its payee's usual range, a first-time sender by
email only, a known sender's PDF by email, and two reminder fees and a late fee
in last year's rows with the bills behind them.
