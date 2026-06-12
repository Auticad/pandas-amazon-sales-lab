# Teoria 3.2 — Logica booleana sulle maschere

## In sintesi

Le maschere booleane si combinano con tre operatori bitwise: `&` (AND), `|` (OR), `~` (NOT). Le parentesi attorno a ogni condizione sono obbligatorie. A questi si aggiungono due scorciatoie espressive: `between()` per gli intervalli e `isin()` per le liste di valori.

## Perché &, | e ~ — e non and, or, not

Gli operatori Python `and`/`or`/`not` chiedono all'oggetto un singolo valore di verità. Una Series di 129.000 booleani non ne ha uno solo: pandas solleva `ValueError: The truth value of a Series is ambiguous`. Gli operatori bitwise `&`, `|`, `~` sono invece sovraccaricati da pandas per operare **elemento per elemento**.

Il prezzo da pagare: `&` e `|` hanno precedenza più alta dei confronti (`>`, `==`). Scritto senza parentesi,

```python
df["Qty"] > 1 | df["Amount"] > 1000     # SBAGLIATO
```

Python valuta prima `1 | df["Amount"]` e il risultato non è quello che intendevi (quando non è direttamente un errore). Da cui la regola meccanica: **ogni condizione tra parentesi, sempre**.

## Tabella di verità applicata

| Operatore | Significato | Riga inclusa se... |
|---|---|---|
| `(a) & (b)` | AND | entrambe vere |
| `(a) \| (b)` | OR | almeno una vera |
| `~(a)` | NOT | la condizione è falsa |

Nota su `~` con i NaN: `~(df["Status"] == "Cancelled")` include anche le righe con Status NaN (il confronto dà False, il NOT lo rende True). Qui Status non ha missing, ma su colonne con NaN il NOT può "ripescare" righe inattese.

## Le scorciatoie che migliorano la leggibilità

- `Series.between(a, b)` — intervallo inclusivo `[a, b]`; con `inclusive="neither"` diventa esclusivo. Sostituisce la doppia condizione `(x >= a) & (x <= b)`.
- `Series.isin([v1, v2, ...])` — appartenenza a un insieme. Sostituisce catene di OR; con 2 valori la differenza è estetica, con 20 è sostanziale.
- `Series.quantile(q)` — il valore sotto cui cade la frazione `q` dei dati. `quantile(0.75)` è il terzo quartile: usarlo come soglia (qui per definire gli ordini "premium") rende il filtro **relativo alla distribuzione** invece che a una soglia arbitraria — se i prezzi cambiano, la definizione di premium si adatta da sola.
