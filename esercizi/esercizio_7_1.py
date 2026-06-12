"""
Esercizio 7.1 - Dashboard Report Completo
Difficoltà: *****
Teoria: vedi teoria/teoria_7_1.md

Report testuale tipo dashboard: executive summary, top performance,
analisi problemi, insight. Tutte le tecniche dei livelli 1-6.
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"

# ------------------------------------------------------------------
# Preparazione: caricamento + feature minime necessarie al report
# ------------------------------------------------------------------
df = pd.read_csv(CSV, low_memory=False)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month
df["is_shipped"] = df["Status"].str.contains("Shipped", na=False)
df["is_cancelled"] = df["Status"].str.contains("Cancelled", na=False)
df["ship-state"] = df["ship-state"].str.upper().str.strip()
p75 = df["Amount"].quantile(0.75)
df["is_premium"] = df["Amount"] > p75


def sezione(titolo):
    """Separatore visivo tra le sezioni del report."""
    print("\n" + "=" * 60)
    print(titolo)
    print("=" * 60)


# ------------------------------------------------------------------
# 1. EXECUTIVE SUMMARY
# ------------------------------------------------------------------
sezione("1. EXECUTIVE SUMMARY")
fatturato_tot = df["Amount"].sum()
n_ordini = df["Order ID"].nunique()
tasso_completamento = df["is_shipped"].mean() * 100
media_ordine = df["Amount"].mean()
print(f"Fatturato totale:        {fatturato_tot:>15,.0f} INR")
print(f"Ordini unici:            {n_ordini:>15,}")
print(f"Righe (articoli):        {len(df):>15,}")
print(f"Tasso completamento:     {tasso_completamento:>14.1f}% (righe shipped)")
print(f"Importo medio per riga:  {media_ordine:>15,.2f} INR")
print(f"Periodo: {df['Date'].min().date()} -> {df['Date'].max().date()}")

# ------------------------------------------------------------------
# 2. TOP PERFORMANCE
# ------------------------------------------------------------------
sezione("2. TOP PERFORMANCE")
print("\nTop 10 categorie per fatturato (INR):")
print(df.groupby("Category")["Amount"].sum()
        .sort_values(ascending=False).head(10).round(0).to_string())

print("\nTop 10 stati per fatturato (INR):")
print(df.groupby("ship-state")["Amount"].sum()
        .sort_values(ascending=False).head(10).round(0).to_string())

print("\nFatturato per mese (NB: marzo e giugno parziali):")
print(df.groupby("mese")["Amount"].sum().round(0).to_string())

print("\nTop 5 combinazioni categoria-stato:")
print(df.groupby(["Category", "ship-state"])["Amount"].sum()
        .sort_values(ascending=False).head(5).round(0).to_string())

# ------------------------------------------------------------------
# 3. ANALISI PROBLEMI
# ------------------------------------------------------------------
sezione("3. ANALISI PROBLEMI")
print("\nTasso di cancellazione per categoria (%, solo cat. con >=100 ordini):")
canc = df.groupby("Category").agg(n=("is_cancelled", "size"),
                                  tasso=("is_cancelled", "mean"))
canc = canc[canc["n"] >= 100]
print((canc["tasso"] * 100).round(2).sort_values(ascending=False).to_string())

print("\nTop 5 stati per ordini cancellati (assoluti):")
print(df[df["is_cancelled"]].groupby("ship-state").size()
        .sort_values(ascending=False).head(5).to_string())

print("\nOutlier di prezzo (>3 std) per categoria:")
media_a, std_a = df["Amount"].mean(), df["Amount"].std()
outlier = df[df["Amount"] > media_a + 3 * std_a]
print(outlier.groupby("Category").size().sort_values(ascending=False).to_string())

# ------------------------------------------------------------------
# 4. INSIGHTS
# ------------------------------------------------------------------
sezione("4. INSIGHTS")
mesi_pieni = df[df["mese"].isin([4, 5, 6])]
trend = mesi_pieni.groupby("mese")["Amount"].sum()
var_pct = (trend.pct_change() * 100).round(1)
print("\nTrend fatturato (mesi pieni apr-giu):")
for mese, val in trend.items():
    extra = f" ({var_pct[mese]:+.1f}%)" if pd.notna(var_pct[mese]) else ""
    print(f"  mese {mese}: {val:,.0f} INR{extra}")
print("  -> trend DECRESCENTE: calo di volume, prezzo medio stabile")

print("\nGeografia premium: % ordini premium nei top 5 stati per fatturato:")
top5_stati = df.groupby("ship-state")["Amount"].sum().nlargest(5).index
prem = df[df["ship-state"].isin(top5_stati)].groupby("ship-state")["is_premium"].mean()
print((prem * 100).round(1).sort_values(ascending=False).to_string())

print("\nCorrelazione Amount-Qty: {:.3f} (quasi nulla: ordini quasi sempre Qty=1)".format(
    df["Amount"].corr(df["Qty"])))
print("\nQuota fatturato delle 2 categorie principali: {:.1f}%".format(
    df.groupby("Category")["Amount"].sum().nlargest(2).sum() / fatturato_tot * 100))

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 
# ============================================================
# 1. EXECUTIVE SUMMARY
# ============================================================
# Fatturato totale:             78,592,678 INR
# Ordini unici:                    120,378
# Righe (articoli):                128,975
# Tasso completamento:               85.1% (righe shipped)
# Importo medio per riga:           648.56 INR
# Periodo: 2022-03-31 -> 2022-06-29
# 
# ============================================================
# 2. TOP PERFORMANCE
# ============================================================
# 
# Top 10 categorie per fatturato (INR):
# Category
# Set              39204124.0
# kurta            21299547.0
# Western Dress    11216073.0
# Top               5347792.0
# Ethnic Dress       791218.0
# Blouse             458408.0
# Bottom             150668.0
# Saree              123934.0
# Dupatta               915.0
# 
# Top 10 stati per fatturato (INR):
# ship-state
# MAHARASHTRA       13335534.0
# KARNATAKA         10481114.0
# TELANGANA          6916616.0
# UTTAR PRADESH      6816642.0
# TAMIL NADU         6515650.0
# DELHI              4346412.0
# KERALA             3830228.0
# WEST BENGAL        3507880.0
# ANDHRA PRADESH     3219832.0
# HARYANA            2882093.0
# 
# Fatturato per mese (NB: marzo e giugno parziali):
# mese
# 3      101684.0
# 4    28838708.0
# 5    26226477.0
# 6    23425809.0
# 
# Top 5 combinazioni categoria-stato:
# Category  ship-state   
# Set       MAHARASHTRA      6273305.0
#           KARNATAKA        4975448.0
#           UTTAR PRADESH    4086170.0
# kurta     MAHARASHTRA      3597726.0
# Set       TELANGANA        3055150.0
# 
# ============================================================
# 3. ANALISI PROBLEMI
# ============================================================
# 
# Tasso di cancellazione per categoria (%, solo cat. con >=100 ordini):
# Category
# Set              14.59
# kurta            14.55
# Western Dress    13.69
# Bottom           13.64
# Saree            12.80
# Blouse           12.53
# Ethnic Dress     12.51
# Top              12.01
# 
# Top 5 stati per ordini cancellati (assoluti):
# ship-state
# MAHARASHTRA      2966
# KARNATAKA        2245
# TELANGANA        1634
# UTTAR PRADESH    1604
# TAMIL NADU       1594
# 
# Outlier di prezzo (>3 std) per categoria:
# Category
# Set              740
# Western Dress     21
# kurta             16
# Top                5
# Saree              2
# 
# ============================================================
# 4. INSIGHTS
# ============================================================
# 
# Trend fatturato (mesi pieni apr-giu):
#   mese 4: 28,838,708 INR
#   mese 5: 26,226,477 INR (-9.1%)
#   mese 6: 23,425,809 INR (-10.7%)
#   -> trend DECRESCENTE: calo di volume, prezzo medio stabile
# 
# Geografia premium: % ordini premium nei top 5 stati per fatturato:
# ship-state
# UTTAR PRADESH    27.5
# TELANGANA        23.2
# KARNATAKA        21.5
# MAHARASHTRA      20.4
# TAMIL NADU       17.7
# 
# Correlazione Amount-Qty: 0.067 (quasi nulla: ordini quasi sempre Qty=1)
# 
# Quota fatturato delle 2 categorie principali: 77.0%
