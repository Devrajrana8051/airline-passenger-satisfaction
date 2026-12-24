# Airline Passenger Satisfaction
[![View Live Dashboard](https://img.shields.io/badge/View_Live_Dashboard-Click_Here-007D77?style=for-the-badge&logo=githubpages&logoColor=white)](https://devrajrana8051.github.io/airline-passenger-satisfaction/)

Business cabin passengers report higher satisfaction. Does that gap hold when we compare people travelling for the same reason?

Exploratory data analysis of 129,880 survey responses in Python. NewtonAI training project by **Devraj Rana**, revisited for this portfolio.

## Key findings

Satisfaction rate by cabin:

| Trip purpose | Business | Economy | Gap (pp) |
|---|---|---|---|
| All trips | 69.4% | 18.8% | 50.7 |
| Business trips | 72.0% | 29.9% | 42.1 |
| Personal trips | 11.7% | 10.2% | 1.5 |

- **Trip purpose changes the picture.** The cabin gap almost disappears on personal trips, but stays large on business trips.
- **Arrival delay:** 47.4% satisfied with no delay. Past 15 minutes it stays between 35.3% and 36.1%.
- **Online boarding:** 72.3% satisfied among those rating it 4–5, against 12.3% for those rating it 1–2. This is the widest gap of the four services compared.

These are associations. The survey cannot show what a change would cause.

## Suggested next step

Review boarding complaints from business travellers in Economy. If a specific issue recurs, pilot a revised flow against the current one.

## Contents

| Path | What it is |
|---|---|
| `notebooks/airline_eda.ipynb` | Full exploratory analysis |
| `src/key_metrics.py` | Reproduces the figures in the case study |
| `reports/airline_case_study.pdf` | One-page case study |
| `reports/figures/` | Charts saved by the notebook |
| `docs/index.html` | Interactive portfolio page |
| `data/` | Where to put the CSV files |

## Run it

```bash
pip install -r requirements.txt
python src/key_metrics.py
jupyter notebook notebooks/airline_eda.ipynb
```

## Method notes

- Train and test files are combined for description only. No model is trained.
- 393 missing arrival delays are left out of delay comparisons only.
- "Neutral" and "dissatisfied" share one label in the data.
- A service rating of 0 is excluded from the rating comparison because its meaning is unclear.
- Each row is a survey response, not a distinct flight.

[LinkedIn](https://www.linkedin.com/in/devraj-rana-b63b51313/)
