# 🌾 Kisan Mitra (किसान मित्र)

**AI-powered assistant for India's underserved farmers — crop advisory, disease diagnosis, weather guidance, and government scheme discovery, in Hindi/English/Hinglish.**

Built for **OOSC 4.0 Hackathon** (GDG IIIT Allahabad) — **Problem Statement 5: AI for Public Good**.

---

## 🎯 Problem

Small and marginal farmers make high-stakes decisions (what to plant, how to treat disease, which scheme to apply for) with incomplete information, scattered across government portals, local agents, and word of mouth — often in language and formats they can't easily use.

## 💡 Solution

Kisan Mitra is a single, simple web app that gives a farmer four things in one place:

1. **💬 Ask Anything** — chat in Hindi/English/Hinglish about crops, farming practices, or government help
2. **📸 Crop Disease Check** — upload a photo of a diseased leaf/plant, get instant diagnosis + treatment steps
3. **🌦️ Weather Advisory** — location + crop-aware 5-day forecast with irrigation/risk guidance
4. **🏛️ Govt Scheme Finder** — describe your need in plain language, get matched schemes with exact eligibility & application steps

All responses are **grounded** in a curated database of real Indian government schemes and crop advisory data (see `data/`), so the AI doesn't hallucinate eligibility criteria or deadlines.

## 🏗️ Architecture

```
                        ┌─────────────────────┐
                        │   Streamlit UI        │
                        │ Chat / Disease / etc  │
                        └──────────┬───────────┘
                                   │
                        ┌──────────▼───────────┐
                        │   Router Agent          │  ← classifies query into an intent
                        │ (Claude, intent labels) │    (scheme / disease / farming / weather)
                        └──────────┬───────────┘
                                   │
              ┌────────────────────┼────────────────────┬──────────────────┐
              ▼                    ▼                    ▼                  ▼
     ┌─────────────────┐ ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐
     │ Scheme Advisor    │ │ Crop Health Agent  │ │ Farming Advisory   │ │ Weather Advisory   │
     │ Agent              │ │ (+ Vision for photos)│ │ Agent               │ │ Agent               │
     └────────┬─────────┘ └────────┬─────────┘ └────────┬─────────┘ └────────┬─────────┘
              │                    │                    │                    │
              └────────────────────┴─────────┬──────────┴────────────────────┘
                                              ▼
                              ┌────────────────────────────┐
                              │  RAG Retrieval Layer (TF-IDF │
                              │  + cosine similarity)        │
                              │  data/schemes.json            │
                              │  data/crop_advisory.json      │
                              └────────────────────────────┘

                              ┌────────────────────────────┐
                              │  Open-Meteo API (weather)    │
                              └────────────────────────────┘
```

**How a query flows (e.g. "PM-KISAN ke liye kaise apply karu?"):**
1. **Router Agent** (`agents.py`) classifies the message → `scheme_query`
2. **RAG Retrieval** (`retrieval.py`) — a TF-IDF vector space is fit once over all scheme + crop
   records at startup; the query is embedded and matched via cosine similarity, returning the
   top-k most relevant records with a relevance score (shown in the UI as chips, for transparency)
3. **Scheme Advisor Agent** gets a focused system prompt + only the retrieved context (not the whole
   knowledge base) and generates a grounded answer
4. UI shows which agent handled it and which knowledge-base records were retrieved — so judges (and
   users) can see *why* the answer was given, not just the answer itself

- **Frontend + backend**: single Streamlit app (fast to build, easy to demo, deployable free on Streamlit Cloud)
- **Intent routing**: a lightweight classifier agent (`agents.py`) dispatches to one of 4 specialized
  agents, each with a focused system prompt — keeps responses on-task and prompts small
- **RAG, not prompt-stuffing**: `retrieval.py` builds a TF-IDF vector space over the knowledge base and
  retrieves only the top-k relevant records per query (with similarity scores), instead of injecting the
  entire database into every prompt
- **Vision**: Claude's multimodal capability powers photo-based crop disease diagnosis, also grounded
  with retrieved crop context when the farmer adds a text note
- **Weather**: Open-Meteo free API (no key required) for real 5-day forecast data, fed to the Weather
  Advisory agent for crop-specific guidance

## 🚀 Running Locally

```bash
# 1. Clone and enter the project
cd kisan-mitra

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set your Anthropic API key
export ANTHROPIC_API_KEY="sk-ant-..."

# 4. Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## ☁️ Deploying (for live demo link)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io), connect your GitHub repo, set main file to `app.py`
3. In **App settings → Secrets**, add:
   ```toml
   ANTHROPIC_API_KEY = "sk-ant-..."
   ```
4. Deploy — you get a public URL to submit as your "hosted prototype link"

## 📁 Project Structure

```
kisan-mitra/
├── app.py                     # Streamlit UI, wires router + retriever into 4 pages
├── agents.py                  # Router agent + 4 specialized agent system prompts
├── retrieval.py                # TF-IDF RAG retrieval layer
├── requirements.txt
├── data/
│   ├── schemes.json           # 12 real Indian government schemes, categorized
│   └── crop_advisory.json     # 10 crop profiles with common issues + advisory
├── .streamlit/
│   └── secrets.toml.example   # Template for API key config
└── README.md
```

## 🌱 Why This Matters (Impact)

- **Accessibility**: works in Hindi, English, or Hinglish — no need to know technical terms
- **Grounded, not hallucinated**: scheme eligibility and application steps come from a real curated database, not model guesswork
- **Low barrier**: no app install, works in any browser; disease check needs only a phone camera
- **Extensible**: `data/` files can be expanded to cover more schemes, crops, and eventually more languages (Bhojpuri, Marathi, Tamil, etc.) or connected to live government APIs

## 🔮 Future Roadmap

- WhatsApp bot interface (most farmers already use WhatsApp)
- Voice input/output for low-literacy users
- SMS fallback for no-internet areas
- Regional language expansion beyond Hindi/English
- Integration with live mandi (market) price APIs and real government scheme portals

## 🎥 Demo Video

_Add your demo video link here before submission._

## 👥 Team

_Add team member names here._

---

*Submitted for OOSC 4.0 Hackathon Phase 1 — Online Prototype Submission (deadline: 23 Aug 2026, 4:00 PM IST)*
