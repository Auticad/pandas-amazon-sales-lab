# Teoria 2.1 — Identificare i valori mancanti

## In sintesi

Prima di decidere *cosa fare* dei missing values bisogna misurarli: quanti sono, dove sono, che percentuale rappresentano. La combinazione `isna()` + `sum()` è lo strumento standard; il report per colonna ordinato per percentuale è il formato di output professionale.

## Come pandas rappresenta il "mancante"

Pandas usa `NaN` (Not a Number, un float IEEE 754) per i valori mancanti nelle colonne numeriche e object, e `NaT` per le date. Due proprietà contano nella pratica:

1. `NaN != NaN` — un NaN non è mai uguale a niente, nemmeno a se stesso. Per questo si usa `isna()` e non `== np.nan` (che restituirebbe sempre `False`).
2. La presenza di NaN **promuove i tipi**: una colonna di interi con un solo NaN diventa `float64`. È il caso di `Amount` e `ship-postal-code` in questo dataset.

## La meccanica di isna().sum()

`df.isna()` restituisce un DataFrame booleano della stessa forma dell'originale. Su valori booleani `sum()` tratta `True` come 1: la somma per colonna conta quindi i missing. Il doppio `.sum().sum()` aggrega prima per colonna, poi sul totale.

La percentuale (`n_missing / len(df) * 100`) è più informativa del conteggio assoluto: 7.795 missing su `Amount` sembrano tanti, ma sono il 6% — gestibile. Il 69,5% di `fulfilled-by` racconta un'altra storia (vedi sotto).

## Leggere il report, non solo produrlo

Il valore dell'esercizio sta nell'interpretazione. In questo dataset:

- `fulfilled-by` (~69,5% missing): non è un dato "perso" — la colonna vale `Easy Ship` solo per gli ordini Merchant; per gli ordini gestiti da Amazon è strutturalmente vuota. È un missing **informativo** (MNAR: Missing Not At Random), non un errore.
- `Amount` e `currency` mancano esattamente sulle stesse 7.795 righe: quando manca l'importo manca anche la valuta. Pattern congiunti come questo suggeriscono una causa comune (ordini cancellati prima della fatturazione).
- `Unnamed: 22` è una colonna spuria creata da virgole in eccesso nel CSV: da eliminare, non da imputare.

Regola generale: la percentuale di missing da sola non dice mai se eliminare, imputare o tenere — serve capire il *meccanismo* che ha generato il buco.
