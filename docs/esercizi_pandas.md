# Esercizi Pandas: Amazon Sale Report
## Dataset: Amazon Sale Report.csv

Questa serie di esercizi ti guiderà attraverso l'utilizzo di pandas per la pulizia e l'analisi dei dati, utilizzando il dataset Amazon Sale Report. Gli esercizi sono organizzati in ordine crescente di difficoltà.

---

## Livello 1: Base - Lettura e Ispezione

### Esercizio 1.1: Caricamento e Prima Esplorazione
**Difficoltà:** ⭐

Carica il dataset `datasets/Amazon Sale Report.csv` e rispondi alle seguenti domande:

1. Quante righe e colonne contiene il dataset?
2. Quali sono i nomi delle colonne?
3. Visualizza le prime 10 righe del dataset.
4. Quali sono i tipi di dati delle colonne principali (Order ID, Date, Amount, Qty)?

**Suggerimento:** Usa `pd.read_csv()`, `df.shape`, `df.columns`, `df.head()`, `df.info()`

---

### Esercizio 1.2: Statistiche Descrittive
**Difficoltà:** ⭐

Calcola le statistiche descrittive per le colonne numeriche:

1. Qual è il valore medio, minimo e massimo di `Amount`?
2. Qual è la mediana di `Qty`?
3. Quanti ordini unici ci sono nel dataset?
4. Quante categorie di prodotti diverse ci sono?

**Suggerimento:** Usa `df.describe()`, `df['colonna'].mean()`, `df['colonna'].median()`, `df['colonna'].nunique()`

---

### Esercizio 1.3: Esplorazione Categoriale
**Difficoltà:** ⭐

Analizza le colonne categoriali:

1. Quali sono tutti i possibili valori di `Status`?
2. Quali sono le top 5 categorie di prodotti più vendute (per numero di ordini)?
3. Quali sono i top 10 stati geografici per numero di ordini?
4. Qual è la distribuzione delle taglie (`Size`) nel dataset?

**Suggerimento:** Usa `df['colonna'].unique()`, `df['colonna'].value_counts()`

---

## Livello 2: Intermedio - Missing Values e Pulizia Base

### Esercizio 2.1: Identificazione Missing Values
**Difficoltà:** ⭐⭐

1. Conta quanti missing values ci sono in totale nel dataset.
2. Per ogni colonna, calcola il numero e la percentuale di valori mancanti.
3. Quali colonne hanno più del 10% di valori mancanti?
4. Crea un DataFrame che mostri colonna, numero di missing e percentuale, ordinato per percentuale decrescente.

**Suggerimento:** Usa `df.isna().sum()`, `df.isna().sum() / len(df) * 100`

---

### Esercizio 2.2: Strategie di Gestione Missing Values
**Difficoltà:** ⭐⭐

1. Rimuovi tutti i record che non hanno un `Order ID` (colonna critica).
2. Per gli ordini con `Status` = "Cancelled", imposta `Amount` a 0 se è mancante.
3. Per gli ordini con `Qty` mancante, imposta il valore a 0.
4. Dopo le operazioni, verifica quanti missing values rimangono nelle colonne chiave.

**Suggerimento:** Usa `df.dropna(subset=['colonna'])`, `df.loc[condizione, 'colonna'] = valore`, `df.fillna()`

---

### Esercizio 2.3: Analisi Missing Values per Categoria
**Difficoltà:** ⭐⭐

1. Analizza i missing values di `Amount` raggruppati per `Category`.
2. Quale categoria ha più missing values in `Amount`?
3. Crea una tabella che mostri per ogni categoria: numero di ordini, numero di Amount mancanti, percentuale di missing.

**Suggerimento:** Usa `df.groupby('Category')['Amount'].apply(lambda x: x.isna().sum())`

---

## Livello 3: Intermedio-Avanzato - Filtri e Data Cleaning

### Esercizio 3.1: Filtri Base
**Difficoltà:** ⭐⭐

1. Crea un DataFrame contenente solo gli ordini con `Status` che contiene "Shipped".
2. Filtra gli ordini con `Amount` maggiore di 1000 INR.
3. Filtra gli ordini spediti in "MAHARASHTRA" con `Amount` maggiore di 500.
4. Quanti ordini sono stati cancellati (`Status` = "Cancelled")?

**Suggerimento:** Usa `df[df['colonna'] == valore]`, `df[df['colonna'] > valore]`, `df[df['colonna'].str.contains('testo')]`

---

### Esercizio 3.2: Filtri Multi-Condizione
**Difficoltà:** ⭐⭐

1. Trova tutti gli ordini che sono stati spediti (`Status` contiene "Shipped") E hanno `Amount` > 500 E sono stati spediti in "KARNATAKA".
2. Trova gli ordini con `Qty` maggiore di 1 O `Amount` maggiore di 1000.
3. Trova gli ordini che NON sono stati cancellati e hanno `Amount` tra 300 e 800.
4. Crea un filtro per trovare ordini premium: `Amount` > 75esimo percentile E `Category` in ['Set', 'kurta'].

