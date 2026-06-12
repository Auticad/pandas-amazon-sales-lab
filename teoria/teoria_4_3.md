# Teoria 4.3 — Feature engineering avanzato

## In sintesi

Quattro tecniche per costruire feature non banali: `map()` per i mapping discreti, `np.select()` per la logica multi-condizione, la concatenazione di stringhe per le feature composite, e `groupby().transform()` per normalizzare un valore rispetto al proprio gruppo — la tecnica più potente delle quattro.

## map() — dizionario come funzione

`df["mese"].map(dizionario)` sostituisce ogni valore con il corrispondente nel dizionario (NaN se la chiave manca — controllare sempre i NaN dopo un map). Per mapping statici è preferibile ad `apply()` con if-elif: il dizionario *è* la documentazione della regola.

## np.select() — la catena di condizioni

```python
np.select([cond1, cond2, cond3], [val1, val2, val3], default="Altro")
```

Valuta le condizioni in ordine: la prima vera assegna il valore. Vantaggi rispetto a `np.where` annidati: leggibilità con 3+ rami, e il `default` esplicito che intercetta i casi non previsti — se nel risultato compare "Altro", c'è un caso che non avevi considerato. È anche molto più veloce di `df.apply(lambda ...)` riga per riga, che resta l'ultima spiaggia per logiche non vettorializzabili.

In alternativa, per fasce numeriche contigue (es. fasce di prezzo) esiste `pd.cut()`, che vedrai nell'esercizio 6.3.

## Feature composite testuali

`df["Fulfilment"] + " - " + df["Sales Channel "]` concatena elemento per elemento. Utile quando l'interazione tra due dimensioni conta più delle dimensioni separate. Promemoria: il nome `Sales Channel ` ha lo spazio finale — il `KeyError` su questo nome è quasi un rito di passaggio con questo dataset.

## transform() — il cuore dell'esercizio

`groupby("Category")["prezzo"].transform("mean")` calcola la media per categoria ma, a differenza di `agg()`, restituisce una Series **lunga quanto il DataFrame**, dove ogni riga contiene la media del proprio gruppo:

| | `agg("mean")` | `transform("mean")` |
|---|---|---|
| Forma output | una riga per gruppo | una riga per riga originale |
| Uso tipico | report aggregati | nuove colonne, normalizzazioni |

È questo allineamento che consente `df["prezzo"] / media_del_gruppo` senza merge. Il risultato — prezzo unitario relativo alla categoria — è una feature *context-aware*: un kurta da 600 INR è caro per i kurta (indice ~1,3), un Set da 600 INR è economico per i Set (~0,75). Il valore assoluto non lo direbbe; il rapporto sì.

Questa normalizzazione per gruppo è un pattern ricorrente in analisi e machine learning: rende confrontabili osservazioni che appartengono a popolazioni con scale diverse.
