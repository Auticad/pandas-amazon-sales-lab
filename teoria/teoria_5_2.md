# Teoria 5.2 — Aggregazioni multiple e named aggregation

## In sintesi

Un report reale richiede più metriche da più colonne, calcolate in un solo passaggio. Lo strumento moderno è la **named aggregation**: `agg(nome=(colonna, funzione))`, che produce colonne con nomi puliti, accetta funzioni custom e tiene il codice autodocumentato.

## Le tre sintassi di agg() a confronto

```python
# 1. Lista di funzioni: stessa colonna, piu' funzioni -> MultiIndex
df.groupby("Category")["Amount"].agg(["sum", "mean"])

# 2. Dizionario: colonne diverse, funzioni diverse -> nomi grezzi
df.groupby("Category").agg({"Amount": "sum", "Order ID": "count"})

# 3. Named aggregation (consigliata, pandas >= 0.25)
df.groupby("Category").agg(
    fatturato=("Amount", "sum"),
    n_ordini=("Order ID", "size"),
)
```

La terza vince su due fronti: i nomi delle colonne di output sono espliciti (niente `("Amount", "sum")` da rinominare a posteriori) e ogni metrica dichiara da quale colonna proviene. In un report che finirà davanti ad altri, i nomi contano.

## Funzioni custom nelle aggregazioni

Qualsiasi funzione che riceve una Series (il gruppo) e restituisce uno scalare può entrare in `agg`:

```python
def top_categoria(serie):
    return serie.value_counts().idxmax()   # la moda del gruppo
```

È il modo per rispondere a domande non standard ("qual è la categoria più venduta in ogni stato?"). Costo: le funzioni Python custom non sono ottimizzate in C come `sum` o `mean` — su gruppi numerosi si sente. Se esiste un'aggregazione nativa equivalente, va preferita.

## Scelte che cambiano i numeri

- **`size` vs `nunique` su Order ID**: nel report per categoria abbiamo contato le righe (`size`), in quello per stato gli ordini distinti (`nunique`). Sono metriche legittime entrambe, ma diverse (~7% di scarto): un report serio dichiara quale sta usando.
- **La std accanto alla media**: la deviazione standard per categoria dice quanto i prezzi sono dispersi. Set ha la std più alta (293 INR contro i 149 di kurta): prezzi eterogenei, la media da sola è meno rappresentativa.
- **`sort_values` + `head(10)`**: ordinare per la metrica di business (fatturato) e tagliare è il formato standard di un top-N. Ordina sempre *dopo* l'aggregazione, mai prima — è gratis sul risultato aggregato, costoso sul dataset intero.
