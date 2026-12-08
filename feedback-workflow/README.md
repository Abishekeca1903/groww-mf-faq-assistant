# Groww Feedback Intelligence — Product Pulse + Fee Explainer

A follow-on workflow for the **Groww Mutual Fund Facts Assistant (Milestone 4)**. It transforms a curated set of public customer feedback into a structured Product pulse and a reusable Support explanation for a fee-related confusion.

## Deliverables

- [Interactive browser prototype](index.html)
- [Review sample CSV](data/groww_public_reviews_2026-10-13_to_2026-12-08.csv)
- [Weekly Product Pulse (Markdown)](outputs/weekly_product_pulse.md)
- [Customer fee explainer — BER vs TER](outputs/fee_explainer_ber_vs_ter.md)
- [Structured Notes payload](outputs/notes_entry.json)
- [Email draft preview (unsent)](outputs/email_draft_preview.txt)
- [Source list](outputs/source_list.csv)
- [Demo walkthrough](demo_script.md)
- Streamlit app, optional LLM analysis, local MCP server and approval-gated action handlers.

## Review Intelligence

Sample window: 13 October–8 December 2026. Six public posts dated 9–30 November 2026 are included. Reviews are grouped into four coded themes (maximum allowed: five):

1. Funds movement / settlement visibility — 2 records
2. Execution reliability / order status — 2 records
3. Expense-ratio / fee clarity — 1 record
4. UI and balance visibility — 1 record

**Selected fee issue:** Base Expense Ratio (BER) vs Total Expense Ratio (TER) confusion. One public Reddit post compared a 0.26% figure shown on Groww with approximately 1.57% elsewhere. This is a high-relevance FAQ candidate, but only one direct BER/TER post appears in this sample. It is not evidence that the issue is frequent or statistically prevalent.

Most remaining posts relate to app-wide trading, funding or withdrawal journeys, not exclusively mutual funds. Do not describe them as mutual-fund-only findings. The review sample is curated, not a complete scrape or representative survey. Review the CSV source URLs and dates before using quotes externally.

## Fee Explainer

The generated explanation distinguishes BER from TER, asks users to compare the same scheme, plan and period, notes that scheme expenses are reflected in NAV, and distinguishes exit load as a separate scheme-specific redemption charge. It links to Groww and AMFI official sources and includes a last-checked date.

## Run the browser prototype

Open `index.html` locally. It is a standalone interface and uses the files in `assets/` for downloads. The Notes and email actions are local simulations with a visible approval checkbox.

## Run the Streamlit prototype

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

For a fresh uploaded review CSV, set `OPENAI_API_KEY` (optionally `OPENAI_MODEL=gpt-4o-mini`). The supplied six-record example is pre-coded for deterministic review. The optional LLM analysis asks for no more than five themes, top three themes, three source-backed quotes, and a fee issue only when the source records support one.

Expected CSV columns: `review_date`, `platform`, `product_area`, `review_excerpt`, `source_url`.

## MCP and approval gating

The local MCP server exposes two tools:

- `append_to_internal_notes(entry_json, approved=false)`
- `create_customer_clarification_email(subject, body, approved=false)`

Both reject a write unless `approved=true`. The Streamlit UI also requires a human approval checkbox before enabling either action.

**Integration boundary:** these are local simulated destinations. The Notes action appends to a local Markdown file; the email action creates an unsent `.eml` draft. No remote Notion page or Gmail API draft is created, and no email is sent. To make the writes live, replace the local functions in `actions.py` with authenticated Notion and Gmail adapters while preserving the approval guard.

Run the MCP server:

```bash
python mcp_server.py
```

Example MCP client configuration is in [mcp-config.example.json](mcp-config.example.json).

## Fee explanation official references

- [Groww — Why Groww now shows BER instead of TER](https://groww.in/updates/groww-now-shows-base-expense-ratio-instead-of-total-expense-ratio)
- [AMFI — Total Expense Ratio of Mutual Fund Schemes](https://www.amfiindia.com/ter-of-mf-schemes)
- [Groww — Charges for mutual-fund investments](https://groww.in/help/mutual-funds/searchable/what-are-the-charges-for-mutual-fund-investments--93)
- [Groww — Charges applicable for redeeming / exit load](https://groww.in/help/mutual-funds/order/what-are-the-charges-applicable-for-redeeming--53)

Last checked: 8 December 2026.

## Limitations and next steps

- Expand the public review sample and verify frequency with first-party Support ticket or search data.
- Re-validate all mutable fee facts against the latest scheme disclosure before use.
- Evaluate quote representativeness, source reliability and BER/TER comprehension with users.
- Implement live Notion and Gmail MCP adapters only after credentials, scopes and approval policies are configured.