**Suggerimento:** Usa `&` (AND), `|` (OR), `~` (NOT), `df['colonna'].quantile(0.75)`, `df['colonna'].isin([lista])`

---

### Esercizio 3.3: Identificazione e Gestione Outlier
**Difficoltà:** ⭐⭐⭐

1. Calcola la media e la deviazione standard di `Amount`.
2. Identifica gli outlier usando il metodo delle 3 deviazioni standard (valori oltre media ± 3*std).
3. Quanti outlier ci sono? Qual è la percentuale sul totale?
4. Visualizza i primi 10 outlier con le loro informazioni principali.
5. **Opzionale:** Crea un nuovo DataFrame senza gli outlier estremi (oltre 3 std).

**Suggerimento:** Usa `df['colonna'].mean()`, `df['colonna'].std()`, `df[(df['colonna'] > soglia) | (df['colonna'] < soglia)]`

---

### Esercizio 3.4: Errori Logici
**Difficoltà:** ⭐⭐⭐

1. Trova tutti i record dove `Qty` = 0 ma `Amount` > 0 (inconsistenza logica).
2. Trova i record dove `Amount` < 0 (valore impossibile).
3. Trova i record dove `Qty` < 0 (valore impossibile).
4. Rimuovi tutti i record con errori logici identificati.
5. Crea un report che mostri quanti record sono stati rimossi per ogni tipo di errore.

**Suggerimento:** Usa condizioni multiple con `&`, `df.drop()` o filtri booleani

---

## Livello 4: Avanzato - Feature Engineering

### Esercizio 4.1: Conversione Date
**Difficoltà:** ⭐⭐

1. Converti la colonna `Date` in formato datetime (formato: MM-DD-YY).
2. Estrai il mese in una nuova colonna `mese`.
3. Estrai l'anno in una nuova colonna `anno`.
4. Estrai il giorno della settimana (nome) in una nuova colonna `giorno_settimana`.
5. Quanti ordini ci sono per ogni mese?

**Suggerimento:** Usa `pd.to_datetime()`, `df['Date'].dt.month`, `df['Date'].dt.year`, `df['Date'].dt.day_name()`

---

### Esercizio 4.2: Colonne Derivate
**Difficoltà:** ⭐⭐

1. Crea una colonna `prezzo_per_unita` che divide `Amount` per `Qty` (gestisci la divisione per zero).
2. Crea una colonna `is_premium` che è `True` se `Amount` è maggiore del 75esimo percentile, altrimenti `False`.
3. Crea una colonna `is_cancelled` che è `True` se `Status` contiene "Cancelled".
4. Crea una colonna `regione_nord` che è `True` se `ship-state` è in ['MAHARASHTRA', 'DELHI', 'UTTAR PRADESH'].

**Suggerimento:** Usa operazioni aritmetiche, `df['colonna'].quantile()`, `df['colonna'].str.contains()`, `df['colonna'].isin()`

---

### Esercizio 4.3: Feature Engineering Avanzato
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

---

## Livello 5: Avanzato - GroupBy e Aggregazioni

### Esercizio 5.1: Aggregazioni Base
**Difficoltà:** ⭐⭐

1. Calcola il totale di `Amount` per ogni `Category`.
2. Conta il numero di ordini per ogni `ship-state`.
3. Calcola la media di `Amount` per ogni `Status`.
4. Trova il valore massimo e minimo di `Qty` per ogni `Category`.

**Suggerimento:** Usa `df.groupby('colonna')['colonna2'].agg(['sum', 'count', 'mean', 'max', 'min'])`

---

### Esercizio 5.2: Aggregazioni Multiple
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

---

### Esercizio 5.3: GroupBy Multi-Livello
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

---

### Esercizio 5.4: Aggregazioni con Filtri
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

---

## Livello 6: Esperto - Analisi Complesse

### Esercizio 6.1: Analisi Temporale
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

---

### Esercizio 6.2: Analisi Geografica Avanzata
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

---

### Esercizio 6.3: Analisi di Performance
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

---

### Esercizio 6.4: Analisi Cross-Dimensionale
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

---

## Livello 7: Master - Progetto Completo

### Esercizio 7.1: Dashboard Report Completo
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

---

### Esercizio 7.2: Pulizia Completa e Validazione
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

---

## Note Finali

- **Dataset Location:** `datasets/Amazon Sale Report.csv`
- **Colonne Principali:**
  - `Order ID`: Identificatore ordine
  - `Date`: Data ordine (MM-DD-YY)
  - `Status`: Stato ordine
  - `Category`: Categoria prodotto
  - `Qty`: Quantità
  - `Amount`: Importo in INR
  - `ship-state`: Stato destinazione
  - `ship-city`: Città destinazione

- **Suggerimenti Generali:**
  - Usa sempre `head()` per verificare le operazioni
  - Documenta le tue scelte (specialmente per missing values)
  - Salva i DataFrame intermedi se necessario
  - Usa `copy()` quando crei nuovi DataFrame per evitare SettingWithCopyWarning

Buon lavoro! 🚀

