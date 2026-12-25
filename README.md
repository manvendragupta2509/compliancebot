# ComplianceBot

Checks an institution's application against regulatory rules and shows which rules pass or fail, with the handbook clause behind every result.

Inspired by a Smart India Hackathon 2026 problem statement on AI-powered application validation and regulatory compliance verification (AICTE). This is an independent student project and is not affiliated with AICTE or SIH.

## What it does

1. Reads an application (plain text).
2. Extracts the key facts: digital signature, affidavit, stamp paper value, land title, fund position, institution name and others.
3. Checks each fact against 11 rules from the AICTE Approval Process Handbook 2024-27.
4. Shows a report: pass or fail per rule, what was found, and the clause the rule comes from.

## Example

Uploading a sample application with planted errors gives 5 of 11 rules passed and 6 failed. For instance:

- R3: stamp paper value found 50, required 100 (clause 1.4.4)
- R9: fund position found 70 lakh, required 100 lakh for Engineering and Technology (clause 1.5.3, Table 1.2)

![Report screenshot](Screenshot.png)

![Remaining failures](Screenshot2.png)

## How it works

- `rules.json`: the 11 rules, each with a field, a check type and its source clause, written by hand from the handbook text
- `extract_facts.py`: pulls facts out of an application
- `check_rules.py`: runs every rule and returns pass or fail with a reason
- `app.py`: Streamlit web interface
- `samples/`: two fake applications, one clean and one with 6 planted errors

## Run it locally

```
pip install -r requirements.txt
streamlit run app.py
```

Then upload `samples/good_application.txt` or `samples/bad_application.txt`.

## Limitations

- Only 11 rules are covered, from the new technical institution section of the handbook.
- The extractor expects a simple `label: value` layout and does not yet handle free-form applications.
- All sample applications are fake. This is not official guidance.

## Planned

- Language-model based extraction for free-form applications
- Accuracy evaluation on more test applications with planted errors
- Land and built-up area rules from Chapter VI of the handbook
- Public deployment

## Tech

Python, Streamlit, pypdf

## Source of rules

AICTE Approval Process Handbook 2024-25 to 2026-27.