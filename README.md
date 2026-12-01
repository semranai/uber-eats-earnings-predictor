# Project 2 — Uber Eats Earnings Predictor

Goal: Predict weekly earnings from activity known at prediction time.

## Setup (Windows PowerShell, VS Code)

1. Open this folder in VS Code.
2. Run `py -m venv .venv`.
3. Run `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.
4. Run `.\.venv\Scripts\python.exe -m streamlit run app.py`.

## Dataset

`data/uber_eats_2026_cleaned.csv` is the provided 2026 weekly dataset. Missing values are not fabricated. Review source values before using for a final model. In particular, August 10–17 has missing activity statistics.

## Learning plan

- Session 1 (30–45 min): run app, inspect data, identify missing values, make one chart.
- Session 2: choose inputs and target; train a simple baseline with chronological train/test split.
- Session 3: evaluate MAE, compare with a naive baseline, experiment with features.
- Session 4: add predictions to Streamlit and explain uncertainty.
- Session 5: clean, document, commit to GitHub, deploy.

**Modeling note:** If the goal is to predict earnings before a week starts, weekly active hours and completed deliveries are unknown and cannot be inputs without separately forecasting them. If the goal is an earnings estimator based on planned or assumed weekly activity, those inputs can be supplied as scenarios. Never use fare or tips as inputs to predict their own sum.
