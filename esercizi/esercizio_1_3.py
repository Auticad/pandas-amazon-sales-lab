"""
Esercizio 1.3 - Esplorazione Categoriale
Difficoltà: *
Teoria: vedi teoria/teoria_1_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Tutti i possibili valori di Status
# unique() restituisce i valori distinti nell'ordine in cui compaiono.
# ------------------------------------------------------------------
print("1) Valori distinti di Status:")
for s in df["Status"].unique():
    print("   -", s)

# ------------------------------------------------------------------
# 2. Top 5 categorie per numero di ordini
# value_counts() conta le occorrenze di ogni valore e ordina
# in modo decrescente: perfetto per le classifiche.
# ------------------------------------------------------------------
print("\n2) Top 5 categorie per numero di righe/ordini:")
print(df["Category"].value_counts().head(5).to_string())

# ------------------------------------------------------------------
# 3. Top 10 stati per numero di ordini
# dropna=True (default) esclude i 33 record senza ship-state.
# ------------------------------------------------------------------
print("\n3) Top 10 stati per numero di ordini:")
print(df["ship-state"].value_counts().head(10).to_string())

# ------------------------------------------------------------------
# 4. Distribuzione delle taglie
# normalize=True trasforma i conteggi in proporzioni: utile per
# leggere la distribuzione in percentuale.
# ------------------------------------------------------------------
print("\n4) Distribuzione taglie (conteggio e %):")
dist = pd.DataFrame({
    "conteggio": df["Size"].value_counts(),
    "percentuale": (df["Size"].value_counts(normalize=True) * 100).round(2),
})
print(dist.to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Valori distinti di Status:
#    - Cancelled
#    - Shipped - Delivered to Buyer
#    - Shipped
#    - Shipped - Returned to Seller
#    - Shipped - Rejected by Buyer
#    - Shipped - Lost in Transit
#    - Shipped - Out for Delivery
#    - Shipped - Returning to Seller
#    - Shipped - Picked Up
#    - Pending
#    - Pending - Waiting for Pick Up
#    - Shipped - Damaged
#    - Shipping
# 
# 2) Top 5 categorie per numero di righe/ordini:
# Category
# Set              50284
# kurta            49877
# Western Dress    15500
# Top              10622
# Ethnic Dress      1159
# 
# 3) Top 10 stati per numero di ordini:
# ship-state
# MAHARASHTRA       22260
# KARNATAKA         17326
# TAMIL NADU        11483
# TELANGANA         11330
# UTTAR PRADESH     10638
# DELHI              6782
# KERALA             6585
# WEST BENGAL        5963
# ANDHRA PRADESH     5430
# Gujarat            4489
# 
# 4) Distribuzione taglie (conteggio e %):
#       conteggio  percentuale
# Size                        
# M         22711        17.61
# L         22132        17.16
# XL        20876        16.19
# XXL       18096        14.03
# S         17090        13.25
# 3XL       14816        11.49
# XS        11161         8.65
# 6XL         738         0.57
# 5XL         550         0.43
# 4XL         427         0.33
# Free        378         0.29
