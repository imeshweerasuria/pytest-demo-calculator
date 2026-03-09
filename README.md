# PyTest Demo (Calculator)

## Setup
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt

## Run
pytest -q
pytest -v
pytest --junitxml=report.xml