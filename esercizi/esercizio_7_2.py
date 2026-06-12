"""
Esercizio 7.2 - Pulizia Completa e Validazione
Difficoltà: *****
Teoria: vedi teoria/teoria_7_2.md

Pipeline modulare di pulizia dati: ogni passo e' una funzione che
riceve un DataFrame, lo trasforma e registra cosa ha fatto nel log.
La funzione finale restituisce (df_pulito, report, statistiche).
"""

from pathlib import Path
import numpy as np
import pandas as pd

CSV = Path(__file__).parent.parent / "datasets" / "Amazon Sale Report.csv"


def pulisci_dataset(percorso_csv):
    """Pipeline completa di pulizia del dataset Amazon Sale Report.

    Restituisce:
        df       : DataFrame pulito
        report   : lista di stringhe con le operazioni eseguite
        stats    : dict con statistiche prima/dopo
    """
    report = []

    # --- 1. Caricamento ------------------------------------------------
    df = pd.read_csv(percorso_csv, low_memory=False)
    stats_prima = {
        "righe": len(df),
        "colonne": df.shape[1],
        "missing_totali": int(df.isna().sum().sum()),
        "fatturato": float(df["Amount"].sum()),
    }
    report.append(f"1. Caricato: {len(df)} righe, {df.shape[1]} colonne")

    # --- 2. Rimozione duplicati ----------------------------------------
    # Il duplicato "vero" e' la stessa riga d'ordine ripetuta:
    # stesso Order ID + stesso SKU + stessa quantita'.
    prima = len(df)
    df = df.drop_duplicates(subset=["Order ID", "SKU", "Qty"], keep="first")
    report.append(f"2. Duplicati rimossi (Order ID+SKU+Qty): {prima - len(df)}")

    # --- 3. Colonne inutili ---------------------------------------------
    # 'Unnamed: 22' e' un artefatto del CSV; 'index' duplica l'indice.
    da_rimuovere = [c for c in ["Unnamed: 22", "index"] if c in df.columns]
    df = df.drop(columns=da_rimuovere)
    report.append(f"3. Colonne rimosse: {da_rimuovere}")

    # --- 4. Conversione tipi ---------------------------------------------
    df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
    nat = int(df["Date"].isna().sum())
    report.append(f"4. Date convertite in datetime ({nat} non parsabili)")

    # --- 5. Normalizzazione testo ----------------------------------------
    for col in ["ship-state", "ship-city"]:
        df[col] = df[col].str.upper().str.strip()
    report.append("5. ship-state e ship-city normalizzati (upper+strip)")

    # --- 6. Gestione missing values ---------------------------------------
    # Regole di business (vedi esercizio 2.2):
    # - cancellato senza importo -> 0
    # - geografia mancante -> 'SCONOSCIUTO' (non si inventa)
    n_canc = int(((df["Status"] == "Cancelled") & df["Amount"].isna()).sum())
    df.loc[(df["Status"] == "Cancelled") & df["Amount"].isna(), "Amount"] = 0
    df[["ship-state", "ship-city"]] = df[["ship-state", "ship-city"]].fillna("SCONOSCIUTO")
    report.append(f"6. Missing: {n_canc} Amount di cancellati -> 0; geografia -> SCONOSCIUTO")

    # --- 7. Errori logici ---------------------------------------------------
    err = ((df["Qty"] == 0) & (df["Amount"] > 0) & (df["Status"] != "Cancelled")) \
          | (df["Amount"] < 0) | (df["Qty"] < 0)
    df = df[~err]
    report.append(f"7. Errori logici rimossi: {int(err.sum())} righe")

    # --- 8. Flag outlier (non rimossi: vendite reali, vedi teoria 3.3) -----
    media, std = df["Amount"].mean(), df["Amount"].std()
    df["is_outlier"] = df["Amount"] > media + 3 * std
    report.append(f"8. Outlier flaggati (non rimossi): {int(df['is_outlier'].sum())}")

    # --- 9. Feature derivate -------------------------------------------------
    df["mese"] = df["Date"].dt.month
    df["is_cancelled"] = df["Status"].str.contains("Cancelled", na=False)
    df["prezzo_per_unita"] = np.where(df["Qty"] > 0, df["Amount"] / df["Qty"], np.nan)
    report.append("9. Feature create: mese, is_cancelled, prezzo_per_unita")

    # --- 10. Validazione finale -----------------------------------------------
    controlli = {
        "nessun Amount negativo": bool((df["Amount"].dropna() >= 0).all()),
        "nessuna Qty negativa": bool((df["Qty"] >= 0).all()),
        "date nel range atteso": bool(df["Date"].between("2022-03-01", "2022-07-01").all()),
        "Order ID sempre presente": bool(df["Order ID"].notna().all()),
    }
    esito = "OK" if all(controlli.values()) else "FALLITI ALCUNI CONTROLLI"
    report.append(f"10. Validazione: {esito}")

    stats_dopo = {
        "righe": len(df),
        "colonne": df.shape[1],
        "missing_totali": int(df.isna().sum().sum()),
        "fatturato": float(df["Amount"].sum()),
    }
    stats = {"prima": stats_prima, "dopo": stats_dopo, "controlli": controlli}
    return df, report, stats


