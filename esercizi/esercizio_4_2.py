"""
Esercizio 4.2 - Colonne Derivate
Difficoltà: **
Teoria: vedi teoria/teoria_4_2.md
"""

from pathlib import Path
import numpy as np
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. prezzo_per_unita = Amount / Qty, gestendo la divisione per zero
# Con Qty=0 la divisione darebbe inf: np.where applica la divisione
# solo dove Qty > 0, altrimenti NaN ("prezzo non definito").
# ------------------------------------------------------------------
df["prezzo_per_unita"] = np.where(df["Qty"] > 0, df["Amount"] / df["Qty"], np.nan)
print("1) prezzo_per_unita (statistiche):")
print(df["prezzo_per_unita"].describe().round(2).to_string())

# ------------------------------------------------------------------
# 2. is_premium: Amount oltre il 75esimo percentile
# Confronto vettorializzato -> colonna booleana. I NaN di Amount
# producono False (non possiamo dire che siano premium).
# ------------------------------------------------------------------
p75 = df["Amount"].quantile(0.75)
df["is_premium"] = df["Amount"] > p75
print("\n2) is_premium (soglia {:.0f} INR):".format(p75))
print(df["is_premium"].value_counts().to_string())

# ------------------------------------------------------------------
# 3. is_cancelled: Status contiene "Cancelled"
# str.contains con na=False per robustezza.
# ------------------------------------------------------------------
df["is_cancelled"] = df["Status"].str.contains("Cancelled", na=False)
print("\n3) is_cancelled:")
print(df["is_cancelled"].value_counts().to_string())

# ------------------------------------------------------------------
# 4. regione_nord: ship-state in una lista di stati
# NB: la lista include MAHARASHTRA come da traccia, anche se
# geograficamente e' uno stato dell'India occidentale.
# ------------------------------------------------------------------
stati_nord = ["MAHARASHTRA", "DELHI", "UTTAR PRADESH"]
df["regione_nord"] = df["ship-state"].isin(stati_nord)
print("\n4) regione_nord:")
print(df["regione_nord"].value_counts().to_string())

print("\nAnteprima delle 4 nuove colonne:")
cols = ["Amount", "Qty", "prezzo_per_unita", "is_premium", "is_cancelled", "regione_nord"]
print(df[cols].head(8).to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) prezzo_per_unita (statistiche):
# count    116044.00
# mean        647.52
# std         278.52
# min           0.00
# 25%         449.00
# 50%         600.50
# 75%         788.00
# max        2598.00
# 
# 2) is_premium (soglia 788 INR):
# is_premium
# False    100053
# True      28922
# 
# 3) is_cancelled:
# is_cancelled
# False    110643
# True      18332
# 
# 4) regione_nord:
# regione_nord
# False    89295
# True     39680
# 
# Anteprima delle 4 nuove colonne:
#    Amount  Qty  prezzo_per_unita  is_premium  is_cancelled  regione_nord
# 0  647.62    0               NaN       False          True          True
# 1  406.00    1             406.0       False         False         False
# 2  329.00    1             329.0       False         False          True
# 3  753.33    0               NaN       False          True         False
# 4  574.00    1             574.0       False         False         False
# 5  824.00    1             824.0        True         False          True
# 6  653.00    1             653.0       False         False         False
# 7  399.00    1             399.0       False         False         False
