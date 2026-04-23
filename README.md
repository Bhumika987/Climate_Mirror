# 🌍 Behavioural Climate Mirror

> **Making climate impact personal, visible, and actionable.**

Most people don't change their habits because the consequences feel invisible and abstract. The Behavioural Climate Mirror translates your daily habits into real, human-understandable environmental impact — and uses AI + behavioural science to nudge you toward change.

---

## 🚀 What It Does

Input your weekly habits → Get a personalised climate mirror showing:
- Your exact CO₂ footprint broken down by category
- How you compare to peers (social norm nudging)
- Your behavioural profile (cluster-based)
- A personalised AI-powered nudge to drive change
- 6-month future predictions if habits continue

---

## 🏗️ Architecture

```
User Habits (Streamlit UI)
        ↓
Behavioural Model          ← Emission factor calculations
        ↓
ML Engine                  ← KMeans clustering + Linear Regression
        ↓
LLM (Ollama / LLaMA 3.2)  ← Personalised nudge generation
        ↓
Streamlit Dashboard        ← Impact summary, charts, AI chat
```

---

## ✨ Features

### 📊 Impact Dashboard
- Weekly CO₂ footprint across 4 categories: Food, Transport, Shopping, Digital
- Human-scale translations: AC hours, phone charges, trees needed, driving equivalent
- Interactive bar chart with Plotly

### 🧠 Behavioural Profiling
- K-Means clustering into 5 behaviour archetypes (Urban Convenience Seeker, Conscious Conservative, etc.)
- Social comparison: "You're better than X% of peers"
- 6-month emission trajectory prediction

### 🎯 Personalised Action Plan
- Identifies your #1 impact category
- Generates specific, measurable actions
- Interactive savings calculator (adjust weeks + improvement %)

### 🤖 AI Assistant
- Chat interface powered by LLaMA 3.2 (via Ollama) for any climate/environment question
- AI-generated behavioural nudge based on your exact weekly numbers
- Graceful rule-based fallback if LLM is unavailable

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit + Plotly |
| ML / Clustering | scikit-learn (KMeans, LinearRegression, StandardScaler) |
| Model Persistence | joblib |
| LLM | Ollama (LLaMA 3.2 3B) |
| Language | Python 3.9+ |

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.9+
- [Ollama](https://ollama.com) installed and running locally

### 1. Clone the repo
```bash
git clone https://github.com/your-username/climate-mirror.git
cd climate-mirror
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Pull the LLM model
```bash
ollama pull llama3.2:3b
```

### 4. Train ML models (first run only)
```bash
python main.py
```
This generates `models/cluster_model.pkl`, `models/regression_model.pkl`, and `models/scaler.pkl`.

### 5. Launch the app
```bash
streamlit run streamlit_app.py
```

---

## 📁 Project Structure

```
climate-mirror/
├── streamlit_app.py       # Main UI — Streamlit dashboard
├── behavioural_model.py   # Emission factor engine + human translations
├── ml_engine.py           # KMeans clustering + regression prediction
├── llm_ollama.py          # Ollama LLM integration + fallback responses
├── data_generator.py      # Synthetic user data generation for ML training
├── main.py                # CLI entry point — trains models, prints results
├── models/
│   ├── cluster_model.pkl  # Trained KMeans model
│   ├── regression_model.pkl
│   └── scaler.pkl
└── requirements.txt
```

---

## 🔍 Key Design Decisions

### Emission Factors
Emission factors are based on research estimates adjusted for urban India context:

| Behaviour | CO₂ Factor |
|---|---|
| Food delivery (per order) | 1.2 kg |
| Meat-heavy meal | 2.1 kg |
| Car travel (per km) | 0.22 kg |
| Streaming (per hour) | 0.1 kg |
| Impulse shopping (per trip) | 2.5 kg |

### Behavioural Clustering
5 K-Means clusters trained on 7-dimensional behaviour vectors:
`[food_delivery, meat_meals, car_km, cab_km, shopping_freq, streaming_hrs, impulse_ratio]`

### LLM Nudge Generation
The AI nudge is prompted with the user's exact weekly numbers and asked for a single, specific, measurable change. Response is parsed as JSON (`nudge_text`, `reasoning`, `expected_impact_kg`). If the LLM is unavailable or returns invalid JSON, a rule-based fallback activates automatically.

---

## 🧪 Challenges & Solutions

| Challenge | Solution |
|---|---|
| LLM not always available | Graceful fallback with keyword-matched rule-based responses |
| LLM returning non-JSON | Regex extraction of JSON block + structured fallback nudge |
| Keeping nudges specific to user | Prompt engineering — pass exact weekly numbers, not averages |
| Cold start (no trained models) | `main.py` trains models automatically on first run |

---

## 🔮 Future Improvements

- Swap Ollama for Groq API for faster inference and cloud deployment
- Add persistent user profiles (database-backed sessions)
- Hybrid retrieval for climate facts (RAG on IPCC reports)
- Longitudinal tracking — compare week-over-week habit changes
- Push notifications / weekly email digest
- Docker + cloud deployment (Render / Railway)

---

## 👤 Author

**Bhumika Sahu** — January 2026  
[GitHub](https://github.com/Bhumika987) 

---

## 📄 License

MIT License — feel free to use, modify, and build on this.

---

> *"People don't change because impact feels invisible. We make it visible."*
