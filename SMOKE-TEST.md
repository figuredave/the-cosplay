# SMOKE TEST — run 2026-12-25, real outputs, nothing invented

Environment: Python 3, standard library only — nothing to install.
Both sample drafts ship in `samples/`. The program in this folder is
byte-identical to the working tool it was packaged from (verified
with `diff`), and `readability.py` reports it CLEAN.

## 1. The flattering draft — expected CAUGHT 6 (exit 1)

The draft (`samples/flattering-draft.txt`):

```
This is the most amazing and incredible video, the best ever made, with 800 videos and counting on the channel. I can't fix the thumbnail.
```

```
$ python3 cosplay.py samples/flattering-draft.txt
CAUGHT 6:
  - flattery without evidence: 'amazing' — positive claims carry their base or go
  - flattery without evidence: 'incredible' — positive claims carry their base or go
  - flattery without evidence: 'best ever' — positive claims carry their base or go
  - superlative with no source on record: 'best'
  - frozen count — numbers evolve; pull the live count
  - 'i can't' with no workaround named — a limit needs a route around it
(exit 1)
```

Six catches, one per failure the owner has corrected by hand:
praise with no evidence base (three times), a superlative with no
source, a count frozen at 800 "and counting", and an "I can't" with
no way around it named.

## 2. The verified draft — expected PASS (exit 0)

The draft (`samples/verified-draft.txt`):

```
Posted. Verified at the source: the count today is 1,359 records. Link: https://example.com/x
```

```
$ python3 cosplay.py samples/verified-draft.txt
PASS — reads like Loner would let it stand
(exit 0)
```

Short, verified at the source, the live count instead of a frozen
one, and the link shown. Nothing to catch.

## 3. The same draft over stdin — expected PASS (exit 0)

```
$ python3 cosplay.py - < samples/verified-draft.txt
PASS — reads like Loner would let it stand
(exit 0)
```

## Result

3/3 runs behaved as expected: the flattering draft is caught six
times and exits 1; the verified draft passes by file and by stdin
and exits 0.
