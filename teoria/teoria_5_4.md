# Teoria 5.4 — Aggregazioni con filtri

## In sintesi

Tre pattern per combinare filtri e aggregazioni: filtrare *prima* del groupby (il caso più comune), unire due aggregazioni con `join` per confrontare sottoinsieme e totale, e usare colonne booleane/condizionali per calcolare metriche filtrate *dentro* un solo groupby. Saperli alternare evita codice contorto e doppi conteggi.

## Pattern 1: filtra, poi raggruppa

```python
df[shipped].groupby("Category").agg(...)
```

Quando la domanda riguarda solo un sottoinsieme ("vendite per categoria *degli ordini spediti*"), si restringe prima e si aggrega dopo. Semplice e leggibile. Da non confondere con `groupby().filter()`, che fa altro: elimina **interi gruppi** in base a una proprietà del gruppo (es. "tieni solo le categorie con più di 1.000 ordini"), non singole righe.

## Pattern 2: due aggregazioni + join

Per confrontare il sottoinsieme con il totale (ordini shipped vs tutti, mese per mese) servono due basi di calcolo diverse: si aggregano separatamente e si uniscono per indice con `join`. La metrica derivata — qui `% completati = shipped / totali` — si calcola sul risultato unito.

Questo è anche il punto dove emerge l'insight del dataset: il tasso di completamento è stabile (~85%) nei tre mesi da aprile a giugno, quindi il calo di fatturato da aprile a giugno è un calo di domanda, non un peggioramento operativo.

## Pattern 3: la colonna condizionale dentro un solo groupby

Il trucco più elegante dei tre. Una colonna booleana si aggrega direttamente:

- `sum` su booleani = numero di True (gli ordini premium);
- `mean` su booleani = **proporzione** di True (la % di ordini premium) — perché True vale 1 e False 0.

E per le somme condizionali, `Series.where(condizione, 0)` crea una colonna che vale l'importo se la condizione è vera, 0 altrimenti: la sua somma per gruppo è il "fatturato premium" senza secondo groupby né merge.

```python
df["amount_premium"] = df["Amount"].where(df["is_premium"], 0)
df.groupby("stato").agg(premium=("amount_premium", "sum"))
```

È l'equivalente pandas di `SUM(CASE WHEN ... THEN amount ELSE 0 END)` in SQL.

## Quale pattern scegliere

Un solo sottoinsieme → pattern 1. Confronto sottoinsieme/totale → pattern 2 o 3. Molte metriche condizionali diverse nello stesso report → pattern 3, che mantiene tutto in un groupby e scala meglio in leggibilità.
