"""
Esercizio 3.2 - Filtri Multi-Condizione
Difficoltà: **
Teoria: vedi teoria/teoria_3_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Shipped AND Amount > 500 AND ship-state = KARNATAKA
# Tre condizioni in AND: tutte devono essere vere.
# ------------------------------------------------------------------
f1 = df[df["Status"].str.contains("Shipped", na=False)
        & (df["Amount"] > 500)
        & (df["ship-state"] == "KARNATAKA")]
print("1) Shipped & Amount>500 & KARNATAKA:", len(f1))

# ------------------------------------------------------------------
# 2. Qty > 1 OR Amount > 1000
# | = OR: basta che una delle due sia vera.
# ------------------------------------------------------------------
f2 = df[(df["Qty"] > 1) | (df["Amount"] > 1000)]
print("2) Qty>1 | Amount>1000:", len(f2))

# ------------------------------------------------------------------
# 3. NON cancellati AND Amount tra 300 e 800
# ~ = NOT: inverte la maschera. between() e' inclusivo sugli estremi
# ed equivale a (Amount >= 300) & (Amount <= 800), ma e' piu' leggibile.
# ------------------------------------------------------------------
f3 = df[~(df["Status"] == "Cancelled") & df["Amount"].between(300, 800)]
print("3) Non cancellati & Amount in [300, 800]:", len(f3))

# ------------------------------------------------------------------
# 4. Ordini premium: Amount > 75esimo percentile & Category in [Set, kurta]
# quantile(0.75) calcola il terzo quartile sulla colonna;
# isin() verifica l'appartenenza a una lista di valori.
# ------------------------------------------------------------------
p75 = df["Amount"].quantile(0.75)
premium = df[(df["Amount"] > p75) & df["Category"].isin(["Set", "kurta"])]
print("4) 75esimo percentile di Amount: {:.2f} INR".format(p75))
print("   Ordini premium (Amount>p75 & Set/kurta):", len(premium))
print("   Ripartizione per categoria:")
print(premium["Category"].value_counts().to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Shipped & Amount>500 & KARNATAKA: 9545
# 2) Qty>1 | Amount>1000: 13493
# 3) Non cancellati & Amount in [300, 800]: 81712
# 4) 75esimo percentile di Amount: 788.00 INR
#    Ordini premium (Amount>p75 & Set/kurta): 23214
#    Ripartizione per categoria:
# Category
# Set      21982
# kurta     1232
