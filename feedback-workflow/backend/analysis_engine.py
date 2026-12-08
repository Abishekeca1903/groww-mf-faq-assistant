"""Optional LLM review analysis for a new review CSV.

The supplied demo sample is pre-coded for reproducibility. For a new CSV,
set OPENAI_API_KEY to run an auditable GPT-4o-mini clustering pass.
"""
import os, json
from openai import OpenAI

SYSTEM = """You are a product feedback analyst for a factual mutual-fund FAQ product in the Groww app context.
Analyse only the supplied public review excerpts. Do not invent quotes, counts, dates, fees or causes.
Return valid JSON with keys: themes (max 5; each has name, count, summary), top_3_themes,
three_user_quotes (exact substrings from source text, each with review_date and source_id),
fee_issue (null unless a real fee/charge misunderstanding appears; if present include issue, evidence_source_ids,
what_is_uncertain), product_pulse (under 250 words with summary, quotes, key_observation, three_action_ideas),
fee_explainer_topic. Keep feedback app-wide vs mutual-fund-specific clearly distinguished.
Use a recurring/most frequent claim only when at least two independent records support it. If a fee issue appears once,
call it a signal / FAQ candidate, not frequent. No investment recommendations."""

def analyze_reviews_with_llm(records, model=None):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set. Add it to the environment or Streamlit secrets to enable LLM analysis.")
    client = OpenAI(api_key=api_key)
    compact = [{k: r.get(k) for k in ("review_id", "review_date", "platform", "product_area", "review_excerpt", "source_url")} for r in records]
    response = client.chat.completions.create(
        model=model or os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": "Review records:\n" + json.dumps(compact, ensure_ascii=False)}
        ],
    )
    return json.loads(response.choices[0].message.content)
