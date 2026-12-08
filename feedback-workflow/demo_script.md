# 2:30-minute demo walkthrough

**0:00–0:20 — Context**  
“This is the Groww Mutual Fund Facts Assistant workflow from Milestone 4. It converts public customer feedback into a product pulse and a facts-only Support explanation.”

**0:20–0:55 — Review intelligence**  
“Here are six public review excerpts dated 9–30 November. The sample is app-wide, not a representative MF-only dataset. Four themes were coded. Funds movement and execution reliability lead by sample mentions.”

**0:55–1:20 — Fee signal**  
“One Reddit post directly compares 0.26% shown on Groww with approximately 1.57% elsewhere. Groww’s October 1 explainer clarifies that the headline is BER while TER includes brokerage, transaction costs and statutory levies. Because only one direct fee post is in the six-record sample, I call it a high-relevance FAQ candidate, not a proven frequent issue.”

**1:20–1:50 — Outputs**  
“Open the product pulse: it is under 250 words, includes three quotes, the key observation and three product actions. The Support snippet has six bullets and official Groww and AMFI sources, with the last-checked date.”

**1:50–2:20 — Approval gate**  
“Nothing is written on load. I tick human approval, then click Append to Notes. The demo saves an append-ready Notes entry. I separately approve Create email draft; it generates an unsent draft file and opens Gmail compose for review. There is no auto-send.”

**2:20–2:30 — Close**  
“The local MCP server exposes both actions and blocks them unless approved=true. Live Notion/Gmail adapters can replace the local mock destinations without changing the review-to-output flow.”