# ------------------------------------------------------------------
# Esecuzione della pipeline
# ------------------------------------------------------------------
df_pulito, report, stats = pulisci_dataset(CSV)

print("REPORT DELLE OPERAZIONI:")
for riga in report:
    print("  ", riga)

print("\nSTATISTICHE PRIMA/DOPO:")
confronto = pd.DataFrame(
    {"prima": stats["prima"], "dopo": stats["dopo"]}
)
print(confronto.to_string())

print("\nCONTROLLI DI VALIDAZIONE:")
for nome, ok in stats["controlli"].items():
    print(f"   [{'OK' if ok else 'KO'}] {nome}")

print("\nAnteprima del DataFrame pulito:")
cols = ["Order ID", "Date", "Status", "Category", "Qty", "Amount",
        "ship-state", "mese", "is_cancelled", "is_outlier"]
print(df_pulito[cols].head(5).to_string())

# ==================================================================
# OUTPUT REALE DELL'ESECUZIONE (verificata il 2026-06-12)
# ==================================================================
# REPORT DELLE OPERAZIONI:
#    1. Caricato: 128975 righe, 24 colonne
#    2. Duplicati rimossi (Order ID+SKU+Qty): 6
#    3. Colonne rimosse: ['Unnamed: 22', 'index']
#    4. Date convertite in datetime (0 non parsabili)
#    5. ship-state e ship-city normalizzati (upper+strip)
#    6. Missing: 7563 Amount di cancellati -> 0; geografia -> SCONOSCIUTO
#    7. Errori logici rimossi: 0 righe
#    8. Outlier flaggati (non rimossi): 439
#    9. Feature create: mese, is_cancelled, prezzo_per_unita
#    10. Validazione: OK
# 
# STATISTICHE PRIMA/DOPO:
#                      prima        dopo
# righe             128975.0    128969.0
# colonne               24.0        26.0
# missing_totali    210495.0    166728.0
# fatturato       78592678.3  78590043.3
# 
# CONTROLLI DI VALIDAZIONE:
#    [OK] nessun Amount negativo
#    [OK] nessuna Qty negativa
#    [OK] date nel range atteso
#    [OK] Order ID sempre presente
# 
# Anteprima del DataFrame pulito:
#               Order ID       Date                        Status       Category  Qty  Amount   ship-state  mese  is_cancelled  is_outlier
# 0  405-8078784-5731545 2022-04-30                     Cancelled            Set    0  647.62  MAHARASHTRA     4          True       False
# 1  171-9198151-1101146 2022-04-30  Shipped - Delivered to Buyer          kurta    1  406.00    KARNATAKA     4         False       False
# 2  404-0687676-7273146 2022-04-30                       Shipped          kurta    1  329.00  MAHARASHTRA     4         False       False
# 3  403-9615377-8133951 2022-04-30                     Cancelled  Western Dress    0  753.33   PUDUCHERRY     4          True       False
# 4  407-1069790-7240320 2022-04-30                       Shipped            Top    1  574.00   TAMIL NADU     4         False       False
