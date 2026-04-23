# 🌍 Behavioural Climate Mirror - ML Enhanced

A behavioural science + AI-powered tool that makes environmental impact personal and actionable.

## 🚀 Quick Start

1. **Install dependencies:**
```bash
pip install -r requirements.txt

Run the demo:

bash
python main_demo.py
Test basic functionality:

bash
python quick_test.py
📁 Project Structure
text
climate_mirror/
├── behavioural_model.py    # Core behavioural-to-climate engine
├── data_generator.py      # Synthetic user data generator
├── main_demo.py          # Complete demo with mirror output
├── quick_test.py         # Basic functionality test
└── requirements.txt      # Dependencies

**To run what we've built:**
```bash
# 1. Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install numpy pandas scikit-learn python-dotenv

# 3. Run the demo
python main_demo.py
Expected output shows:

Weekly emissions in kg CO₂

Translated to human terms (AC hours, trees needed)

Social comparison (better than X% of people)

6-month prediction

Behavioural insight

Next Step (Tomorrow):
We'll add the ML components:

K-means clustering for behaviour segmentation

Regression model for personalized predictions

Change probability modeling

Simple web interface

Action items for you right now:

Run python main_demo.py - see the mirror in action

Modify test_day in quick_test.py with your own habits

Think about 2-3 more "human translation" metrics we could add

The foundation is laid! The behavioural science framework is working. Tomorrow we make it intelligent. 🚀

climate-folder/
│
├── data/
│   ├── raw/
│   │   └── sample_user_logs.csv
│   ├── processed/
│   │   └── behaviour_vectors.csv
│
├── src/
│   ├── core/
│   │   ├── emission_factors.py
│   │   ├── emission_calculator.py
│   │   └── behaviour_schema.py
│   │
│   ├── ml/
│   │   ├── clustering.py
│   │   ├── prediction.py
│   │   └── change_probability.py
│   │
│   ├── mirror/
│   │   ├── translation.py
│   │   ├── comparison.py
│   │   └── nudges.py
│   │
│   └── utils/
│       ├── data_generator.py
│       └── helpers.py
│
├── app/
│   └── demo.py
│
├── notebooks/
│   └── exploration.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore