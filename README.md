# Project Risk Monitoring

Interactive **Streamlit** dashboard and EDA project for monitoring project risk across
4,000 projects. Built with **Poppins**, a cream–red–green palette, and a **Nimbus BI**-inspired
top-navigation layout.

## Deploy on Streamlit Community Cloud
This repository is ready and pre-configured for Streamlit Community Cloud:

1. Open the prefilled deploy page (sign in with GitHub `Wahyu40` if asked):
   <https://share.streamlit.io/deploy?repository=Wahyu40/project-risk-monitoring&branch=main&mainModule=streamlit_app.py>
2. Confirm the form shows **Repository** `Wahyu40/project-risk-monitoring`, **Branch** `main`,
   **Main file path** `streamlit_app.py`.

`requirements.txt`, `.streamlit/config.toml`, and `streamlit_app.py` are placed at the
repository root so Streamlit Cloud installs dependencies, loads the Poppins theme, and
finds the entrypoint automatically. The virtual environment (`.venv/`) is ignored by git
and is never uploaded to GitHub.

## Dashboard Pages
1. **Overview** — KPI summary, Risk Level distribution, composition by project type, average
   timeline/turnover/external dependencies per risk level, and risk by organizational maturity.
2. **Risk Drivers** — Critical / High + Critical share across human, organizational, and
   technology factors + Project Type × Risk Level heatmap.
3. **Risk Interactions** — avg Complexity by Project Type & Risk Level, maturity × team
   experience heatmap, complexity vs timeline scatter, documentation/phase/volatility drivers.
4. **Project Drill-down** — searchable, sortable project table with complexity progress bars
   and CSV export.
5. **Data Quality & Method** — KPI summary of data quality (duplicates, structural missingness,
   not-implemented maturity categories).

## Repository Structure
```
.
├── streamlit_app.py          # Streamlit Cloud entrypoint
├── streamlit_dashboard/
│   ├── app.py                # Nimbus-style top nav, global URL-bound filters
│   ├── views/                # 5 pages
│   ├── utils/                # data, charts, theme
│   └── static/               # logo + icon SVG
├── .streamlit/config.toml    # Poppins + color theme (single source of truth)
├── project_risk_raw_dataset.csv  # raw dataset; cleaned & renamed in memory by utils/data.py
├── PM_Porto_EDA_Risk_Analysis.ipynb
└── requirements.txt
```

## Run Locally (virtual environment)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

Or run the app from its subfolder:
```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_dashboard\app.py
```

## Features
- Global **Filters** popover (Risk Level, Project Type, Project Phase, Methodology,
  Organizational Maturity, Team Experience, Technology Familiarity) bound to URL query
  parameters, with a Reset button.
- Native `st.metric` KPI cards with icons, borders, and comparison against all projects.
- Interactive Plotly charts themed with Poppins and a consistent risk palette.
- Drill-down table with complexity progress bar, sorting, Project ID search, CSV export.

## Data
Synthetic project-management dataset: 4,000 projects × 51 attributes,
`project_risk_raw_dataset.csv` (target `Risk_Level`: Low / Medium / High / Critical).
`streamlit_dashboard/utils/data.py` cleans and renames the raw columns in memory when the
app loads (missing maturity values → Not Implemented, structural Tech Environment missing
→ Not Applicable (non-IT), plus helper score columns), so no separate cleaned CSV is needed.
See `PM_Porto_EDA_Risk_Analysis.ipynb` for the full cleaning → validation →
univariate/bivariate/multivariate EDA workflow.
