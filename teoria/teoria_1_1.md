# Teoria 1.1 — Caricamento e prima esplorazione

## In sintesi

Prima di qualsiasi analisi serve sapere *cosa* hai in mano: dimensioni, nomi delle colonne, tipi di dati. Le quattro funzioni di questo esercizio (`read_csv`, `shape`, `columns`, `head`, `info`) sono il check-up iniziale di ogni dataset.

## pd.read_csv()

Legge un file CSV e restituisce un `DataFrame`, la struttura tabellare centrale di pandas (righe etichettate da un indice, colonne tipizzate).

Parametri rilevanti qui:

- `low_memory=False` — pandas di default legge il file a blocchi e inferisce il tipo di ogni blocco separatamente. Se una colonna contiene tipi misti (es. numeri e stringhe), blocchi diversi producono tipi diversi e ottieni un `DtypeWarning`. Con `low_memory=False` l'inferenza avviene sull'intera colonna: più RAM, ma tipi coerenti.
- Il percorso costruito con `Path(__file__).parent` rende lo script eseguibile da qualunque directory: una buona abitudine, non un dettaglio.

## Ispezione strutturale

| Strumento | Cosa restituisce | Quando usarlo |
|---|---|---|
| `df.shape` | tupla `(n_righe, n_colonne)` | controllo immediato delle dimensioni |
| `df.columns` | `Index` con i nomi delle colonne | verifica nomi esatti (spazi inclusi) |
| `df.head(n)` | prime `n` righe | sguardo qualitativo ai dati reali |
| `df.dtypes` | tipo di ogni colonna | capire come pandas ha interpretato i dati |
| `df.info()` | righe, non-null, dtype, memoria | panoramica completa in una chiamata |

## Due insidie da ricordare

1. **`object` non significa "testo pulito"**: è il tipo che pandas usa per stringhe *e* per colonne miste. `Date` qui è `object`, non datetime — andrà convertita (esercizio 4.1).
2. **I nomi delle colonne vanno verificati carattere per carattere**: in questo dataset `Sales Channel ` ha uno spazio finale. `df['Sales Channel']` solleva `KeyError`; serve `df['Sales Channel ']`. È il motivo per cui si stampa sempre `df.columns.tolist()` all'inizio.

Nota inoltre che `Amount` è `float64` benché rappresenti importi: le colonne numeriche con valori mancanti non possono essere `int64` (il NaN è un float), quindi pandas le promuove a float. È un segnale indiretto della presenza di missing values, che tratterai nel Livello 2.
