# Teoria 6.1 — Analisi temporale

## In sintesi

L'analisi temporale aggrega le metriche lungo il tempo (mese, giorno della settimana) e ne misura l'evoluzione con `pct_change()`. Il rischio principale non è tecnico ma metodologico: confrontare periodi non confrontabili — qui, un marzo con un solo giorno di dati contro mesi interi.

## Gli strumenti

- **Aggregazione su componenti temporali**: `groupby("mese")` dopo aver estratto il mese (teoria 4.1). Per serie più lunghe di un anno, meglio `dt.to_period("M")`, che distingue aprile 2022 da aprile 2023 — col solo numero del mese si sommerebbero.
- **`pct_change()`**: variazione relativa rispetto alla riga precedente, `(x_t − x_{t−1}) / x_{t−1}`. Presuppone che le righe siano in ordine cronologico (con l'indice mese ordinato lo sono). Il primo valore è sempre NaN.
- **`is_monotonic_increasing` / `is_monotonic_decreasing`**: verificano se una serie è interamente crescente o decrescente — un test di trend rapido, anche se rozzo (non distingue un calo del 2% da uno del 40%).
- **`reindex(lista)`**: impone un ordine esplicito alle righe. Indispensabile per i giorni della settimana, che altrimenti escono in ordine alfabetico (Friday, Monday, ...) rendendo illeggibile il pattern settimanale.

## La trappola del periodo parziale

Marzo 2022 compare con 171 ordini contro i ~49.000 di aprile: il dataset inizia il 31 marzo. Se incluso nei confronti, marzo produce due distorsioni:

1. nel trend: sembra un mese disastroso seguito da una crescita esplosiva;
2. in `pct_change()`: il +28.261% di aprile è un artefatto puro.

Lo stesso problema, in forma più lieve, riguarda giugno, che si ferma al 29 (e l'ultimo giorno sembra incompleto). La difesa è sempre la stessa: **verificare l'intervallo di copertura (`Date.min()`, `Date.max()`) prima di trarre conclusioni temporali**, ed escludere o annotare i periodi parziali. Nei report di questo esercizio marzo viene escluso esplicitamente dal calcolo del trend — la scelta è documentata nel codice, come dovrebbe sempre essere.

## Cosa emerge dai dati

Da aprile a giugno il fatturato cala: aprile → maggio −9,1%, maggio → giugno −10,7% sul totale mensile. Il totale però dipende dai giorni coperti (30, 31 e 29): in media giornaliera il calo è −12,0% tra aprile e maggio ma solo −4,5% tra maggio e giugno, e −2,8% se si esclude il 29/06, che sembra incompleto. Il calo c'è, ma non accelera come suggerisce il totale mensile. Anche il numero di ordini scende, mentre la media per riga d'ordine resta nell'intervallo 626-663 INR: il calo è di *volume*, non di valore unitario. Il pattern settimanale è invece quasi piatto, con domenica leggermente sopra gli altri giorni — coerente con gli acquisti e-commerce nel weekend, ma la differenza è modesta e andrebbe testata su più settimane prima di costruirci sopra decisioni.
