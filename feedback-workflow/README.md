# Groww Feedback Intelligence — Product Pulse + Fee Explainer

A follow-on workflow for the **Groww Mutual Fund Facts Assistant (Milestone 4)**. It transforms public customer feedback into a structured Product pulse and a reusable Support explanation for a fee-related confusion.

## Working prototype and deliverables

This folder is the static website root for the Vercel project. Its root `index.html` is the interactive prototype. Open [index.html](index.html) locally or deploy this folder as a static site.

- [Interactive browser prototype](index.html)
- [Review sample CSV](data/groww_public_reviews_2026-10-13_to-2026-12-08.csv)
- [Weekly Product Pulse](outputs/weekly_product_pulse.md)
- [Customer fee explainer — BER vs TER](outputs/fee_explainer_ber_vs_ter.md)
- [Structured Notes payload](outputs/notes_entry.json)
- [Unsent email draft preview](outputs/email_draft_preview.txt)
- [Source list](outputs/source_list.csv)
- [Demo walkthrough](demo_script.md)

## Review Intelligence

Sample window: 13 October–8 December 2026. Six curated public posts dated 9–30 November 2026 are included. They are grouped into four themes: funds movement / settlement visibility (2), execution reliability / order status (2), expense-ratio / fee clarity (1), and UI / balance visibility (1).

**Selected fee issue:** Base Expense Ratio (BER) vs Total Expense Ratio (TER) confusion. One public Reddit post compared a 0.26% figure shown on Groww with approximately 1.57% elsewhere. This is a high-relevance FAQ candidate, but only one direct BER/TER post appears in the sample; it is not evidence of a frequent or statistically prevalent issue.

Most remaining posts relate to app-wide trading, funding or withdrawal journeys, not exclusively mutual funds. The sample is curated, not a complete scrape or representative survey.

## Fee Explainer

The explanation distinguishes BER from TER, encourages comparison of the same scheme, plan and period, notes that scheme expenses are reflected in NAV, and distinguishes exit load as a separate scheme-specific redemption charge. It links to official Groww and AMFI sources and includes a last-checked date.

## Vercel deployment

The Vercel project should deploy this folder as a **static site**:

- Root Directory: `feedback-workflow`
- Framework Preset: `Other`
- Build Command: empty
- Output Directory: `.` or blank
- Install Command: empty

There are no Python runtime files in this folder now. The optional Python/MCP backend was moved to the repository-level [groww-feedback-backend](../groww-feedback-backend/) directory so Vercel will not try to treat Streamlit as a serverless function.

## Optional Python / MCP backend

The Streamlit app, analysis engine and local approval-gated MCP server are in [groww-feedback-backend](../groww-feedback-backend/). Read its README for setup.

**Integration boundary:** current Notes and email handlers write to local Markdown and an unsent .eml file; they do not call remote Notion or Gmail. No email is sent. Keep a human approval gate when replacing local adapters with authenticated remote integrations.

## Official fee references

- [Groww — Why Groww now shows BER instead of TER](https://groww.in/updates/groww-now-shows-base-expense-ratio-instead-of-total-expense-ratio)
- [AMFI — Total Expense Ratio of Mutual Fund Schemes](https://www.amfiindia.com/ter-of-mf-schemes)
- [Groww — Charges for mutual-fund investments](https://groww.in/help/mutual-funds/searchable/what-are-the-charges-for-mutual-fund-investments--93)
- [Groww — Charges applicable for redeeming / exit load](https://groww.in/help/mutual-funds/order/what-are-the-charges-applicable-for-redeeming--53)

Last checked: 8 December 2026.

## Limitations

Expand the review sample, verify fee-confusion frequency with first-party support data, re-check mutable fee information against current scheme disclosures, and implement live Notion/Gmail adapters only after configuring authentication and scopes.
