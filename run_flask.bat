@echo off
cd /d "%~dp0a"

if not exist ".venv\Scripts\activate.bat" (
    python -m venv .venv
)

call .venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
python app_web.py
