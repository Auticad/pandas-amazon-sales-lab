"""
Esercizio 4.1 - Conversione Date
Difficoltà: **
Teoria: vedi teoria/teoria_4_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Conversione di Date in datetime
# Il formato e' MM-DD-YY: lo dichiariamo esplicitamente con format=
# per evitare ambiguita' (04-05-22 = 5 aprile o 4 maggio?)
# e per velocizzare il parsing (~10x rispetto all'inferenza).
# errors='coerce' trasforma le date non parsabili in NaT.
# ------------------------------------------------------------------
print("Tipo di Date prima:", df["Date"].dtype)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
print("1) Tipo di Date dopo:", df["Date"].dtype)
print("   Date non parsate (NaT):", df["Date"].isna().sum())
print("   Intervallo: dal {} al {}".format(df["Date"].min().date(), df["Date"].max().date()))

# ------------------------------------------------------------------
# 2-4. Estrazione di componenti con l'accessor .dt
# Disponibile SOLO su colonne datetime: .dt.month, .dt.year,
# .dt.day_name() ecc.
# ------------------------------------------------------------------
df["mese"] = df["Date"].dt.month
df["anno"] = df["Date"].dt.year
df["giorno_settimana"] = df["Date"].dt.day_name()

print("\n2-4) Nuove colonne (prime 5 righe):")
print(df[["Date", "mese", "anno", "giorno_settimana"]].head(5).to_string())

# ------------------------------------------------------------------
# 5. Ordini per mese
# sort_index() ordina per numero di mese (3=marzo ... 6=giugno),
# mantenendo l'ordine cronologico invece di quello per frequenza.
# ------------------------------------------------------------------
print("\n5) Ordini per mese:")
print(df["mese"].value_counts().sort_index().to_string())
# Il dataset copre fine marzo - giugno 2022: il valore basso di
# marzo (mese 3) non e' un calo, e' una copertura parziale del mese.

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# Tipo di Date prima: object
# 1) Tipo di Date dopo: datetime64[ns]
#    Date non parsate (NaT): 0
#    Intervallo: dal 2022-03-31 al 2022-06-29
# 
# 2-4) Nuove colonne (prime 5 righe):
#         Date  mese  anno giorno_settimana
# 0 2022-04-30     4  2022         Saturday
# 1 2022-04-30     4  2022         Saturday
# 2 2022-04-30     4  2022         Saturday
# 3 2022-04-30     4  2022         Saturday
# 4 2022-04-30     4  2022         Saturday
# 
# 5) Ordini per mese:
# mese
# 3      171
# 4    49067
# 5    42040
# 6    37697
