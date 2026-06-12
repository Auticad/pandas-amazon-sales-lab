"""
Esercizio 1.1 - Caricamento e Prima Esplorazione
Difficoltà: *
Dataset: Amazon Sale Report.csv
Teoria: vedi teoria/teoria_1_1.md
"""

from pathlib import Path
import pandas as pd

# Percorso del CSV: stesso file ovunque venga lanciato lo script,
# perché lo risolviamo rispetto alla posizione del file .py
CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"

# low_memory=False: il file è grande (~69 MB) e alcune colonne hanno tipi
# misti; senza questo parametro pandas emette un DtypeWarning perché
# inferisce i tipi a blocchi invece che sull'intera colonna.
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Quante righe e colonne contiene il dataset?
# df.shape restituisce una tupla (righe, colonne)
# ------------------------------------------------------------------
print("1) Dimensioni (righe, colonne):", df.shape)

# ------------------------------------------------------------------
# 2. Quali sono i nomi delle colonne?
# df.columns è un Index; con .tolist() lo trasformiamo in lista leggibile.
# Nota: 'Sales Channel ' contiene uno spazio finale -> insidia classica!
# ------------------------------------------------------------------
print("\n2) Nomi delle colonne:")
print(df.columns.tolist())

# ------------------------------------------------------------------
# 3. Visualizza le prime 10 righe
# head(n) mostra le prime n righe; selezioniamo poche colonne chiave
# per non rendere illeggibile la stampa (24 colonne sono troppe a video).
# ------------------------------------------------------------------
colonne_chiave = ["Order ID", "Date", "Status", "Category", "Qty", "Amount", "ship-state"]
print("\n3) Prime 10 righe (colonne principali):")
print(df[colonne_chiave].head(10).to_string())

# ------------------------------------------------------------------
# 4. Tipi di dati delle colonne principali
# .dtypes restituisce il tipo NumPy/pandas di ogni colonna:
#  - object  = stringhe (o tipi misti)
#  - int64   = interi
#  - float64 = decimali (anche colonne intere con NaN diventano float!)
# ------------------------------------------------------------------
print("\n4) Tipi di dati delle colonne principali:")
print(df[["Order ID", "Date", "Amount", "Qty"]].dtypes)

# info() riassume tutto: righe, colonne, non-null count, dtype, memoria
print("\nRiepilogo df.info():")
df.info(memory_usage="deep")

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Dimensioni (righe, colonne): (128975, 24)
# 
# 2) Nomi delle colonne:
# ['index', 'Order ID', 'Date', 'Status', 'Fulfilment', 'Sales Channel ', 'ship-service-level', 'Style', 'SKU', 'Category', 'Size', 'ASIN', 'Courier Status', 'Qty', 'currency', 'Amount', 'ship-city', 'ship-state', 'ship-postal-code', 'ship-country', 'promotion-ids', 'B2B', 'fulfilled-by', 'Unnamed: 22']
# 
# 3) Prime 10 righe (colonne principali):
#               Order ID      Date                        Status       Category  Qty  Amount     ship-state
# 0  405-8078784-5731545  04-30-22                     Cancelled            Set    0  647.62    MAHARASHTRA
# 1  171-9198151-1101146  04-30-22  Shipped - Delivered to Buyer          kurta    1  406.00      KARNATAKA
# 2  404-0687676-7273146  04-30-22                       Shipped          kurta    1  329.00    MAHARASHTRA
# 3  403-9615377-8133951  04-30-22                     Cancelled  Western Dress    0  753.33     PUDUCHERRY
# 4  407-1069790-7240320  04-30-22                       Shipped            Top    1  574.00     TAMIL NADU
# 5  404-1490984-4578765  04-30-22                       Shipped            Set    1  824.00  UTTAR PRADESH
# 6  408-5748499-6859555  04-30-22                       Shipped            Set    1  653.00     CHANDIGARH
# 7  406-7807733-3785945  04-30-22  Shipped - Delivered to Buyer          kurta    1  399.00      TELANGANA
# 8  407-5443024-5233168  04-30-22                     Cancelled            Set    0     NaN      TELANGANA
# 9  402-4393761-0311520  04-30-22                       Shipped          kurta    1  363.00     TAMIL NADU
# 
# 4) Tipi di dati delle colonne principali:
# Order ID     object
# Date         object
# Amount      float64
# Qty           int64
# dtype: object
# 
# Riepilogo df.info():
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 128975 entries, 0 to 128974
# Data columns (total 24 columns):
#  #   Column              Non-Null Count   Dtype  
# ---  ------              --------------   -----  
#  0   index               128975 non-null  int64  
#  1   Order ID            128975 non-null  object 
#  2   Date                128975 non-null  object 
#  3   Status              128975 non-null  object 
#  4   Fulfilment          128975 non-null  object 
#  5   Sales Channel       128975 non-null  object 
#  6   ship-service-level  128975 non-null  object 
#  7   Style               128975 non-null  object 
#  8   SKU                 128975 non-null  object 
#  9   Category            128975 non-null  object 
#  10  Size                128975 non-null  object 
#  11  ASIN                128975 non-null  object 
#  12  Courier Status      122103 non-null  object 
#  13  Qty                 128975 non-null  int64  
#  14  currency            121180 non-null  object 
#  15  Amount              121180 non-null  float64
#  16  ship-city           128942 non-null  object 
#  17  ship-state          128942 non-null  object 
#  18  ship-postal-code    128942 non-null  float64
#  19  ship-country        128942 non-null  object 
#  20  promotion-ids       79822 non-null   object 
#  21  B2B                 128975 non-null  bool   
#  22  fulfilled-by        39277 non-null   object 
#  23  Unnamed: 22         79925 non-null   object 
# dtypes: bool(1), float64(2), int64(2), object(19)
# memory usage: 189.9 MB
