"""
Esercizio 6.4 - Analisi Cross-Dimensionale
Difficoltà: *****
Teoria: vedi teoria/teoria_6_4.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month
df["is_cancelled"] = df["Status"].str.contains("Cancelled", na=False)

# ------------------------------------------------------------------
# 1. Pivot: fatturato per Category (righe) x mese (colonne)
# pivot_table = groupby + reshape in un colpo solo.
# fill_value=0 al posto dei NaN per le combinazioni assenti.
# ------------------------------------------------------------------
pivot = pd.pivot_table(df, values="Amount", index="Category",
                       columns="mese", aggfunc="sum", fill_value=0).round(0)
print("1) Fatturato per categoria x mese:")
print(pivot.to_string())

# ------------------------------------------------------------------
# 2. Tabella di contingenza: Status x Category
# crosstab conta le occorrenze di ogni combinazione.
# Raggruppiamo gli Status in macro-classi per leggibilita'.
# ------------------------------------------------------------------
df["macro_status"] = df["Status"].str.extract(r"^(Cancelled|Shipped|Pending|Shipping)")[0]
ct = pd.crosstab(df["macro_status"], df["Category"])
print("\n2) Contingenza macro-Status x Category:")
print(ct.to_string())

# ------------------------------------------------------------------
# 3. Correlazioni
# a) Amount vs Qty a livello di riga
# b) prezzo medio vs tasso di cancellazione a livello di categoria
# c) fatturato mensile vs n. ordini mensile
# corr() di default usa Pearson (relazione lineare).
# ------------------------------------------------------------------
print("\n3a) Correlazione Amount-Qty (riga per riga): {:.4f}".format(
    df["Amount"].corr(df["Qty"])))

per_cat = df.groupby("Category").agg(
    prezzo_medio=("Amount", "mean"),
    tasso_canc=("is_cancelled", "mean"),
    n=("Amount", "size"),
)
per_cat_solide = per_cat[per_cat["n"] >= 100]   # niente Dupatta/Saree minuscole
print("3b) Correlazione prezzo medio - tasso cancellazione (per categoria, n>=100): {:.4f}".format(
    per_cat_solide["prezzo_medio"].corr(per_cat_solide["tasso_canc"])))
print("    (ATTENZIONE: calcolata su {} categorie -> indicativa, non conclusiva)".format(
    len(per_cat_solide)))

mensile = df.groupby("mese").agg(fatturato=("Amount", "sum"),
                                 n_ordini=("Order ID", "size"))
print("3c) Correlazione fatturato mensile - ordini mensili: {:.4f}".format(
    mensile["fatturato"].corr(mensile["n_ordini"])))
print("    (4 soli punti: numericamente alta, statisticamente quasi vuota)")

# ------------------------------------------------------------------
# 4. Pattern: quota di mercato delle categorie mese per mese
# normalize='columns' su crosstab pesato -> composizione % del
# fatturato di ogni mese. Se le quote sono stabili, niente
# stagionalita' di categoria nel trimestre osservato.
# ------------------------------------------------------------------
quota = pd.crosstab(df["Category"], df["mese"], values=df["Amount"],
                    aggfunc="sum", normalize="columns").mul(100).round(1)
print("\n4) Quota % del fatturato mensile per categoria:")
print(quota.to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Fatturato per categoria x mese:
# mese                 3           4           5           6
# Category                                                  
# Blouse           280.0    195583.0    159795.0    102750.0
# Bottom             0.0     63308.0     50867.0     36493.0
# Dupatta            0.0         0.0         0.0       915.0
# Ethnic Dress    1099.0    250667.0    293092.0    246360.0
# Saree              0.0     55655.0     41537.0     26742.0
# Set            53884.0  15506676.0  12643698.0  10999866.0
# Top             4511.0   1821893.0   1995607.0   1525781.0
# Western Dress   7653.0   2927781.0   4381304.0   3899334.0
# kurta          34257.0   8017145.0   6660577.0   6587568.0
# 
# 2) Contingenza macro-Status x Category:
# Category      Blouse  Bottom  Dupatta  Ethnic Dress  Saree    Set   Top  Western Dress  kurta
# macro_status                                                                                 
# Cancelled        116      60        0           145     21   7337  1276           2122   7255
# Pending            4       3        0             7      0    360    74            171    320
# Shipped          806     377        3          1007    143  42581  9271          13207  42301
# Shipping           0       0        0             0      0      6     1              0      1
# 
# 3a) Correlazione Amount-Qty (riga per riga): 0.0669
# 3b) Correlazione prezzo medio - tasso cancellazione (per categoria, n>=100): 0.0545
#     (ATTENZIONE: calcolata su 8 categorie -> indicativa, non conclusiva)
# 3c) Correlazione fatturato mensile - ordini mensili: 0.9984
#     (4 soli punti: numericamente alta, statisticamente quasi vuota)
# 
# 4) Quota % del fatturato mensile per categoria:
# mese              3     4     5     6
# Category                             
# Blouse          0.3   0.7   0.6   0.4
# Bottom          0.0   0.2   0.2   0.2
# Dupatta         0.0   0.0   0.0   0.0
# Ethnic Dress    1.1   0.9   1.1   1.1
# Saree           0.0   0.2   0.2   0.1
# Set            53.0  53.8  48.2  47.0
# Top             4.4   6.3   7.6   6.5
# Western Dress   7.5  10.2  16.7  16.6
# kurta          33.7  27.8  25.4  28.1
