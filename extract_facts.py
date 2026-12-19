import re
import json
import sys


def yes(value):
    return value.strip().lower().startswith("yes")


def number(value):
    m = re.search(r"(\d+(?:\.\d+)?)", value)
    return float(m.group(1)) if m else None


def read_lines(path):
    data = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if ":" in line:
                label, value = line.split(":", 1)
                data[label.strip().lower()] = value.strip()
    return data


def find(data, start):
    for label, value in data.items():
        if label.startswith(start.lower()):
            return value
    return ""


def extract_facts(path):
    d = read_lines(path)
    land = find(d, "land ownership").lower()
    plan = find(d, "building plan").lower()

    facts = {
        "institution_name": find(d, "institution name"),
        "programme": find(d, "programme proposed"),
        "digital_signature_present": yes(find(d, "digital signature certificate")),
        "affidavit_2_present": yes(find(d, "affidavit 2 submitted")),
        "affidavit_stamp_paper_value": number(find(d, "affidavit 2 stamp paper value")),
        "copy_submitted_to_state_and_university_receipt": yes(find(d, "copy of application submitted")),
        "annexure_1_documents_uploaded_signed": yes(find(d, "annexure-1 documents uploaded")),
        "land_clear_title_in_promoter_name": ("clear title" in land and "lease" not in land),
        "building_plan_approved": ("approved by the competent authority" in plan and "not approved" not in plan),
        "principal_or_director_designated": yes(find(d, "principal/director designated")),
        "fund_position_lakhs": number(find(d, "fund position")),
        "faculty_info_uploaded": yes(find(d, "faculty and principal details uploaded")),
    }
    return facts


if __name__ == "__main__":
    path = sys.argv[1]
    print(json.dumps(extract_facts(path), indent=2))