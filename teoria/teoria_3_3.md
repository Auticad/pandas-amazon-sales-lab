# Teoria 3.3 — Outlier: identificazione con il metodo 3-sigma

## In sintesi

Un outlier è un valore anomalo rispetto alla distribuzione. Il metodo delle 3 deviazioni standard marca come outlier ciò che cade oltre `media ± 3·std`. È semplice e diffuso, ma ha limiti precisi che vanno conosciuti prima di fidarsi del risultato.

## La regola 3-sigma

Per una distribuzione normale, il 99,73% dei valori cade entro 3 deviazioni standard dalla media. Tutto ciò che sta fuori (0,27% atteso) è "sospetto". In pandas:

```python
soglia_sup = df["Amount"].mean() + 3 * df["Amount"].std()
outlier = df[df["Amount"] > soglia_sup]
```

In questo dataset la soglia inferiore (`media − 3·std`) risulta **negativa**: poiché gli importi non possono essere negativi, esiste solo la coda destra. È un caso tipico delle variabili economiche, asimmetriche per natura.

## I limiti del metodo — da conoscere, non da ignorare

1. **Assume la normalità**: gli importi di vendita non sono distribuiti normalmente (asimmetria a destra). La % reale di outlier (qui 0,65%) supera lo 0,27% teorico non perché i dati siano "sbagliati", ma perché il modello di riferimento non è quello giusto.
2. **Media e std sono esse stesse sensibili agli outlier**: i valori estremi gonfiano la std, alzando la soglia che dovrebbe individuarli (effetto mascheramento). Alternative robuste: il metodo IQR (`Q1 − 1.5·IQR`, `Q3 + 1.5·IQR`) o lo z-score modificato basato sulla mediana (MAD).
3. **Outlier ≠ errore**: un Set da 5.584 INR è un ordine vero, solo costoso. Gli errori veri (importi negativi, Qty=0 con Amount>0) si cercano con regole logiche (esercizio 3.4), non con la statistica.

## Decisioni operative

- La **percentuale va calcolata sul denominatore giusto**: i valori non nulli di `Amount` (121.180), perché è su quelli che media e std sono stimate.
- Rimuovere gli outlier con `df[~maschera]` mantiene le righe con `Amount` NaN (il confronto con NaN dà False, il NOT le rende True): comportamento desiderato qui — eliminare outlier non deve trasformarsi in un `dropna` involontario.
- `.copy()` sul risultato evita il `SettingWithCopyWarning` nelle modifiche successive.

Rimuovere o tenere gli outlier è una scelta analitica: per stimare il fatturato si tengono (sono vendite reali); per modellare il "prezzo tipico" si possono escludere o si usa la mediana.
