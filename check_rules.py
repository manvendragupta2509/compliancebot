import json
import re
import sys

from extract_facts import extract_facts

FORBIDDEN_WORDS = {"government", "india", "indian", "national", "commission"}
FORBIDDEN_ABBREVIATIONS = {"IIM", "IIT", "IISC", "NIT", "IISER", "IIIT", "IIEST", "AICTE", "UGC", "MOE", "GOI"}
SMALL_WORDS = {"of", "and", "for", "the"}


def check_name(name):
    words = re.findall(r"[a-z]+", name.lower())
    bad_words = [w for w in words if w in FORBIDDEN_WORDS]
    initials = "".join(w[0] for w in words if w not in SMALL_WORDS).upper()
    tokens = {t.upper() for t in re.findall(r"[A-Za-z]+", name)}
    bad_abbr = (tokens | {initials}) & FORBIDDEN_ABBREVIATIONS
    if bad_words or bad_abbr:
        problems = sorted(set(bad_words) | bad_abbr)
        return False, "name contains: " + ", ".join(problems)
    return True, "name is acceptable"


def run_check(rule, facts):
    check = rule["check"]
    value = facts.get(rule["field"])

    if check == "must_be_true":
        return value is True, f"found: {value}"

    if check == "must_equal":
        return value == rule["value"], f"found: {value}, required: {rule['value']}"

    if check == "min_value_by_programme":
        required = rule["values"].get(facts.get("programme"))
        if required is None:
            return False, f"programme not recognised: {facts.get('programme')}"
        if value is None:
            return False, "fund position not found in application"
        return value >= required, f"found: {value} lakh, required at least: {required} lakh"

    if check == "must_not_contain_words":
        return check_name(value or "")

    return False, f"unknown check type: {check}"


def main(path):
    rules = json.load(open("rules.json", encoding="utf-8"))
    facts = extract_facts(path)

    print(f"\nCOMPLIANCE REPORT for {path}")
    print("=" * 60)
    failed = 0
    for rule in rules:
        passed, detail = run_check(rule, facts)
        status = "PASS" if passed else "FAIL"
        if not passed:
            failed += 1
        print(f"[{status}] {rule['id']}: {rule['description'][:70]}")
        if not passed:
            print(f"         {detail}")
            print(f"         Rule source: {rule['source']}")
    print("=" * 60)
    print(f"{len(rules) - failed} of {len(rules)} rules passed, {failed} failed\n")


if __name__ == "__main__":
        main(sys.argv[1])