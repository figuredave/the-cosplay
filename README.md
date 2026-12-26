# THE COSPLAY — my logic in a jacket

*Technical name: House-style claim linter.*

![The Cosplay](the-cosplay.png)


Part of **The Jacket** (David Morales, 2026).

**My logic in a jacket.** Built from three things: my empathy, my passion for philosophy, my logic. That is the whole definition: one man's way
of thinking — his recorded catches, the things he has corrected a
hundred times — worn by a checker, so the checker judges the way he
would judge when he isn't in the room.

**The family — one system, every piece on its own page:**

- [The Jacket](https://github.com/figuredave/the-jacket-muse) — the whole system these pieces came from
- [Grid Judge](https://github.com/figuredave/grid-judge) — see the exact thumbnail tile phones serve, pass or fail, before you post
- [Never-Twice Bank](https://github.com/figuredave/never-twice-bank) — a content bank that refuses duplicates by record — nothing the same twice
- [Proof Pack Builder](https://github.com/figuredave/proof-pack-builder) — packs the screenshot proof behind a claim, stamped with address and time
- [Profile Doctor](https://github.com/figuredave/profile-doctor) — reads a public profile with cold eyes and flags what a stranger cannot find
- [Receipt Checker](https://github.com/figuredave/receipt-checker) — checks a listing's claims against the source record before money moves
- [Marketplace Runner](https://github.com/figuredave/marketplace-runner) — one product to every marketplace, each venue's own rules, at a human pace
- [Town Crier](https://github.com/figuredave/town-crier) — one announcement fitted to every platform, scheduled like a person, not a machine
- [Listing Coldscan](https://github.com/figuredave/listing-coldscan) — the cold eye for sale listings — the gaps a stranger bounces off
- [Served-Page Checker](https://github.com/figuredave/served-page-checker) — reads the page the public is actually served, never the settings copy
- [Handover Diary](https://github.com/figuredave/handover-diary) — the never-trimmed honest record a replacement inherits

## The law it comes from

Corrections only count if they stick.

Anyone who works with an AI assistant teaches it the same lessons
over and over: don't flatter me, back a claim or drop it, numbers are
live or they're lies, never say "can't" without a way around it, show
me the result instead of narrating at me. Said in conversation, those
lessons evaporate. Written into a checker, they run every time —
including on the assistant itself.

The Cosplay came from one night of that teaching. Asked to "cosplay
me" — to think the way the owner thinks — the assistant did, and then
he asked the real question: *can you turn cosplay into code?* This is
the answer. The pattern registry became five checks.

## What it does

Give it a draft — a message, a caption, a plan. It hands back a
verdict: **PASS**, or **CAUGHT** with every catch named.

| Catch | What it means |
|---|---|
| flattery without evidence | praise words (*amazing, incredible, best ever…*) with no "verified" on the page — a positive claim carries its base or it goes |
| superlative with no source | *first ever, only one, best, greatest…* with no source on record — proof earns the yes |
| frozen count | a number welded to *forever / always / and counting* — numbers evolve; pull the live count |
| "can't" with no workaround | *i can't, impossible, can't be done* with no *instead* and no *workaround* — a limit needs a route around it |
| long narration, no result | 600+ characters and no link — results, not chatter |

Exit codes: 0 = PASS, 1 = CAUGHT, 2 = wrong usage.

## How to run it

You need Python 3. Nothing to install.

```bash
python3 cosplay.py DRAFT.txt          # judge a file
cat DRAFT.txt | python3 cosplay.py -  # judge stdin
```

Two sample drafts ship in `samples/`: a flattering one that takes
six catches, and a verified one that passes. See SMOKE-TEST.md for
the real runs.

## What it does NOT do

- **It does not rewrite.** It judges and names the catches. Fixing
  the draft is the writer's job — a checker that quietly rewrites
  would be hiding the lesson.
- **It does not read minds.** The checks are the owner's recorded
  catches, nothing more. A draft can pass every check and still be
  wrong about the facts — that is what the rest of the Jacket is for.
- **The word lists are one man's registry.** Flattery, superlatives,
  and giving-up phrases are his, from his corrections. Wearing
  somebody else's logic means writing their registry, not borrowing
  his.

## Where it sits in the Jacket

The other pieces check work against the world — sources, tiles,
records. The Cosplay checks words against the man. It is the
smallest piece in the family and the most personal one: his logic,
in a jacket, still on duty when he isn't.

By figuredave
