# Teoria 3.1 — Boolean indexing: i filtri in pandas

## In sintesi

In pandas non si filtrano le righe con cicli `for`: si costruisce una **maschera booleana** (una Series di True/False lunga quanto il DataFrame) e la si usa come indice. `df[maschera]` restituisce solo le righe dove la maschera vale True.

## La meccanica

```python
df["Amount"] > 1000          # Series booleana (la maschera)
df[df["Amount"] > 1000]      # DataFrame filtrato
```

Il confronto è **vettorializzato**: viene applicato all'intera colonna in C, senza loop Python. È il motivo per cui pandas è efficiente su 129.000 righe — e il paradigma da interiorizzare: si descrive *quali* righe servono, non *come* iterarle.

I NaN nei confronti numerici producono `False` (un NaN non è né maggiore né minore di nulla), quindi vengono esclusi in silenzio. Comodo, ma da sapere: il filtro `Amount > 1000` scarta anche i 7.795 record senza importo, non solo quelli ≤ 1000.

## Uguaglianza esatta vs match parziale

| Caso | Strumento | Esempio |
|---|---|---|
| Il valore è una etichetta precisa | `==` | `df["Status"] == "Cancelled"` |
| Il valore è una famiglia di etichette | `.str.contains()` | `df["Status"].str.contains("Shipped")` |

In questo dataset la distinzione non è accademica: esistono 10 varianti di "Shipped". Filtrare con `== "Shipped"` ne cattura una sola (~77.800 righe), `str.contains("Shipped")` le cattura tutte (~110.000). Scegliere male significa sbagliare i numeri del report.

Su `str.contains()` due parametri contano:

- `na=False` — se la colonna ha NaN, il risultato del match sarebbe NaN e l'indicizzazione fallirebbe; con `na=False` i mancanti contano come "no match".
- `regex=True` è il default: caratteri come `(` o `|` nel pattern vanno escapati o si passa `regex=False`.

## AND con più condizioni

`(cond1) & (cond2)` — l'operatore è `&`, non `and` (che su Series solleva `ValueError: truth value ambiguous`), e le parentesi sono obbligatorie perché `&` ha precedenza più alta dei confronti. Approfondimento nella teoria 3.2.
