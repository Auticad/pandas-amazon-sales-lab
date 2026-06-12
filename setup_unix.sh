#!/usr/bin/env bash
# Setup ambiente virtuale - macOS / Linux
# Uso: bash setup_unix.sh (dalla radice del repository)
set -e

echo "[1/3] Creazione ambiente virtuale .venv ..."
python3 -m venv .venv

echo "[2/3] Installazione dipendenze ..."
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

echo "[3/3] Fatto."
echo
echo "Per attivare l'ambiente:   source .venv/bin/activate"
echo "Per eseguire un esercizio: python esercizi/esercizio_1_1.py"
echo "NB: scarica prima il dataset (vedi datasets/url.txt)"
