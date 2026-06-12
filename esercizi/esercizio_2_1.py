"""
Esercizio 2.1 - Identificazione Missing Values
Difficoltà: **
Teoria: vedi teoria/teoria_2_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Totale missing values nel dataset
# isna() produce un DataFrame booleano della stessa forma;
# il primo .sum() somma per colonna, il secondo somma le colonne.
# ------------------------------------------------------------------
totale_missing = df.isna().sum().sum()
print("1) Missing values totali nel dataset:", totale_missing)

# ------------------------------------------------------------------
# 2. Numero e percentuale di missing per colonna
# ------------------------------------------------------------------
n_missing = df.isna().sum()
pct_missing = (n_missing / len(df) * 100).round(2)
print("\n2) Missing per colonna (n e %):")
print(pd.DataFrame({"n_missing": n_missing, "pct": pct_missing}).to_string())

# ------------------------------------------------------------------
# 3. Colonne con più del 10% di missing
# Filtro booleano su una Series: pct_missing > 10 produce True/False,
# l'indicizzazione tiene solo le righe True.
# ------------------------------------------------------------------
oltre_10 = pct_missing[pct_missing > 10]
print("\n3) Colonne con piu' del 10% di missing:")
print(oltre_10.to_string())

# ------------------------------------------------------------------
# 4. Report ordinato per percentuale decrescente
# reset_index() trasforma l'indice (i nomi colonna) in colonna normale.
# Mostriamo solo le colonne con almeno 1 missing.
# ------------------------------------------------------------------
report = (pd.DataFrame({"colonna": n_missing.index,
                        "n_missing": n_missing.values,
                        "pct_missing": pct_missing.values})
          .query("n_missing > 0")
          .sort_values("pct_missing", ascending=False)
          .reset_index(drop=True))
print("\n4) Report missing ordinato (solo colonne con missing):")
print(report.to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Missing values totali nel dataset: 210495
# 
# 2) Missing per colonna (n e %):
#                     n_missing    pct
# index                       0   0.00
# Order ID                    0   0.00
# Date                        0   0.00
# Status                      0   0.00
# Fulfilment                  0   0.00
# Sales Channel               0   0.00
# ship-service-level          0   0.00
# Style                       0   0.00
# SKU                         0   0.00
# Category                    0   0.00
# Size                        0   0.00
# ASIN                        0   0.00
# Courier Status           6872   5.33
# Qty                         0   0.00
# currency                 7795   6.04
# Amount                   7795   6.04
# ship-city                  33   0.03
# ship-state                 33   0.03
# ship-postal-code           33   0.03
# ship-country               33   0.03
# promotion-ids           49153  38.11
# B2B                         0   0.00
# fulfilled-by            89698  69.55
# Unnamed: 22             49050  38.03
# 
# 3) Colonne con piu' del 10% di missing:
# promotion-ids    38.11
# fulfilled-by     69.55
# Unnamed: 22      38.03
# 
# 4) Report missing ordinato (solo colonne con missing):
#             colonna  n_missing  pct_missing
# 0      fulfilled-by      89698        69.55
# 1     promotion-ids      49153        38.11
# 2       Unnamed: 22      49050        38.03
# 3          currency       7795         6.04
# 4            Amount       7795         6.04
# 5    Courier Status       6872         5.33
# 6         ship-city         33         0.03
# 7        ship-state         33         0.03
# 8  ship-postal-code         33         0.03
# 9      ship-country         33         0.03
