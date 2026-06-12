# Teoria 5.3 — GroupBy multi-livello e MultiIndex

## In sintesi

Raggruppare per due (o più) chiavi — `groupby(["Category", "ship-state"])` — produce una riga per ogni *combinazione* osservata. Il risultato ha un indice gerarchico (MultiIndex) che conviene quasi sempre appiattire con `reset_index()` prima di ordinare, filtrare o esportare.

## Come funziona il raggruppamento multiplo

Con una lista di chiavi, il "split" avviene sulle combinazioni: 9 categorie × ~70 stati genera fino a 630 gruppi potenziali, ma solo le combinazioni **realmente presenti** nei dati compaiono nel risultato (qui ~400). Le combinazioni assenti non sono righe a zero: semplicemente non esistono — dettaglio rilevante se poi si fanno join o si calcolano medie "per combinazione".

L'ordine delle chiavi nella lista non cambia i numeri, solo l'organizzazione dell'indice: `["mese", "Category"]` raggruppa prima per mese, dentro ogni mese per categoria.

## MultiIndex: quando tenerlo, quando appiattirlo

Il risultato di un groupby multiplo ha un indice a due livelli. Due strade:

- **Tenerlo** se serve la selezione gerarchica: `rep.loc[(4, "Set")]` estrae direttamente la combinazione aprile-Set; `rep.xs("Set", level="Category")` taglia per un solo livello.
- **Appiattirlo** con `reset_index()` per il resto: `sort_values` su più colonne, `query`, merge, export CSV. I MultiIndex sono potenti ma fragili da manipolare; nella pratica analitica il flusso `groupby → agg → reset_index → sort_values` è il pattern standard dei report.

## Trovare il massimo di un report aggregato

Per "quale combinazione ha il fatturato più alto?" due idiomi equivalenti:

```python
rep.sort_values("totale_vendite", ascending=False).iloc[0]   # ordina e prendi il primo
rep.loc[rep["totale_vendite"].idxmax()]                       # indice del massimo
```

`idxmax()` è O(n) e più esplicito; `sort_values + iloc[0]` è comodo se comunque serve la classifica completa. Il risultato qui — aprile + Set, ~15,5 milioni INR — combina il mese a maggior volume con la categoria a maggior prezzo medio: il drill-down su due dimensioni rivela ciò che i due groupby separati non mostrano, cioè *dove* si concentra davvero il fatturato.

Avvertenza pratica: ogni livello in più moltiplica i gruppi e assottiglia i dati per gruppo. Con tre o quattro chiavi molte combinazioni contengono una manciata di righe, e medie o percentuali calcolate su 5 osservazioni non sono statistiche, sono aneddoti.
