# Guida pandas — dai fondamenti all'analisi completa

## Come usare questa guida

La guida segue i quattro obiettivi formativi del corso — strutture dati, caricamento e ispezione, selezione e pulizia, aggregazione e combinazione — e li collega agli esercizi svolti in questa cartella sul dataset *Amazon Sale Report* (128.975 righe, vendite e-commerce India, marzo-giugno 2022). Ogni sezione rimanda ai file `teoria_X_Y.md` per l'approfondimento e agli `esercizio_X_Y.py` per il codice eseguito e verificato. Tutti i numeri citati provengono da esecuzioni reali sul dataset.

Percorso consigliato: leggi la sezione della guida, poi esegui gli esercizi collegati, poi torna alla teoria specifica per i dettagli.

---

## 1. Strutture dati: Series, DataFrame e la differenza con NumPy

### I due oggetti fondamentali

**Series** — un array monodimensionale con un'**etichetta per ogni elemento** (l'indice). Ogni colonna di un DataFrame è una Series.

**DataFrame** — una tabella bidimensionale: un dizionario ordinato di Series che condividono lo stesso indice di riga. È l'oggetto su cui lavorerai il 95% del tempo.

```python
import pandas as pd

s = pd.Series([10, 20, 30], index=["a", "b", "c"])   # Series con indice esplicito
df = pd.DataFrame({"prezzo": [100, 200], "qty": [1, 2]})  # DataFrame da dizionario
```

### Cosa cambia rispetto a un array NumPy

Un array NumPy è un blocco omogeneo di numeri posizionali. Una Series aggiunge due proprietà che cambiano il modo di lavorare:

**1. Etichettatura.** Gli elementi si raggiungono per nome, non solo per posizione: `df["Amount"]`, `df.loc[42, "Status"]`. Il codice diventa autodocumentato — `riga["Amount"]` si capisce, `array[15]` no.

**2. Allineamento automatico per indice.** Nelle operazioni tra Series, pandas allinea gli elementi **per etichetta**, non per posizione. Esempio verificato:

```python
s1 = pd.Series([10, 20, 30], index=["a", "b", "c"])
s2 = pd.Series([1, 2, 3],    index=["b", "c", "d"])
s1 + s2
# a     NaN     <- 'a' esiste solo in s1
# b    21.0     <- 20 + 1: allineati per etichetta, non per posizione
# c    32.0
# d     NaN     <- 'd' esiste solo in s2
```

Con NumPy la stessa somma avrebbe sommato 10+1, 20+2, 30+3 — posizionale, e silenziosamente sbagliata se le due serie rappresentano entità diverse. L'allineamento è una protezione, ma genera NaN dove le etichette non combaciano: se dopo un'operazione spuntano NaN inattesi, il primo sospetto è un disallineamento di indici.

Una terza differenza pratica: un DataFrame ha **un dtype per colonna** (numeri, stringhe, date convivono), un array NumPy ne ha uno solo per l'intera struttura.

### I dtype che incontrerai

| dtype | Contenuto | Nota dal dataset |
|---|---|---|
| `int64` | interi | `Qty` |
| `float64` | decimali | `Amount` — float anche perché ha NaN: il NaN è un float, e promuove la colonna |
| `object` | stringhe o tipi misti | `Date` appena caricata: testo, non data |
| `datetime64[ns]` | date/orari | `Date` dopo `pd.to_datetime()` |
| `bool` | True/False | `B2B`, i flag creati negli esercizi |

Il controllo dei dtype dopo il caricamento non è una formalità: una data rimasta `object` non si ordina cronologicamente, un numero letto come stringa non si somma.

*Approfondimenti: teoria_1_1.md (tipi e insidie), teoria_4_1.md (datetime).*

---

## 2. Caricare e ispezionare

### Caricamento da formati diversi

```python
df = pd.read_csv("file.csv", low_memory=False)       # CSV
df = pd.read_excel("file.xlsx", sheet_name="Foglio1") # Excel (richiede openpyxl)
df = pd.read_json("file.json")                        # JSON
df = pd.read_parquet("file.parquet")                  # Parquet (richiede pyarrow)
df = pd.read_sql("SELECT * FROM ordini", connessione) # SQL (richiede un connettore DB)
```

