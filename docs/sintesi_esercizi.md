# Sintesi completa degli esercizi pandas — Amazon Sale Report

Documento unico di sintesi: per ogni esercizio la **traccia** originale, il **codice** dello script (eseguito e verificato sul dataset reale, 128.975 righe) e la **teoria applicata con gli insight**. Gli output completi delle esecuzioni sono nei file `esercizio_X_Y.py`; gli approfondimenti nei `teoria_X_Y.md`.

## Indice

- [Esercizio 1.1: Caricamento e Prima Esplorazione](#esercizio-11-caricamento-e-prima-esplorazione)
- [Esercizio 1.2: Statistiche Descrittive](#esercizio-12-statistiche-descrittive)
- [Esercizio 1.3: Esplorazione Categoriale](#esercizio-13-esplorazione-categoriale)
- [Esercizio 2.1: Identificazione Missing Values](#esercizio-21-identificazione-missing-values)
- [Esercizio 2.2: Strategie di Gestione Missing Values](#esercizio-22-strategie-di-gestione-missing-values)
- [Esercizio 2.3: Analisi Missing Values per Categoria](#esercizio-23-analisi-missing-values-per-categoria)
- [Esercizio 3.1: Filtri Base](#esercizio-31-filtri-base)
- [Esercizio 3.2: Filtri Multi-Condizione](#esercizio-32-filtri-multi-condizione)
- [Esercizio 3.3: Identificazione e Gestione Outlier](#esercizio-33-identificazione-e-gestione-outlier)
- [Esercizio 3.4: Errori Logici](#esercizio-34-errori-logici)
- [Esercizio 4.1: Conversione Date](#esercizio-41-conversione-date)
- [Esercizio 4.2: Colonne Derivate](#esercizio-42-colonne-derivate)
- [Esercizio 4.3: Feature Engineering Avanzato](#esercizio-43-feature-engineering-avanzato)
- [Esercizio 5.1: Aggregazioni Base](#esercizio-51-aggregazioni-base)
- [Esercizio 5.2: Aggregazioni Multiple](#esercizio-52-aggregazioni-multiple)
- [Esercizio 5.3: GroupBy Multi-Livello](#esercizio-53-groupby-multi-livello)
- [Esercizio 5.4: Aggregazioni con Filtri](#esercizio-54-aggregazioni-con-filtri)
- [Esercizio 6.1: Analisi Temporale](#esercizio-61-analisi-temporale)
- [Esercizio 6.2: Analisi Geografica Avanzata](#esercizio-62-analisi-geografica-avanzata)
- [Esercizio 6.3: Analisi di Performance](#esercizio-63-analisi-di-performance)
- [Esercizio 6.4: Analisi Cross-Dimensionale](#esercizio-64-analisi-cross-dimensionale)
- [Esercizio 7.1: Dashboard Report Completo](#esercizio-71-dashboard-report-completo)
- [Esercizio 7.2: Pulizia Completa e Validazione](#esercizio-72-pulizia-completa-e-validazione)


---

# Livello 1: Base - Lettura e Ispezione


## Esercizio 1.1: Caricamento e Prima Esplorazione

### Traccia

**Difficoltà:** ⭐

Carica il dataset `datasets/Amazon Sale Report.csv` e rispondi alle seguenti domande:

1. Quante righe e colonne contiene il dataset?
2. Quali sono i nomi delle colonne?
3. Visualizza le prime 10 righe del dataset.
4. Quali sono i tipi di dati delle colonne principali (Order ID, Date, Amount, Qty)?

**Suggerimento:** Usa `pd.read_csv()`, `df.shape`, `df.columns`, `df.head()`, `df.info()`

### Codice

```python
"""
Esercizio 1.1 - Caricamento e Prima Esplorazione
Difficoltà: *
Dataset: Amazon Sale Report.csv
Teoria: vedi teoria_1_1.md
"""

from pathlib import Path
import pandas as pd

# Percorso del CSV: stesso file ovunque venga lanciato lo script,
# perché lo risolviamo rispetto alla posizione del file .py
CSV = Path(__file__).parent / "Amazon Sale Report.csv"

# low_memory=False: il file è grande (~69 MB) e alcune colonne hanno tipi
# misti; senza questo parametro pandas emette un DtypeWarning perché
# inferisce i tipi a blocchi invece che sull'intera colonna.
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Quante righe e colonne contiene il dataset?
# df.shape restituisce una tupla (righe, colonne)
# ------------------------------------------------------------------
print("1) Dimensioni (righe, colonne):", df.shape)

# ------------------------------------------------------------------
# 2. Quali sono i nomi delle colonne?
# df.columns è un Index; con .tolist() lo trasformiamo in lista leggibile.
# Nota: 'Sales Channel ' contiene uno spazio finale -> insidia classica!
# ------------------------------------------------------------------
print("\n2) Nomi delle colonne:")
print(df.columns.tolist())

# ------------------------------------------------------------------
# 3. Visualizza le prime 10 righe
# head(n) mostra le prime n righe; selezioniamo poche colonne chiave
# per non rendere illeggibile la stampa (24 colonne sono troppe a video).
# ------------------------------------------------------------------
colonne_chiave = ["Order ID", "Date", "Status", "Category", "Qty", "Amount", "ship-state"]
print("\n3) Prime 10 righe (colonne principali):")
print(df[colonne_chiave].head(10).to_string())

# ------------------------------------------------------------------
# 4. Tipi di dati delle colonne principali
# .dtypes restituisce il tipo NumPy/pandas di ogni colonna:
#  - object  = stringhe (o tipi misti)
#  - int64   = interi
#  - float64 = decimali (anche colonne intere con NaN diventano float!)
# ------------------------------------------------------------------
print("\n4) Tipi di dati delle colonne principali:")
print(df[["Order ID", "Date", "Amount", "Qty"]].dtypes)

# info() riassume tutto: righe, colonne, non-null count, dtype, memoria
print("\nRiepilogo df.info():")
df.info(memory_usage="deep")
```

### Teoria applicata e insight

#### In sintesi

Prima di qualsiasi analisi serve sapere *cosa* hai in mano: dimensioni, nomi delle colonne, tipi di dati. Le quattro funzioni di questo esercizio (`read_csv`, `shape`, `columns`, `head`, `info`) sono il check-up iniziale di ogni dataset.

#### pd.read_csv()

Legge un file CSV e restituisce un `DataFrame`, la struttura tabellare centrale di pandas (righe etichettate da un indice, colonne tipizzate).

Parametri rilevanti qui:

- `low_memory=False` — pandas di default legge il file a blocchi e inferisce il tipo di ogni blocco separatamente. Se una colonna contiene tipi misti (es. numeri e stringhe), blocchi diversi producono tipi diversi e ottieni un `DtypeWarning`. Con `low_memory=False` l'inferenza avviene sull'intera colonna: più RAM, ma tipi coerenti.
- Il percorso costruito con `Path(__file__).parent` rende lo script eseguibile da qualunque directory: una buona abitudine, non un dettaglio.

#### Ispezione strutturale

| Strumento | Cosa restituisce | Quando usarlo |
|---|---|---|
| `df.shape` | tupla `(n_righe, n_colonne)` | controllo immediato delle dimensioni |
| `df.columns` | `Index` con i nomi delle colonne | verifica nomi esatti (spazi inclusi) |
| `df.head(n)` | prime `n` righe | sguardo qualitativo ai dati reali |
| `df.dtypes` | tipo di ogni colonna | capire come pandas ha interpretato i dati |
| `df.info()` | righe, non-null, dtype, memoria | panoramica completa in una chiamata |

#### Due insidie da ricordare

1. **`object` non significa "testo pulito"**: è il tipo che pandas usa per stringhe *e* per colonne miste. `Date` qui è `object`, non datetime — andrà convertita (esercizio 4.1).
2. **I nomi delle colonne vanno verificati carattere per carattere**: in questo dataset `Sales Channel ` ha uno spazio finale. `df['Sales Channel']` solleva `KeyError`; serve `df['Sales Channel ']`. È il motivo per cui si stampa sempre `df.columns.tolist()` all'inizio.

Nota inoltre che `Amount` è `float64` benché rappresenti importi: le colonne numeriche con valori mancanti non possono essere `int64` (il NaN è un float), quindi pandas le promuove a float. È un segnale indiretto della presenza di missing values, che tratterai nel Livello 2.


## Esercizio 1.2: Statistiche Descrittive

### Traccia

**Difficoltà:** ⭐

Calcola le statistiche descrittive per le colonne numeriche:

1. Qual è il valore medio, minimo e massimo di `Amount`?
2. Qual è la mediana di `Qty`?
3. Quanti ordini unici ci sono nel dataset?
4. Quante categorie di prodotti diverse ci sono?

**Suggerimento:** Usa `df.describe()`, `df['colonna'].mean()`, `df['colonna'].median()`, `df['colonna'].nunique()`

### Codice

```python
"""
Esercizio 1.2 - Statistiche Descrittive
Difficoltà: *
Teoria: vedi teoria_1_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# Panoramica: describe() calcola in un colpo solo count, mean, std,
# min, quartili e max per tutte le colonne numeriche.
# Nota: i NaN vengono ESCLUSI automaticamente dai calcoli.
# ------------------------------------------------------------------
print("describe() delle colonne numeriche principali:")
print(df[["Amount", "Qty"]].describe().to_string())

# ------------------------------------------------------------------
# 1. Media, minimo e massimo di Amount
# Ogni metodo opera su una Series (singola colonna) e ignora i NaN.
# ------------------------------------------------------------------
print("\n1) Amount -> media: {:.2f} | min: {:.2f} | max: {:.2f}".format(
    df["Amount"].mean(), df["Amount"].min(), df["Amount"].max()))

# ------------------------------------------------------------------
# 2. Mediana di Qty
# La mediana è il valore centrale: robusta agli outlier,
# a differenza della media.
# ------------------------------------------------------------------
print("2) Mediana di Qty:", df["Qty"].median())

# ------------------------------------------------------------------
# 3. Ordini unici
# nunique() conta i valori DISTINTI: lo stesso Order ID può comparire
# su più righe (un ordine con più articoli), quindi
# "numero di righe" != "numero di ordini".
# ------------------------------------------------------------------
print("3) Righe totali: {} | Ordini unici: {}".format(
    len(df), df["Order ID"].nunique()))

# ------------------------------------------------------------------
# 4. Categorie di prodotto diverse
# ------------------------------------------------------------------
print("4) Categorie diverse: {} -> {}".format(
    df["Category"].nunique(), sorted(df["Category"].unique())))
```

### Teoria applicata e insight

#### In sintesi

Le statistiche descrittive condensano migliaia di righe in pochi numeri che descrivono posizione (media, mediana), dispersione (std, min/max) e cardinalità (valori unici). Sono il primo strumento per capire se i dati "hanno senso".

#### describe() e i metodi puntuali

`df.describe()` calcola per ogni colonna numerica: `count` (valori non nulli), `mean`, `std`, `min`, quartili (25%, 50%, 75%) e `max`. I metodi puntuali (`mean()`, `median()`, `min()`, `max()`, `std()`) fanno la stessa cosa su una singola `Series`.

Dettaglio che spesso sfugge: **tutti questi metodi escludono i NaN** (`skipna=True` di default). La media di `Amount` qui è calcolata su ~121.000 valori, non su 128.975 — il `count` di `describe()` te lo dice esplicitamente.

#### Media vs mediana

- La **media** è sensibile agli outlier: un singolo ordine da 100.000 INR la sposta sensibilmente.
- La **mediana** (50° percentile) è il valore che divide a metà la distribuzione ordinata: gli estremi non la toccano.

Se media e mediana divergono molto, la distribuzione è asimmetrica — tipico degli importi di vendita, dove pochi ordini grossi allungano la coda destra. Confrontarle è un test di asimmetria a costo zero.

#### Cardinalità: nunique() e unique()

- `nunique()` → quante etichette distinte (un intero).
- `unique()` → quali etichette (un array).

Il punto concettuale importante: in questo dataset una riga è un *articolo di un ordine*, non un ordine. Lo stesso `Order ID` compare su più righe quando l'ordine contiene più prodotti. Per questo `len(df)` (128.975 righe) e `df['Order ID'].nunique()` (~120.000) non coincidono. Confondere la granularità delle righe con l'unità di analisi è una delle fonti di errore più comuni in analisi dati: ogni conteggio "per ordine" va fatto su `nunique`, non su `count`.


## Esercizio 1.3: Esplorazione Categoriale

### Traccia

**Difficoltà:** ⭐

Analizza le colonne categoriali:

1. Quali sono tutti i possibili valori di `Status`?
2. Quali sono le top 5 categorie di prodotti più vendute (per numero di ordini)?
3. Quali sono i top 10 stati geografici per numero di ordini?
4. Qual è la distribuzione delle taglie (`Size`) nel dataset?

**Suggerimento:** Usa `df['colonna'].unique()`, `df['colonna'].value_counts()`

### Codice

```python
"""
Esercizio 1.3 - Esplorazione Categoriale
Difficoltà: *
Teoria: vedi teoria_1_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Tutti i possibili valori di Status
# unique() restituisce i valori distinti nell'ordine in cui compaiono.
# ------------------------------------------------------------------
print("1) Valori distinti di Status:")
for s in df["Status"].unique():
    print("   -", s)

# ------------------------------------------------------------------
# 2. Top 5 categorie per numero di ordini
# value_counts() conta le occorrenze di ogni valore e ordina
# in modo decrescente: perfetto per le classifiche.
# ------------------------------------------------------------------
print("\n2) Top 5 categorie per numero di righe/ordini:")
print(df["Category"].value_counts().head(5).to_string())

# ------------------------------------------------------------------
# 3. Top 10 stati per numero di ordini
# dropna=True (default) esclude i 33 record senza ship-state.
# ------------------------------------------------------------------
print("\n3) Top 10 stati per numero di ordini:")
print(df["ship-state"].value_counts().head(10).to_string())

# ------------------------------------------------------------------
# 4. Distribuzione delle taglie
# normalize=True trasforma i conteggi in proporzioni: utile per
# leggere la distribuzione in percentuale.
# ------------------------------------------------------------------
print("\n4) Distribuzione taglie (conteggio e %):")
dist = pd.DataFrame({
    "conteggio": df["Size"].value_counts(),
    "percentuale": (df["Size"].value_counts(normalize=True) * 100).round(2),
})
print(dist.to_string())
```

### Teoria applicata e insight

#### In sintesi

Le colonne categoriali (Status, Category, Size, ship-state) si esplorano con due strumenti: `unique()` per vedere *quali* valori esistono, `value_counts()` per vedere *quanto pesano*. Da qui emergono subito anomalie, squilibri e problemi di qualità dei dati.

#### unique() — l'inventario dei valori

Restituisce un array con i valori distinti, nell'ordine di prima apparizione (include `NaN` se presente). Serve a rispondere a "che cosa può contenere questa colonna?".

Su `Status` rivela un dettaglio importante di questo dataset: non esiste un solo valore "Shipped", ma una famiglia di stati (`Shipped`, `Shipped - Delivered to Buyer`, `Shipped - Returned to Seller`, ecc.). Conseguenza pratica: nei filtri non basta `== "Shipped"`, serve `str.contains("Shipped")` — lo userai dal Livello 3 in poi.

#### value_counts() — la distribuzione di frequenza

Conta le occorrenze di ogni valore e ordina in modo decrescente. Tre parametri utili:

- `normalize=True` → proporzioni invece di conteggi (moltiplica per 100 per le percentuali);
- `dropna=False` → include i NaN nel conteggio (di default li esclude, e questo può nascondere dati mancanti);
- `.head(n)` in coda → top-n immediata.

#### Perché contare prima di analizzare

La distribuzione di frequenza è diagnostica, non solo descrittiva:

1. **Squilibrio delle classi**: se 3 categorie su 9 coprono il 90% delle righe, le statistiche aggregate saranno dominate da quelle — e le categorie rare avranno stime poco affidabili.
2. **Valori sporchi**: `value_counts()` su `ship-state` fa emergere varianti dello stesso stato scritte in modo diverso (es. maiuscole/minuscole, abbreviazioni) — un problema reale di questo dataset, da gestire in fase di pulizia.
3. **Granularità**: contare le righe non equivale a contare gli ordini (vedi teoria 1.2); per classifiche "per ordine" servirebbe `groupby("Category")["Order ID"].nunique()`.

L'esplorazione categoriale è il punto in cui un dataset smette di essere una tabella anonima e inizia a raccontare come è fatto il business: qui, vendite di abbigliamento indiano dominate da Set e kurta, concentrate in pochi stati grandi (Maharashtra, Karnataka).


---

# Livello 2: Intermedio - Missing Values e Pulizia Base


## Esercizio 2.1: Identificazione Missing Values

### Traccia

**Difficoltà:** ⭐⭐

1. Conta quanti missing values ci sono in totale nel dataset.
2. Per ogni colonna, calcola il numero e la percentuale di valori mancanti.
3. Quali colonne hanno più del 10% di valori mancanti?
4. Crea un DataFrame che mostri colonna, numero di missing e percentuale, ordinato per percentuale decrescente.

**Suggerimento:** Usa `df.isna().sum()`, `df.isna().sum() / len(df) * 100`

### Codice

```python
"""
Esercizio 2.1 - Identificazione Missing Values
Difficoltà: **
Teoria: vedi teoria_2_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Totale missing values nel dataset
# isna() produce un DataFrame booleano della stessa forma;
# il primo .sum() somma per colonna, il secondo somma le colonne.
# ------------------------------------------------------------------
totale_missing = df.isna().sum().sum()
print("1) Missing values totali nel dataset:", totale_missing)

# ------------------------------------------------------------------
# 2. Numero e percentuale di missing per colonna
# ------------------------------------------------------------------
n_missing = df.isna().sum()
pct_missing = (n_missing / len(df) * 100).round(2)
print("\n2) Missing per colonna (n e %):")
print(pd.DataFrame({"n_missing": n_missing, "pct": pct_missing}).to_string())

# ------------------------------------------------------------------
# 3. Colonne con più del 10% di missing
# Filtro booleano su una Series: pct_missing > 10 produce True/False,
# l'indicizzazione tiene solo le righe True.
# ------------------------------------------------------------------
oltre_10 = pct_missing[pct_missing > 10]
print("\n3) Colonne con piu' del 10% di missing:")
print(oltre_10.to_string())

# ------------------------------------------------------------------
# 4. Report ordinato per percentuale decrescente
# reset_index() trasforma l'indice (i nomi colonna) in colonna normale.
# Mostriamo solo le colonne con almeno 1 missing.
# ------------------------------------------------------------------
report = (pd.DataFrame({"colonna": n_missing.index,
                        "n_missing": n_missing.values,
                        "pct_missing": pct_missing.values})
          .query("n_missing > 0")
          .sort_values("pct_missing", ascending=False)
          .reset_index(drop=True))
print("\n4) Report missing ordinato (solo colonne con missing):")
print(report.to_string())
```

### Teoria applicata e insight

#### In sintesi

Prima di decidere *cosa fare* dei missing values bisogna misurarli: quanti sono, dove sono, che percentuale rappresentano. La combinazione `isna()` + `sum()` è lo strumento standard; il report per colonna ordinato per percentuale è il formato di output professionale.

#### Come pandas rappresenta il "mancante"

Pandas usa `NaN` (Not a Number, un float IEEE 754) per i valori mancanti nelle colonne numeriche e object, e `NaT` per le date. Due proprietà contano nella pratica:

1. `NaN != NaN` — un NaN non è mai uguale a niente, nemmeno a se stesso. Per questo si usa `isna()` e non `== np.nan` (che restituirebbe sempre `False`).
2. La presenza di NaN **promuove i tipi**: una colonna di interi con un solo NaN diventa `float64`. È il caso di `Amount` e `ship-postal-code` in questo dataset.

#### La meccanica di isna().sum()

`df.isna()` restituisce un DataFrame booleano della stessa forma dell'originale. Su valori booleani `sum()` tratta `True` come 1: la somma per colonna conta quindi i missing. Il doppio `.sum().sum()` aggrega prima per colonna, poi sul totale.

La percentuale (`n_missing / len(df) * 100`) è più informativa del conteggio assoluto: 7.795 missing su `Amount` sembrano tanti, ma sono il 6% — gestibile. Il 69,5% di `fulfilled-by` racconta un'altra storia (vedi sotto).

#### Leggere il report, non solo produrlo

Il valore dell'esercizio sta nell'interpretazione. In questo dataset:

- `fulfilled-by` (~69,5% missing): non è un dato "perso" — la colonna vale `Easy Ship` solo per gli ordini Merchant; per gli ordini gestiti da Amazon è strutturalmente vuota. È un missing **informativo** (MNAR: Missing Not At Random), non un errore.
- `Amount` e `currency` mancano esattamente sulle stesse 7.795 righe: quando manca l'importo manca anche la valuta. Pattern congiunti come questo suggeriscono una causa comune (ordini cancellati prima della fatturazione).
- `Unnamed: 22` è una colonna spuria creata da virgole in eccesso nel CSV: da eliminare, non da imputare.

Regola generale: la percentuale di missing da sola non dice mai se eliminare, imputare o tenere — serve capire il *meccanismo* che ha generato il buco.


## Esercizio 2.2: Strategie di Gestione Missing Values

### Traccia

**Difficoltà:** ⭐⭐

1. Rimuovi tutti i record che non hanno un `Order ID` (colonna critica).
2. Per gli ordini con `Status` = "Cancelled", imposta `Amount` a 0 se è mancante.
3. Per gli ordini con `Qty` mancante, imposta il valore a 0.
4. Dopo le operazioni, verifica quanti missing values rimangono nelle colonne chiave.

**Suggerimento:** Usa `df.dropna(subset=['colonna'])`, `df.loc[condizione, 'colonna'] = valore`, `df.fillna()`

### Codice

```python
"""
Esercizio 2.2 - Strategie di Gestione Missing Values
Difficoltà: **
Teoria: vedi teoria_2_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

print("Righe iniziali:", len(df))
print("Missing iniziali -> Order ID: {} | Amount: {} | Qty: {}".format(
    df["Order ID"].isna().sum(), df["Amount"].isna().sum(), df["Qty"].isna().sum()))

# ------------------------------------------------------------------
# 1. Rimuovi i record senza Order ID (colonna critica)
# dropna(subset=[...]) elimina solo le righe con NaN in quelle colonne.
# In questo dataset Order ID non ha missing: l'operazione rimuove 0
# righe, ma in una pipeline difensiva il controllo va fatto comunque.
# ------------------------------------------------------------------
prima = len(df)
df = df.dropna(subset=["Order ID"])
print("\n1) Righe rimosse per Order ID mancante:", prima - len(df))

# ------------------------------------------------------------------
# 2. Status = Cancelled e Amount mancante -> Amount = 0
# df.loc[maschera, colonna] = valore: assegnazione condizionale.
# Logica di business: un ordine cancellato senza importo fatturato
# vale 0, non "sconosciuto".
# ------------------------------------------------------------------
maschera = (df["Status"] == "Cancelled") & (df["Amount"].isna())
print("\n2) Cancellati con Amount mancante:", maschera.sum())
df.loc[maschera, "Amount"] = 0

# ------------------------------------------------------------------
# 3. Qty mancante -> 0
# Qui Qty non ha NaN (e' int64), ma fillna() e' comunque la via giusta:
# se non c'e' nulla da riempire, non fa nulla.
# ------------------------------------------------------------------
df["Qty"] = df["Qty"].fillna(0)
print("3) Qty mancanti dopo fillna:", df["Qty"].isna().sum())

# ------------------------------------------------------------------
# 4. Verifica finale sulle colonne chiave
# I missing residui in Amount sono ordini NON cancellati senza importo
# (per lo piu' resi/sostituzioni): li lasciamo NaN perche' imputare 0
# falserebbe il fatturato.
# ------------------------------------------------------------------
print("\n4) Missing residui nelle colonne chiave:")
print(df[["Order ID", "Amount", "Qty"]].isna().sum().to_string())
print("\nDettaglio: Status dei record con Amount ancora NaN:")
print(df.loc[df["Amount"].isna(), "Status"].value_counts().to_string())
```

### Teoria applicata e insight

#### In sintesi

Non esiste una strategia unica per i missing: si sceglie colonna per colonna in base al ruolo del dato. Le tre mosse di questo esercizio — eliminare (`dropna`), imputare condizionatamente (`df.loc[maschera] = valore`), riempire con una costante (`fillna`) — coprono i casi più comuni.

#### I tre strumenti

##### dropna(subset=[...])

Elimina le righe con NaN nelle colonne indicate. Si usa quando il dato mancante rende la riga **inutilizzabile**: un ordine senza `Order ID` non è aggregabile né tracciabile. Senza `subset`, `dropna()` elimina ogni riga con almeno un NaN ovunque — su questo dataset cancellerebbe quasi tutto (il 69% delle righe non ha `fulfilled-by`). Errore classico.

##### Assegnazione condizionale con df.loc

`df.loc[maschera, "colonna"] = valore` modifica solo le celle dove la maschera è `True`. È la forma corretta per imputazioni **guidate dalla logica di business**: qui "cancellato + importo mancante = importo 0" è una regola di dominio, non una scelta statistica. Usare sempre `.loc` in scrittura: la forma concatenata `df[maschera]["colonna"] = valore` opera su una copia e genera il `SettingWithCopyWarning` senza modificare nulla.

##### fillna(valore)

Sostituisce tutti i NaN della Series con una costante (o con media/mediana/moda, o con `ffill`/`bfill` per serie temporali). Idempotente: se non ci sono NaN non fa nulla — per questo va bene applicarlo a `Qty` anche se qui è già completa.

#### Il punto metodologico: non imputare alla cieca

Dopo le tre operazioni restano ~2.700 `Amount` NaN su ordini *non* cancellati (in gran parte resi e sostituzioni). Imputarli a 0 sarebbe sbagliato: sono transazioni realmente avvenute di cui non conosciamo l'importo, e azzerarle deprimerebbe artificialmente il fatturato medio. Lasciarli NaN è una decisione, non una dimenticanza: i metodi di aggregazione li escluderanno correttamente.

Due principi da portarsi via: ogni imputazione introduce un'ipotesi sui dati, e va documentata; la strategia giusta dipende dal *perché* il dato manca (vedi teoria 2.1 sul meccanismo dei missing).


## Esercizio 2.3: Analisi Missing Values per Categoria

### Traccia

**Difficoltà:** ⭐⭐

1. Analizza i missing values di `Amount` raggruppati per `Category`.
2. Quale categoria ha più missing values in `Amount`?
3. Crea una tabella che mostri per ogni categoria: numero di ordini, numero di Amount mancanti, percentuale di missing.

**Suggerimento:** Usa `df.groupby('Category')['Amount'].apply(lambda x: x.isna().sum())`

### Codice

```python
"""
Esercizio 2.3 - Analisi Missing Values per Categoria
Difficoltà: **
Teoria: vedi teoria_2_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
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
```

### Teoria applicata e insight

#### In sintesi

Contare i missing per gruppo (qui: per categoria) serve a capire se il dato manca in modo uniforme o concentrato. È il passaggio da "quanti missing ho" a "perché li ho" — e cambia la strategia di gestione.

#### groupby + apply per i missing

`df.groupby("Category")["Amount"].apply(lambda x: x.isna().sum())` spezza la colonna `Amount` in un gruppo per categoria e applica a ciascuno la funzione di conteggio dei NaN. Il risultato è una Series indicizzata per categoria.

Per il report completo conviene `agg()` con le tuple `nome=(colonna, funzione)`:

- `size` conta tutte le righe del gruppo, **NaN inclusi**;
- `count` conta solo i valori **non nulli**.

La differenza `size - count` è essa stessa il numero di missing — un'alternativa elegante alla lambda. Confondere `size` e `count` è un errore frequente che falsa i denominatori delle percentuali.

#### idxmax() vs max()

Su una Series, `max()` restituisce il valore massimo, `idxmax()` l'etichetta dell'indice dove si trova. Per domande tipo "quale categoria ha più missing?" serve `idxmax()`: la risposta è un nome, non un numero.

#### Perché la distribuzione dei missing è diagnostica

Tre scenari possibili quando si analizzano i missing per gruppo:

1. **Percentuali uniformi tra gruppi** → il meccanismo che genera i missing è trasversale. È il caso di questo dataset: ogni categoria ha ~6% di `Amount` mancanti, coerente con l'ipotesi che i missing derivino dalle cancellazioni (che colpiscono tutte le categorie in proporzione simile).
2. **Missing concentrati in pochi gruppi** → problema specifico (es. un fornitore che non trasmette i prezzi di una linea di prodotti). Richiede gestione mirata per gruppo.
3. **Gruppi piccoli con % alte** → attenzione alla base: 50% di missing su 12 righe è statisticamente irrilevante rispetto a 5% su 50.000.

Il conteggio assoluto (domanda 2: la categoria Set ha più missing) e la percentuale (report 3: tutte intorno al 6%) raccontano storie diverse: Set ha più missing solo perché ha più ordini. Senza normalizzare per la dimensione del gruppo, i conteggi assoluti ingannano.


---

# Livello 3: Intermedio-Avanzato - Filtri e Data Cleaning


## Esercizio 3.1: Filtri Base

### Traccia

**Difficoltà:** ⭐⭐

1. Crea un DataFrame contenente solo gli ordini con `Status` che contiene "Shipped".
2. Filtra gli ordini con `Amount` maggiore di 1000 INR.
3. Filtra gli ordini spediti in "MAHARASHTRA" con `Amount` maggiore di 500.
4. Quanti ordini sono stati cancellati (`Status` = "Cancelled")?

**Suggerimento:** Usa `df[df['colonna'] == valore]`, `df[df['colonna'] > valore]`, `df[df['colonna'].str.contains('testo')]`

### Codice

```python
"""
Esercizio 3.1 - Filtri Base
Difficoltà: **
Teoria: vedi teoria_3_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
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
```

### Teoria applicata e insight

#### In sintesi

In pandas non si filtrano le righe con cicli `for`: si costruisce una **maschera booleana** (una Series di True/False lunga quanto il DataFrame) e la si usa come indice. `df[maschera]` restituisce solo le righe dove la maschera vale True.

#### La meccanica

```python
df["Amount"] > 1000          # Series booleana (la maschera)
df[df["Amount"] > 1000]      # DataFrame filtrato
```

Il confronto è **vettorializzato**: viene applicato all'intera colonna in C, senza loop Python. È il motivo per cui pandas è efficiente su 129.000 righe — e il paradigma da interiorizzare: si descrive *quali* righe servono, non *come* iterarle.

I NaN nei confronti numerici producono `False` (un NaN non è né maggiore né minore di nulla), quindi vengono esclusi in silenzio. Comodo, ma da sapere: il filtro `Amount > 1000` scarta anche i 7.795 record senza importo, non solo quelli ≤ 1000.

#### Uguaglianza esatta vs match parziale

| Caso | Strumento | Esempio |
|---|---|---|
| Il valore è una etichetta precisa | `==` | `df["Status"] == "Cancelled"` |
| Il valore è una famiglia di etichette | `.str.contains()` | `df["Status"].str.contains("Shipped")` |

In questo dataset la distinzione non è accademica: esistono 10 varianti di "Shipped". Filtrare con `== "Shipped"` ne cattura una sola (~77.800 righe), `str.contains("Shipped")` le cattura tutte (~110.000). Scegliere male significa sbagliare i numeri del report.

Su `str.contains()` due parametri contano:

- `na=False` — se la colonna ha NaN, il risultato del match sarebbe NaN e l'indicizzazione fallirebbe; con `na=False` i mancanti contano come "no match".
- `regex=True` è il default: caratteri come `(` o `|` nel pattern vanno escapati o si passa `regex=False`.

#### AND con più condizioni

`(cond1) & (cond2)` — l'operatore è `&`, non `and` (che su Series solleva `ValueError: truth value ambiguous`), e le parentesi sono obbligatorie perché `&` ha precedenza più alta dei confronti. Approfondimento nella teoria 3.2.


## Esercizio 3.2: Filtri Multi-Condizione

### Traccia

**Difficoltà:** ⭐⭐

1. Trova tutti gli ordini che sono stati spediti (`Status` contiene "Shipped") E hanno `Amount` > 500 E sono stati spediti in "KARNATAKA".
2. Trova gli ordini con `Qty` maggiore di 1 O `Amount` maggiore di 1000.
3. Trova gli ordini che NON sono stati cancellati e hanno `Amount` tra 300 e 800.
4. Crea un filtro per trovare ordini premium: `Amount` > 75esimo percentile E `Category` in ['Set', 'kurta'].

**Suggerimento:** Usa `&` (AND), `|` (OR), `~` (NOT), `df['colonna'].quantile(0.75)`, `df['colonna'].isin([lista])`

### Codice

```python
"""
Esercizio 3.2 - Filtri Multi-Condizione
Difficoltà: **
Teoria: vedi teoria_3_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Shipped AND Amount > 500 AND ship-state = KARNATAKA
# Tre condizioni in AND: tutte devono essere vere.
# ------------------------------------------------------------------
f1 = df[df["Status"].str.contains("Shipped", na=False)
        & (df["Amount"] > 500)
        & (df["ship-state"] == "KARNATAKA")]
print("1) Shipped & Amount>500 & KARNATAKA:", len(f1))

# ------------------------------------------------------------------
# 2. Qty > 1 OR Amount > 1000
# | = OR: basta che una delle due sia vera.
# ------------------------------------------------------------------
f2 = df[(df["Qty"] > 1) | (df["Amount"] > 1000)]
print("2) Qty>1 | Amount>1000:", len(f2))

# ------------------------------------------------------------------
# 3. NON cancellati AND Amount tra 300 e 800
# ~ = NOT: inverte la maschera. between() e' inclusivo sugli estremi
# ed equivale a (Amount >= 300) & (Amount <= 800), ma e' piu' leggibile.
# ------------------------------------------------------------------
f3 = df[~(df["Status"] == "Cancelled") & df["Amount"].between(300, 800)]
print("3) Non cancellati & Amount in [300, 800]:", len(f3))

# ------------------------------------------------------------------
# 4. Ordini premium: Amount > 75esimo percentile & Category in [Set, kurta]
# quantile(0.75) calcola il terzo quartile sulla colonna;
# isin() verifica l'appartenenza a una lista di valori.
# ------------------------------------------------------------------
p75 = df["Amount"].quantile(0.75)
premium = df[(df["Amount"] > p75) & df["Category"].isin(["Set", "kurta"])]
print("4) 75esimo percentile di Amount: {:.2f} INR".format(p75))
print("   Ordini premium (Amount>p75 & Set/kurta):", len(premium))
print("   Ripartizione per categoria:")
print(premium["Category"].value_counts().to_string())
```

### Teoria applicata e insight

#### In sintesi

Le maschere booleane si combinano con tre operatori bitwise: `&` (AND), `|` (OR), `~` (NOT). Le parentesi attorno a ogni condizione sono obbligatorie. A questi si aggiungono due scorciatoie espressive: `between()` per gli intervalli e `isin()` per le liste di valori.

#### Perché &, | e ~ — e non and, or, not

Gli operatori Python `and`/`or`/`not` chiedono all'oggetto un singolo valore di verità. Una Series di 129.000 booleani non ne ha uno solo: pandas solleva `ValueError: The truth value of a Series is ambiguous`. Gli operatori bitwise `&`, `|`, `~` sono invece sovraccaricati da pandas per operare **elemento per elemento**.

Il prezzo da pagare: `&` e `|` hanno precedenza più alta dei confronti (`>`, `==`). Scritto senza parentesi,

```python
df["Qty"] > 1 | df["Amount"] > 1000     # SBAGLIATO
```

Python valuta prima `1 | df["Amount"]` e il risultato non è quello che intendevi (quando non è direttamente un errore). Da cui la regola meccanica: **ogni condizione tra parentesi, sempre**.

#### Tabella di verità applicata

| Operatore | Significato | Riga inclusa se... |
|---|---|---|
| `(a) & (b)` | AND | entrambe vere |
| `(a) \| (b)` | OR | almeno una vera |
| `~(a)` | NOT | la condizione è falsa |

Nota su `~` con i NaN: `~(df["Status"] == "Cancelled")` include anche le righe con Status NaN (il confronto dà False, il NOT lo rende True). Qui Status non ha missing, ma su colonne con NaN il NOT può "ripescare" righe inattese.

#### Le scorciatoie che migliorano la leggibilità

- `Series.between(a, b)` — intervallo inclusivo `[a, b]`; con `inclusive="neither"` diventa esclusivo. Sostituisce la doppia condizione `(x >= a) & (x <= b)`.
- `Series.isin([v1, v2, ...])` — appartenenza a un insieme. Sostituisce catene di OR; con 2 valori la differenza è estetica, con 20 è sostanziale.
- `Series.quantile(q)` — il valore sotto cui cade la frazione `q` dei dati. `quantile(0.75)` è il terzo quartile: usarlo come soglia (qui per definire gli ordini "premium") rende il filtro **relativo alla distribuzione** invece che a una soglia arbitraria — se i prezzi cambiano, la definizione di premium si adatta da sola.


## Esercizio 3.3: Identificazione e Gestione Outlier

### Traccia

**Difficoltà:** ⭐⭐⭐

1. Calcola la media e la deviazione standard di `Amount`.
2. Identifica gli outlier usando il metodo delle 3 deviazioni standard (valori oltre media ± 3*std).
3. Quanti outlier ci sono? Qual è la percentuale sul totale?
4. Visualizza i primi 10 outlier con le loro informazioni principali.
5. **Opzionale:** Crea un nuovo DataFrame senza gli outlier estremi (oltre 3 std).

**Suggerimento:** Usa `df['colonna'].mean()`, `df['colonna'].std()`, `df[(df['colonna'] > soglia) | (df['colonna'] < soglia)]`

### Codice

```python
"""
Esercizio 3.3 - Identificazione e Gestione Outlier
Difficoltà: ***
Teoria: vedi teoria_3_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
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
```

### Teoria applicata e insight

#### In sintesi

Un outlier è un valore anomalo rispetto alla distribuzione. Il metodo delle 3 deviazioni standard marca come outlier ciò che cade oltre `media ± 3·std`. È semplice e diffuso, ma ha limiti precisi che vanno conosciuti prima di fidarsi del risultato.

#### La regola 3-sigma

Per una distribuzione normale, il 99,73% dei valori cade entro 3 deviazioni standard dalla media. Tutto ciò che sta fuori (0,27% atteso) è "sospetto". In pandas:

```python
soglia_sup = df["Amount"].mean() + 3 * df["Amount"].std()
outlier = df[df["Amount"] > soglia_sup]
```

In questo dataset la soglia inferiore (`media − 3·std`) risulta **negativa**: poiché gli importi non possono essere negativi, esiste solo la coda destra. È un caso tipico delle variabili economiche, asimmetriche per natura.

#### I limiti del metodo — da conoscere, non da ignorare

1. **Assume la normalità**: gli importi di vendita non sono distribuiti normalmente (asimmetria a destra). La % reale di outlier (qui 0,65%) supera lo 0,27% teorico non perché i dati siano "sbagliati", ma perché il modello di riferimento non è quello giusto.
2. **Media e std sono esse stesse sensibili agli outlier**: i valori estremi gonfiano la std, alzando la soglia che dovrebbe individuarli (effetto mascheramento). Alternative robuste: il metodo IQR (`Q1 − 1.5·IQR`, `Q3 + 1.5·IQR`) o lo z-score modificato basato sulla mediana (MAD).
3. **Outlier ≠ errore**: un Set da 5.584 INR è un ordine vero, solo costoso. Gli errori veri (importi negativi, Qty=0 con Amount>0) si cercano con regole logiche (esercizio 3.4), non con la statistica.

#### Decisioni operative

- La **percentuale va calcolata sul denominatore giusto**: i valori non nulli di `Amount` (121.180), perché è su quelli che media e std sono stimate.
- Rimuovere gli outlier con `df[~maschera]` mantiene le righe con `Amount` NaN (il confronto con NaN dà False, il NOT le rende True): comportamento desiderato qui — eliminare outlier non deve trasformarsi in un `dropna` involontario.
- `.copy()` sul risultato evita il `SettingWithCopyWarning` nelle modifiche successive.

Rimuovere o tenere gli outlier è una scelta analitica: per stimare il fatturato si tengono (sono vendite reali); per modellare il "prezzo tipico" si possono escludere o si usa la mediana.


## Esercizio 3.4: Errori Logici

### Traccia

**Difficoltà:** ⭐⭐⭐

1. Trova tutti i record dove `Qty` = 0 ma `Amount` > 0 (inconsistenza logica).
2. Trova i record dove `Amount` < 0 (valore impossibile).
3. Trova i record dove `Qty` < 0 (valore impossibile).
4. Rimuovi tutti i record con errori logici identificati.
5. Crea un report che mostri quanti record sono stati rimossi per ogni tipo di errore.

**Suggerimento:** Usa condizioni multiple con `&`, `df.drop()` o filtri booleani

### Codice

```python
"""
Esercizio 3.4 - Errori Logici
Difficoltà: ***
Teoria: vedi teoria_3_4.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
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
```

### Teoria applicata e insight

#### In sintesi

Gli errori logici sono violazioni di regole di dominio: quantità negative, importi negativi, combinazioni impossibili (Qty=0 con importo positivo). A differenza degli outlier — valori estremi ma plausibili — gli errori logici sono *certamente* sbagliati o incoerenti, e si individuano con condizioni booleane, non con la statistica.

#### Outlier vs errori logici

| | Outlier (3.3) | Errore logico (3.4) |
|---|---|---|
| Definizione | estremo rispetto alla distribuzione | viola una regola del dominio |
| Metodo | statistico (sigma, IQR) | regole booleane esplicite |
| Certezza | sospetto, da valutare | violazione oggettiva |
| Azione tipica | dipende dall'analisi | correggere o rimuovere |

#### Costruire le regole di validazione

Ogni regola è una maschera booleana che marca le righe sospette:

```python
err1 = (df["Qty"] == 0) & (df["Amount"] > 0)   # combinazione incoerente
err2 = df["Amount"] < 0                          # valore impossibile
err3 = df["Qty"] < 0                             # valore impossibile
errori = err1 | err2 | err3                      # unione in OR
df_pulito = df[~errori]
```

Tenere le maschere **separate** (e non un'unica condizione gigante) permette di produrre il report per tipo di errore: in una pipeline professionale sapere *quanti* record viola *quale* regola vale quanto la pulizia stessa.

Avvertenza sul report: le maschere possono sovrapporsi (una riga può violare due regole), quindi la somma dei conteggi per tipo può superare il totale dell'unione. Il numero di righe effettivamente rimosse è `errori.sum()`, non la somma dei singoli conteggi.

#### Il contesto prima della cancellazione

I 5.136 record con `Qty=0` e `Amount>0` di questo dataset hanno tutti `Status = "Cancelled"`: sono ordini annullati che conservano l'importo originale a sistema. Capirlo cambia la decisione possibile:

- per un'analisi del **fatturato effettivo** → rimuoverli (o azzerarne l'Amount) è corretto;
- per un'analisi delle **cancellazioni** (es. fatturato perso, esercizio 6.3) → sono proprio i dati che servono, e cancellarli distruggerebbe l'analisi.

La lezione metodologica: "errore logico" è sempre relativo a una definizione di coerenza che dipende dall'uso dei dati. La regola va dichiarata, applicata e documentata — mai applicata in silenzio.


---

# Livello 4: Avanzato - Feature Engineering


## Esercizio 4.1: Conversione Date

### Traccia

**Difficoltà:** ⭐⭐

1. Converti la colonna `Date` in formato datetime (formato: MM-DD-YY).
2. Estrai il mese in una nuova colonna `mese`.
3. Estrai l'anno in una nuova colonna `anno`.
4. Estrai il giorno della settimana (nome) in una nuova colonna `giorno_settimana`.
5. Quanti ordini ci sono per ogni mese?

**Suggerimento:** Usa `pd.to_datetime()`, `df['Date'].dt.month`, `df['Date'].dt.year`, `df['Date'].dt.day_name()`

### Codice

```python
"""
Esercizio 4.1 - Conversione Date
Difficoltà: **
Teoria: vedi teoria_4_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Conversione di Date in datetime
# Il formato e' MM-DD-YY: lo dichiariamo esplicitamente con format=
# per evitare ambiguita' (04-05-22 = 5 aprile o 4 maggio?)
# e per velocizzare il parsing (~10x rispetto all'inferenza).
# errors='coerce' trasforma le date non parsabili in NaT.
# ------------------------------------------------------------------
print("Tipo di Date prima:", df["Date"].dtype)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
print("1) Tipo di Date dopo:", df["Date"].dtype)
print("   Date non parsate (NaT):", df["Date"].isna().sum())
print("   Intervallo: dal {} al {}".format(df["Date"].min().date(), df["Date"].max().date()))

# ------------------------------------------------------------------
# 2-4. Estrazione di componenti con l'accessor .dt
# Disponibile SOLO su colonne datetime: .dt.month, .dt.year,
# .dt.day_name() ecc.
# ------------------------------------------------------------------
df["mese"] = df["Date"].dt.month
df["anno"] = df["Date"].dt.year
df["giorno_settimana"] = df["Date"].dt.day_name()

print("\n2-4) Nuove colonne (prime 5 righe):")
print(df[["Date", "mese", "anno", "giorno_settimana"]].head(5).to_string())

# ------------------------------------------------------------------
# 5. Ordini per mese
# sort_index() ordina per numero di mese (3=marzo ... 6=giugno),
# mantenendo l'ordine cronologico invece di quello per frequenza.
# ------------------------------------------------------------------
print("\n5) Ordini per mese:")
print(df["mese"].value_counts().sort_index().to_string())
# Il dataset copre fine marzo - giugno 2022: il valore basso di
# marzo (mese 3) non e' un calo, e' una copertura parziale del mese.
```

### Teoria applicata e insight

#### In sintesi

Finché `Date` è una stringa, è solo testo: niente ordinamento cronologico affidabile, niente estrazione di mese o giorno, niente analisi temporali. `pd.to_datetime()` la converte in `datetime64[ns]`, sbloccando l'accessor `.dt` con tutte le componenti temporali.

#### pd.to_datetime() fatto bene

```python
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
```

Tre scelte, tre motivi:

1. **`format="%m-%d-%y"` esplicito** — `04-05-22` è ambiguo: 5 aprile (convenzione USA) o 4 maggio (convenzione europea)? Lasciare che pandas indovini significa accettare il rischio di un'interpretazione sbagliata *silenziosa* — l'errore peggiore, perché non produce eccezioni, solo risultati errati. Dichiarare il formato elimina l'ambiguità e accelera il parsing di un ordine di grandezza (niente inferenza riga per riga).
2. **`errors="coerce"`** — le stringhe non parsabili diventano `NaT` (Not a Time, l'equivalente datetime del NaN) invece di far fallire l'intera conversione. Subito dopo si contano i NaT: se sono tanti, il formato dichiarato è sbagliato.
3. **Verifica dell'intervallo** — `min()` e `max()` dopo la conversione confermano che le date cadono nel periodo atteso (qui: 31 marzo – 29 giugno 2022). È il test più rapido per scoprire un formato invertito.

I codici di formato principali: `%d` giorno, `%m` mese, `%y` anno a 2 cifre, `%Y` anno a 4 cifre, `%H:%M:%S` per l'orario.

#### L'accessor .dt

Su una colonna datetime, `.dt` espone le componenti senza loop:

| Espressione | Risultato |
|---|---|
| `.dt.year` / `.dt.month` / `.dt.day` | componenti numeriche |
| `.dt.day_name()` / `.dt.month_name()` | nomi ("Monday", "April") |
| `.dt.dayofweek` | 0=lunedì ... 6=domenica |
| `.dt.quarter` | trimestre |
| `.dt.to_period("M")` | periodo mensile (es. 2022-04), utile per groupby |

Materializzare `mese`, `anno`, `giorno_settimana` come colonne (feature engineering temporale) conviene quando verranno riusate in più aggregazioni: si paga il calcolo una volta sola.

#### Avvertenza sulla copertura temporale

Il conteggio per mese mostra marzo con ~170 ordini contro i ~38.000 di aprile: marzo è presente solo con l'ultimo giorno. Qualsiasi confronto "mese su mese" che includa mesi parziali è fuorviante — un punto che tornerà nell'analisi temporale (esercizio 6.1).


## Esercizio 4.2: Colonne Derivate

### Traccia

**Difficoltà:** ⭐⭐

1. Crea una colonna `prezzo_per_unita` che divide `Amount` per `Qty` (gestisci la divisione per zero).
2. Crea una colonna `is_premium` che è `True` se `Amount` è maggiore del 75esimo percentile, altrimenti `False`.
3. Crea una colonna `is_cancelled` che è `True` se `Status` contiene "Cancelled".
4. Crea una colonna `regione_nord` che è `True` se `ship-state` è in ['MAHARASHTRA', 'DELHI', 'UTTAR PRADESH'].

**Suggerimento:** Usa operazioni aritmetiche, `df['colonna'].quantile()`, `df['colonna'].str.contains()`, `df['colonna'].isin()`

### Codice

```python
"""
Esercizio 4.2 - Colonne Derivate
Difficoltà: **
Teoria: vedi teoria_4_2.md
"""

from pathlib import Path
import numpy as np
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. prezzo_per_unita = Amount / Qty, gestendo la divisione per zero
# Con Qty=0 la divisione darebbe inf: np.where applica la divisione
# solo dove Qty > 0, altrimenti NaN ("prezzo non definito").
# ------------------------------------------------------------------
df["prezzo_per_unita"] = np.where(df["Qty"] > 0, df["Amount"] / df["Qty"], np.nan)
print("1) prezzo_per_unita (statistiche):")
print(df["prezzo_per_unita"].describe().round(2).to_string())

# ------------------------------------------------------------------
# 2. is_premium: Amount oltre il 75esimo percentile
# Confronto vettorializzato -> colonna booleana. I NaN di Amount
# producono False (non possiamo dire che siano premium).
# ------------------------------------------------------------------
p75 = df["Amount"].quantile(0.75)
df["is_premium"] = df["Amount"] > p75
print("\n2) is_premium (soglia {:.0f} INR):".format(p75))
print(df["is_premium"].value_counts().to_string())

# ------------------------------------------------------------------
# 3. is_cancelled: Status contiene "Cancelled"
# str.contains con na=False per robustezza.
# ------------------------------------------------------------------
df["is_cancelled"] = df["Status"].str.contains("Cancelled", na=False)
print("\n3) is_cancelled:")
print(df["is_cancelled"].value_counts().to_string())

# ------------------------------------------------------------------
# 4. regione_nord: ship-state in una lista di stati
# NB: la lista include MAHARASHTRA come da traccia, anche se
# geograficamente e' uno stato dell'India occidentale.
# ------------------------------------------------------------------
stati_nord = ["MAHARASHTRA", "DELHI", "UTTAR PRADESH"]
df["regione_nord"] = df["ship-state"].isin(stati_nord)
print("\n4) regione_nord:")
print(df["regione_nord"].value_counts().to_string())

print("\nAnteprima delle 4 nuove colonne:")
cols = ["Amount", "Qty", "prezzo_per_unita", "is_premium", "is_cancelled", "regione_nord"]
print(df[cols].head(8).to_string())
```

### Teoria applicata e insight

#### In sintesi

Una colonna derivata trasforma dati grezzi in segnali analitici: `Amount/Qty` diventa un prezzo unitario confrontabile, una soglia sul percentile diventa il flag `is_premium`. La regola d'oro: tutto vettorializzato, niente cicli, e i casi limite (divisione per zero, NaN) gestiti esplicitamente.

#### Aritmetica vettorializzata e divisione per zero

`df["Amount"] / df["Qty"]` opera elemento per elemento. Ma con `Qty = 0` il risultato è `inf` (o `NaN` per 0/0) — valori che inquinano medie e grafici in silenzio. La soluzione:

```python
np.where(df["Qty"] > 0, df["Amount"] / df["Qty"], np.nan)
```

`np.where(condizione, se_vero, se_falso)` è l'if-else vettorializzato. Scegliere `NaN` (e non 0) per i casi indefiniti è concettualmente corretto: il prezzo unitario di un ordine con quantità zero *non esiste*, non vale zero. Con 0 al suo posto, la media dei prezzi unitari risulterebbe artificiosamente bassa.

#### Flag booleani come feature

Le colonne booleane (`is_premium`, `is_cancelled`, `regione_nord`) sono il formato più versatile per le analisi successive:

- `df["is_cancelled"].mean()` dà direttamente il **tasso** di cancellazione (True=1, False=0);
- si combinano nei filtri senza ricalcolare le condizioni;
- in `groupby` aggregano in modo naturale (`sum` = conteggio dei True).

Tre meccanismi di costruzione, già visti nei filtri ma qui *materializzati* in colonne:

| Meccanismo | Esempio | Nota |
|---|---|---|
| soglia statistica | `Amount > quantile(0.75)` | soglia relativa alla distribuzione, non hard-coded |
| match testuale | `str.contains("Cancelled", na=False)` | cattura anche eventuali varianti composte |
| appartenenza | `isin(["MAHARASHTRA", ...])` | leggibile e estendibile |

Attenzione semantica ai NaN: `Amount NaN > p75` dà `False`, quindi gli ordini senza importo risultano "non premium". È un'assunzione (non sappiamo se lo fossero), accettabile purché consapevole.

#### Quando materializzare una colonna

Creare la colonna conviene se il valore verrà riusato (più aggregazioni, più filtri) o se rende il codice leggibile (`df[df["is_premium"]]` si spiega da solo). Per un uso singolo, meglio il filtro inline: ogni colonna in più costa memoria — su 129.000 righe poco, su dataset da milioni di righe no.


## Esercizio 4.3: Feature Engineering Avanzato

### Traccia

**Difficoltà:** ⭐⭐⭐

1. Crea una colonna `stagione` basata sul mese:
   - Inverno: 12, 1, 2
   - Primavera: 3, 4, 5
   - Estate: 6, 7, 8
   - Autunno: 9, 10, 11

2. Crea una colonna `tipo_ordine`:
   - "Bulk" se Qty >= 3
   - "Standard" se Qty = 1 o 2
   - "Zero" se Qty = 0

3. Crea una colonna `canale_fulfilment` che combina `Fulfilment` e `Sales Channel `.

4. Crea una colonna `prezzo_unita_categoria` che calcola il prezzo per unità normalizzato rispetto alla media della categoria (`prezzo_per_unita` / media_prezzo_per_unita_categoria).

**Suggerimento:** Usa `np.where()`, `pd.cut()`, `df.apply()` con funzioni lambda, `groupby().transform()` per calcoli per gruppo

### Codice

```python
"""
Esercizio 4.3 - Feature Engineering Avanzato
Difficoltà: ***
Teoria: vedi teoria_4_3.md
"""

from pathlib import Path
import numpy as np
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# Prerequisiti dagli esercizi precedenti: data e prezzo per unita'
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month
df["prezzo_per_unita"] = np.where(df["Qty"] > 0, df["Amount"] / df["Qty"], np.nan)

# ------------------------------------------------------------------
# 1. Colonna 'stagione' a partire dal mese
# map() con dizionario: esplicito e leggibile per mapping discreti.
# ------------------------------------------------------------------
mappa_stagioni = {12: "Inverno", 1: "Inverno", 2: "Inverno",
                  3: "Primavera", 4: "Primavera", 5: "Primavera",
                  6: "Estate", 7: "Estate", 8: "Estate",
                  9: "Autunno", 10: "Autunno", 11: "Autunno"}
df["stagione"] = df["mese"].map(mappa_stagioni)
print("1) Distribuzione stagioni:")
print(df["stagione"].value_counts().to_string())

# ------------------------------------------------------------------
# 2. Colonna 'tipo_ordine' con np.select: piu' condizioni ordinate,
# la prima vera vince. Piu' chiaro di if annidati in np.where.
# ------------------------------------------------------------------
condizioni = [df["Qty"] >= 3, df["Qty"].between(1, 2), df["Qty"] == 0]
valori = ["Bulk", "Standard", "Zero"]
df["tipo_ordine"] = np.select(condizioni, valori, default="Altro")
print("\n2) Distribuzione tipo_ordine:")
print(df["tipo_ordine"].value_counts().to_string())

# ------------------------------------------------------------------
# 3. canale_fulfilment: concatenazione di due colonne testuali
# Attenzione al nome 'Sales Channel ' CON spazio finale!
# ------------------------------------------------------------------
df["canale_fulfilment"] = df["Fulfilment"] + " - " + df["Sales Channel "]
print("\n3) Distribuzione canale_fulfilment:")
print(df["canale_fulfilment"].value_counts().to_string())

# ------------------------------------------------------------------
# 4. prezzo_unita_categoria: prezzo per unita' normalizzato sulla
# media della propria categoria.
# groupby().transform('mean') calcola la media PER GRUPPO ma
# restituisce una Series allineata riga per riga al DataFrame:
# e' questo che permette la divisione diretta.
# Valore 1.0 = prezzo nella media della categoria; 1.5 = 50% sopra.
# ------------------------------------------------------------------
media_cat = df.groupby("Category")["prezzo_per_unita"].transform("mean")
df["prezzo_unita_categoria"] = df["prezzo_per_unita"] / media_cat
print("\n4) prezzo_unita_categoria (statistiche):")
print(df["prezzo_unita_categoria"].describe().round(3).to_string())
print("\nEsempio (prime 5 righe con categoria):")
cols = ["Category", "prezzo_per_unita", "prezzo_unita_categoria"]
print(df[cols].head(5).to_string())
```

### Teoria applicata e insight

#### In sintesi

Quattro tecniche per costruire feature non banali: `map()` per i mapping discreti, `np.select()` per la logica multi-condizione, la concatenazione di stringhe per le feature composite, e `groupby().transform()` per normalizzare un valore rispetto al proprio gruppo — la tecnica più potente delle quattro.

#### map() — dizionario come funzione

`df["mese"].map(dizionario)` sostituisce ogni valore con il corrispondente nel dizionario (NaN se la chiave manca — controllare sempre i NaN dopo un map). Per mapping statici è preferibile ad `apply()` con if-elif: il dizionario *è* la documentazione della regola.

#### np.select() — la catena di condizioni

```python
np.select([cond1, cond2, cond3], [val1, val2, val3], default="Altro")
```

Valuta le condizioni in ordine: la prima vera assegna il valore. Vantaggi rispetto a `np.where` annidati: leggibilità con 3+ rami, e il `default` esplicito che intercetta i casi non previsti — se nel risultato compare "Altro", c'è un caso che non avevi considerato. È anche molto più veloce di `df.apply(lambda ...)` riga per riga, che resta l'ultima spiaggia per logiche non vettorializzabili.

In alternativa, per fasce numeriche contigue (es. fasce di prezzo) esiste `pd.cut()`, che vedrai nell'esercizio 6.3.

#### Feature composite testuali

`df["Fulfilment"] + " - " + df["Sales Channel "]` concatena elemento per elemento. Utile quando l'interazione tra due dimensioni conta più delle dimensioni separate. Promemoria: il nome `Sales Channel ` ha lo spazio finale — il `KeyError` su questo nome è quasi un rito di passaggio con questo dataset.

#### transform() — il cuore dell'esercizio

`groupby("Category")["prezzo"].transform("mean")` calcola la media per categoria ma, a differenza di `agg()`, restituisce una Series **lunga quanto il DataFrame**, dove ogni riga contiene la media del proprio gruppo:

| | `agg("mean")` | `transform("mean")` |
|---|---|---|
| Forma output | una riga per gruppo | una riga per riga originale |
| Uso tipico | report aggregati | nuove colonne, normalizzazioni |

È questo allineamento che consente `df["prezzo"] / media_del_gruppo` senza merge. Il risultato — prezzo unitario relativo alla categoria — è una feature *context-aware*: un kurta da 600 INR è caro per i kurta (indice ~1,3), un Set da 600 INR è economico per i Set (~0,75). Il valore assoluto non lo direbbe; il rapporto sì.

Questa normalizzazione per gruppo è un pattern ricorrente in analisi e machine learning: rende confrontabili osservazioni che appartengono a popolazioni con scale diverse.


---

# Livello 5: Avanzato - GroupBy e Aggregazioni


## Esercizio 5.1: Aggregazioni Base

### Traccia

**Difficoltà:** ⭐⭐

1. Calcola il totale di `Amount` per ogni `Category`.
2. Conta il numero di ordini per ogni `ship-state`.
3. Calcola la media di `Amount` per ogni `Status`.
4. Trova il valore massimo e minimo di `Qty` per ogni `Category`.

**Suggerimento:** Usa `df.groupby('colonna')['colonna2'].agg(['sum', 'count', 'mean', 'max', 'min'])`

### Codice

```python
"""
Esercizio 5.1 - Aggregazioni Base
Difficoltà: **
Teoria: vedi teoria_5_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Totale Amount per Category
# groupby('Category') partiziona le righe; ['Amount'].sum() somma
# l'importo dentro ogni partizione (NaN esclusi automaticamente).
# ------------------------------------------------------------------
print("1) Fatturato totale per categoria (INR):")
print(df.groupby("Category")["Amount"].sum()
        .sort_values(ascending=False).round(0).to_string())

# ------------------------------------------------------------------
# 2. Numero di ordini per ship-state
# size() conta le righe del gruppo (NaN inclusi).
# Mostriamo i top 10 per leggibilita' (i 'stati' distinti sono ~70,
# con parecchi duplicati sporchi tipo 'Goa'/'GOA').
# ------------------------------------------------------------------
print("\n2) Numero di ordini per stato (top 10):")
print(df.groupby("ship-state").size()
        .sort_values(ascending=False).head(10).to_string())

# ------------------------------------------------------------------
# 3. Media di Amount per Status
# ------------------------------------------------------------------
print("\n3) Amount medio per Status:")
print(df.groupby("Status")["Amount"].mean()
        .sort_values(ascending=False).round(2).to_string())

# ------------------------------------------------------------------
# 4. Max e min di Qty per Category
# agg() con lista di funzioni produce una colonna per funzione.
# ------------------------------------------------------------------
print("\n4) Qty max e min per categoria:")
print(df.groupby("Category")["Qty"].agg(["max", "min"]).to_string())
```

### Teoria applicata e insight

#### In sintesi

`groupby` implementa il pattern **split-apply-combine**: dividi le righe in gruppi secondo una chiave, applica una funzione a ogni gruppo, ricombina i risultati in una struttura unica. È lo strumento con cui una tabella di 129.000 transazioni diventa un report di 9 categorie.

#### La meccanica

```python
df.groupby("Category")["Amount"].sum()
#  └── split ──┘ └─ selezione ─┘ └ apply+combine ┘
```

1. **Split**: le righe vengono partizionate per valore di `Category`. Nessun calcolo avviene qui — `df.groupby(...)` da solo restituisce un oggetto lazy.
2. **Selezione**: `["Amount"]` limita il calcolo a una colonna (più efficiente che aggregare tutto).
3. **Apply + combine**: `sum()` calcola la somma per ogni gruppo e ricompone una Series indicizzata per categoria.

Il risultato ha come **indice** la chiave di raggruppamento: per riportarla a colonna normale si usa `.reset_index()` (utile per merge o export).

#### Le aggregazioni fondamentali

| Funzione | Calcola | Nota sui NaN |
|---|---|---|
| `sum()` | somma | esclusi |
| `mean()` | media | esclusi |
| `count()` | valori non nulli | **esclusi** |
| `size()` | righe del gruppo | **inclusi** |
| `max()` / `min()` | estremi | esclusi |
| `nunique()` | valori distinti | esclusi |

La coppia `count` vs `size` è la trappola ricorrente: su `Amount` (6% di NaN) i due conteggi differiscono di migliaia di unità. Per "quanti ordini" serve `size` (o `nunique` su `Order ID` se l'unità è l'ordine, vedi teoria 1.2).

`agg(["max", "min"])` applica più funzioni in un colpo e restituisce un DataFrame con una colonna per funzione — l'anticamera dei report multi-metrica (esercizio 5.2).

#### Cosa dicono i numeri

Due osservazioni dai risultati che meritano attenzione metodologica:

- La classifica per fatturato (Set > kurta > Western Dress) non coincide con quella per numero di righe (Set e kurta quasi pari): i Set costano di più. Fatturato e volume sono domande diverse.
- `groupby("ship-state")` rivela ~70 "stati", molti dei quali duplicati sporchi (`Goa`/`GOA`, `delhi`/`DELHI`): il groupby aggrega *etichette*, non entità reali. Senza normalizzazione delle stringhe (es. `.str.upper().str.strip()`), i totali per stato sono frammentati.


## Esercizio 5.2: Aggregazioni Multiple

### Traccia

**Difficoltà:** ⭐⭐⭐

1. Crea un report per `Category` che mostri:
   - Somma di `Amount` (fatturato totale)
   - Numero di ordini
   - Media di `Amount`
   - Deviazione standard di `Amount`

2. Crea un report per `ship-state` che mostri:
   - Totale fatturato (somma di `Amount`)
   - Numero di ordini unici
   - Prezzo medio per ordine
   - Top categoria venduta (categoria con più ordini)

3. Ordina i risultati per fatturato decrescente e mostra i top 10.

**Suggerimento:** Usa `df.groupby().agg({'col1': 'sum', 'col2': 'count', 'col3': 'mean', 'col4': 'std'})`, `df.sort_values()`

### Codice

```python
"""
Esercizio 5.2 - Aggregazioni Multiple
Difficoltà: ***
Teoria: vedi teoria_5_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# ------------------------------------------------------------------
# 1. Report per Category: fatturato, n. ordini, media e std di Amount
# Named aggregation: nome_colonna=(colonna_sorgente, funzione).
# Produce nomi di colonna puliti, senza MultiIndex.
# ------------------------------------------------------------------
report_cat = df.groupby("Category").agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
    media_amount=("Amount", "mean"),
    std_amount=("Amount", "std"),
).round(2).sort_values("fatturato", ascending=False)
print("1) Report per categoria:")
print(report_cat.to_string())

# ------------------------------------------------------------------
# 2. Report per ship-state: fatturato, ordini unici, prezzo medio,
# top categoria. Per la "top categoria" serve una funzione custom:
# value_counts().idxmax() = il valore piu' frequente (la moda).
# ------------------------------------------------------------------
def top_categoria(serie):
    """Categoria piu' frequente del gruppo."""
    return serie.value_counts().idxmax()

report_stato = df.groupby("ship-state").agg(
    fatturato=("Amount", "sum"),
    ordini_unici=("Order ID", "nunique"),
    prezzo_medio=("Amount", "mean"),
    top_categoria=("Category", top_categoria),
).round(2)

# ------------------------------------------------------------------
# 3. Top 10 per fatturato decrescente
# ------------------------------------------------------------------
print("\n2-3) Report per stato - top 10 per fatturato:")
print(report_stato.sort_values("fatturato", ascending=False).head(10).to_string())
```

### Teoria applicata e insight

#### In sintesi

Un report reale richiede più metriche da più colonne, calcolate in un solo passaggio. Lo strumento moderno è la **named aggregation**: `agg(nome=(colonna, funzione))`, che produce colonne con nomi puliti, accetta funzioni custom e tiene il codice autodocumentato.

#### Le tre sintassi di agg() a confronto

```python
# 1. Lista di funzioni: stessa colonna, piu' funzioni -> MultiIndex
df.groupby("Category")["Amount"].agg(["sum", "mean"])

# 2. Dizionario: colonne diverse, funzioni diverse -> nomi grezzi
df.groupby("Category").agg({"Amount": "sum", "Order ID": "count"})

# 3. Named aggregation (consigliata, pandas >= 0.25)
df.groupby("Category").agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
)
```

La terza vince su due fronti: i nomi delle colonne di output sono espliciti (niente `("Amount", "sum")` da rinominare a posteriori) e ogni metrica dichiara da quale colonna proviene. In un report che finirà davanti ad altri, i nomi contano.

#### Funzioni custom nelle aggregazioni

Qualsiasi funzione che riceve una Series (il gruppo) e restituisce uno scalare può entrare in `agg`:

```python
def top_categoria(serie):
    return serie.value_counts().idxmax()   # la moda del gruppo
```

È il modo per rispondere a domande non standard ("qual è la categoria più venduta in ogni stato?"). Costo: le funzioni Python custom non sono ottimizzate in C come `sum` o `mean` — su gruppi numerosi si sente. Se esiste un'aggregazione nativa equivalente, va preferita.

#### Scelte che cambiano i numeri

- **`size` vs `nunique` su Order ID**: nel report per categoria abbiamo contato le righe (`size`), in quello per stato gli ordini distinti (`nunique`). Sono metriche legittime entrambe, ma diverse (~7% di scarto): un report serio dichiara quale sta usando.
- **La std accanto alla media**: la deviazione standard per categoria dice quanto i prezzi sono dispersi. Set ha la std più alta (293 INR contro i 149 di kurta): prezzi eterogenei, la media da sola è meno rappresentativa.
- **`sort_values` + `head(10)`**: ordinare per la metrica di business (fatturato) e tagliare è il formato standard di un top-N. Ordina sempre *dopo* l'aggregazione, mai prima — è gratis sul risultato aggregato, costoso sul dataset intero.


## Esercizio 5.3: GroupBy Multi-Livello

### Traccia

**Difficoltà:** ⭐⭐⭐

1. Crea un report che aggrega per `Category` e `ship-state`:
   - Totale vendite (somma di `Amount`)
   - Numero di ordini
   - Prezzo medio ordine (media di `Amount`)

2. Crea un report che aggrega per `mese` e `Category`:
   - Totale vendite per mese-categoria
   - Numero di ordini per mese-categoria

3. Trova la combinazione mese-categoria con il fatturato più alto.

**Suggerimento:** Usa `df.groupby(['col1', 'col2'])`, `.reset_index()`, `.sort_values()`

### Codice

```python
"""
Esercizio 5.3 - GroupBy Multi-Livello
Difficoltà: ***
Teoria: vedi teoria_5_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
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
```

### Teoria applicata e insight

#### In sintesi

Raggruppare per due (o più) chiavi — `groupby(["Category", "ship-state"])` — produce una riga per ogni *combinazione* osservata. Il risultato ha un indice gerarchico (MultiIndex) che conviene quasi sempre appiattire con `reset_index()` prima di ordinare, filtrare o esportare.

#### Come funziona il raggruppamento multiplo

Con una lista di chiavi, il "split" avviene sulle combinazioni: 9 categorie × ~70 stati genera fino a 630 gruppi potenziali, ma solo le combinazioni **realmente presenti** nei dati compaiono nel risultato (qui ~400). Le combinazioni assenti non sono righe a zero: semplicemente non esistono — dettaglio rilevante se poi si fanno join o si calcolano medie "per combinazione".

L'ordine delle chiavi nella lista non cambia i numeri, solo l'organizzazione dell'indice: `["mese", "Category"]` raggruppa prima per mese, dentro ogni mese per categoria.

#### MultiIndex: quando tenerlo, quando appiattirlo

Il risultato di un groupby multiplo ha un indice a due livelli. Due strade:

- **Tenerlo** se serve la selezione gerarchica: `rep.loc[(4, "Set")]` estrae direttamente la combinazione aprile-Set; `rep.xs("Set", level="Category")` taglia per un solo livello.
- **Appiattirlo** con `reset_index()` per il resto: `sort_values` su più colonne, `query`, merge, export CSV. I MultiIndex sono potenti ma fragili da manipolare; nella pratica analitica il flusso `groupby → agg → reset_index → sort_values` è il pattern standard dei report.

#### Trovare il massimo di un report aggregato

Per "quale combinazione ha il fatturato più alto?" due idiomi equivalenti:

```python
rep.sort_values("totale_vendite", ascending=False).iloc[0]   # ordina e prendi il primo
rep.loc[rep["totale_vendite"].idxmax()]                       # indice del massimo
```

`idxmax()` è O(n) e più esplicito; `sort_values + iloc[0]` è comodo se comunque serve la classifica completa. Il risultato qui — aprile + Set, ~15,5 milioni INR — combina il mese a maggior volume con la categoria a maggior prezzo medio: il drill-down su due dimensioni rivela ciò che i due groupby separati non mostrano, cioè *dove* si concentra davvero il fatturato.

Avvertenza pratica: ogni livello in più moltiplica i gruppi e assottiglia i dati per gruppo. Con tre o quattro chiavi molte combinazioni contengono una manciata di righe, e medie o percentuali calcolate su 5 osservazioni non sono statistiche, sono aneddoti.


## Esercizio 5.4: Aggregazioni con Filtri

### Traccia

**Difficoltà:** ⭐⭐⭐

1. Calcola le statistiche di vendita (totale, media, count) per categoria, considerando SOLO gli ordini con `Status` che contiene "Shipped".

2. Crea un report mensile che mostri:
   - Totale vendite per mese (solo ordini shipped)
   - Numero di ordini per mese
   - Confronta con il totale (inclusi cancellati) per vedere la percentuale di ordini completati.

3. Per ogni stato, calcola:
   - Fatturato totale
   - Fatturato da ordini premium (Amount > 75esimo percentile)
   - Percentuale di ordini premium sul totale

**Suggerimento:** Filtra prima con `df[condizione]` poi applica `groupby()`, oppure usa `df.groupby().filter()`

### Codice

```python
"""
Esercizio 5.4 - Aggregazioni con Filtri
Difficoltà: ***
Teoria: vedi teoria_5_4.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month

# Maschera riutilizzabile: ordini spediti
shipped = df["Status"].str.contains("Shipped", na=False)

# ------------------------------------------------------------------
# 1. Statistiche per categoria SOLO sugli ordini shipped
# Pattern "filtra poi raggruppa": df[maschera].groupby(...)
# ------------------------------------------------------------------
print("1) Vendite per categoria (solo Shipped):")
rep1 = df[shipped].groupby("Category").agg(
    totale=("Amount", "sum"),
    media=("Amount", "mean"),
    n_ordini=("Order ID", "size"),
).round(2).sort_values("totale", ascending=False)
print(rep1.to_string())

# ------------------------------------------------------------------
# 2. Report mensile: shipped vs totale e % di completamento
# Due aggregazioni (filtrata e completa) unite per indice.
# ------------------------------------------------------------------
mensile_shipped = df[shipped].groupby("mese").agg(
    vendite_shipped=("Amount", "sum"),
    ordini_shipped=("Order ID", "size"),
)
mensile_tot = df.groupby("mese").agg(
    ordini_totali=("Order ID", "size"),
)
rep2 = mensile_shipped.join(mensile_tot)
rep2["pct_completati"] = (rep2["ordini_shipped"] / rep2["ordini_totali"] * 100).round(2)
print("\n2) Report mensile shipped vs totale:")
print(rep2.round(2).to_string())

# ------------------------------------------------------------------
# 3. Per stato: fatturato totale, fatturato premium, % ordini premium
# La colonna booleana is_premium si aggrega con sum (conta i True)
# e mean (proporzione di True): niente doppio groupby.
# ------------------------------------------------------------------
p75 = df["Amount"].quantile(0.75)
df["is_premium"] = df["Amount"] > p75
df["amount_premium"] = df["Amount"].where(df["is_premium"], 0)  # 0 se non premium

rep3 = df.groupby("ship-state").agg(
    fatturato_totale=("Amount", "sum"),
    fatturato_premium=("amount_premium", "sum"),
    pct_ordini_premium=("is_premium", "mean"),
).round(2)
rep3["pct_ordini_premium"] = (rep3["pct_ordini_premium"] * 100).round(2)
print("\n3) Report premium per stato (top 10 per fatturato):")
print(rep3.sort_values("fatturato_totale", ascending=False).head(10).to_string())
```

### Teoria applicata e insight

#### In sintesi

Tre pattern per combinare filtri e aggregazioni: filtrare *prima* del groupby (il caso più comune), unire due aggregazioni con `join` per confrontare sottoinsieme e totale, e usare colonne booleane/condizionali per calcolare metriche filtrate *dentro* un solo groupby. Saperli alternare evita codice contorto e doppi conteggi.

#### Pattern 1: filtra, poi raggruppa

```python
df[shipped].groupby("Category").agg(...)
```

Quando la domanda riguarda solo un sottoinsieme ("vendite per categoria *degli ordini spediti*"), si restringe prima e si aggrega dopo. Semplice e leggibile. Da non confondere con `groupby().filter()`, che fa altro: elimina **interi gruppi** in base a una proprietà del gruppo (es. "tieni solo le categorie con più di 1.000 ordini"), non singole righe.

#### Pattern 2: due aggregazioni + join

Per confrontare il sottoinsieme con il totale (ordini shipped vs tutti, mese per mese) servono due basi di calcolo diverse: si aggregano separatamente e si uniscono per indice con `join`. La metrica derivata — qui `% completati = shipped / totali` — si calcola sul risultato unito.

Questo è anche il punto dove emerge l'insight del dataset: il tasso di completamento è stabile (~85%) nei tre mesi da aprile a giugno, quindi il calo di fatturato da aprile a giugno è un calo di domanda, non un peggioramento operativo.

#### Pattern 3: la colonna condizionale dentro un solo groupby

Il trucco più elegante dei tre. Una colonna booleana si aggrega direttamente:

- `sum` su booleani = numero di True (gli ordini premium);
- `mean` su booleani = **proporzione** di True (la % di ordini premium) — perché True vale 1 e False 0.

E per le somme condizionali, `Series.where(condizione, 0)` crea una colonna che vale l'importo se la condizione è vera, 0 altrimenti: la sua somma per gruppo è il "fatturato premium" senza secondo groupby né merge.

```python
df["amount_premium"] = df["Amount"].where(df["is_premium"], 0)
df.groupby("stato").agg(premium=("amount_premium", "sum"))
```

È l'equivalente pandas di `SUM(CASE WHEN ... THEN amount ELSE 0 END)` in SQL.

#### Quale pattern scegliere

Un solo sottoinsieme → pattern 1. Confronto sottoinsieme/totale → pattern 2 o 3. Molte metriche condizionali diverse nello stesso report → pattern 3, che mantiene tutto in un groupby e scala meglio in leggibilità.


---

# Livello 6: Esperto - Analisi Complesse


## Esercizio 6.1: Analisi Temporale

### Traccia

**Difficoltà:** ⭐⭐⭐⭐

1. Crea un'analisi temporale che mostri:
   - Fatturato totale per mese
   - Numero di ordini per mese
   - Media ordine per mese
   - Trend crescente o decrescente?

2. Identifica il mese con il fatturato più alto e quello con il più basso.

3. Calcola la crescita percentuale mese su mese del fatturato.

4. Quale giorno della settimana ha più ordini? E quale ha il fatturato più alto?

**Suggerimento:** Usa `groupby()` su colonne temporali, `pct_change()` per calcolare variazioni percentuali

### Codice

```python
"""
Esercizio 6.1 - Analisi Temporale
Difficoltà: ****
Teoria: vedi teoria_6_1.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
df["mese"] = df["Date"].dt.month
df["giorno_settimana"] = df["Date"].dt.day_name()

# ------------------------------------------------------------------
# 1. Analisi mensile: fatturato, ordini, media ordine
# Nota metodologica: marzo 2022 e' presente con UN solo giorno
# (31/03) -> lo escludiamo dai confronti di trend per non falsarli.
# ------------------------------------------------------------------
mensile = df.groupby("mese").agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
    media_ordine=("Amount", "mean"),
).round(2)
print("1) Analisi mensile (marzo = 1 solo giorno di dati!):")
print(mensile.to_string())

apr_giu = mensile.drop(index=3)  # senza marzo (1 solo giorno); giugno arriva al 29/06
trend = "decrescente" if apr_giu["fatturato"].is_monotonic_decreasing else \
        "crescente" if apr_giu["fatturato"].is_monotonic_increasing else "misto"
print("   Trend del fatturato mensile apr-giu (senza marzo):", trend)

# ------------------------------------------------------------------
# 2. Mese migliore e peggiore (senza marzo)
# ------------------------------------------------------------------
print("\n2) Mese con fatturato max: {} | min: {} (senza marzo)".format(
    apr_giu["fatturato"].idxmax(), apr_giu["fatturato"].idxmin()))

# ------------------------------------------------------------------
# 3. Crescita percentuale mese su mese
# pct_change() calcola (valore - valore_precedente) / valore_precedente.
# La prima riga e' NaN (non ha un mese precedente).
# ------------------------------------------------------------------
mensile["crescita_pct"] = (mensile["fatturato"].pct_change() * 100).round(2)
print("\n3) Crescita % mese su mese del fatturato:")
print(mensile[["fatturato", "crescita_pct"]].to_string())
print("   (il +28261% di aprile e' l'artefatto del marzo parziale)")

# ------------------------------------------------------------------
# 4. Giorno della settimana: ordini e fatturato
# reindex() forza l'ordine naturale dei giorni invece dell'ordine
# alfabetico o per valore.
# ------------------------------------------------------------------
ordine_giorni = ["Monday", "Tuesday", "Wednesday", "Thursday",
                 "Friday", "Saturday", "Sunday"]
settimana = df.groupby("giorno_settimana").agg(
    n_ordini=("Order ID", "size"),
    fatturato=("Amount", "sum"),
).reindex(ordine_giorni).round(0)
print("\n4) Ordini e fatturato per giorno della settimana:")
print(settimana.to_string())
print("   Giorno con piu' ordini: {} | con fatturato max: {}".format(
    settimana["n_ordini"].idxmax(), settimana["fatturato"].idxmax()))
```

### Teoria applicata e insight

#### In sintesi

L'analisi temporale aggrega le metriche lungo il tempo (mese, giorno della settimana) e ne misura l'evoluzione con `pct_change()`. Il rischio principale non è tecnico ma metodologico: confrontare periodi non confrontabili — qui, un marzo con un solo giorno di dati contro mesi interi.

#### Gli strumenti

- **Aggregazione su componenti temporali**: `groupby("mese")` dopo aver estratto il mese (teoria 4.1). Per serie più lunghe di un anno, meglio `dt.to_period("M")`, che distingue aprile 2022 da aprile 2023 — col solo numero del mese si sommerebbero.
- **`pct_change()`**: variazione relativa rispetto alla riga precedente, `(x_t − x_{t−1}) / x_{t−1}`. Presuppone che le righe siano in ordine cronologico (con l'indice mese ordinato lo sono). Il primo valore è sempre NaN.
- **`is_monotonic_increasing` / `is_monotonic_decreasing`**: verificano se una serie è interamente crescente o decrescente — un test di trend rapido, anche se rozzo (non distingue un calo del 2% da uno del 40%).
- **`reindex(lista)`**: impone un ordine esplicito alle righe. Indispensabile per i giorni della settimana, che altrimenti escono in ordine alfabetico (Friday, Monday, ...) rendendo illeggibile il pattern settimanale.

#### La trappola del periodo parziale

Marzo 2022 compare con 171 ordini contro i ~49.000 di aprile: il dataset inizia il 31 marzo. Se incluso nei confronti, marzo produce due distorsioni:

1. nel trend: sembra un mese disastroso seguito da una crescita esplosiva;
2. in `pct_change()`: il +28.261% di aprile è un artefatto puro.

Lo stesso problema, in forma più lieve, riguarda giugno, che si ferma al 29 (e l'ultimo giorno sembra incompleto). La difesa è sempre la stessa: **verificare l'intervallo di copertura (`Date.min()`, `Date.max()`) prima di trarre conclusioni temporali**, ed escludere o annotare i periodi parziali. Nei report di questo esercizio marzo viene escluso esplicitamente dal calcolo del trend — la scelta è documentata nel codice, come dovrebbe sempre essere.

#### Cosa emerge dai dati

Da aprile a giugno il fatturato cala: aprile → maggio −9,1%, maggio → giugno −10,7% sul totale mensile. Il totale però dipende dai giorni coperti (30, 31 e 29): in media giornaliera il calo è −12,0% tra aprile e maggio ma solo −4,5% tra maggio e giugno, e −2,8% se si esclude il 29/06, che sembra incompleto. Il calo c'è, ma non accelera come suggerisce il totale mensile. Anche il numero di ordini scende, mentre la media per riga d'ordine resta nell'intervallo 626-663 INR: il calo è di *volume*, non di valore unitario. Il pattern settimanale è invece quasi piatto, con domenica leggermente sopra gli altri giorni — coerente con gli acquisti e-commerce nel weekend, ma la differenza è modesta e andrebbe testata su più settimane prima di costruirci sopra decisioni.


## Esercizio 6.2: Analisi Geografica Avanzata

### Traccia

**Difficoltà:** ⭐⭐⭐⭐

1. Crea un report geografico completo che mostri per ogni stato:
   - Fatturato totale
   - Numero di ordini
   - Prezzo medio ordine
   - Top 3 categorie vendute
   - Percentuale di ordini premium

2. Identifica gli stati con la più alta concentrazione di ordini premium (percentuale > 30%).

3. Calcola il fatturato per città (top 20 città) e confronta con lo stato di appartenenza.

**Suggerimento:** Usa `groupby()` multipli, `apply()` con funzioni personalizzate, `value_counts()` per top categorie

### Codice

```python
"""
Esercizio 6.2 - Analisi Geografica Avanzata
Difficoltà: ****
Teoria: vedi teoria_6_2.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
df = pd.read_csv(CSV, low_memory=False)

# Normalizzazione minima della geografia: gli stati compaiono con
# maiuscole/minuscole diverse ('Goa'/'GOA'). Senza upper().strip()
# i totali si frammentano su etichette duplicate.
df["ship-state"] = df["ship-state"].str.upper().str.strip()
df["ship-city"] = df["ship-city"].str.upper().str.strip()

p75 = df["Amount"].quantile(0.75)
df["is_premium"] = df["Amount"] > p75

# ------------------------------------------------------------------
# 1. Report geografico completo per stato
# Per le metriche standard usiamo agg(); per la top-3 categorie
# serve apply() su ogni gruppo (restituisce una stringa).
# ------------------------------------------------------------------
report = df.groupby("ship-state").agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
    prezzo_medio=("Amount", "mean"),
    pct_premium=("is_premium", "mean"),
).round(2)
report["pct_premium"] = (report["pct_premium"] * 100).round(2)

top3 = (df.groupby("ship-state")["Category"]
          .apply(lambda s: ", ".join(s.value_counts().head(3).index)))
report["top3_categorie"] = top3

print("1) Report geografico (top 10 stati per fatturato):")
print(report.sort_values("fatturato", ascending=False).head(10).to_string())

# ------------------------------------------------------------------
# 2. Stati con concentrazione premium > 30%
# Filtriamo anche per dimensione minima (>= 100 ordini): le
# percentuali su basi piccole non sono affidabili.
# ------------------------------------------------------------------
alta_premium = report[(report["pct_premium"] > 30) & (report["n_ordini"] >= 100)]
print("\n2) Stati con % ordini premium > 30% (e almeno 100 ordini):")
print(alta_premium.sort_values("pct_premium", ascending=False)
      [["fatturato", "n_ordini", "pct_premium"]].to_string())

# ------------------------------------------------------------------
# 3. Fatturato per citta' (top 20) con stato di appartenenza
# Il groupby a 2 chiavi (citta', stato) evita di fondere citta'
# omonime di stati diversi.
# ------------------------------------------------------------------
citta = df.groupby(["ship-city", "ship-state"]).agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
).round(0).sort_values("fatturato", ascending=False).head(20)

# Quota della citta' sul fatturato del proprio stato
fatturato_stato = df.groupby("ship-state")["Amount"].sum()
citta = citta.reset_index()
citta["pct_su_stato"] = (citta["fatturato"] /
                         citta["ship-state"].map(fatturato_stato) * 100).round(1)
print("\n3) Top 20 citta' per fatturato (con quota sul proprio stato):")
print(citta.to_string(index=False))
```

### Teoria applicata e insight

#### In sintesi

Un'analisi per area geografica è affidabile quanto le sue chiavi di raggruppamento. Questo esercizio combina tre tecniche — normalizzazione delle stringhe, `apply()` per metriche non standard, groupby a doppia chiave per le città — e una regola statistica: mai fidarsi di percentuali calcolate su basi piccole.

#### Normalizzare prima di raggruppare

`groupby` aggrega *etichette*, non luoghi: `Goa`, `GOA` e `goa` sono tre gruppi distinti. La normalizzazione minima è

```python
df["ship-state"].str.upper().str.strip()
```

che unifica maiuscole e spazi. Non risolve tutto (abbreviazioni come `RJ` per Rajasthan, refusi come `Punjab/Mohali/Zirakpur` richiedono mapping manuali), ma elimina la frammentazione più grossolana. In un dataset reale questa pulizia vale più di qualsiasi raffinatezza statistica successiva: i totali per stato cambiano in modo misurabile.

#### apply() sui gruppi per metriche non standard

La "top 3 categorie per stato" non è un'aggregazione predefinita. `groupby()["Category"].apply(f)` passa a `f` la Series di ogni gruppo; la funzione può restituire qualsiasi cosa — qui una stringa costruita con `value_counts().head(3)`. Flessibilità massima, velocità minima: `apply` esegue Python puro per ogni gruppo. Regola pratica: prima tutte le metriche possibili con `agg()` (ottimizzato), poi `apply()` solo per ciò che `agg` non sa fare, e si uniscono i risultati per indice.

#### La doppia chiave per le città

`groupby(["ship-city", "ship-state"])` invece della sola città: in India (come ovunque) esistono città omonime in stati diversi, e la chiave singola le fonderebbe. La quota della città sul fatturato del proprio stato — calcolata con `map()` del fatturato statale sulla colonna stato — aggiunge il contesto: Bengaluru da sola genera oltre metà del fatturato del Karnataka, mentre il Maharashtra è più distribuito tra Mumbai, Pune e Thane.

#### Il filtro sulla base minima

Nel punto 2 il filtro `pct_premium > 30` è accompagnato da `n_ordini >= 100`. Senza, la classifica sarebbe dominata da territori con 5-20 ordini, dove un singolo ordine sposta la percentuale di punti interi. È la stessa logica dell'intervallo di confidenza: una proporzione stimata su n piccolo ha varianza alta, e ordinare per quella proporzione seleziona sistematicamente il rumore (un fenomeno noto come *small sample bias* nelle classifiche). La soglia esatta (100, 500, 1000) è una scelta; dichiararla nel codice è l'obbligo.


## Esercizio 6.3: Analisi di Performance

### Traccia

**Difficoltà:** ⭐⭐⭐⭐

1. Calcola il tasso di cancellazione per categoria (ordini cancellati / totale ordini).

2. Identifica le categorie con il tasso di cancellazione più alto e più basso.

3. Analizza la relazione tra `Amount` e probabilità di cancellazione:
   - Gli ordini più costosi vengono cancellati più spesso?
   - Crea fasce di prezzo e calcola il tasso di cancellazione per fascia.

4. Per ogni stato, calcola:
   - Tasso di cancellazione
   - Fatturato perso per cancellazioni
   - Fatturato effettivo (solo ordini shipped)

**Suggerimento:** Usa `groupby()` con calcoli condizionali, `pd.cut()` per creare fasce, operazioni booleane

### Codice

```python
"""
Esercizio 6.3 - Analisi di Performance (cancellazioni)
Difficoltà: ****
Teoria: vedi teoria_6_3.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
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
```

### Teoria applicata e insight

#### In sintesi

Le metriche di performance sono quasi sempre rapporti: cancellati/totali, fatturato perso/potenziale. Gli strumenti chiave sono i flag booleani aggregati con `mean()` (il tasso) e `pd.cut()` per discretizzare una variabile continua in fasce confrontabili.

#### Il tasso come media di un booleano

`is_cancelled.mean()` è il tasso di cancellazione: True=1, False=0, la media è la proporzione. Un solo groupby produce numeratore, denominatore e rapporto:

```python
df.groupby("Category").agg(
    n_ordini=("is_cancelled", "size"),     # denominatore
    tasso=("is_cancelled", "mean"),         # il rapporto, direttamente
)
```

Mostrare sempre anche il denominatore: il tasso 0% di Dupatta si basa su 3 ordini — non è un dato, è un incidente del campione. Il filtro `n_ordini >= 100` prima di proclamare "migliore" e "peggiore" è la stessa difesa contro le basi piccole vista nella teoria 6.2.

#### pd.cut(): discretizzare una variabile continua

`pd.cut(df["Amount"], bins=[0, 300, 500, 700, 1000, inf], labels=[...])` assegna ogni importo a una fascia. Dettagli che contano:

- gli intervalli sono **chiusi a destra** di default: 300 cade in "0-300", non in "300-500";
- i **NaN restano NaN**: nessuna fascia, esclusi dai groupby successivi;
- `observed=True` nel groupby su colonne categoriali evita righe vuote per fasce senza dati;
- alternativa `pd.qcut()`: fasce con uguale numerosità (quantili) invece di soglie fisse — preferibile quando le soglie "tonde" lascerebbero fasce semivuote.

La fascia trasforma la domanda vaga "gli ordini cari si cancellano di più?" in una tabella leggibile. Qui il risultato smentisce l'intuizione: il tasso *scende* al crescere del prezzo (9,1% nella fascia 300-500, 7,9% oltre i 1000 INR), mentre la fascia 0-300 spicca al 16,6% — probabilmente perché contiene importi anomali e ordini parzialmente registrati, oltre a prodotti a basso coinvolgimento.

#### Il limite da dichiarare: il bias dei NaN

C'è però un'insidia che l'esercizio rende esplicita: i ~7.800 record senza `Amount` sono in maggioranza ordini cancellati (teoria 2.1), e senza importo non entrano in nessuna fascia. I tassi per fascia sono quindi calcolati su una popolazione che **sottorappresenta proprio i cancellati**: il tasso complessivo reale (~14%) è più alto di quello che le fasce mostrano. Non è un errore di codice — è un bias di selezione, e la sola gestione corretta è dichiararlo accanto al risultato.

#### Fatturato perso vs effettivo

`Amount.where(is_cancelled, 0)` e `Amount.where(is_shipped, 0)` creano le due colonne condizionali; le loro somme per stato separano il fatturato svanito da quello reale (pattern 3 della teoria 5.4). Nota che perso + effettivo ≠ totale: esistono stati intermedi (Pending, resi) che non sono né l'uno né l'altro.


## Esercizio 6.4: Analisi Cross-Dimensionale

### Traccia

**Difficoltà:** ⭐⭐⭐⭐⭐

1. Crea una matrice pivot che mostri il fatturato per combinazione di:
   - Righe: `Category`
   - Colonne: `mese`
   - Valori: somma di `Amount`

2. Crea una tabella di contingenza che mostri la distribuzione di `Status` per `Category`.

3. Analizza la correlazione tra:
   - `Amount` e `Qty`
   - `Amount` e tasso di cancellazione per categoria
   - Fatturato mensile e numero di ordini mensili

4. Identifica pattern: ci sono categorie che vendono meglio in certi mesi? Quali stati preferiscono quali categorie?

**Suggerimento:** Usa `pd.pivot_table()`, `pd.crosstab()`, `df.corr()` per correlazioni, analisi esplorative

### Codice

```python
"""
Esercizio 6.4 - Analisi Cross-Dimensionale
Difficoltà: *****
Teoria: vedi teoria_6_4.md
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"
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
```

### Teoria applicata e insight

#### In sintesi

Tre strumenti per incrociare dimensioni: `pivot_table` (metrica aggregata su griglia righe×colonne), `crosstab` (conteggi o quote di combinazioni categoriali) e `corr()` (forza della relazione lineare tra variabili). Più la potenza cresce, più cresce il rischio di leggere nei numeri cose che non ci sono — questo esercizio è tanto tecnica quanto disciplina interpretativa.

#### pivot_table: groupby con reshape

```python
pd.pivot_table(df, values="Amount", index="Category", columns="mese",
               aggfunc="sum", fill_value=0)
```

Equivale a `groupby(["Category","mese"]).sum()` seguito da `unstack()`: stessa informazione, layout a matrice — il formato in cui l'occhio coglie i pattern riga per riga. `fill_value=0` distingue "combinazione senza vendite" da NaN; corretto per somme, da evitare per medie (uno zero non è una media mancante).

#### crosstab: contingenza e composizione

`pd.crosstab(A, B)` conta le combinazioni di due categoriali. Due estensioni lo rendono uno strumento d'analisi vero:

- `values=` + `aggfunc=` lo trasformano in pivot pesato (qui: fatturato invece di conteggi);
- `normalize="columns"` (o `"index"`, o `True`) converte in proporzioni: la **composizione percentuale** di ogni colonna. È la mossa che permette di confrontare mesi con volumi diversi: le quote risultano in gran parte stabili (Set ~47-54%, kurta ~25-28%), con un'eccezione leggibile — Western Dress passa dal 10,2% di aprile al 16,6% di giugno, l'unico vero spostamento di mix del trimestre.

Nel codice gli Status vengono prima compressi in macro-classi con `str.extract(regex)`: 13 livelli incrociati con 9 categorie produrrebbero una tabella illeggibile. Ridurre la cardinalità prima dell'incrocio è una scelta di design del report.

#### corr(): cosa misura e cosa no

`corr()` calcola il coefficiente di Pearson: r ∈ [−1, 1], misura solo relazioni **lineari**. Tre avvertenze, tutte concrete in questo esercizio:

1. **Il livello di aggregazione cambia la domanda**: Amount-Qty riga per riga (r≈0,07: quasi nulla — la maggior parte degli ordini ha Qty=1) è una domanda diversa da prezzo-cancellazione a livello di categoria. Correlazioni su dati aggregati sono in genere più alte che sui dati grezzi (effetto di aggregazione / fallacia ecologica: ciò che vale per i gruppi può non valere per gli individui).
2. **n conta**: la correlazione fatturato-ordini mensile usa 4 punti. Con n=4 anche r=0,99 ha un intervallo di confidenza enorme: il numero va riportato come descrittivo, mai come evidenza.
3. **Correlazione ≠ causa**: fatturato e ordini correlano perché il primo è quasi una funzione del secondo (stesso prezzo medio). Una correlazione alta tra X e Y non dice nulla sulla direzione, né esclude una terza variabile che guida entrambe.

La regola che riassume il livello 6: ogni numero prodotto da un incrocio di dimensioni va accompagnato da *quante osservazioni lo sostengono* e da *quale meccanismo potrebbe spiegarlo*. Senza queste due righe, una tabella pivot è solo decorazione.


---

# Livello 7: Master - Progetto Completo


## Esercizio 7.1: Dashboard Report Completo

### Traccia

**Difficoltà:** ⭐⭐⭐⭐⭐

Crea un report completo tipo dashboard che includa:

1. **Executive Summary:**
   - Fatturato totale
   - Numero totale ordini
   - Tasso di completamento (shipped / totale)
   - Fatturato medio per ordine

2. **Top Performance:**
   - Top 10 categorie per fatturato
   - Top 10 stati per fatturato
   - Top 10 mesi per fatturato
   - Top 5 combinazioni categoria-stato

3. **Analisi Problemi:**
   - Tasso di cancellazione per categoria
   - Stati con più cancellazioni
   - Categorie con più outlier (prezzi anomali)

4. **Insights:**
   - Trend temporale (crescita/decrescita)
   - Stagionalità delle vendite
   - Geografia delle vendite premium
   - Correlazioni chiave

**Suggerimento:** Combina tutte le tecniche apprese, crea funzioni riutilizzabili, organizza il codice in sezioni logiche

### Codice

```python
"""
Esercizio 7.1 - Dashboard Report Completo
Difficoltà: *****
Teoria: vedi teoria_7_1.md

Report testuale tipo dashboard: executive summary, top performance,
analisi problemi, insight. Tutte le tecniche dei livelli 1-6.
"""

from pathlib import Path
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"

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
# Aprile e maggio sono mesi completi; giugno arriva al 29/06 e l'ultimo giorno
# sembra incompleto. Il totale mensile dipende dai giorni coperti, quindi si
# confronta anche la MEDIA GIORNALIERA (totale / giorni con dati).
apr_giu = df[df["mese"].isin([4, 5, 6])]
trend = apr_giu.groupby("mese")["Amount"].sum()
giorni = apr_giu.groupby("mese")["Date"].nunique()
media_g = trend / giorni
var_tot = trend.pct_change() * 100
var_g = media_g.pct_change() * 100
print("\nTrend fatturato apr-giu (totale mensile e media giornaliera):")
for mese in trend.index:
    extra_t = f" ({var_tot[mese]:+.1f}%)" if pd.notna(var_tot[mese]) else ""
    extra_g = f" ({var_g[mese]:+.1f}%)" if pd.notna(var_g[mese]) else ""
    print(f"  mese {mese}: {trend[mese]:,.0f} INR{extra_t} | "
          f"{giorni[mese]} giorni, {media_g[mese]:,.0f} INR/giorno{extra_g}")
ultimo_giorno = df["Date"].max()
giu_ok = df[(df["mese"] == 6) & (df["Date"] < ultimo_giorno)]
media_giu_ok = giu_ok["Amount"].sum() / giu_ok["Date"].nunique()
print(f"  giugno senza l'ultimo giorno ({ultimo_giorno.date()}): {media_giu_ok:,.0f} INR/giorno "
      f"({(media_giu_ok / media_g[5] - 1) * 100:+.1f}% su maggio)")
importo_medio = apr_giu.groupby("mese")["Amount"].mean()
print("  importo medio per riga: " + ", ".join(
    f"mese {m}: {v:,.0f} INR" for m, v in importo_medio.items()))
direzione = "decrescente" if media_g.is_monotonic_decreasing else "non monotona"
print(f"  -> media giornaliera {direzione}: il calo c'e', ma quello di giugno e' piu'")
print("     contenuto di quanto mostri il totale mensile (meno giorni nel file)")

print("\nGeografia premium: % ordini premium nei top 5 stati per fatturato:")
top5_stati = df.groupby("ship-state")["Amount"].sum().nlargest(5).index
prem = df[df["ship-state"].isin(top5_stati)].groupby("ship-state")["is_premium"].mean()
print((prem * 100).round(1).sort_values(ascending=False).to_string())

print("\nCorrelazione Amount-Qty: {:.3f} (quasi nulla: ordini quasi sempre Qty=1)".format(
    df["Amount"].corr(df["Qty"])))
print("\nQuota fatturato delle 2 categorie principali: {:.1f}%".format(
    df.groupby("Category")["Amount"].sum().nlargest(2).sum() / fatturato_tot * 100))
```

### Teoria applicata e insight

#### In sintesi

L'esercizio non introduce funzioni pandas nuove: integra tutto il percorso (ispezione, pulizia, filtri, feature, groupby, pivot) in un report con una struttura precisa — summary, top performance, problemi, insight. La teoria qui è la *struttura*, perché un'analisi che non comunica non esiste.

#### L'architettura del report

La sequenza delle quattro sezioni segue la logica del lettore, non quella dell'analista:

1. **Executive summary** — i 4-5 numeri che inquadrano tutto (fatturato, ordini, completamento, scontrino medio, periodo). Chi legge solo questa sezione deve già avere il quadro.
2. **Top performance** — dove si concentra il valore: classifiche per categoria, geografia, tempo. Sempre top-N ordinati, mai tabelle complete.
3. **Problemi** — cancellazioni, anomalie, outlier. La sezione che giustifica decisioni correttive.
4. **Insight** — le letture trasversali: trend, correlazioni, concentrazione. Qui i numeri diventano affermazioni verificabili ("il calo è di volume, non di prezzo").

#### Scelte tecniche che diventano scelte editoriali

- **Definire le metriche prima di calcolarle**: "tasso di completamento" = righe shipped / righe totali. Legittimo anche ordini unici shipped / ordini unici totali — darebbe un numero diverso. Il report deve dichiarare la definizione, perché il lettore non può indovinarla.
- **`nunique()` per gli ordini, `size` per le righe**, coerentemente in tutto il report (la distinzione della teoria 1.2 qui paga: 120.378 ordini vs 128.975 righe).
- **Annotare i limiti dei dati dentro il report**: marzo e giugno parziali, missing di Amount concentrati nei cancellati. Un numero senza la sua avvertenza è una trappola per chi lo riusa.
- **Funzioni di supporto** (qui `sezione()`): anche in uno script di analisi, l'organizzazione del codice in blocchi riutilizzabili è ciò che separa uno script usa-e-getta da uno strumento ripetibile.

#### Il principio di concentrazione

Due numeri del report meritano attenzione metodologica: le prime 2 categorie generano ~77% del fatturato, e in stati come Telangana una sola città fa l'80% del totale. È la distribuzione di Pareto che ricorre in quasi tutti i dati commerciali. Implicazione analitica: le medie globali descrivono male un sistema così concentrato — quasi ogni metrica andrebbe letta "per le 2-3 categorie che contano" separatamente dalla coda.

#### Un giudizio onesto sul formato

Un report testuale via `print()` è il formato giusto per un esercizio e per log riproducibili, ma in produzione le stesse aggregazioni alimenterebbero un notebook con grafici o una dashboard interattiva. Ciò che rimane invariato è il lavoro pandas sottostante: la qualità di una dashboard dipende dal groupby che la alimenta, non dal grafico che la veste.


## Esercizio 7.2: Pulizia Completa e Validazione

### Traccia

**Difficoltà:** ⭐⭐⭐⭐⭐

Implementa una funzione completa di pulizia dati che:

1. Carica il dataset
2. Rimuove duplicati
3. Gestisce missing values con strategie appropriate
4. Converte i tipi di dati
5. Rimuove errori logici
6. Identifica e gestisce outlier
7. Crea feature derivate
8. Valida la qualità dei dati (controlli di coerenza)
9. Genera un report di pulizia con statistiche

La funzione dovrebbe restituire:
- DataFrame pulito
- Report delle operazioni eseguite
- Statistiche prima/dopo

**Suggerimento:** Crea una classe o funzione modulare, documenta ogni passo, gestisci eccezioni

### Codice

```python
"""
Esercizio 7.2 - Pulizia Completa e Validazione
Difficoltà: *****
Teoria: vedi teoria_7_2.md

Pipeline modulare di pulizia dati: ogni passo e' una funzione che
riceve un DataFrame, lo trasforma e registra cosa ha fatto nel log.
La funzione finale restituisce (df_pulito, report, statistiche).
"""

from pathlib import Path
import numpy as np
import pandas as pd

CSV = Path(__file__).parent / "Amazon Sale Report.csv"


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
```

### Teoria applicata e insight

#### In sintesi

Una pulizia dati professionale non è una sequenza di comandi nel terminale: è una **funzione** con input, output e log, che chiunque può rieseguire ottenendo lo stesso risultato. I tre prodotti obbligatori: il DataFrame pulito, il report delle operazioni, le statistiche prima/dopo.

#### I principi di progettazione

##### Riproducibilità

Tutta la pulizia vive in `pulisci_dataset(percorso)`: nessuno stato esterno, nessun passaggio manuale. Rieseguire la funzione su una nuova versione del CSV applica le stesse regole — la pipeline è il documento.

##### Tracciabilità

Ogni passo aggiunge una riga al report con i numeri (quante righe rimosse, quanti valori imputati). Le statistiche prima/dopo sono il test di sanità globale, e ogni variazione deve essere *spiegabile*: qui il fatturato passa da 78.592.678 a 78.590.043 INR (−2.635, i 6 duplicati rimossi), i missing totali da 210.495 a 166.728 (le imputazioni su Amount e geografia, più le due colonne eliminate). Se una variazione non ha una spiegazione riconducibile a un passo preciso del log, la pipeline ha un bug — è esattamente questo il valore del confronto prima/dopo.

##### L'ordine dei passi non è arbitrario

Duplicati → colonne → tipi → normalizzazione → missing → errori logici → outlier → feature → validazione. Le dipendenze sono reali: i duplicati vanno rimossi prima di contare qualsiasi cosa; le date convertite prima di estrarre il mese; la normalizzazione delle stringhe prima di qualsiasi groupby geografico. Invertire i passi produce risultati diversi in modo silenzioso.

#### Decisioni di merito incorporate nella pipeline

- **Duplicati**: la chiave è `Order ID + SKU + Qty`, non la riga intera — due articoli diversi dello stesso ordine non sono duplicati. La definizione di duplicato è una scelta di dominio, mai un default.
- **Geografia mancante → "SCONOSCIUTO"**: una categoria esplicita invece del NaN, perché nei report geografici è meglio una riga "sconosciuto" visibile che 33 righe che spariscono in silenzio.
- **Outlier flaggati, non rimossi**: sono vendite reali (teoria 3.3); il flag `is_outlier` lascia la decisione a chi userà i dati. Una pipeline di pulizia non dovrebbe distruggere informazione che qualche analisi a valle potrebbe volere.
- **Errori logici**: la regola esclude i cancellati con importo (legittimi per l'analisi delle cancellazioni) e rimuove solo le incoerenze vere — un raffinamento rispetto all'esercizio 3.4, reso possibile dal contesto accumulato.

#### La validazione finale

I controlli di coerenza (`(df["Amount"] >= 0).all()`, date nel range, chiavi non nulle) sono asserzioni sul *risultato*, indipendenti da come ci si è arrivati. È il collaudo: se un domani un passo della pipeline si rompe, i controlli falliscono prima che i dati sporchi raggiungano un report. In produzione questi stessi controlli diventerebbero test automatici (es. con `pytest` o `great_expectations`) — il salto concettuale da script ad applicazione è tutto qui.
