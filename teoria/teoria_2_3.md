# Teoria 2.3 — Analisi dei missing per gruppo

## In sintesi

Contare i missing per gruppo (qui: per categoria) serve a capire se il dato manca in modo uniforme o concentrato. È il passaggio da "quanti missing ho" a "perché li ho" — e cambia la strategia di gestione.

## groupby + apply per i missing

`df.groupby("Category")["Amount"].apply(lambda x: x.isna().sum())` spezza la colonna `Amount` in un gruppo per categoria e applica a ciascuno la funzione di conteggio dei NaN. Il risultato è una Series indicizzata per categoria.

Per il report completo conviene `agg()` con le tuple `nome=(colonna, funzione)`:

- `size` conta tutte le righe del gruppo, **NaN inclusi**;
- `count` conta solo i valori **non nulli**.

La differenza `size - count` è essa stessa il numero di missing — un'alternativa elegante alla lambda. Confondere `size` e `count` è un errore frequente che falsa i denominatori delle percentuali.

## idxmax() vs max()

Su una Series, `max()` restituisce il valore massimo, `idxmax()` l'etichetta dell'indice dove si trova. Per domande tipo "quale categoria ha più missing?" serve `idxmax()`: la risposta è un nome, non un numero.

## Perché la distribuzione dei missing è diagnostica

Tre scenari possibili quando si analizzano i missing per gruppo:

1. **Percentuali uniformi tra gruppi** → il meccanismo che genera i missing è trasversale. È il caso di questo dataset: ogni categoria ha ~6% di `Amount` mancanti, coerente con l'ipotesi che i missing derivino dalle cancellazioni (che colpiscono tutte le categorie in proporzione simile).
2. **Missing concentrati in pochi gruppi** → problema specifico (es. un fornitore che non trasmette i prezzi di una linea di prodotti). Richiede gestione mirata per gruppo.
3. **Gruppi piccoli con % alte** → attenzione alla base: 50% di missing su 12 righe è statisticamente irrilevante rispetto a 5% su 50.000.

Il conteggio assoluto (domanda 2: la categoria Set ha più missing) e la percentuale (report 3: tutte intorno al 6%) raccontano storie diverse: Set ha più missing solo perché ha più ordini. Senza normalizzare per la dimensione del gruppo, i conteggi assoluti ingannano.