Parametri di `read_csv` che negli esercizi si sono rivelati necessari, non opzionali:

- `low_memory=False` — il dataset ha colonne a tipi misti; senza, pandas inferisce i tipi a blocchi e produce `DtypeWarning` e dtype incoerenti;
- `sep=";"`, `encoding="latin-1"`, `decimal=","` — frequenti nei CSV europei;
- `parse_dates=["Date"]` — conversione date già in lettura (ma con formati ambigui meglio `pd.to_datetime` esplicito dopo, vedi sezione 3).

Sul formato: il CSV è universale ma fragile (il dataset contiene la colonna spuria `Unnamed: 22`, artefatto di virgole in eccesso). Parquet conserva i dtype, comprime meglio ed è un ordine di grandezza più veloce in lettura: appena un dataset diventa ricorrente, conviene salvarlo in Parquet con `df.to_parquet()`.

### Il metodo sistematico di ispezione

Sequenza applicata nell'esercizio 1.1, valida per qualsiasi dataset sconosciuto:

```python
df.shape            # 1. dimensioni: (128975, 24)
df.columns.tolist() # 2. nomi ESATTI delle colonne
df.head(10)         # 3. occhio sui dati reali
df.info()           # 4. dtype + non-null count per colonna
df.describe()       # 5. statistiche delle colonne numeriche
df.isna().sum()     # 6. missing per colonna
df["col"].value_counts()  # 7. distribuzione delle categoriali
```

Cosa ha rivelato questa sequenza sul dataset — il motivo per cui nessun passo si salta:

1. `df.columns` ha mostrato che `Sales Channel ` ha uno **spazio finale**: `df["Sales Channel"]` solleva `KeyError`.
2. `df.info()` ha mostrato `Date` come `object` e `Amount` con 7.795 valori mancanti (6%).
3. `value_counts()` su `Status` ha rivelato **13 stati diversi**, di cui 10 varianti di "Shipped": ogni filtro con `== "Shipped"` avrebbe perso ~30% delle righe spedite.
4. `value_counts()` su `ship-state` ha rivelato ~70 etichette per ~35 stati reali (`Goa`/`GOA`, maiuscole incoerenti).
5. `describe()` su `Qty` ha mostrato un minimo di 0: quantità zero che si sono rivelate ordini cancellati.

La regola: **prima di analizzare, inventariare**. Dieci minuti di ispezione evitano ore di risultati sbagliati.

*Approfondimenti: teoria_1_1.md, teoria_1_2.md, teoria_1_3.md — esercizi 1.1-1.3.*

---

## 3. Selezionare e pulire

### loc, iloc e boolean indexing

I tre meccanismi di selezione, da non confondere:

| Strumento | Seleziona per | Esempio |
|---|---|---|
| `df.loc[riga, col]` | **etichetta** | `df.loc[0, "Status"]` → 'Cancelled' |
| `df.iloc[i, j]` | **posizione** | `df.iloc[0, 3]` → stesso valore, per indice numerico |
| `df[maschera]` | **condizione booleana** | `df[df["Amount"] > 1000]` → 13.332 righe |

`loc` accetta anche maschere e liste di colonne insieme — la forma più usata in pratica:

```python
df.loc[df["Category"] == "Saree", ["Order ID", "Amount"]]   # 164 righe, 2 colonne
```

Due regole operative dagli esercizi:

- **In scrittura, sempre `loc`**: `df.loc[maschera, "col"] = valore`. La forma concatenata `df[maschera]["col"] = valore` modifica una copia e fallisce in silenzio (`SettingWithCopyWarning`).
- **Maschere combinate**: operatori `&`, `|`, `~` (mai `and`/`or`/`not`) e ogni condizione tra parentesi. `str.contains()` per match parziali (con `na=False`), `isin()` per liste, `between()` per intervalli.

### Pulire dati sporchi: le quattro famiglie

