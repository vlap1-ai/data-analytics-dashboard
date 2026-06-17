# Data Analytics Dashboard

Production-ready Flask dashboard for dataset upload, analysis, and visualization.

Features
- CSV upload and management
- Data preview and summary statistics
- Missing value analysis
- Interactive correlation heatmap (Plotly)
- KPI cards and CSV export
- Dark modern Bootstrap UI

Quick start

1. Create and activate a Python virtual environment

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Run locally

```bash
python run.py
```

3. Open http://127.0.0.1:5000

Deployment
- Uses `gunicorn` via the provided `Procfile` for platforms like Heroku or Railway.

Project layout
- `app/` - application package
- `templates/` - Jinja2 templates
- `static/` - CSS and JS
- `run.py` - entrypoint
- `requirements.txt` - Python dependencies
