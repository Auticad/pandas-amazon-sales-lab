# Teoria 6.3 — Tassi, fasce e metriche di performance

## In sintesi

Le metriche di performance sono quasi sempre rapporti: cancellati/totali, fatturato perso/potenziale. Gli strumenti chiave sono i flag booleani aggregati con `mean()` (il tasso) e `pd.cut()` per discretizzare una variabile continua in fasce confrontabili.

## Il tasso come media di un booleano

`is_cancelled.mean()` è il tasso di cancellazione: True=1, False=0, la media è la proporzione. Un solo groupby produce numeratore, denominatore e rapporto:

```python
df.groupby("Category").agg(
    n_ordini=("is_cancelled", "size"),     # denominatore
    tasso=("is_cancelled", "mean"),         # il rapporto, direttamente
)
```

Mostrare sempre anche il denominatore: il tasso 0% di Dupatta si basa su 3 ordini — non è un dato, è un incidente del campione. Il filtro `n_ordini >= 100` prima di proclamare "migliore" e "peggiore" è la stessa difesa contro le basi piccole vista nella teoria 6.2.

## pd.cut(): discretizzare una variabile continua

`pd.cut(df["Amount"], bins=[0, 300, 500, 700, 1000, inf], labels=[...])` assegna ogni importo a una fascia. Dettagli che contano:

- gli intervalli sono **chiusi a destra** di default: 300 cade in "0-300", non in "300-500";
- i **NaN restano NaN**: nessuna fascia, esclusi dai groupby successivi;
- `observed=True` nel groupby su colonne categoriali evita righe vuote per fasce senza dati;
- alternativa `pd.qcut()`: fasce con uguale numerosità (quantili) invece di soglie fisse — preferibile quando le soglie "tonde" lascerebbero fasce semivuote.

La fascia trasforma la domanda vaga "gli ordini cari si cancellano di più?" in una tabella leggibile. Qui il risultato smentisce l'intuizione: il tasso *scende* al crescere del prezzo (9,1% nella fascia 300-500, 7,9% oltre i 1000 INR), mentre la fascia 0-300 spicca al 16,6% — probabilmente perché contiene importi anomali e ordini parzialmente registrati, oltre a prodotti a basso coinvolgimento.

## Il limite da dichiarare: il bias dei NaN

C'è però un'insidia che l'esercizio rende esplicita: i ~7.800 record senza `Amount` sono in maggioranza ordini cancellati (teoria 2.1), e senza importo non entrano in nessuna fascia. I tassi per fascia sono quindi calcolati su una popolazione che **sottorappresenta proprio i cancellati**: il tasso complessivo reale (~14%) è più alto di quello che le fasce mostrano. Non è un errore di codice — è un bias di selezione, e la sola gestione corretta è dichiararlo accanto al risultato.

## Fatturato perso vs effettivo

`Amount.where(is_cancelled, 0)` e `Amount.where(is_shipped, 0)` creano le due colonne condizionali; le loro somme per stato separano il fatturato svanito da quello reale (pattern 3 della teoria 5.4). Nota che perso + effettivo ≠ totale: esistono stati intermedi (Pending, resi) che non sono né l'uno né l'altro.
