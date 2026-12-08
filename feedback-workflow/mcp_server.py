"""Local MCP server for the Groww feedback workflow.

Tools are approval-gated and write only local artifacts (a Notes-style markdown
log and an unsent .eml draft). They do not call Notion or Gmail APIs.
"""
import json
from mcp.server.fastmcp import FastMCP
from actions import append_product_pulse, create_email_draft

mcp = FastMCP("Groww Product Feedback Workflow")

@mcp.tool()
def append_to_internal_notes(entry_json: str, approved: bool = False) -> str:
    """Append the reviewed weekly pulse and fee explanation to a local Notes-style document. Human approval is mandatory."""
    try:
        entry = json.loads(entry_json)
        result = append_product_pulse(entry, approved=approved)
        return json.dumps(result, ensure_ascii=False)
    except Exception as exc:
        return json.dumps({"status": "blocked_or_failed", "reason": str(exc)})

@mcp.tool()
def create_customer_clarification_email(subject: str, body: str, approved: bool = False) -> str:
    """Create an UNSENT local email draft. Human approval is mandatory; this tool never sends email."""
    try:
        result = create_email_draft(subject, body, approved=approved)
        return json.dumps(result, ensure_ascii=False)
    except Exception as exc:
        return json.dumps({"status": "blocked_or_failed", "reason": str(exc)})

if __name__ == "__main__":
    mcp.run()
