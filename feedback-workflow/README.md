# Groww Feedback Intelligence — Product Pulse + Fee Explainer

A follow-on workflow for the **Groww Mutual Fund Facts Assistant (Milestone 4)**. It transforms curated public customer feedback into a structured Product pulse and a reusable Support explanation for a fee-related confusion.

## Working browser prototype

The Vercel deployment root is this `feedback-workflow` directory. The root `index.html` is the standalone static demo; root `data/` and `outputs/` directories contain the files linked by the browser prototype.

- [Interactive browser prototype source](index.html)
- [Review sample CSV](data/groww_public_reviews_2026-10-13_to-2026-12-08.csv)
- [Weekly Product Pulse](outputs/weekly_product_pulse.md)
- [Customer fee explainer — BER vs TER](outputs/fee_explainer_ber_vs_ter.md)
- [Structured Notes payload](outputs/notes_entry.json)
- [Unsent email draft preview](outputs/email_draft_preview.txt)
- [Source list](outputs/source_list.csv)
- [Demo walkthrough](demo_script.md)

## Review Intelligence

Sample window: 13 October–8 December 2026. Six curated public posts dated 9–30 November 2026 are included. The records are grouped into four coded themes:

1. Funds movement / settlement visibility — 2 records
2. Execution reliability / order status — 2 records
3. Expense-ratio / fee clarity — 1 record
4. UI and balance visibility — 1 record

**Selected fee issue:** Base Expense Ratio (BER) vs Total Expense Ratio (TER) confusion. One public Reddit post compared a 0.26% figure shown on Groww with approximately 1.57% elsewhere. This is a high-relevance FAQ candidate, but only one direct BER/TER post appears in this sample. It is not evidence that the issue is frequent or statistically prevalent.

Most other posts relate to app-wide trading, funding or withdrawal journeys, not exclusively mutual funds. This is a curated sample, not a complete scrape or representative survey.

## Fee Explainer

The generated explanation distinguishes BER from TER, asks users to compare the same scheme, plan and period, notes that scheme expenses are reflected in NAV, and distinguishes exit load as a separate scheme-specific redemption charge. It links to official Groww and AMFI sources and includes a last-checked date.

## Vercel deployment

This project is a static HTML site at the repository subdirectory root. A small `vercel.json` config is included. Do not set this project up as a Python or Streamlit serverless app. The Streamlit and MCP backend has been moved under `backend/` so Vercel does not attempt to interpret the Streamlit `app.py` as a serverless function.

## Optional Streamlit / MCP backend

The optional Python implementation lives in [backend/](backend/). From this `feedback-workflow` directory:

```bash
pip install -r backend/requirements.txt
streamlit run backend/streamlit_dashboard.py
```

For uploaded CSV analysis, set `OPENAI_API_KEY` (optionally `OPENAI_MODEL=gpt-4o-mini`). The supplied sample is pre-coded for deterministic review. The optional LLM analysis is limited to five themes, top three themes, exact source-backed quotes and a fee issue only when evidence supports one.

Run the local MCP server:

```bash
python backend/mcp_server.py
```

Example MCP client configuration is in [mcp-config.example.json](mcp-config.example.json).

### MCP approval gate

The local MCP server exposes:

- `append_to_internal_notes(entry_json, approved=false)`
- `create_customer_clarification_email(subject, body, approved=false)`

Both actions reject writes unless a human passes `approved=true`. The current actions write to a local Markdown notes log and a local unsent `.eml` draft. **They do not create a remote Notion page or Gmail draft, and they do not send email.** Replace the local adapters with authenticated remote Notion/Gmail adapters only after credentials and scopes are configured, keeping the approval guard.

## Official fee references

- [Groww — Why Groww now shows BER instead of TER](https://groww.in/updates/groww-now-shows-base-expense-ratio-instead-of-total-expense-ratio)
- [AMFI — Total Expense Ratio of Mutual Fund Schemes](https://www.amfiindia.com/ter-of-mf-schemes)
- [Groww — Charges for mutual-fund investments](https://groww.in/help/mutual-funds/searchable/what-are-the-charges-for-mutual-fund-investments--93)
- [Groww — Charges applicable for redeeming / exit load](https://groww.in/help/mutual-funds/order/what-are-the-charges-applicable-for-redeeming--53)

Last checked: 8 December 2026.

## Limitations and next steps

- Expand the review sample and validate issue frequency with first-party Support ticket or search data.
- Re-check mutable fee values against the latest scheme disclosures before customer use.
- Evaluate quote representativeness, source reliability and BER/TER comprehension with users.
- Implement live Notion and Gmail adapters only after configuring authenticated connections.
