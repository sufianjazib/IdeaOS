IdeaOS — AI Venture Evaluation & Investment Decision Support
Files
- app.py: Streamlit application
- requirements.txt: Python dependencies
- .streamlit/secrets.toml.example: example secrets file
Run locally
1. Install Python 3.11 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:pip install -r requirements.txt
4. Copy .streamlit/secrets.toml.example to .streamlit/secrets.toml.
5. Add your Groq key to GROQ_API_KEY. Gemini is optional.
6. Run:streamlit run app.py
You can also enter a key temporarily in the sidebar. The app does not write API keys to files or logs. Groq is the default and requires no Gemini package. To enable Gemini, additionally install google-genai with pip install google-genai.
Deploy to Streamlit Community Cloud
1. Create a private or public GitHub repository and upload app.py, requirements.txt, and .streamlit/secrets.toml.example.
2. Do NOT upload .streamlit/secrets.toml. Add it to .gitignore.
3. In Streamlit Community Cloud, select Create app, connect the repository, and set the main file path to app.py.
4. Open App settings → Secrets and add:GROQ_API_KEY = "your_real_key"
   # GEMINI_API_KEY = "optional_key"
5. Deploy. The app uses secrets first and sidebar BYOK second.
Groq model discovery and rate limits
- Use Fetch Active Models to query GET https://api.groq.com/openai/v1/models.
- Select an active model or enter a custom model ID.
- If a model is retired or unavailable, the app tries configured fallback candidates.
- HTTP 429 responses trigger bounded exponential backoff, then model fallback.
- Keep candidate lists small on free-tier limits. Evaluate fewer ideas per run if you hit TPM/TPD limits.
- Demo / Offline Mock Mode is available without an API key and uses synthetic scores.
Important limitations
- This is a functional MVP / hackathon-ready prototype, not a fully hardened institutional diligence platform.
- It does not independently browse the web, verify market size, verify competitor claims, or validate willingness to pay.
- The deterministic layer calculates the weighted score and applies transparent red-flag rules; the LLM supplies qualitative criterion assessments.
- Session state is not durable storage. Refreshes may preserve state during a live session, but it is not a database or long-term project workspace.
- Do not enter confidential, personal, or commercially sensitive information unless you understand the provider's data handling terms.
