# Teoria 7.2 — Pipeline di pulizia: progettazione e validazione

## In sintesi

Una pulizia dati professionale non è una sequenza di comandi nel terminale: è una **funzione** con input, output e log, che chiunque può rieseguire ottenendo lo stesso risultato. I tre prodotti obbligatori: il DataFrame pulito, il report delle operazioni, le statistiche prima/dopo.

## I principi di progettazione

### Riproducibilità

Tutta la pulizia vive in `pulisci_dataset(percorso)`: nessuno stato esterno, nessun passaggio manuale. Rieseguire la funzione su una nuova versione del CSV applica le stesse regole — la pipeline è il documento.

### Tracciabilità

Ogni passo aggiunge una riga al report con i numeri (quante righe rimosse, quanti valori imputati). Le statistiche prima/dopo sono il test di sanità globale, e ogni variazione deve essere *spiegabile*: qui il fatturato passa da 78.592.678 a 78.590.043 INR (−2.635, i 6 duplicati rimossi), i missing totali da 210.495 a 166.728 (le imputazioni su Amount e geografia, più le due colonne eliminate). Se una variazione non ha una spiegazione riconducibile a un passo preciso del log, la pipeline ha un bug — è esattamente questo il valore del confronto prima/dopo.

### L'ordine dei passi non è arbitrario

Duplicati → colonne → tipi → normalizzazione → missing → errori logici → outlier → feature → validazione. Le dipendenze sono reali: i duplicati vanno rimossi prima di contare qualsiasi cosa; le date convertite prima di estrarre il mese; la normalizzazione delle stringhe prima di qualsiasi groupby geografico. Invertire i passi produce risultati diversi in modo silenzioso.

## Decisioni di merito incorporate nella pipeline

- **Duplicati**: la chiave è `Order ID + SKU + Qty`, non la riga intera — due articoli diversi dello stesso ordine non sono duplicati. La definizione di duplicato è una scelta di dominio, mai un default.
- **Geografia mancante → "SCONOSCIUTO"**: una categoria esplicita invece del NaN, perché nei report geografici è meglio una riga "sconosciuto" visibile che 33 righe che spariscono in silenzio.
- **Outlier flaggati, non rimossi**: sono vendite reali (teoria 3.3); il flag `is_outlier` lascia la decisione a chi userà i dati. Una pipeline di pulizia non dovrebbe distruggere informazione che qualche analisi a valle potrebbe volere.
- **Errori logici**: la regola esclude i cancellati con importo (legittimi per l'analisi delle cancellazioni) e rimuove solo le incoerenze vere — un raffinamento rispetto all'esercizio 3.4, reso possibile dal contesto accumulato.

## La validazione finale

I controlli di coerenza (`(df["Amount"] >= 0).all()`, date nel range, chiavi non nulle) sono asserzioni sul *risultato*, indipendenti da come ci si è arrivati. È il collaudo: se un domani un passo della pipeline si rompe, i controlli falliscono prima che i dati sporchi raggiungano un report. In produzione questi stessi controlli diventerebbero test automatici (es. con `pytest` o `great_expectations`) — il salto concettuale da script ad applicazione è tutto qui.
