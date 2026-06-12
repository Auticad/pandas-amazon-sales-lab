"""
Esercizio 5.2 - Aggregazioni Multiple
Difficoltà: ***
Teoria: vedi teoria/teoria_5_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Report per Category: fatturato, n. ordini, media e std di Amount
# Named aggregation: nome_colonna=(colonna_sorgente, funzione).
# Produce nomi di colonna puliti, senza MultiIndex.
# ------------------------------------------------------------------
report_cat = df.groupby("Category").agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
    media_amount=("Amount", "mean"),
    std_amount=("Amount", "std"),
).round(2).sort_values("fatturato", ascending=False)
print("1) Report per categoria:")
print(report_cat.to_string())

# ------------------------------------------------------------------
# 2. Report per ship-state: fatturato, ordini unici, prezzo medio,
# top categoria. Per la "top categoria" serve una funzione custom:
# value_counts().idxmax() = il valore piu' frequente (la moda).
# ------------------------------------------------------------------
def top_categoria(serie):
    """Categoria piu' frequente del gruppo."""
    return serie.value_counts().idxmax()

report_stato = df.groupby("ship-state").agg(
    fatturato=("Amount", "sum"),
    ordini_unici=("Order ID", "nunique"),
    prezzo_medio=("Amount", "mean"),
    top_categoria=("Category", top_categoria),
).round(2)

# ------------------------------------------------------------------
# 3. Top 10 per fatturato decrescente
# ------------------------------------------------------------------
print("\n2-3) Report per stato - top 10 per fatturato:")
print(report_stato.sort_values("fatturato", ascending=False).head(10).to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Report per categoria:
#                  fatturato  n_ordini  media_amount  std_amount
# Category                                                      
# Set            39204124.03     50284        833.39      293.35
# kurta          21299546.70     49877        455.93      148.86
# Western Dress  11216072.69     15500        762.79      167.73
# Top             5347792.30     10622        526.10      149.06
# Ethnic Dress     791217.66      1159        723.90      264.33
# Blouse           458408.18       926        520.33      175.19
# Bottom           150667.98       440        358.73      116.95
# Saree            123933.76       164        799.57      202.92
# Dupatta             915.00         3        305.00        0.00
# 
# 2-3) Report per stato - top 10 per fatturato:
#                   fatturato  ordini_unici  prezzo_medio top_categoria
# ship-state                                                           
# MAHARASHTRA     13335534.14         20780        632.83         kurta
# KARNATAKA       10481114.37         16182        639.33         kurta
# TELANGANA        6916615.65         10405        650.24         kurta
# UTTAR PRADESH    6816642.08         10062        685.30           Set
# TAMIL NADU       6515650.11         10519        602.80         kurta
# DELHI            4235215.97          6359        662.48           Set
# KERALA           3830227.58          6105        622.70         kurta
# WEST BENGAL      3507880.44          5653        632.39         kurta
# ANDHRA PRADESH   3219831.72          4979        636.96         kurta
# HARYANA          2882092.99          4142        688.18           Set
