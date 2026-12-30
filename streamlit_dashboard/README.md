# Project Risk Monitoring — Streamlit Dashboard

Interactive dashboard built from the EDA result. The app loads
`../project_risk_raw_dataset.csv` and applies cleaning/renaming in memory (`utils/data.py`).
The visual style follows **Nimbus BI · Streamlit** (top navigation, global filter
popover bound to URL query parameters, native metric cards, card headers) with
the **Poppins** font and the same cream–red–green color template. All UI copy is
in English.

## Structure
- `app.py` — entrypoint: top navigation (`st.navigation`), "Project Risk Monitoring"
  logo, **Filters** popover (`st.pills` + `bind="query-params"`), **Reset** button.
- `views/` — 5 pages:
  - `overview.py` — Overview (Project Risk Profile)
  - `drivers.py` — Risk Drivers (Critical / High + Critical segmented control)
  - `interactions.py` — Risk Interactions & Numeric Drivers
  - `drilldown.py` — Project Drill-down (search, progress bar, CSV export)
  - `quality.py` — Data Quality & Method (top KPI summary only)
- `utils/` — `data.py` (load + filter + formatting), `charts.py` (Plotly),
  `theme.py` (CSS, insight box, section/card headers).
- `static/` — `logo-light.svg`, `icon.svg`.
- `../.streamlit/config.toml` — Poppins theme + color palette (single source of truth, repo root).
- `../project_risk_raw_dataset.csv` — raw data source (cleaned in memory on load).

## Run (using the virtual environment)
From `D:\DS_DIGITALSKOLA\PM Porto`:

```powershell
# one-time (venv already available at .venv)
.\.venv\Scripts\python.exe -m pip install -r streamlit_dashboard\requirements.txt

# run
.\.venv\Scripts\python.exe -m streamlit run streamlit_dashboard\app.py
```

Browser opens at `http://localhost:8501`.

## Features
- Nimbus-style top navigation across 5 pages + PM Porto mark.
- Global **Filters** popover: Risk Level, Project Type, Project Phase, Methodology,
  Organizational Maturity, Team Experience, Technology Familiarity; saved in URL
  query parameters (shareable) with a **Reset** button.
- `st.metric` KPIs with icons, borders, and comparisons against all projects.
- Interactive Plotly charts themed with Poppins and the same risk palette.
- Project drill-down table: complexity progress bar, sorting, Project ID search,
  CSV export.
