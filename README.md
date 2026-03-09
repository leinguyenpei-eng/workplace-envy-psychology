# 🧠 Perceived Favoritism & Workplace Envy
### Capstone Research Project — Organizational Psychology × Data Analysis

> *How does perceived favoritism shape workplace envy — and what can employees do to heal?*

---

## 📌 Overview

This project investigates the psychological relationship between **perceived favoritism** and **workplace envy** among employees. Using a dataset of 300 participants, it explores how feelings of envy are triggered by perceptions of unequal treatment, how they affect job satisfaction, and — most importantly — how individuals can psychologically recover.

The project combines **organizational psychology theory** with **quantitative data analysis**, making it suitable both as an academic capstone and as a data science portfolio piece.

---

## 🔬 Research Questions

1. Does perceived favoritism increase workplace envy among employees?
2. How does workplace envy affect job satisfaction?
3. Can coping strategies reduce the intensity of workplace envy?

---

## 📚 Theoretical Framework

| Theory | Role in this study |
|---|---|
| **Social Comparison Theory** (Festinger, 1954) | Explains why employees compare themselves to favored colleagues |
| **Organizational Justice** | Links perceived favoritism to emotional responses |
| **Cognitive Reappraisal** (Gross, 1998) | Foundation of the healing framework |

---

## 📊 Dataset

`data/workplace_envy_dataset.csv` — 300 participants, 9 variables

| Column | Description | Scale |
|---|---|---|
| `participant_id` | Unique ID | — |
| `gender` | Gender identity | Categorical |
| `age_group` | Age range | Categorical |
| `job_tenure` | Years at current job | Categorical |
| `industry` | Industry sector | Categorical |
| `perceived_favoritism` | Perception of unequal supervisor treatment | 1–5 |
| `workplace_envy` | Envy toward favored colleagues | 1–5 |
| `coping_strategy_score` | Use of emotional regulation strategies | 1–5 |
| `job_satisfaction` | Overall job satisfaction | 1–5 |

---

## 📈 Key Findings

| Hypothesis | Relationship | r | Result |
|---|---|---|---|
| H1 | Favoritism → Envy | +0.59 | ✅ Supported |
| H2 | Envy → Job Satisfaction | −0.64 | ✅ Supported |
| H3 | Coping Strategy → Envy | −0.29 | ✅ Supported |

---

## 🛠 Analysis

Run the full analysis:

```bash
pip install pandas numpy matplotlib seaborn statsmodels scipy
python analysis.py
```

The script produces:
- Descriptive statistics
- Pearson correlation matrix
- OLS regression (predicting envy from favoritism + coping)
- Hypothesis test results
- 4-panel visualization saved as `capstone_visualizations.png`

---

## 💊 Healing Framework

Rather than treating envy as purely destructive, this project proposes a **3-step psychological recovery model**:

```
┌─────────────────────────────────────────┐
│  STEP 1 — AWARENESS                     │
│  Recognize and name the feeling of envy │
└────────────────────┬────────────────────┘
                     ↓
┌─────────────────────────────────────────┐
│  STEP 2 — COGNITIVE REFRAMING           │
│  Reinterpret the situation              │
│  "What can I learn from this?"          │
└────────────────────┬────────────────────┘
                     ↓
┌─────────────────────────────────────────┐
│  STEP 3 — GROWTH MINDSET                │
│  Focus on personal goals, not others    │
│  Practice reflection & gratitude        │
└─────────────────────────────────────────┘
```

---

## 🗂 Project Structure

```
workplace-envy-capstone/
│
├── data/
│   └── workplace_envy_dataset.csv
│
├── analysis.py              ← Full Python analysis script
│
├── figures/
│   └── capstone_visualizations.png
│
├── report/
│   └── capstone_paper.docx  ← Full academic paper (9 sections)
│
└── README.md
```

---

## 🧰 Tools & Libraries

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-data_analysis-green?logo=pandas)
![Seaborn](https://img.shields.io/badge/Seaborn-visualization-orange)
![SciPy](https://img.shields.io/badge/SciPy-statistics-9cf)

---

## 📖 References

- Festinger, L. (1954). A theory of social comparison processes. *Human Relations*, 7(2), 117–140.
- Gross, J. J. (1998). Antecedent- and response-focused emotion regulation. *Journal of Personality and Social Psychology*, 74(1), 224–237.
- Van de Ven, N., Zeelenberg, M., & Pieters, R. (2009). Leveling up and down: The experiences of benign and malicious envy. *Emotion*, 9(3), 419–429.

---

*Made with ❤️ as a capstone project in Organizational Psychology × Data Science*
