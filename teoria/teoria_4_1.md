# Teoria 4.1 — Date: da stringhe a datetime

## In sintesi

Finché `Date` è una stringa, è solo testo: niente ordinamento cronologico affidabile, niente estrazione di mese o giorno, niente analisi temporali. `pd.to_datetime()` la converte in `datetime64[ns]`, sbloccando l'accessor `.dt` con tutte le componenti temporali.

## pd.to_datetime() fatto bene

```python
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
```

Tre scelte, tre motivi:

1. **`format="%m-%d-%y"` esplicito** — `04-05-22` è ambiguo: 5 aprile (convenzione USA) o 4 maggio (convenzione europea)? Lasciare che pandas indovini significa accettare il rischio di un'interpretazione sbagliata *silenziosa* — l'errore peggiore, perché non produce eccezioni, solo risultati errati. Dichiarare il formato elimina l'ambiguità e accelera il parsing di un ordine di grandezza (niente inferenza riga per riga).
2. **`errors="coerce"`** — le stringhe non parsabili diventano `NaT` (Not a Time, l'equivalente datetime del NaN) invece di far fallire l'intera conversione. Subito dopo si contano i NaT: se sono tanti, il formato dichiarato è sbagliato.
3. **Verifica dell'intervallo** — `min()` e `max()` dopo la conversione confermano che le date cadono nel periodo atteso (qui: 31 marzo – 29 giugno 2022). È il test più rapido per scoprire un formato invertito.

I codici di formato principali: `%d` giorno, `%m` mese, `%y` anno a 2 cifre, `%Y` anno a 4 cifre, `%H:%M:%S` per l'orario.

## L'accessor .dt

Su una colonna datetime, `.dt` espone le componenti senza loop:

| Espressione | Risultato |
|---|---|
| `.dt.year` / `.dt.month` / `.dt.day` | componenti numeriche |
| `.dt.day_name()` / `.dt.month_name()` | nomi ("Monday", "April") |
| `.dt.dayofweek` | 0=lunedì ... 6=domenica |
| `.dt.quarter` | trimestre |
| `.dt.to_period("M")` | periodo mensile (es. 2022-04), utile per groupby |

Materializzare `mese`, `anno`, `giorno_settimana` come colonne (feature engineering temporale) conviene quando verranno riusate in più aggregazioni: si paga il calcolo una volta sola.

## Avvertenza sulla copertura temporale

Il conteggio per mese mostra marzo con ~170 ordini contro i ~38.000 di aprile: marzo è presente solo con l'ultimo giorno. Qualsiasi confronto "mese su mese" che includa mesi parziali è fuorviante — un punto che tornerà nell'analisi temporale (esercizio 6.1).
