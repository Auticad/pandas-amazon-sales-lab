# Teoria 5.1 — GroupBy: il paradigma split-apply-combine

## In sintesi

`groupby` implementa il pattern **split-apply-combine**: dividi le righe in gruppi secondo una chiave, applica una funzione a ogni gruppo, ricombina i risultati in una struttura unica. È lo strumento con cui una tabella di 129.000 transazioni diventa un report di 9 categorie.

## La meccanica

```python
df.groupby("Category")["Amount"].sum()
#  └── split ──┘ └─ selezione ─┘ └ apply+combine ┘
```

1. **Split**: le righe vengono partizionate per valore di `Category`. Nessun calcolo avviene qui — `df.groupby(...)` da solo restituisce un oggetto lazy.
2. **Selezione**: `["Amount"]` limita il calcolo a una colonna (più efficiente che aggregare tutto).
3. **Apply + combine**: `sum()` calcola la somma per ogni gruppo e ricompone una Series indicizzata per categoria.

Il risultato ha come **indice** la chiave di raggruppamento: per riportarla a colonna normale si usa `.reset_index()` (utile per merge o export).

## Le aggregazioni fondamentali

| Funzione | Calcola | Nota sui NaN |
|---|---|---|
| `sum()` | somma | esclusi |
| `mean()` | media | esclusi |
| `count()` | valori non nulli | **esclusi** |
| `size()` | righe del gruppo | **inclusi** |
| `max()` / `min()` | estremi | esclusi |
| `nunique()` | valori distinti | esclusi |

La coppia `count` vs `size` è la trappola ricorrente: su `Amount` (6% di NaN) i due conteggi differiscono di migliaia di unità. Per "quanti ordini" serve `size` (o `nunique` su `Order ID` se l'unità è l'ordine, vedi teoria 1.2).

`agg(["max", "min"])` applica più funzioni in un colpo e restituisce un DataFrame con una colonna per funzione — l'anticamera dei report multi-metrica (esercizio 5.2).

## Cosa dicono i numeri

Due osservazioni dai risultati che meritano attenzione metodologica:

- La classifica per fatturato (Set > kurta > Western Dress) non coincide con quella per numero di righe (Set e kurta quasi pari): i Set costano di più. Fatturato e volume sono domande diverse.
- `groupby("ship-state")` rivela ~70 "stati", molti dei quali duplicati sporchi (`Goa`/`GOA`, `delhi`/`DELHI`): il groupby aggrega *etichette*, non entità reali. Senza normalizzazione delle stringhe (es. `.str.upper().str.strip()`), i totali per stato sono frammentati.
