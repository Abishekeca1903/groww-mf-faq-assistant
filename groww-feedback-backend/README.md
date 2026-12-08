# Optional Python / MCP backend

The browser demo is static and deployed from the parent folder. This subfolder contains optional Streamlit and local MCP implementations.

From the `feedback-workflow` folder:

```bash
pip install -r groww-feedback-backend/requirements.txt
streamlit run groww-feedback-backend/streamlit_dashboard.py
```

Run the local MCP server:

```bash
python groww-feedback-backend/mcp_server.py
```

Set `OPENAI_API_KEY` in your environment to enable the optional LLM analysis on an uploaded CSV. Notes and email handlers remain local simulations; they do not call remote Notion or Gmail APIs.
