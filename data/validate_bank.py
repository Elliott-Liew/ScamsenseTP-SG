"""ScamSense SG - question bank validator (Module A).

Checks questions.json against the contract before it is imported or used by the quiz.
Run:  python validate_bank.py questions.json
Exit code 0 = valid, 1 = errors found (so it can fail a GitHub Action).
"""
import json
import re
import sys

CHANNELS = {"sms", "whatsapp", "telegram", "email"}
CATEGORIES = {"bank", "parcel", "job", "government", "ecommerce",
              "investment", "social_impersonation", "legit"}
SETS = {"practice", "pre", "post", "delayed"}
FLAG_TYPES = {"urgency", "spoofed_sender", "suspicious_link", "credential_request",
              "payment_request", "too_good_to_be_true", "poor_language", "unusual_channel"}
REQUIRED = ["id", "set", "channel", "category", "difficulty", "sender_name",
            "sender_address", "subject", "body", "is_phishing", "red_flags", "explanation"]

# A web address: something.something, optionally with a path
URL = re.compile(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)+(?:/[^\s]*)?", re.I)
# Official domains a LEGIT message may mention (they are never clickable in the quiz)
OFFICIAL = ("singpost.com", "gov.sg", "dbs.com.sg", "dbs.com", "carousell.sg")
# Things that look like a domain but are not links
NOT_LINKS = re.compile(r"^(\d+(\.\d+)*|s\$[\d.,]+)$", re.I)


def check(q, seen_ids):
    errs = []
    qid = q.get("id", "?")

    for field in REQUIRED:
        if field not in q:
            errs.append(f"missing field '{field}'")
    if errs:
        return errs

    if not re.fullmatch(r"Q\d{3}", q["id"]):
        errs.append("id must look like Q001")
    if q["id"] in seen_ids:
        errs.append("duplicate id")
    seen_ids.add(q["id"])

    if q["set"] not in SETS:
        errs.append(f"set '{q['set']}' not one of {sorted(SETS)}")
    if q["channel"] not in CHANNELS:
        errs.append(f"channel '{q['channel']}' not allowed")
    if q["category"] not in CATEGORIES:
        errs.append(f"category '{q['category']}' not allowed")
    if q["difficulty"] not in (1, 2, 3):
        errs.append("difficulty must be 1, 2 or 3")
    if not isinstance(q["is_phishing"], bool):
        errs.append("is_phishing must be true or false")
    if q["channel"] != "email" and q["subject"]:
        errs.append("subject must be empty unless channel is email")
    if q["channel"] == "email" and not q["subject"]:
        errs.append("email needs a subject")
    if (q["category"] == "legit") == q["is_phishing"]:
        errs.append("category 'legit' must match is_phishing false (and the reverse)")

    # Red flags: scams need at least one, legit messages none
    flags = q["red_flags"]
    if q["is_phishing"] and not flags:
        errs.append("scam message has no red flags")
    if not q["is_phishing"] and flags:
        errs.append("legit message should have no red flags")
    text = q["body"] + "\n" + q["sender_address"]
    for f in flags:
        if f.get("type") not in FLAG_TYPES:
            errs.append(f"unknown flag type '{f.get('type')}'")
        if not f.get("evidence") or f["evidence"] not in text:
            errs.append(f"evidence not found in message: '{f.get('evidence')}'")

    # Content safety: scam links must be inert example.com addresses,
    # legit links may only be known official domains
    for m in URL.findall(q["body"]):
        link = m.rstrip(".,)")
        if NOT_LINKS.match(link):
            continue
        host = link.split("/")[0].lower()
        if q["is_phishing"] and not host.endswith("example.com"):
            errs.append(f"scam link must use example.com: '{link}'")
        if not q["is_phishing"] and not host.endswith(OFFICIAL):
            errs.append(f"legit link is not a known official domain: '{link}'")

    # Safe output: no HTML in content
    for field in ("body", "sender_name", "sender_address", "subject", "explanation"):
        if re.search(r"<[a-z/!]", q[field], re.I):
            errs.append(f"HTML tags are not allowed in '{field}'")

    return [f"{qid}: {e}" for e in errs]


def main(path):
    with open(path, encoding="utf-8") as fh:
        bank = json.load(fh)
    seen, errors = set(), []
    for q in bank:
        errors += check(q, seen)

    scams = sum(q.get("is_phishing") is True for q in bank)
    print(f"{len(bank)} messages checked: {scams} scam, {len(bank) - scams} legit")

    # Matched sets: every set must have the same mix of category, channel and difficulty,
    # so pre, post and delayed scores can be compared fairly
    mix = {}
    for q in bank:
        key = (q.get("category"), q.get("channel"), q.get("difficulty"))
        mix.setdefault(q.get("set"), []).append(key)
    sets = {s: sorted(v) for s, v in mix.items()}
    print("Messages per set:", ", ".join(f"{s} {len(v)}" for s, v in sets.items()))
    first = next(iter(sets.values()), [])
    for s, v in sets.items():
        if v != first:
            errors.append(f"set '{s}' does not match the others in category, channel and difficulty")
    if bank:
        diff = {d: sum(k[2] == d for k in first) for d in (1, 2, 3)}
        print(f"Each set: difficulty 1/2/3 = {diff[1]}/{diff[2]}/{diff[3]}")
    if errors:
        print(f"{len(errors)} problem(s):")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print("All checks passed.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "questions.json")
