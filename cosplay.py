#!/usr/bin/env python3
"""THE COSPLAY (David, 2026-12-25) — his thinking as a checker.
"My logic in a jacket." Feed it a draft (a message, a caption, a plan)
and it judges the draft the way Loner would, from his pattern registry.
Three verdicts, like his scans: PASS (stands), FLAG (judgment-class —
his to rule), CAUGHT (fact-class — dead on his recorded rules).
It judges; it never rewrites. His rulings extend it without code:
cosplay.py learn <word-or-phrase> adds a catch to the rules file.
Run: cosplay.py <file> | cosplay.py - | cosplay.py learn <phrase>
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RULES_FILE = os.path.join(HERE, "cosplay-rules.json")
DEFAULT_RULES = {
    "flattery": ["amazing", "incredible", "fantastic", "wonderful",
                 "brilliant", "awesome", "perfect", "best ever"],
    "superlatives": ["first ever", "only one", "best", "greatest",
                     "never been done", "nobody else"],
    "giving_up": ["i can't", "i cannot", "impossible",
                  "can't be done"],
    "learned": [],
}

def load_rules():
    if not os.path.exists(RULES_FILE):
        return dict(DEFAULT_RULES)
    with open(RULES_FILE, encoding="utf-8") as handle:
        rules = json.load(handle)
    for key, value in DEFAULT_RULES.items():
        rules.setdefault(key, value)
    return rules

def learn(phrase):
    rules = load_rules()
    phrase = phrase.lower().strip()
    if phrase in rules["learned"]:
        return f"already caught: '{phrase}'"
    rules["learned"].append(phrase)
    with open(RULES_FILE, "w", encoding="utf-8") as handle:
        json.dump(rules, handle, indent=1)
    return f"learned: '{phrase}' is now a catch, forever"

def repeated_sentences(text):
    sentences = re.split(r"[.!?]\s+", text.lower())
    seen, repeats = set(), set()
    for sentence in sentences:
        cleaned = re.sub(r"\s+", " ", sentence).strip()
        if len(cleaned) > 25 and cleaned in seen:
            repeats.add(cleaned[:50])
        seen.add(cleaned)
    return repeats

def judge(text, rules):
    caught, flagged = [], []
    lowered = text.lower()
    for word in rules["flattery"]:
        if word in lowered and "verified" not in lowered:
            caught.append(f"flattery without evidence: '{word}'")
    for word in rules["superlatives"]:
        if word in lowered and "source" not in lowered:
            caught.append(f"superlative, no source on record: '{word}'")
    for phrase in rules["giving_up"]:
        if phrase in lowered and "instead" not in lowered \
                and "workaround" not in lowered:
            caught.append(f"'{phrase}' with no workaround named")
    for phrase in rules["learned"]:
        if phrase in lowered:
            caught.append(f"learned catch: '{phrase}'")
    if re.search(r"\b\d{2,}\b[^.]{0,40}\b(forever|always|and counting)\b",
                 lowered):
        caught.append("frozen count — pull the live count")
    if re.search(r"\b\d{3,}\b", text) and not re.search(
            r"\b(19|20)\d\d\b|today|tonight|this morning", lowered):
        flagged.append("a bare number with no date on it — "
                       "his numbers carry their day")
    for repeat in repeated_sentences(text):
        flagged.append(f"sentence said twice: '{repeat}...' — "
                       "nothing twice, even in one draft")
    if len(text) > 600 and "http" not in lowered:
        flagged.append("long narration, no result shown")
    return caught, flagged

def main():
    arguments = sys.argv[1:]
    if len(arguments) == 2 and arguments[0] == "learn":
        print(learn(arguments[1]))
        return 0
    if len(arguments) != 1:
        print(__doc__)
        return 2
    if arguments[0] == "-":
        text = sys.stdin.read()
    else:
        with open(arguments[0], encoding="utf-8") as handle:
            text = handle.read()
    caught, flagged = judge(text, load_rules())
    if caught:
        print(f"CAUGHT {len(caught)}:")
        for item in caught:
            print(f"  - {item}")
    if flagged:
        print(f"FLAG {len(flagged)} (judgment-class, his to rule):")
        for item in flagged:
            print(f"  - {item}")
    if not caught and not flagged:
        print("PASS — reads like Loner would let it stand")
        return 0
    return 1 if caught else 0

if __name__ == "__main__":
    sys.exit(main())
