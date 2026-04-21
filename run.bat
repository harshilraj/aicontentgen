@echo off
cd /d %~dp0

echo Starting AI Content Engine...

rem Boot Streamlit Server Detached Explicitly using python module runner (Solves Windows PATH issues)
start "" cmd /k "python -m streamlit run app.py --server.port 8501"

echo Waiting for localized internal server initialization...
timeout /t 5

echo Opening Browser target endpoint...
start "" http://localhost:8501
