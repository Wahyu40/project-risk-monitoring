# -*- coding: utf-8 -*-
"""Root entrypoint for Streamlit Community Cloud.

Runs the dashboard in `streamlit_dashboard/app.py`.
"""
from pathlib import Path
import runpy

APP = Path(__file__).resolve().parent / "streamlit_dashboard" / "app.py"
runpy.run_path(str(APP), run_name="__main__")
