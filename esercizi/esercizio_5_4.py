"""
Esercizio 5.4 - Aggregazioni con Filtri
Difficoltà: ***
Teoria: vedi teoria/teoria_5_4.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month

# Maschera riutilizzabile: ordini spediti
shipped = df["Status"].str.contains("Shipped", na=False)

# ------------------------------------------------------------------
# 1. Statistiche per categoria SOLO sugli ordini shipped
# Pattern "filtra poi raggruppa": df[maschera].groupby(...)
# ------------------------------------------------------------------
print("1) Vendite per categoria (solo Shipped):")
rep1 = df[shipped].groupby("Category").agg(
    totale=("Amount", "sum"),
    media=("Amount", "mean"),
    n_ordini=("Order ID", "size"),
).round(2).sort_values("totale", ascending=False)
print(rep1.to_string())

# ------------------------------------------------------------------
# 2. Report mensile: shipped vs totale e % di completamento
# Due aggregazioni (filtrata e completa) unite per indice.
# ------------------------------------------------------------------
mensile_shipped = df[shipped].groupby("mese").agg(
    vendite_shipped=("Amount", "sum"),
    ordini_shipped=("Order ID", "size"),
)
mensile_tot = df.groupby("mese").agg(
    ordini_totali=("Order ID", "size"),
)
rep2 = mensile_shipped.join(mensile_tot)
rep2["pct_completati"] = (rep2["ordini_shipped"] / rep2["ordini_totali"] * 100).round(2)
print("\n2) Report mensile shipped vs totale:")
print(rep2.round(2).to_string())

# ------------------------------------------------------------------
# 3. Per stato: fatturato totale, fatturato premium, % ordini premium
# La colonna booleana is_premium si aggrega con sum (conta i True)
# e mean (proporzione di True): niente doppio groupby.
# ------------------------------------------------------------------
p75 = df["Amount"].quantile(0.75)
df["is_premium"] = df["Amount"] > p75
df["amount_premium"] = df["Amount"].where(df["is_premium"], 0)  # 0 se non premium

rep3 = df.groupby("ship-state").agg(
    fatturato_totale=("Amount", "sum"),
    fatturato_premium=("amount_premium", "sum"),
    pct_ordini_premium=("is_premium", "mean"),
).round(2)
rep3["pct_ordini_premium"] = (rep3["pct_ordini_premium"] * 100).round(2)
print("\n3) Report premium per stato (top 10 per fatturato):")
print(rep3.sort_values("fatturato_totale", ascending=False).head(10).to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Vendite per categoria (solo Shipped):
#                    totale   media  n_ordini
# Category                                   
# Set            35435987.0  834.10     42581
# kurta          19276245.0  456.75     42301
# Western Dress  10080922.0  763.82     13207
# Top             4864109.0  525.17      9271
# Ethnic Dress     727040.0  722.70      1007
# Blouse           416222.0  518.98       806
# Bottom           134851.0  358.65       377
# Saree            114694.0  802.06       143
# Dupatta             915.0  305.00         3
# 
# 2) Report mensile shipped vs totale:
#       vendite_shipped  ordini_shipped  ordini_totali  pct_completati
# mese                                                                
# 3             94810.0             153            171           89.47
# 4          26234121.0           41929          49067           85.45
# 5          23948113.0           36158          42040           86.01
# 6          20773941.0           31456          37697           83.44
# 
# 3) Report premium per stato (top 10 per fatturato):
#                 fatturato_totale  fatturato_premium  pct_ordini_premium
# ship-state                                                             
# MAHARASHTRA          13335534.14         4675383.52                20.0
# KARNATAKA            10481114.37         3816129.17                22.0
# TELANGANA             6916615.65         2699038.24                23.0
# UTTAR PRADESH         6816642.08         3080456.79                28.0
# TAMIL NADU            6515650.11         2075382.66                18.0
# DELHI                 4235215.97         1751534.40                25.0
# KERALA                3830227.58         1114506.11                17.0
# WEST BENGAL           3507880.44         1212302.35                19.0
# ANDHRA PRADESH        3219831.72         1211337.60                21.0
# HARYANA               2882092.99         1296572.43                28.0
