"""
Esercizio 2.3 - Analisi Missing Values per Categoria
Difficoltà: **
Teoria: vedi teoria/teoria_2_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Missing di Amount raggruppati per Category
# groupby('Category')['Amount'] crea un gruppo per categoria;
# apply() esegue la funzione (qui: conteggio dei NaN) su ogni gruppo.
# ------------------------------------------------------------------
missing_per_cat = df.groupby("Category")["Amount"].apply(lambda x: x.isna().sum())
print("1) Amount mancanti per categoria:")
print(missing_per_cat.sort_values(ascending=False).to_string())

# ------------------------------------------------------------------
# 2. Categoria con piu' missing in Amount
# idxmax() restituisce l'ETICHETTA (la categoria) del valore massimo,
# max() il valore stesso.
# ------------------------------------------------------------------
print("\n2) Categoria con piu' missing: {} ({} mancanti)".format(
    missing_per_cat.idxmax(), missing_per_cat.max()))

# ------------------------------------------------------------------
# 3. Tabella riassuntiva: ordini, missing, percentuale per categoria
# agg() con tuple (nome_colonna, funzione) crea piu' metriche in un
# solo passaggio. 'size' conta TUTTE le righe del gruppo (NaN inclusi),
# a differenza di 'count' che esclude i NaN.
# ------------------------------------------------------------------
report = df.groupby("Category").agg(
    n_ordini=("Amount", "size"),
    n_missing=("Amount", lambda x: x.isna().sum()),
)
report["pct_missing"] = (report["n_missing"] / report["n_ordini"] * 100).round(2)
report = report.sort_values("pct_missing", ascending=False)
print("\n3) Report missing per categoria:")
print(report.to_string())

# Lettura del risultato: la % di missing e' simile tra le categorie
# principali (~6%), segno che il fenomeno dipende dallo Status
# (cancellazioni) e non dalla categoria di prodotto.

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Amount mancanti per categoria:
# Category
# Set              3242
# kurta            3160
# Western Dress     796
# Top               457
# Ethnic Dress       66
# Blouse             45
# Bottom             20
# Saree               9
# Dupatta             0
# 
# 2) Categoria con piu' missing: Set (3242 mancanti)
# 
# 3) Report missing per categoria:
#                n_ordini  n_missing  pct_missing
# Category                                       
# Set               50284       3242         6.45
# kurta             49877       3160         6.34
# Ethnic Dress       1159         66         5.69
# Saree               164          9         5.49
# Western Dress     15500        796         5.14
# Blouse              926         45         4.86
# Bottom              440         20         4.55
# Top               10622        457         4.30
# Dupatta               3          0         0.00
