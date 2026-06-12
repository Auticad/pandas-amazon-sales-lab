"""
Esercizio 2.2 - Strategie di Gestione Missing Values
Difficoltà: **
Teoria: vedi teoria/teoria_2_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

print("Righe iniziali:", len(df))
print("Missing iniziali -> Order ID: {} | Amount: {} | Qty: {}".format(
    df["Order ID"].isna().sum(), df["Amount"].isna().sum(), df["Qty"].isna().sum()))

# ------------------------------------------------------------------
# 1. Rimuovi i record senza Order ID (colonna critica)
# dropna(subset=[...]) elimina solo le righe con NaN in quelle colonne.
# In questo dataset Order ID non ha missing: l'operazione rimuove 0
# righe, ma in una pipeline difensiva il controllo va fatto comunque.
# ------------------------------------------------------------------
prima = len(df)
df = df.dropna(subset=["Order ID"])
print("\n1) Righe rimosse per Order ID mancante:", prima - len(df))

# ------------------------------------------------------------------
# 2. Status = Cancelled e Amount mancante -> Amount = 0
# df.loc[maschera, colonna] = valore: assegnazione condizionale.
# Logica di business: un ordine cancellato senza importo fatturato
# vale 0, non "sconosciuto".
# ------------------------------------------------------------------
maschera = (df["Status"] == "Cancelled") & (df["Amount"].isna())
print("\n2) Cancellati con Amount mancante:", maschera.sum())
df.loc[maschera, "Amount"] = 0

# ------------------------------------------------------------------
# 3. Qty mancante -> 0
# Qui Qty non ha NaN (e' int64), ma fillna() e' comunque la via giusta:
# se non c'e' nulla da riempire, non fa nulla.
# ------------------------------------------------------------------
df["Qty"] = df["Qty"].fillna(0)
print("3) Qty mancanti dopo fillna:", df["Qty"].isna().sum())

# ------------------------------------------------------------------
# 4. Verifica finale sulle colonne chiave
# I missing residui in Amount sono ordini NON cancellati senza importo
# (per lo piu' resi/sostituzioni): li lasciamo NaN perche' imputare 0
# falserebbe il fatturato.
# ------------------------------------------------------------------
print("\n4) Missing residui nelle colonne chiave:")
print(df[["Order ID", "Amount", "Qty"]].isna().sum().to_string())
print("\nDettaglio: Status dei record con Amount ancora NaN:")
print(df.loc[df["Amount"].isna(), "Status"].value_counts().to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# Righe iniziali: 128975
# Missing iniziali -> Order ID: 0 | Amount: 7795 | Qty: 0
# 
# 1) Righe rimosse per Order ID mancante: 0
# 
# 2) Cancellati con Amount mancante: 7566
# 3) Qty mancanti dopo fillna: 0
# 
# 4) Missing residui nelle colonne chiave:
# Order ID      0
# Amount      229
# Qty           0
# 
# Dettaglio: Status dei record con Amount ancora NaN:
# Status
# Shipped                         208
# Shipped - Delivered to Buyer      8
# Shipping                          8
# Shipped - Returned to Seller      3
# Pending                           2