**Mancanti.** Prima misurarli (`isna().sum()`, percentuali, pattern per gruppo), poi decidere colonna per colonna: `dropna(subset=...)` se il dato rende la riga inutilizzabile, imputazione condizionale guidata dalla logica di business (`df.loc[maschera, col] = valore`), `fillna()` con costante o statistica. Nel dataset: i 7.795 `Amount` mancanti erano per il 97% ordini cancellati → imputati a 0 quelli, lasciati NaN gli altri 229 (imputarli avrebbe falsato il fatturato). Il *perché* manca un dato decide *come* trattarlo.

**Duplicati.** `df.drop_duplicates(subset=[...])` — e il `subset` è una scelta di dominio: nel dataset il duplicato vero è `Order ID + SKU + Qty` (6 righe trovate), non la riga identica, perché due articoli diversi dello stesso ordine non sono duplicati.

**Tipi errati.** `pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")` con formato **esplicito**: `04-05-22` è ambiguo (5 aprile o 4 maggio?), e l'inferenza automatica può sbagliare in silenzio. `errors="coerce"` trasforma il non parsabile in `NaT` da contare subito dopo. Per i numeri: `pd.to_numeric(errors="coerce")`, `astype()`.

**Stringhe incoerenti.** L'accessor `.str` lavora sull'intera colonna: `df["ship-state"].str.upper().str.strip()` ha unificato `Goa`/`GOA` e gli spazi vaganti. Senza questa normalizzazione, ogni `groupby` geografico frammenta i totali su etichette duplicate.

A queste si aggiungono gli **errori logici** (violazioni di regole di dominio: `Qty=0` con `Amount>0`, importi negativi) che si individuano con maschere booleane, non con la statistica — e gli **outlier** (estremi ma plausibili) che si individuano con la statistica (3-sigma, IQR) e spesso si flaggano invece di rimuoverli: nel dataset i 784 outlier di prezzo sono vendite reali.

*Approfondimenti: teorie 2.1-2.3 (missing), 3.1-3.4 (filtri, outlier, errori logici), 7.2 (pipeline completa con validazione) — esercizi corrispondenti.*

---

## 4. Aggregare e combinare

### Feature con operazioni vettorializzate

Mai cicli `for` sulle righe: le operazioni si applicano all'intera colonna.

```python
df["prezzo_unitario"] = np.where(df["Qty"] > 0, df["Amount"] / df["Qty"], np.nan)
df["is_premium"]  = df["Amount"] > df["Amount"].quantile(0.75)     # flag da soglia
df["is_cancelled"] = df["Status"].str.contains("Cancelled", na=False)  # flag da testo
df["tipo_ordine"] = np.select([df["Qty"] >= 3, df["Qty"] >= 1], ["Bulk", "Standard"], "Zero")
```

I flag booleani sono le feature più produttive: `mean()` di un booleano è direttamente un tasso (il tasso di cancellazione per categoria nasce così), `sum()` un conteggio. Per i casi limite la scelta conta: il prezzo unitario con `Qty=0` è NaN, non 0 — un prezzo inesistente non vale zero.

La tecnica più potente è `groupby().transform()`, che calcola una statistica per gruppo restituendola **allineata riga per riga**: `df["Amount"] / df.groupby("Category")["Amount"].transform("mean")` dà il prezzo relativo alla propria categoria, senza merge.

### Aggregare con groupby

Il pattern split-apply-combine, dalla forma minima al report completo:

```python
df.groupby("Category")["Amount"].sum()                  # una metrica

df.groupby("Category").agg(                             # report multi-metrica
    fatturato=("Amount", "sum"),                        # (named aggregation)
    n_righe=("Order ID", "size"),
    ordini_unici=("Order ID", "nunique"),
).sort_values("fatturato", ascending=False)

df.groupby(["Category", "ship-state"]).agg(...)          # multi-livello -> reset_index()
pd.pivot_table(df, values="Amount", index="Category",    # groupby + reshape a matrice
               columns="mese", aggfunc="sum")
```

Le due distinzioni che cambiano i numeri (entrambe misurate sul dataset):

- `size` conta le righe (NaN inclusi), `count` i valori non nulli: su `Amount` differiscono di 7.795;
- righe ≠ ordini: 128.975 righe ma 120.378 `Order ID` unici (~7% di scarto). "Quanti ordini" si risponde con `nunique`, non contando le righe.

### Combinare fonti: merge e concat

