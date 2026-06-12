"""
Esercizio 4.3 - Feature Engineering Avanzato
Difficoltà: ***
Teoria: vedi teoria/teoria_4_3.md
"""

from pathlib import Path
import numpy as np
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# Prerequisiti dagli esercizi precedenti: data e prezzo per unita'
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month
df["prezzo_per_unita"] = np.where(df["Qty"] > 0, df["Amount"] / df["Qty"], np.nan)

# ------------------------------------------------------------------
# 1. Colonna 'stagione' a partire dal mese
# map() con dizionario: esplicito e leggibile per mapping discreti.
# ------------------------------------------------------------------
mappa_stagioni = {12: "Inverno", 1: "Inverno", 2: "Inverno",
                  3: "Primavera", 4: "Primavera", 5: "Primavera",
                  6: "Estate", 7: "Estate", 8: "Estate",
                  9: "Autunno", 10: "Autunno", 11: "Autunno"}
df["stagione"] = df["mese"].map(mappa_stagioni)
print("1) Distribuzione stagioni:")
print(df["stagione"].value_counts().to_string())

# ------------------------------------------------------------------
# 2. Colonna 'tipo_ordine' con np.select: piu' condizioni ordinate,
# la prima vera vince. Piu' chiaro di if annidati in np.where.
# ------------------------------------------------------------------
condizioni = [df["Qty"] >= 3, df["Qty"].between(1, 2), df["Qty"] == 0]
valori = ["Bulk", "Standard", "Zero"]
df["tipo_ordine"] = np.select(condizioni, valori, default="Altro")
print("\n2) Distribuzione tipo_ordine:")
print(df["tipo_ordine"].value_counts().to_string())

# ------------------------------------------------------------------
# 3. canale_fulfilment: concatenazione di due colonne testuali
# Attenzione al nome 'Sales Channel ' CON spazio finale!
# ------------------------------------------------------------------
df["canale_fulfilment"] = df["Fulfilment"] + " - " + df["Sales Channel "]
print("\n3) Distribuzione canale_fulfilment:")
print(df["canale_fulfilment"].value_counts().to_string())

# ------------------------------------------------------------------
# 4. prezzo_unita_categoria: prezzo per unita' normalizzato sulla
# media della propria categoria.
# groupby().transform('mean') calcola la media PER GRUPPO ma
# restituisce una Series allineata riga per riga al DataFrame:
# e' questo che permette la divisione diretta.
# Valore 1.0 = prezzo nella media della categoria; 1.5 = 50% sopra.
# ------------------------------------------------------------------
media_cat = df.groupby("Category")["prezzo_per_unita"].transform("mean")
df["prezzo_unita_categoria"] = df["prezzo_per_unita"] / media_cat
print("\n4) prezzo_unita_categoria (statistiche):")
print(df["prezzo_unita_categoria"].describe().round(3).to_string())
print("\nEsempio (prime 5 righe con categoria):")
cols = ["Category", "prezzo_per_unita", "prezzo_unita_categoria"]
print(df[cols].head(5).to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Distribuzione stagioni:
# stagione
# Primavera    91278
# Estate       37697
# 
# 2) Distribuzione tipo_ordine:
# tipo_ordine
# Standard    116121
# Zero         12807
# Bulk            47
# 
# 3) Distribuzione canale_fulfilment:
# canale_fulfilment
# Amazon - Amazon.in      89574
# Merchant - Amazon.in    39277
# Amazon - Non-Amazon       124
# 
# 4) prezzo_unita_categoria (statistiche):
# count    116044.000
# mean          1.000
# std           0.317
# min           0.000
# 25%           0.804
# 50%           0.964
# 75%           1.157
# max           3.119
# 
# Esempio (prime 5 righe con categoria):
#         Category  prezzo_per_unita  prezzo_unita_categoria
# 0            Set               NaN                     NaN
# 1          kurta             406.0                0.892772
# 2          kurta             329.0                0.723453
# 3  Western Dress               NaN                     NaN
# 4            Top             574.0                1.092017
