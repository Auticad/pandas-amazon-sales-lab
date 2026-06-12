# Teoria 1.2 — Statistiche descrittive

## In sintesi

Le statistiche descrittive condensano migliaia di righe in pochi numeri che descrivono posizione (media, mediana), dispersione (std, min/max) e cardinalità (valori unici). Sono il primo strumento per capire se i dati "hanno senso".

## describe() e i metodi puntuali

`df.describe()` calcola per ogni colonna numerica: `count` (valori non nulli), `mean`, `std`, `min`, quartili (25%, 50%, 75%) e `max`. I metodi puntuali (`mean()`, `median()`, `min()`, `max()`, `std()`) fanno la stessa cosa su una singola `Series`.

Dettaglio che spesso sfugge: **tutti questi metodi escludono i NaN** (`skipna=True` di default). La media di `Amount` qui è calcolata su ~121.000 valori, non su 128.975 — il `count` di `describe()` te lo dice esplicitamente.

## Media vs mediana

- La **media** è sensibile agli outlier: un singolo ordine da 100.000 INR la sposta sensibilmente.
- La **mediana** (50° percentile) è il valore che divide a metà la distribuzione ordinata: gli estremi non la toccano.

Se media e mediana divergono molto, la distribuzione è asimmetrica — tipico degli importi di vendita, dove pochi ordini grossi allungano la coda destra. Confrontarle è un test di asimmetria a costo zero.

## Cardinalità: nunique() e unique()

- `nunique()` → quante etichette distinte (un intero).
- `unique()` → quali etichette (un array).

Il punto concettuale importante: in questo dataset una riga è un *articolo di un ordine*, non un ordine. Lo stesso `Order ID` compare su più righe quando l'ordine contiene più prodotti. Per questo `len(df)` (128.975 righe) e `df['Order ID'].nunique()` (~120.000) non coincidono. Confondere la granularità delle righe con l'unità di analisi è una delle fonti di errore più comuni in analisi dati: ogni conteggio "per ordine" va fatto su `nunique`, non su `count`.
