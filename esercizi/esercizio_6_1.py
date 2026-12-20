"""
Esercizio 6.1 - Analisi Temporale
Difficoltà: ****
Teoria: vedi teoria/teoria_6_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month
df["giorno_settimana"] = df["Date"].dt.day_name()

# ------------------------------------------------------------------
# 1. Analisi mensile: fatturato, ordini, media ordine
# Nota metodologica: marzo 2022 e' presente con UN solo giorno
# (31/03) -> lo escludiamo dai confronti di trend per non falsarli.
# ------------------------------------------------------------------
mensile = df.groupby("mese").agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
    media_ordine=("Amount", "mean"),
).round(2)
print("1) Analisi mensile (marzo = 1 solo giorno di dati!):")
print(mensile.to_string())

apr_giu = mensile.drop(index=3)  # senza marzo (1 solo giorno); giugno arriva al 29/06
trend = "decrescente" if apr_giu["fatturato"].is_monotonic_decreasing else \
        "crescente" if apr_giu["fatturato"].is_monotonic_increasing else "misto"
print("   Trend del fatturato mensile apr-giu (senza marzo):", trend)

# ------------------------------------------------------------------
# 2. Mese migliore e peggiore (senza marzo)
# ------------------------------------------------------------------
print("\n2) Mese con fatturato max: {} | min: {} (senza marzo)".format(
    apr_giu["fatturato"].idxmax(), apr_giu["fatturato"].idxmin()))

# ------------------------------------------------------------------
# 3. Crescita percentuale mese su mese
# pct_change() calcola (valore - valore_precedente) / valore_precedente.
# La prima riga e' NaN (non ha un mese precedente).
# ------------------------------------------------------------------
mensile["crescita_pct"] = (mensile["fatturato"].pct_change() * 100).round(2)
print("\n3) Crescita % mese su mese del fatturato:")
print(mensile[["fatturato", "crescita_pct"]].to_string())
print("   (il +28261% di aprile e' l'artefatto del marzo parziale)")

# ------------------------------------------------------------------
# 4. Giorno della settimana: ordini e fatturato
# reindex() forza l'ordine naturale dei giorni invece dell'ordine
# alfabetico o per valore.
# ------------------------------------------------------------------
ordine_giorni = ["Monday", "Tuesday", "Wednesday", "Thursday",
                 "Friday", "Saturday", "Sunday"]
settimana = df.groupby("giorno_settimana").agg(
    n_ordini=("Order ID", "size"),
    fatturato=("Amount", "sum"),
).reindex(ordine_giorni).round(0)
print("\n4) Ordini e fatturato per giorno della settimana:")
print(settimana.to_string())
print("   Giorno con piu' ordini: {} | con fatturato max: {}".format(
    settimana["n_ordini"].idxmax(), settimana["fatturato"].idxmax()))

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Analisi mensile (marzo = 1 solo giorno di dati!):
#         fatturato  n_ordini  media_ordine
# mese                                     
# 3       101683.85       171        627.68
# 4     28838708.32     49067        626.00
# 5     26226476.75     42040        663.36
# 6     23425809.38     37697        661.48
#    Trend del fatturato mensile apr-giu (senza marzo): decrescente
# 
# 2) Mese con fatturato max: 4 | min: 6 (senza marzo)
# 
# 3) Crescita % mese su mese del fatturato:
#         fatturato  crescita_pct
# mese                           
# 3       101683.85           NaN
# 4     28838708.32      28261.15
# 5     26226476.75         -9.06
# 6     23425809.38        -10.68
#    (il +28261% di aprile e' l'artefatto del marzo parziale)
# 
# 4) Ordini e fatturato per giorno della settimana:
#                   n_ordini   fatturato
# giorno_settimana                      
# Monday               18568  11318441.0
# Tuesday              18883  11491626.0
# Wednesday            18594  11249823.0
# Thursday             17069  10358594.0
# Friday               17718  10805395.0
# Saturday             18524  11339358.0
# Sunday               19619  12029441.0
#    Giorno con piu' ordini: Sunday | con fatturato max: Sunday
