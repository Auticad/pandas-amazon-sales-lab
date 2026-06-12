"""
Esercizio 1.2 - Statistiche Descrittive
Difficoltà: *
Teoria: vedi teoria/teoria_1_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# Panoramica: describe() calcola in un colpo solo count, mean, std,
# min, quartili e max per tutte le colonne numeriche.
# Nota: i NaN vengono ESCLUSI automaticamente dai calcoli.
# ------------------------------------------------------------------
print("describe() delle colonne numeriche principali:")
print(df[["Amount", "Qty"]].describe().to_string())

# ------------------------------------------------------------------
# 1. Media, minimo e massimo di Amount
# Ogni metodo opera su una Series (singola colonna) e ignora i NaN.
# ------------------------------------------------------------------
print("\n1) Amount -> media: {:.2f} | min: {:.2f} | max: {:.2f}".format(
    df["Amount"].mean(), df["Amount"].min(), df["Amount"].max()))

# ------------------------------------------------------------------
# 2. Mediana di Qty
# La mediana è il valore centrale: robusta agli outlier,
# a differenza della media.
# ------------------------------------------------------------------
print("2) Mediana di Qty:", df["Qty"].median())

# ------------------------------------------------------------------
# 3. Ordini unici
# nunique() conta i valori DISTINTI: lo stesso Order ID può comparire
# su più righe (un ordine con più articoli), quindi
# "numero di righe" != "numero di ordini".
# ------------------------------------------------------------------
print("3) Righe totali: {} | Ordini unici: {}".format(
    len(df), df["Order ID"].nunique()))

# ------------------------------------------------------------------
# 4. Categorie di prodotto diverse
# ------------------------------------------------------------------
print("4) Categorie diverse: {} -> {}".format(
    df["Category"].nunique(), sorted(df["Category"].unique())))

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# describe() delle colonne numeriche principali:
#               Amount            Qty
# count  121180.000000  128975.000000
# mean      648.561465       0.904431
# std       281.211687       0.313354
# min         0.000000       0.000000
# 25%       449.000000       1.000000
# 50%       605.000000       1.000000
# 75%       788.000000       1.000000
# max      5584.000000      15.000000
# 
# 1) Amount -> media: 648.56 | min: 0.00 | max: 5584.00
# 2) Mediana di Qty: 1.0
# 3) Righe totali: 128975 | Ordini unici: 120378
# 4) Categorie diverse: 9 -> ['Blouse', 'Bottom', 'Dupatta', 'Ethnic Dress', 'Saree', 'Set', 'Top', 'Western Dress', 'kurta']
