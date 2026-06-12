"""
Esercizio 5.1 - Aggregazioni Base
Difficoltà: **
Teoria: vedi teoria/teoria_5_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Totale Amount per Category
# groupby('Category') partiziona le righe; ['Amount'].sum() somma
# l'importo dentro ogni partizione (NaN esclusi automaticamente).
# ------------------------------------------------------------------
print("1) Fatturato totale per categoria (INR):")
print(df.groupby("Category")["Amount"].sum()
        .sort_values(ascending=False).round(0).to_string())

# ------------------------------------------------------------------
# 2. Numero di ordini per ship-state
# size() conta le righe del gruppo (NaN inclusi).
# Mostriamo i top 10 per leggibilita' (i 'stati' distinti sono ~70,
# con parecchi duplicati sporchi tipo 'Goa'/'GOA').
# ------------------------------------------------------------------
print("\n2) Numero di ordini per stato (top 10):")
print(df.groupby("ship-state").size()
        .sort_values(ascending=False).head(10).to_string())

# ------------------------------------------------------------------
# 3. Media di Amount per Status
# ------------------------------------------------------------------
print("\n3) Amount medio per Status:")
print(df.groupby("Status")["Amount"].mean()
        .sort_values(ascending=False).round(2).to_string())

# ------------------------------------------------------------------
# 4. Max e min di Qty per Category
# agg() con lista di funzioni produce una colonna per funzione.
# ------------------------------------------------------------------
print("\n4) Qty max e min per categoria:")
print(df.groupby("Category")["Qty"].agg(["max", "min"]).to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Fatturato totale per categoria (INR):
# Category
# Set              39204124.0
# kurta            21299547.0
# Western Dress    11216073.0
# Top               5347792.0
# Ethnic Dress       791218.0
# Blouse             458408.0
# Bottom             150668.0
# Saree              123934.0
# Dupatta               915.0
# 
# 2) Numero di ordini per stato (top 10):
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
# 3) Amount medio per Status:
# Status
# Shipped - Damaged                1136.00
# Shipped - Out for Delivery        770.60
# Shipped - Returning to Seller     742.21
# Pending - Waiting for Pick Up     683.77
# Shipped - Picked Up               679.60
# Shipped - Rejected by Buyer       663.18
# Pending                           655.90
# Shipped - Returned to Seller      651.10
# Shipped                           648.54
# Shipped - Delivered to Buyer      648.48
# Cancelled                         642.70
# Shipped - Lost in Transit         399.40
# Shipping                             NaN
# 
# 4) Qty max e min per categoria:
#                max  min
# Category               
# Blouse          15    0
# Bottom           2    0
# Dupatta          1    1
# Ethnic Dress     2    0
# Saree            3    0
# Set              8    0
# Top              3    0
# Western Dress    4    0
# kurta           13    0