**`merge`** — il join relazionale (come in SQL): unisce due DataFrame **per chiave**.

```python
fatt = df.groupby("ship-state")["Amount"].sum().reset_index(name="fatturato")
canc = (df["Status"] == "Cancelled").groupby(df["ship-state"]).mean().reset_index(name="tasso_canc")
report = fatt.merge(canc, on="ship-state", how="left")   # 69 righe, 3 colonne
```

I quattro `how`: `inner` (solo chiavi comuni, default), `left`/`right` (tutte le righe di un lato, NaN dove manca il riscontro), `outer` (tutte le chiavi). Due controlli da fare sempre dopo un merge: il **numero di righe** (un merge su chiave non univoca moltiplica le righe — il classico bug silenzioso) e i **NaN introdotti** dalle chiavi senza corrispondenza. Il parametro `validate="one_to_one"` (o `"many_to_one"`) trasforma l'assunzione sulla chiave in un controllo esplicito che fallisce rumorosamente.

**`concat`** — impila DataFrame con le stesse colonne (o le stesse righe, con `axis=1`):

```python
pd.concat([df_aprile, df_maggio], ignore_index=True)   # 49067 + 42040 = 91107 righe
```

Regola di scelta: stessi **soggetti**, informazioni diverse → `merge` per chiave; stesse **colonne**, soggetti diversi (mesi, file, fonti) → `concat`. `ignore_index=True` evita indici duplicati dopo l'impilamento.

*Approfondimenti: teorie 4.2-4.3 (feature), 5.1-5.4 (groupby), 6.4 (pivot e crosstab) — esercizi corrispondenti.*

---

## I dieci errori più comuni, visti accadere in questo dataset

1. Filtrare `Status == "Shipped"` perdendo le altre 9 varianti → `str.contains`.
2. Usare `and`/`or` sulle maschere → `ValueError`; servono `&`/`|` con parentesi.
3. Dimenticare `na=False` in `str.contains` su colonne con NaN.
4. Confondere `count` (non nulli) e `size` (righe) nei denominatori delle percentuali.
5. Contare righe credendo di contare ordini → `nunique("Order ID")`.
6. Convertire date senza `format=` esplicito → interpretazione MM/DD vs DD/MM silenziosamente sbagliata.
7. Raggruppare per stato senza normalizzare le stringhe → totali frammentati su `Goa`/`GOA`.
8. Scrivere con `df[maschera]["col"] = ...` → modifica una copia, non i dati.
9. Confrontare mesi parziali con mesi pieni → il +28.000% di "crescita" di aprile su un marzo da un giorno solo.
10. Ordinare classifiche di tassi senza base minima → il 45% di ordini premium del Nagaland viene da 185 ordini; sotto ~100 osservazioni una percentuale è rumore.

---

## Riepilogo: dove trovare cosa

| Tema | Teoria | Esercizio |
|---|---|---|
| Caricamento e ispezione | teoria_1_1 / 1_2 / 1_3 | esercizio_1_1 / 1_2 / 1_3 |
| Missing values | teoria_2_1 / 2_2 / 2_3 | esercizio_2_1 / 2_2 / 2_3 |
| Filtri e boolean indexing | teoria_3_1 / 3_2 | esercizio_3_1 / 3_2 |
| Outlier ed errori logici | teoria_3_3 / 3_4 | esercizio_3_3 / 3_4 |
| Date e feature engineering | teoria_4_1 / 4_2 / 4_3 | esercizio_4_1 / 4_2 / 4_3 |
| GroupBy e aggregazioni | teoria_5_1 / 5_2 / 5_3 / 5_4 | esercizio_5_1 ... 5_4 |
| Analisi temporali, geografiche, pivot | teoria_6_1 / 6_2 / 6_3 / 6_4 | esercizio_6_1 ... 6_4 |
| Report completo e pipeline di pulizia | teoria_7_1 / 7_2 | esercizio_7_1 / 7_2 |

Gli unici temi della slide non coperti dagli esercizi — caricamento da Excel/JSON/Parquet/SQL e combinazione con `merge`/`concat` — sono trattati direttamente in questa guida (sezioni 2 e 4), con esempi verificati sul dataset.
