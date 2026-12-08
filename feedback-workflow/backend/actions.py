"""Approval-gated local action handlers shared by the Streamlit app and MCP server.

These handlers persist to local files. They do not contact Notion or Gmail.
"""
from pathlib import Path
from email.message import EmailMessage
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
OUTPUTS = ROOT / "outputs"
APPROVED_NOTES = ROOT / "approved_internal_notes.md"
DRAFTS = ROOT / "drafts"


def append_product_pulse(entry: dict, approved: bool = False) -> dict:
    if approved is not True:
        raise PermissionError("Approval required. Set approved=True only after a human reviews the preview.")
    OUTPUTS.mkdir(exist_ok=True)
    rendered = [
        "\n\n---\n",
        f"## Product Pulse Entry — {entry.get('date', 'undated')}\n\n",
        "**Top themes**\n\n",
    ]
    for theme in entry.get("top_themes", []):
        rendered.append(f"- **{theme.get('theme','')}** ({theme.get('sample_count','?')}/{theme.get('sample_total','?')}): {theme.get('summary','')}\n")
    rendered += ["\n**Weekly pulse**\n\n", entry.get("weekly_pulse", ""), "\n\n", "**Identified fee issue**\n\n", entry.get("identified_fee_issue", ""), "\n\n", "**Customer explanation**\n\n"]
    for bullet in entry.get("explanation_bullets", []):
        rendered.append(f"- {bullet}\n")
    rendered += ["\n**Sources**\n\n"]
    for url in entry.get("source_links", []):
        rendered.append(f"- {url}\n")
    with APPROVED_NOTES.open("a", encoding="utf-8") as f:
        f.write("".join(rendered))
    return {"status": "appended", "path": str(APPROVED_NOTES), "timestamp_utc": datetime.now(timezone.utc).isoformat()}


def create_email_draft(subject: str, body: str, approved: bool = False) -> dict:
    if approved is not True:
        raise PermissionError("Approval required. Set approved=True only after a human reviews the draft.")
    DRAFTS.mkdir(exist_ok=True)
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["X-Unsent"] = "1"
    msg.set_content(body)
    path = DRAFTS / "weekly_product_pulse_customer_clarification.eml"
    path.write_bytes(msg.as_bytes())
    return {"status": "draft_created_locally", "path": str(path), "sent": False, "timestamp_utc": datetime.now(timezone.utc).isoformat()}
