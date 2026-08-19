# 🌾 Kisan Mitra (किसान मित्र) v2.0 Ultra
### AI-Powered Multilingual Farmer Advisory & Government Scheme Assistant
**OOSC 4.0 Hackathon — Problem Statement 5: AI for Public Good**  
*Organized by GDG IIIT Allahabad*

---

![Kisan Mitra Banner](screenshots/chat_advisory.png)

## 📌 Project Overview
**Kisan Mitra (किसान मित्र)** is an AI-powered, empathetic, multilingual agricultural advisory system engineered to empower smallholder and underserved farmers across India. It provides real-time crop disease diagnosis, customized irrigation & fertilizer scheduling, live weather-driven advisories, and grounded government scheme assistance in **Hindi, Hinglish, and English**.

Designed with a modern **Dark Glassmorphism & Neumorphic UI**, dynamic click-ripple micro-animations, and native Web Speech API voice synthesis, Kisan Mitra ensures an accessible, intuitive experience for farmers regardless of technical literacy or connectivity limitations.

---

## 📸 Key Application Features & UI Screenshots

### 1. 💬 AI Crop & Farming Advisory (Stateful Multilingual RAG)
- **Context-Aware Intent Engine:** Remembers active crop context across conversation turns (e.g., asking `"gehu"` followed by `"sichai kab du"` yields Wheat's 4-stage CRI irrigation schedule).
- **Fuzzy Keyword Normalization:** Gracefully handles dialect variations (`sarso`, `sarson`, `sichai`, `khad`, `bimari`).
- **Native Browser Speech Readout:** Integrated Web Speech API (`window.speechSynthesis`) for clear voice playback in Hindi and English.

![AI Advisory Chat Interface](screenshots/chat_advisory.png)

---

### 2. 📸 AI Plant Disease & Pest Diagnosis
- **Visual Leaf Scanning:** Upload leaf, fruit, or plant photos to receive instant diagnostic reports with confidence levels.
- **Actionable Remediation:** Step-by-step organic/cultural remedies, safe chemical treatments with precise dosages, and preventive tips.

![Crop Disease Check Interface](screenshots/crop_disease.png)

---

### 3. 🌦️ Weather-Driven Precision Agriculture
- **Open-Meteo API Integration:** 5-day live meteorological forecasts tailored to major agricultural zones.
- **Irrigation & Spray Safeguards:** Alerts farmers against spraying pesticides during high winds or irrigating prior to forecasted rainfall.

![Weather Advisory Interface](screenshots/weather_advisory.png)

---

### 4. 🏛️ Government Schemes & Subsidy Matcher
- **Grounded Dataset:** Direct integration with schemes like **PM-KISAN** (₹6,000 annual support), **PMFBY** (Pradhan Mantri Fasal Bima Yojana), **KCC** (Kisan Credit Card), **Soil Health Card**, and **PMKSY** (Irrigation).
- **Eligibility & Application Guidance:** Instant breakdown of required documents (Aadhaar, Khatauni, Bank Passbook) and application steps.

![Govt Schemes Interface](screenshots/govt_schemes.png)

---

## 🛠️ Technology Stack

| Component | Technology Used |
| :--- | :--- |
| **Frontend Framework** | [Streamlit](https://streamlit.io/) with Custom HTML5/CSS3 Injection |
| **Design System** | Dark Glassmorphism, Neumorphism Depth, Micro-animations, Click Ripple |
| **Voice / Speech Engine** | Native Web Speech API (`window.speechSynthesis` tuned to `hi-IN` & `en-US`) |
| **AI / LLM Infrastructure** | Anthropic Claude 3.5 Sonnet (`claude-3-5-sonnet-20241022`) + Offline Smart RAG Engine |
| **Weather API** | [Open-Meteo REST API](https://open-meteo.com/) (No API key required) |
| **Data Storage** | Structured JSON Grounded Repositories (`schemes.json`, `crop_advisory.json`) |

---

## ⚡ Quick Start & Installation

### Prerequisites
- Python 3.9 or higher
- Git

### 1. Clone Repository
```bash
git clone https://github.com/VarshneyParag/kisan-mitra.git
cd kisan-mitra
```

### 2. Install Dependencies
```bash
pip install streamlit requests anthropic
```

### 3. Run Application
```bash
streamlit run app.py
```
Open your browser and navigate to `http://localhost:8501`.

---

## 📂 Project Directory Structure

```
kisan-mitra/
├── app.py                      # Main Streamlit Application (Glassmorphism UI, RAG, TTS, Routing)
├── README.md                   # Project Documentation
├── data/
│   ├── crop_advisory.json      # Grounded Crop Disease, Irrigation & Fertilizer Database
│   └── schemes.json           # Grounded Government Schemes & Subsidy Database
├── screenshots/
│   ├── chat_advisory.png       # AI Advisory Chat Screenshot
│   ├── crop_disease.png        # Crop Disease Check Screenshot
│   ├── weather_advisory.png    # Weather Advisory Screenshot
│   └── govt_schemes.png        # Government Schemes Screenshot
└── .streamlit/
    └── secrets.toml            # Streamlit Configuration & Optional Secret Keys
```

---

## 🏆 Hackathon Context

- **Event:** OOSC 4.0 Hackathon (Phase 1 Submission)
- **Organizer:** GDG IIIT Allahabad
- **Theme:** AI for Public Good / Public Services
- **Problem Statement 5:** AI-Powered Solutions for Farmers & Agriculture

---

## 🤝 Contact & Credits
Developed for **OOSC 4.0 Hackathon**. For queries or contributions, please open an issue in this repository.
