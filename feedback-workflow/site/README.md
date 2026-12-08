# Static Vercel demo

This folder contains only static HTML and downloadable assets for the browser prototype. Set this folder as the Vercel project's Root Directory. Do not deploy the parent `feedback-workflow` folder because it contains a Streamlit `app.py` intended to run with Streamlit, not as a Vercel Python serverless handler.

Vercel settings: Framework Preset = Other; Build Command = empty; Output Directory = `.` (or leave blank if Vercel defaults to the project root); Install Command = empty.
