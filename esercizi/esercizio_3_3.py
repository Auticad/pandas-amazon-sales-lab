"""
Esercizio 3.3 - Identificazione e Gestione Outlier
Difficoltà: ***
Teoria: vedi teoria/teoria_3_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Media e deviazione standard di Amount (NaN esclusi di default)
# ------------------------------------------------------------------
media = df["Amount"].mean()
std = df["Amount"].std()
print("1) Amount -> media: {:.2f} | dev. standard: {:.2f}".format(media, std))

# ------------------------------------------------------------------
# 2. Outlier con il metodo delle 3 deviazioni standard
# Soglie: media +/- 3*std. Sotto ipotesi di normalita', oltre le
# 3 sigma cade solo lo 0.27% dei dati.
# ------------------------------------------------------------------
soglia_sup = media + 3 * std
soglia_inf = media - 3 * std
print("2) Soglie -> inferiore: {:.2f} | superiore: {:.2f}".format(soglia_inf, soglia_sup))
# La soglia inferiore e' negativa: nessun outlier "basso" possibile,
# dato che Amount >= 0. Conta solo la coda destra.

outlier = df[(df["Amount"] > soglia_sup) | (df["Amount"] < soglia_inf)]

# ------------------------------------------------------------------
# 3. Quanti outlier e quale percentuale
# Percentuale calcolata sui valori NON nulli di Amount, che e' la
# popolazione su cui media e std sono state stimate.
# ------------------------------------------------------------------
n_validi = df["Amount"].notna().sum()
print("3) Outlier: {} | percentuale sui {} Amount validi: {:.2f}%".format(
    len(outlier), n_validi, len(outlier) / n_validi * 100))

# ------------------------------------------------------------------
# 4. Primi 10 outlier (ordinati per importo decrescente)
# ------------------------------------------------------------------
print("\n4) Primi 10 outlier per Amount:")
cols = ["Order ID", "Date", "Status", "Category", "Qty", "Amount", "ship-state"]
print(outlier.sort_values("Amount", ascending=False)[cols].head(10).to_string())

# ------------------------------------------------------------------
# 5. (Opzionale) DataFrame senza outlier estremi
# Manteniamo anche i NaN di Amount: rimuovere gli outlier non deve
# diventare un dropna involontario. ~maschera con fillna(False).
# ------------------------------------------------------------------
maschera_outlier = (df["Amount"] > soglia_sup) | (df["Amount"] < soglia_inf)
df_pulito = df[~maschera_outlier].copy()
print("\n5) Righe prima: {} | dopo rimozione outlier: {} (rimosse {})".format(
    len(df), len(df_pulito), len(df) - len(df_pulito)))
print("   Nuovo max di Amount: {:.2f}".format(df_pulito["Amount"].max()))

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Amount -> media: 648.56 | dev. standard: 281.21
# 2) Soglie -> inferiore: -195.07 | superiore: 1492.20
# 3) Outlier: 784 | percentuale sui 121180 Amount validi: 0.65%
# 
# 4) Primi 10 outlier per Amount:
#                    Order ID      Date                        Status       Category  Qty   Amount      ship-state
# 42039   402-5239558-4281957  04-05-22                       Shipped            Set    8  5584.00  ANDHRA PRADESH
# 11160   403-4106553-1691525  04-23-22  Shipped - Delivered to Buyer            Set    5  5495.00          PUNJAB
# 24494   407-3483041-9133135  04-16-22                     Cancelled            Set    0  4235.72       RAJASTHAN
# 89150   406-7195963-2374765  05-02-22                       Shipped            Set    4  3036.00   UTTAR PRADESH
# 121225  404-4712917-7300332  06-06-22                       Shipped            Set    2  2894.00     MAHARASHTRA
# 28814   408-9885439-6698733  04-13-22                       Shipped            Set    2  2864.00       KARNATAKA
# 39944   408-3363121-6123562  04-06-22  Shipped - Delivered to Buyer  Western Dress    4  2860.00   UTTAR PRADESH
# 79899   405-6877720-7865168  05-07-22  Shipped - Returned to Seller          kurta    4  2796.00         HARYANA
# 63974   408-9361250-7029128  05-19-22                       Shipped            Set    2  2698.00     WEST BENGAL
# 75760   402-9141667-1791537  05-10-22                     Cancelled            Set    2  2676.00      TAMIL NADU
# 
# 5) Righe prima: 128975 | dopo rimozione outlier: 128191 (rimosse 784)
#    Nuovo max di Amount: 1488.00
