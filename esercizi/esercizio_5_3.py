"""
Esercizio 5.3 - GroupBy Multi-Livello
Difficoltà: ***
Teoria: vedi teoria/teoria_5_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# Prerequisito: colonna mese (esercizio 4.1)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month

# ------------------------------------------------------------------
# 1. Aggregazione per Category E ship-state
# groupby con lista di colonne -> indice MultiIndex (2 livelli).
# reset_index() lo appiattisce in colonne normali.
# ------------------------------------------------------------------
rep1 = df.groupby(["Category", "ship-state"]).agg(
    totale_vendite=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
    prezzo_medio=("Amount", "mean"),
).round(2).reset_index()
print("1) Report Category x ship-state (top 10 per vendite):")
print(rep1.sort_values("totale_vendite", ascending=False).head(10).to_string(index=False))

# ------------------------------------------------------------------
# 2. Aggregazione per mese E Category
# ------------------------------------------------------------------
rep2 = df.groupby(["mese", "Category"]).agg(
    totale_vendite=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
).round(2).reset_index()
print("\n2) Report mese x Category (prime 12 righe):")
print(rep2.head(12).to_string(index=False))

# ------------------------------------------------------------------
# 3. Combinazione mese-categoria con fatturato massimo
# idxmax() sull'indice del DataFrame ordinato, oppure piu' semplice:
# sort_values + iloc[0].
# ------------------------------------------------------------------
top = rep2.sort_values("totale_vendite", ascending=False).iloc[0]
print("\n3) Combinazione mese-categoria con fatturato massimo:")
print("   Mese {} - {} -> {:,.0f} INR su {} ordini".format(
    int(top["mese"]), top["Category"], top["totale_vendite"], int(top["n_ordini"])))

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Report Category x ship-state (top 10 per vendite):
# Category    ship-state  totale_vendite  n_ordini  prezzo_medio
#      Set   MAHARASHTRA      6273304.71      8189        813.03
#      Set     KARNATAKA      4975448.28      6443        817.93
#      Set UTTAR PRADESH      4086169.68      5153        853.42
#    kurta   MAHARASHTRA      3597726.02      8447        453.51
#      Set     TELANGANA      3055149.54      3869        839.79
#    kurta     KARNATAKA      2895573.93      6775        452.79
#      Set    TAMIL NADU      2625648.29      3391        814.66
#    kurta    TAMIL NADU      2442159.34      5821        448.68
#      Set         DELHI      2372061.67      3090        820.78
#    kurta     TELANGANA      2071949.75      4779        462.80
# 
# 2) Report mese x Category (prime 12 righe):
#  mese      Category  totale_vendite  n_ordini
#     3        Blouse          280.00         1
#     3  Ethnic Dress         1099.00         1
#     3           Set        53884.00        75
#     3           Top         4511.00         9
#     3 Western Dress         7653.28         9
#     3         kurta        34256.57        76
#     4        Blouse       195583.21       418
#     4        Bottom        63308.45       180
#     4  Ethnic Dress       250666.65       351
#     4         Saree        55655.24        75
#     4           Set     15506675.56     20204
#     4           Top      1821893.22      3928
# 
# 3) Combinazione mese-categoria con fatturato massimo:
#    Mese 4 - Set -> 15,506,676 INR su 20204 ordini
