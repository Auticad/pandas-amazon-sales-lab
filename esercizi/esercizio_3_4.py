"""
Esercizio 3.4 - Errori Logici
Difficoltà: ***
Teoria: vedi teoria/teoria_3_4.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)
print("Righe iniziali:", len(df))

# ------------------------------------------------------------------
# 1. Qty = 0 ma Amount > 0: inconsistenza logica
# Nota di dominio: in questo dataset Qty=0 corrisponde quasi sempre
# a ordini cancellati che pero' riportano l'importo originale.
# ------------------------------------------------------------------
err_qty0 = (df["Qty"] == 0) & (df["Amount"] > 0)
print("\n1) Record con Qty=0 e Amount>0:", err_qty0.sum())
print("   Status di questi record (top 3):")
print(df.loc[err_qty0, "Status"].value_counts().head(3).to_string())

# ------------------------------------------------------------------
# 2. Amount < 0: impossibile per un importo di vendita
# ------------------------------------------------------------------
err_amount_neg = df["Amount"] < 0
print("\n2) Record con Amount < 0:", err_amount_neg.sum())

# ------------------------------------------------------------------
# 3. Qty < 0: impossibile per una quantita'
# ------------------------------------------------------------------
err_qty_neg = df["Qty"] < 0
print("3) Record con Qty < 0:", err_qty_neg.sum())

# ------------------------------------------------------------------
# 4. Rimozione dei record con errori logici
# Le tre maschere si uniscono in OR: basta un errore per scartare.
# df[~errori] tiene solo le righe pulite.
# ------------------------------------------------------------------
errori = err_qty0 | err_amount_neg | err_qty_neg
df_pulito = df[~errori].copy()
print("\n4) Righe rimosse: {} | Righe rimanenti: {}".format(
    errori.sum(), len(df_pulito)))

# ------------------------------------------------------------------
# 5. Report di rimozione per tipo di errore
# Attenzione: i conteggi per tipo possono sovrapporsi (una riga puo'
# avere piu' errori), quindi la somma per tipo puo' superare il totale.
# ------------------------------------------------------------------
report = pd.DataFrame({
    "tipo_errore": ["Qty=0 con Amount>0", "Amount negativo", "Qty negativa", "TOTALE righe rimosse (unione)"],
    "n_record": [err_qty0.sum(), err_amount_neg.sum(), err_qty_neg.sum(), errori.sum()],
})
print("\n5) Report rimozioni:")
print(report.to_string(index=False))

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# Righe iniziali: 128975
# 
# 1) Record con Qty=0 e Amount>0: 5136
#    Status di questi record (top 3):
# Status
# Cancelled    5136
# 
# 2) Record con Amount < 0: 0
# 3) Record con Qty < 0: 0
# 
# 4) Righe rimosse: 5136 | Righe rimanenti: 123839
# 
# 5) Report rimozioni:
#                   tipo_errore  n_record
#            Qty=0 con Amount>0      5136
#               Amount negativo         0
#                  Qty negativa         0
# TOTALE righe rimosse (unione)      5136
