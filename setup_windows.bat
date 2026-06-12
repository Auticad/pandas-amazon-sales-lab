@echo off
REM Setup ambiente virtuale - Windows
REM Uso: setup_windows.bat (dalla radice del repository)

echo [1/3] Creazione ambiente virtuale .venv ...
python -m venv .venv
if errorlevel 1 (
    echo ERRORE: Python non trovato. Installa Python 3.10+ da python.org
    exit /b 1
)

echo [2/3] Installazione dipendenze ...
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements.txt

echo [3/3] Fatto.
echo.
echo Per attivare l'ambiente:   .venv\Scripts\activate
echo Per eseguire un esercizio: python esercizi\esercizio_1_1.py
echo NB: scarica prima il dataset (vedi datasets\url.txt)
