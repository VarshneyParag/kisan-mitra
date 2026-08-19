# 🌾 Kisan Mitra (किसान मित्र) v2.0 Ultra
### AI-Powered Multilingual Farmer Advisory, Crop Disease Diagnosis & Scheme Intelligence System
**Built for OOSC 4.0 Hackathon — Problem Statement 5: AI for Public Good**  
*Organized by GDG IIIT Allahabad | Track: Agriculture & Rural Public Good*

---

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit Framework](https://img.shields.io/badge/Streamlit-1.32%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Claude 3.5 Sonnet](https://img.shields.io/badge/Anthropic-Claude%203.5%20Sonnet-D97706?style=for-the-badge&logo=anthropic&logoColor=white)](https://anthropic.com)
[![Open-Meteo API](https://img.shields.io/badge/Weather-Open--Meteo%20API-00B4D8?style=for-the-badge&logo=icloud&logoColor=white)](https://open-meteo.com)
[![Web Speech API](https://img.shields.io/badge/Audio-Native%20Web%20Speech%20TTS-10B981?style=for-the-badge&logo=google-chrome&logoColor=white)](https://developer.mozilla.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

---

## 📌 Executive Summary

India has over **140 million farmers**, of whom **85% are smallholder farmers** managing under 2 hectares of land. Access to timely agricultural expertise, crop disease diagnosis, weather-adjusted irrigation guidance, and government subsidies remains severely bottlenecked by language barriers, digital illiteracy, and regional isolation.

**Kisan Mitra (किसान मित्र)** bridges this critical gap. It is an empathetic, high-octane AI farming assistant that integrates:
1. **Stateful Multilingual Intent RAG Engine** (Hindi, Hinglish, English).
2. **AI Plant Disease Diagnosis** via visual leaf scanning.
3. **5-Day Micro-Climate Weather Integration** via Open-Meteo API.
4. **Native Browser Speech Synthesis (TTS)** for hands-free audio advisories.
5. **Grounded Government Schemes Database** (PM-KISAN, PMFBY, KCC, Soil Health Card).
6. **Dark Glassmorphism & Neumorphic Interactive UI** with click-ripple micro-animations.

---

## 🖼️ Application Showcase & Feature Deep Dive

| Feature | Interface Preview | Capability Highlights |
| :--- | :---: | :--- |
| **💬 AI Advisory Chat** | ![Chat Advisory](screenshots/chat_advisory.png) | • Active crop session memory (`gehu` → `sichai kab du`).<br>• Dialect & spelling normalization (`sarso`, `sarson`).<br>• Native `hi-IN` / `en-US` Voice Readout. |
| **📸 Plant Disease Check** | ![Disease Check](screenshots/crop_disease.png) | • Image upload & leaf pattern analysis.<br>• Organic + safe chemical treatment dosages.<br>• Preventive guidelines to stop crop loss. |
| **🌦️ Weather Advisory** | ![Weather Advisory](screenshots/weather_advisory.png) | • 5-day temperature, rainfall & wind forecast.<br>• Spraying & irrigation risk warnings.<br>• Location presets (Agra, Ludhiana, Patna, etc.). |
| **🏛️ Government Schemes** | ![Govt Schemes](screenshots/govt_schemes.png) | • Instant eligibility checking for PM-KISAN, PMFBY.<br>• Application steps & CSC document checklists.<br>• Interactive query matcher. |

---

## 🏗️ System Architecture & Data Flow Diagrams (DFD)

### 📊 Level 0 Data Flow Diagram (Context Diagram)

```mermaid
graph TD
    Farmer[🧑‍🌾 Indian Farmer / User] -->|Input: Voice, Text, Image, Location| KisanMitra[🌾 Kisan Mitra Platform Engine]
    KisanMitra -->|Audio Advisory, Crop Solutions, Weather Grid| Farmer

    KisanMitra <-->|Local RAG Vector Search| DataRepo[(📦 Grounded Crop & Scheme Data)]
    KisanMitra <-->|Vision & LLM Prompts| ClaudeAPI[🤖 Anthropic Claude 3.5 Sonnet]
    KisanMitra <-->|Location Coordinates| WeatherAPI[🛰️ Open-Meteo Weather API]
    KisanMitra -->|HTML5 Utterance Stream| WebSpeech[🔊 Native Web Speech Engine]
```

---

### 🔄 Level 1 Data Flow Diagram (Detailed Processing Pipeline)

```mermaid
flowchart TB
    subgraph Client Layer [User Interface & Presentation]
        U1[Farmer Query / Image Upload]
        UI1[Glassmorphism UI Container]
        CR[Click Ripple Animation Engine]
        TTS[Native Web Speech Audio Player]
    end

    subgraph Logic & State Engine [Core Intelligence Layer]
        NLP[Fuzzy Synonym & Spelling Normalizer]
        SM[Session State Crop Context Tracker]
        IE[Multi-Intent Parser Engine]
    end

    subgraph Data & External APIs [Grounded Knowledge Layer]
        RAG[(Grounded Json: schemes.json & crop_advisory.json)]
        LLM[Anthropic Claude 3.5 Sonnet API]
        METEO[Open-Meteo Satellite API]
    end

    U1 --> UI1
    UI1 --> CR
    UI1 --> NLP
    NLP --> SM
    SM --> IE

    IE -->|Matched Intent| RAG
    IE -->|Fallback / Vision Analysis| LLM
    IE -->|Lat/Lon Coordinates| METEO

    RAG --> UI1
    LLM --> UI1
    METEO --> UI1

    UI1 --> TTS
```

---

### 🧬 Sequence Diagram (User Interaction Flow)

```mermaid
sequenceDiagram
    autonumber
    actor Farmer as 🧑‍🌾 Farmer
    participant UI as 🎨 Streamlit Glass UI
    participant State as 🧠 Context State Engine
    participant RAG as 📦 Grounded Data
    participant API as 🤖 Claude / Weather API
    participant Audio as 🔊 Web Speech API

    Farmer->>UI: Types "gehu me sichai kab du"
    UI->>State: Check active session crop
    State-->>UI: Active Crop = "Wheat"
    UI->>RAG: Fetch Wheat Irrigation Schedule
    RAG-->>UI: CRI Stage (21 days), Tillering, Flowering, Grain Filling
    UI->>Farmer: Display Structured Glassmorphism Response Card
    UI->>Audio: Trigger SpeechSynthesisUtterance(lang='hi-IN')
    Audio-->>Farmer: 🔊 Plays Hindi Voice Advisory
```

---

## 🧠 Multilingual Synonym & Crop Coverage Matrix

Kisan Mitra handles phonetic variations, Hinglish transliterations, and local regional terminology seamlessly:

| Crop Category | Accepted Synonyms / Keywords | Key Addressed Diseases & Advice |
| :--- | :--- | :--- |
| **🌾 Wheat (गेहूं)** | `gehu`, `gehun`, `wheat`, `गेहूं`, `गेहुं` | Yellow Rust (पीला रतुआ), Aphids (माहूं), 21-Day CRI Irrigation schedule. |
| **🟡 Mustard (सरसों)** | `sarso`, `sarson`, `mustard`, `सरसों`, `सरसो` | Aphids (चेपा), White Rust (सफेद रोली), Sulfur dosage (10kg/acre). |
| **🌾 Rice/Paddy (धान)** | `dhan`, `chawal`, `paddy`, `rice`, `धान` | Blast disease (ब्लास्ट), Stem Borer, Standing water management. |
| **🌸 Cotton (कपास)** | `kapas`, `cotton`, `कपास` | Pink Bollworm (गुलाबी सूंडी), Whitefly, Pheromone traps. |
| **🥔 Potato (आलू)** | `aloo`, `alu`, `potato`, `आलू` | Late Blight (पछेती झुलसा), Mancozeb 75% WP spray schedule. |
| **🍅 Tomato (टमाटर)** | `tamatar`, `tomato`, `टमाटर` | Early Blight (अगेती झुलसा), Copper Oxychloride (3g/L). |
| **🎋 Sugarcane (गन्ना)**| `ganna`, `sugarcane`, `गन्ना` | Red Rot (रेड रॉट), Trichogramma bio-control. |
| **🌽 Maize (मक्का)** | `makka`, `corn`, `maize`, `मक्का` | Fall Armyworm, Emamectin Benzoate 5% SG. |

---

## 🏛️ Grounded Government Schemes Database

Kisan Mitra grounds its answers directly in official Indian government schemes:

1. **PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)**:
   - **Benefit:** ₹6,000 per year in 3 equal installments of ₹2,000 directly into bank accounts.
   - **Eligibility:** Small and marginal landholding farmer families.
   - **Documents Required:** Aadhaar Card, Land Khatauni, Bank Passbook.
2. **PMFBY (Pradhan Mantri Fasal Bima Yojana)**:
   - **Benefit:** Comprehensive crop insurance against natural risks, droughts, and floods at nominal premiums (1.5% Rabi, 2% Kharif).
3. **KCC (Kisan Credit Card)**:
   - **Benefit:** Concessional institutional credit at 4% interest rate (with prompt repayment incentive).
4. **Soil Health Card Scheme**:
   - **Benefit:** Bi-annual soil nutrient status report with crop-wise fertilizer recommendations.
5. **PMKSY (Pradhan Mantri Krishi Sinchayee Yojana)**:
   - **Benefit:** Up to 55% subsidy on Drip and Sprinkler micro-irrigation systems.

---

## ⚡ Local Setup & Execution Guide

### 1. Clone Repository
```bash
git clone https://github.com/VarshneyParag/kisan-mitra.git
cd kisan-mitra
```

### 2. Set Up Virtual Environment & Dependencies
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Launch Streamlit Application
```bash
streamlit run app.py
```
App will launch locally at `http://localhost:8501`.

---

## 🛠️ Technology Stack Breakdown

```
Frontend Presentation  ────> Streamlit + HTML5 + CSS3 (Glassmorphism & Neumorphism)
Audio Engine           ────> Native Browser Web Speech Synthesis API (window.speechSynthesis)
Intelligence Engine    ────> Stateful Multilingual RAG Engine + Anthropic Claude 3.5 Sonnet
Weather Data Provider  ────> Open-Meteo Satellite REST API
Database Layer         ────> Structured Grounded JSON Stores (schemes.json, crop_advisory.json)
Version Control        ────> Git & GitHub Desktop CLI Integration
```

---

## 🏆 Hackathon Submission Details

- **Event:** OOSC 4.0 Hackathon (Phase 1 Submission)
- **Host Institution:** GDG IIIT Allahabad
- **Problem Statement:** Problem Statement 5 (AI for Public Good / Farmers)
- **Repository URI:** [https://github.com/VarshneyParag/kisan-mitra](https://github.com/VarshneyParag/kisan-mitra)

---

## 📜 License & Copyright

Distributed under the **MIT License**. See `LICENSE` for more information.  
© 2026 **Kisan Mitra Team** — Built with ❤️ for India's Farmers.
