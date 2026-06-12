"""
Esercizio 6.3 - Analisi di Performance (cancellazioni)
Difficoltà: ****
Teoria: vedi teoria/teoria_6_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# Flag booleani: media = tasso, somma = conteggio (vedi teoria 5.4)
df["is_cancelled"] = df["Status"].str.contains("Cancelled", na=False)
df["is_shipped"] = df["Status"].str.contains("Shipped", na=False)

# ------------------------------------------------------------------
# 1. Tasso di cancellazione per categoria
# mean() su una colonna booleana = proporzione di True.
# ------------------------------------------------------------------
tasso_cat = (df.groupby("Category").agg(
    n_ordini=("is_cancelled", "size"),
    tasso_cancellazione=("is_cancelled", "mean"),
))
tasso_cat["tasso_cancellazione"] = (tasso_cat["tasso_cancellazione"] * 100).round(2)
tasso_cat = tasso_cat.sort_values("tasso_cancellazione", ascending=False)
print("1) Tasso di cancellazione per categoria (%):")
print(tasso_cat.to_string())

# ------------------------------------------------------------------
# 2. Categoria con tasso piu' alto e piu' basso
# Dupatta ha solo 3 ordini: tasso 0% ma statisticamente irrilevante.
# Consideriamo solo categorie con almeno 100 ordini.
# ------------------------------------------------------------------
solide = tasso_cat[tasso_cat["n_ordini"] >= 100]
print("\n2) Tra le categorie con >= 100 ordini:")
print("   Tasso max: {} ({}%) | Tasso min: {} ({}%)".format(
    solide["tasso_cancellazione"].idxmax(), solide["tasso_cancellazione"].max(),
    solide["tasso_cancellazione"].idxmin(), solide["tasso_cancellazione"].min()))

# ------------------------------------------------------------------
# 3. Relazione tra Amount e probabilita' di cancellazione
# pd.cut() divide Amount in fasce di prezzo; il tasso per fascia
# rivela se gli ordini costosi vengono cancellati piu' spesso.
# observed=True evita categorie vuote nell'output.
# ------------------------------------------------------------------
fasce = [0, 300, 500, 700, 1000, float("inf")]
etichette = ["0-300", "300-500", "500-700", "700-1000", "1000+"]
df["fascia_prezzo"] = pd.cut(df["Amount"], bins=fasce, labels=etichette)

tasso_fascia = df.groupby("fascia_prezzo", observed=True).agg(
    n_ordini=("is_cancelled", "size"),
    tasso_cancellazione=("is_cancelled", "mean"),
)
tasso_fascia["tasso_cancellazione"] = (tasso_fascia["tasso_cancellazione"] * 100).round(2)
print("\n3) Tasso di cancellazione per fascia di prezzo:")
print(tasso_fascia.to_string())
# NB: i 7.795 record con Amount NaN (in gran parte cancellati senza
# importo) sono esclusi dalle fasce -> i tassi per fascia sottostimano
# la cancellazione complessiva. Limite dichiarato dell'analisi.

# ------------------------------------------------------------------
# 4. Per stato: tasso di cancellazione, fatturato perso, fatturato netto
# where(): Amount conta solo se la condizione e' vera, altrimenti 0.
# ------------------------------------------------------------------
df["amount_perso"] = df["Amount"].where(df["is_cancelled"], 0)
df["amount_netto"] = df["Amount"].where(df["is_shipped"], 0)

rep_stato = df.groupby("ship-state").agg(
    n_ordini=("is_cancelled", "size"),
    tasso_cancellazione=("is_cancelled", "mean"),
    fatturato_perso=("amount_perso", "sum"),
    fatturato_effettivo=("amount_netto", "sum"),
).round(2)
rep_stato["tasso_cancellazione"] = (rep_stato["tasso_cancellazione"] * 100).round(2)
print("\n4) Performance per stato (top 10 per fatturato effettivo):")
print(rep_stato.sort_values("fatturato_effettivo", ascending=False).head(10).to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Tasso di cancellazione per categoria (%):
#                n_ordini  tasso_cancellazione
# Category                                    
# Set               50284                14.59
# kurta             49877                14.55
# Western Dress     15500                13.69
# Bottom              440                13.64
# Saree               164                12.80
# Blouse              926                12.53
# Ethnic Dress       1159                12.51
# Top               10622                12.01
# Dupatta               3                 0.00
# 
# 2) Tra le categorie con >= 100 ordini:
#    Tasso max: Set (14.59%) | Tasso min: Top (12.01%)
# 
# 3) Tasso di cancellazione per fascia di prezzo:
#                n_ordini  tasso_cancellazione
# fascia_prezzo                               
# 0-300              1967                16.57
# 300-500           39326                 9.14
# 500-700           32283                 9.63
# 700-1000          31929                 8.41
# 1000+             13332                 7.87
# 
# 4) Performance per stato (top 10 per fatturato effettivo):
#                 n_ordini  tasso_cancellazione  fatturato_perso  fatturato_effettivo
# ship-state                                                                         
# MAHARASHTRA        22260                 13.0       1110764.14           12125325.0
# KARNATAKA          17326                 13.0        831133.37            9563391.0
# TELANGANA          11330                 14.0        626487.65            6229394.0
# UTTAR PRADESH      10638                 15.0        629986.08            6131996.0
# TAMIL NADU         11483                 14.0        561301.11            5905788.0
# DELHI               6782                 13.0        329126.97            3875378.0
# KERALA              6585                 18.0        452906.58            3351171.0
# WEST BENGAL         5963                 15.0        300667.44            3178150.0
# ANDHRA PRADESH      5430                 16.0        337625.72            2855286.0
# HARYANA             4415                 13.0        227818.99            2640262.0
