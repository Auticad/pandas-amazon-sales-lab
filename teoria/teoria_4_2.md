# Teoria 4.2 — Colonne derivate

## In sintesi

Una colonna derivata trasforma dati grezzi in segnali analitici: `Amount/Qty` diventa un prezzo unitario confrontabile, una soglia sul percentile diventa il flag `is_premium`. La regola d'oro: tutto vettorializzato, niente cicli, e i casi limite (divisione per zero, NaN) gestiti esplicitamente.

## Aritmetica vettorializzata e divisione per zero

`df["Amount"] / df["Qty"]` opera elemento per elemento. Ma con `Qty = 0` il risultato è `inf` (o `NaN` per 0/0) — valori che inquinano medie e grafici in silenzio. La soluzione:

```python
np.where(df["Qty"] > 0, df["Amount"] / df["Qty"], np.nan)
```

`np.where(condizione, se_vero, se_falso)` è l'if-else vettorializzato. Scegliere `NaN` (e non 0) per i casi indefiniti è concettualmente corretto: il prezzo unitario di un ordine con quantità zero *non esiste*, non vale zero. Con 0 al suo posto, la media dei prezzi unitari risulterebbe artificiosamente bassa.

## Flag booleani come feature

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

## Quando materializzare una colonna

Creare la colonna conviene se il valore verrà riusato (più aggregazioni, più filtri) o se rende il codice leggibile (`df[df["is_premium"]]` si spiega da solo). Per un uso singolo, meglio il filtro inline: ogni colonna in più costa memoria — su 129.000 righe poco, su dataset da milioni di righe no.
