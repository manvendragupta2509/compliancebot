import json
import tempfile

import streamlit as st

from extract_facts import extract_facts
from check_rules import run_check

st.set_page_config(page_title="ComplianceBot", page_icon="✅")
st.title("ComplianceBot")
st.caption(
    "Checks an application against rules taken from the AICTE Approval Process "
    "Handbook 2024-27. Demo uses fake sample applications."
)

rules = json.load(open("rules.json", encoding="utf-8"))
uploaded = st.file_uploader("Upload an application (.txt)", type=["txt"])

if uploaded:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt", mode="wb") as tmp:
        tmp.write(uploaded.read())
        path = tmp.name

    facts = extract_facts(path)
    results = []
    for rule in rules:
        passed, detail = run_check(rule, facts)
        results.append((rule, passed, detail))

    failed = [r for r in results if not r[1]]
    col1, col2 = st.columns(2)
    col1.metric("Rules passed", f"{len(results) - len(failed)} / {len(results)}")
    col2.metric("Issues found", len(failed))

    if failed:
        st.error("This application has compliance issues.")
    else:
        st.success("All checked rules passed.")

    st.subheader("Results")
    for rule, passed, detail in results:
        if passed:
            st.success(f"{rule['id']}: {rule['description']}")
        else:
            st.error(f"{rule['id']}: {rule['description']}")
            st.write(f"**Problem:** {detail}")
            st.write(f"**Rule source:** {rule['source']}")

    with st.expander("Facts extracted from the application"):
        st.json(facts)