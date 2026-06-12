"""
Esercizio 3.1 - Filtri Base
Difficoltà: **
Teoria: vedi teoria/teoria_3_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Ordini con Status che CONTIENE "Shipped"
# str.contains() fa match parziale: cattura 'Shipped',
# 'Shipped - Delivered to Buyer', ecc. (vedi esercizio 1.3).
# na=False: i NaN diventerebbero NaN nella maschera -> errore;
# cosi' vengono trattati come "non corrisponde".
# ------------------------------------------------------------------
spediti = df[df["Status"].str.contains("Shipped", na=False)]
print("1) Ordini con Status contenente 'Shipped':", len(spediti))

# ------------------------------------------------------------------
# 2. Ordini con Amount > 1000 INR
# Confronto su Series -> maschera booleana -> indicizzazione.
# I NaN risultano False nel confronto: esclusi automaticamente.
# ------------------------------------------------------------------
oltre_1000 = df[df["Amount"] > 1000]
print("2) Ordini con Amount > 1000 INR:", len(oltre_1000))

# ------------------------------------------------------------------
# 3. Ordini in MAHARASHTRA con Amount > 500
# Due condizioni combinate con & (AND); ogni condizione tra parentesi
# perche' & ha precedenza piu' alta dei confronti.
# ------------------------------------------------------------------
maha_500 = df[(df["ship-state"] == "MAHARASHTRA") & (df["Amount"] > 500)]
print("3) Ordini in MAHARASHTRA con Amount > 500:", len(maha_500))
print("   Esempio (prime 3 righe):")
print(maha_500[["Order ID", "Status", "Category", "Amount", "ship-city"]].head(3).to_string())

# ------------------------------------------------------------------
# 4. Ordini cancellati: qui serve l'uguaglianza ESATTA, perche'
# 'Cancelled' e' un valore preciso di Status.
# ------------------------------------------------------------------
cancellati = df[df["Status"] == "Cancelled"]
print("4) Ordini cancellati:", len(cancellati))

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# 1) Ordini con Status contenente 'Shipped': 109696
# 2) Ordini con Amount > 1000 INR: 13332
# 3) Ordini in MAHARASHTRA con Amount > 500: 13189
#    Esempio (prime 3 righe):
#                Order ID                        Status Category  Amount ship-city
# 0   405-8078784-5731545                     Cancelled      Set  647.62    MUMBAI
# 13  408-7955685-3083534                       Shipped      Set  657.00    MUMBAI
# 14  408-1298370-1920302  Shipped - Delivered to Buyer      Set  771.00    MUMBAI
# 4) Ordini cancellati: 18332
