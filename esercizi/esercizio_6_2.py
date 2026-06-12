"""
Esercizio 6.2 - Analisi Geografica Avanzata
Difficoltà: ****
Teoria: vedi teoria/teoria_6_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# Normalizzazione minima della geografia: gli stati compaiono con
# maiuscole/minuscole diverse ('Goa'/'GOA'). Senza upper().strip()
# i totali si frammentano su etichette duplicate.
df["ship-state"] = df["ship-state"].str.upper().str.strip()
df["ship-city"] = df["ship-city"].str.upper().str.strip()

p75 = df["Amount"].quantile(0.75)
df["is_premium"] = df["Amount"] > p75

# ------------------------------------------------------------------
# 1. Report geografico completo per stato
# Per le metriche standard usiamo agg(); per la top-3 categorie
# serve apply() su ogni gruppo (restituisce una stringa).
# ------------------------------------------------------------------
report = df.groupby("ship-state").agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
    prezzo_medio=("Amount", "mean"),
    pct_premium=("is_premium", "mean"),
).round(2)
report["pct_premium"] = (report["pct_premium"] * 100).round(2)

top3 = (df.groupby("ship-state")["Category"]
          .apply(lambda s: ", ".join(s.value_counts().head(3).index)))
report["top3_categorie"] = top3

print("1) Report geografico (top 10 stati per fatturato):")
print(report.sort_values("fatturato", ascending=False).head(10).to_string())

# ------------------------------------------------------------------
# 2. Stati con concentrazione premium > 30%
# Filtriamo anche per dimensione minima (>= 100 ordini): le
# percentuali su basi piccole non sono affidabili.
# ------------------------------------------------------------------
alta_premium = report[(report["pct_premium"] > 30) & (report["n_ordini"] >= 100)]
print("\n2) Stati con % ordini premium > 30% (e almeno 100 ordini):")
print(alta_premium.sort_values("pct_premium", ascending=False)
      [["fatturato", "n_ordini", "pct_premium"]].to_string())

# ------------------------------------------------------------------
# 3. Fatturato per citta' (top 20) con stato di appartenenza
# Il groupby a 2 chiavi (citta', stato) evita di fondere citta'
# omonime di stati diversi.
# ------------------------------------------------------------------
citta = df.groupby(["ship-city", "ship-state"]).agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
).round(0).sort_values("fatturato", ascending=False).head(20)

# Quota della citta' sul fatturato del proprio stato
fatturato_stato = df.groupby("ship-state")["Amount"].sum()
citta = citta.reset_index()
citta["pct_su_stato"] = (citta["fatturato"] /
                         citta["ship-state"].map(fatturato_stato) * 100).round(1)
print("\n3) Top 20 citta' per fatturato (con quota sul proprio stato):")
print(citta.to_string(index=False))

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Report geografico (top 10 stati per fatturato):
#                   fatturato  n_ordini  prezzo_medio  pct_premium             top3_categorie
# ship-state                                                                                 
# MAHARASHTRA     13335534.14     22260        632.83         20.0  kurta, Set, Western Dress
# KARNATAKA       10481114.37     17326        639.33         22.0  kurta, Set, Western Dress
# TELANGANA        6916615.65     11330        650.24         23.0  kurta, Set, Western Dress
# UTTAR PRADESH    6816642.08     10638        685.30         28.0  Set, kurta, Western Dress
# TAMIL NADU       6515650.11     11483        602.80         18.0  kurta, Set, Western Dress
# DELHI            4346412.46      6967        661.66         25.0            Set, kurta, Top
# KERALA           3830227.58      6585        622.70         17.0  kurta, Set, Western Dress
# WEST BENGAL      3507880.44      5963        632.39         19.0  kurta, Set, Western Dress
# ANDHRA PRADESH   3219831.72      5430        636.96         21.0  kurta, Set, Western Dress
# HARYANA          2882092.99      4415        688.18         28.0            Set, kurta, Top
# 
# 2) Stati con % ordini premium > 30% (e almeno 100 ordini):
#             fatturato  n_ordini  pct_premium
# ship-state                                  
# NAGALAND    144094.67       185         45.0
# SIKKIM      140828.66       205         32.0
# MANIPUR     213981.99       316         31.0
# 
# 3) Top 20 citta' per fatturato (con quota sul proprio stato):
#     ship-city     ship-state  fatturato  n_ordini  pct_su_stato
#     BENGALURU      KARNATAKA  7257749.0     11898          69.2
#     HYDERABAD      TELANGANA  5579520.0      9092          80.7
#        MUMBAI    MAHARASHTRA  4293210.0      7122          32.2
#     NEW DELHI          DELHI  3935367.0      6311          90.5
#       CHENNAI     TAMIL NADU  3606918.0      6284          55.4
#          PUNE    MAHARASHTRA  2794976.0      4617          21.0
#       KOLKATA    WEST BENGAL  1682047.0      2844          48.0
#      GURUGRAM        HARYANA  1280855.0      1954          44.4
#         THANE    MAHARASHTRA  1111506.0      1877           8.3
#       LUCKNOW  UTTAR PRADESH  1049983.0      1627          15.4
#         NOIDA  UTTAR PRADESH  1037799.0      1627          15.2
#     GHAZIABAD  UTTAR PRADESH   938153.0      1485          13.8
#     AHMEDABAD        GUJARAT   896844.0      1444          32.9
#   NAVI MUMBAI    MAHARASHTRA   838221.0      1403           6.3
#     BANGALORE      KARNATAKA   825152.0      1362           7.9
#        JAIPUR      RAJASTHAN   667130.0      1060          37.9
#         PATNA          BIHAR   533140.0       816          37.7
#     FARIDABAD        HARYANA   531871.0       820          18.5
# VISAKHAPATNAM ANDHRA PRADESH   510478.0       858          15.9
#   BHUBANESWAR         ODISHA   507036.0       778          36.6
