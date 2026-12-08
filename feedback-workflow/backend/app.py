from pathlib import Path
import json, os
import pandas as pd
import streamlit as st
from actions import append_product_pulse, create_email_draft

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "groww_public_reviews_2026-10-13_to_2026-12-08.csv"
ENTRY_PATH = ROOT / "outputs" / "notes_entry.json"
PULSE_PATH = ROOT / "outputs" / "weekly_product_pulse.md"
FEE_PATH = ROOT / "outputs" / "fee_explainer_ber_vs_ter.md"
EMAIL_PATH = ROOT / "outputs" / "email_draft_preview.txt"

st.set_page_config(page_title="Groww Feedback Intelligence", page_icon="📘", layout="wide")
st.title("Groww · Voice of Customer → Product + Support")
st.caption("Review intelligence, BER vs TER clarification, weekly pulse and approval-gated local MCP actions.")

if not CSV_PATH.exists():
    st.error("Review CSV missing. Keep the data folder at the feedback-workflow project root.")
    st.stop()

reviews = pd.read_csv(CSV_PATH)
entry = json.loads(ENTRY_PATH.read_text(encoding="utf-8"))
pulse = PULSE_PATH.read_text(encoding="utf-8")
fee_md = FEE_PATH.read_text(encoding="utf-8")
email_text = EMAIL_PATH.read_text(encoding="utf-8")
subject = email_text.splitlines()[0].replace("Subject: ", "")
body = "\n".join(email_text.splitlines()[2:])

topics = reviews.groupby("theme", dropna=False).size().sort_values(ascending=False)
fee_count = int((reviews["fee_related"].astype(str).str.lower() == "yes").sum())

c1, c2, c3, c4 = st.columns(4)
for col, value, label in [
    (c1, len(reviews), "Public review excerpts"),
    (c2, len(topics), "Coded issue themes"),
    (c3, fee_count, "Direct fee-related posts"),
    (c4, "BER vs TER", "Selected fee issue"),
]:
    col.metric(label, value)

st.warning("Evidence caveat: this is a curated sample of six public Groww app reviews/posts dated 9–30 Nov 2026. Most are app-wide (trading/funding) rather than mutual-fund-only. Only one sampled post directly raises BER-vs-TER confusion; treat it as a high-relevance FAQ candidate, not a prevalence estimate.")

pulse_tab, fee_tab, reviews_tab, approval_tab = st.tabs(["Weekly product pulse", "Fee explainer", "Review intelligence", "Approval gate & MCP actions"])
with pulse_tab:
    st.subheader("Weekly Product Pulse")
    st.markdown(pulse)
    st.download_button("Download weekly pulse (Markdown)", pulse, file_name="weekly_product_pulse.md", mime="text/markdown")
    pdf_path = ROOT / "outputs" / "weekly_product_pulse.pdf"
    if pdf_path.exists():
        st.download_button("Download weekly pulse (PDF)", pdf_path.read_bytes(), file_name=pdf_path.name, mime="application/pdf")

with fee_tab:
    st.subheader("Customer clarification: BER vs TER")
    st.markdown(fee_md)
    st.download_button("Download fee explainer", fee_md, file_name="fee_explainer_ber_vs_ter.md", mime="text/markdown")

with reviews_tab:
    st.subheader("Six-record public review sample")
    st.dataframe(reviews[["review_date", "platform", "reviewer", "product_area", "theme", "review_excerpt", "source_url"]], use_container_width=True, hide_index=True)
    st.bar_chart(topics.rename("reviews"))
    st.download_button("Download review CSV", CSV_PATH.read_bytes(), file_name=CSV_PATH.name, mime="text/csv")
    st.divider()
    st.markdown("#### Analyse a new review export (optional LLM pass)")
    st.caption("Upload a CSV with review_date, platform, product_area, review_excerpt and source_url columns. This calls GPT-4o-mini only when OPENAI_API_KEY is configured.")
    uploaded = st.file_uploader("New public review CSV", type=["csv"], key="new_reviews")
    if uploaded is not None and st.button("Run LLM theme analysis"):
        try:
            from analysis_engine import analyze_reviews_with_llm
            new_df = pd.read_csv(uploaded)
            analysis = analyze_reviews_with_llm(new_df.fillna("").to_dict(orient="records"))
            st.session_state["llm_review_analysis"] = analysis
        except Exception as exc:
            st.error(str(exc))
    if "llm_review_analysis" in st.session_state:
        st.json(st.session_state["llm_review_analysis"])

with approval_tab:
    st.subheader("Human approval required before any write action")
    st.info("Destination mode: local simulation adapters. No remote Notion/Gmail API is called by this demo.")
    approved = st.checkbox("I reviewed the pulse, fee explanation and source links. I approve the following write action(s).")
    left, right = st.columns(2)
    with left:
        st.markdown("#### 1. Append to internal Notes")
        if st.button("Approve & append to Notes", disabled=not approved, use_container_width=True):
            result = append_product_pulse(entry, approved=True)
            st.success(f"Notes entry appended locally: {result['path']}")
    with right:
        st.markdown("#### 2. Create email draft")
        if st.button("Approve & create email draft", disabled=not approved, use_container_width=True):
            result = create_email_draft(subject, body, approved=True)
            st.success(f"Unsent draft created locally: {result['path']}")
    st.divider()
    st.markdown("**Email preview**")
    st.code(email_text, language="text")
    st.caption("Both actions require explicit approval. The email is saved as an unsent .eml file; nothing is sent.")

st.caption("Data checked 8 Dec 2026. Public review excerpts are not representative and should be validated against first-party support tickets before prioritization.")
