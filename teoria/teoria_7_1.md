# Teoria 7.1 — Dal notebook al report: struttura di una dashboard

## In sintesi

L'esercizio non introduce funzioni pandas nuove: integra tutto il percorso (ispezione, pulizia, filtri, feature, groupby, pivot) in un report con una struttura precisa — summary, top performance, problemi, insight. La teoria qui è la *struttura*, perché un'analisi che non comunica non esiste.

## L'architettura del report

La sequenza delle quattro sezioni segue la logica del lettore, non quella dell'analista:

1. **Executive summary** — i 4-5 numeri che inquadrano tutto (fatturato, ordini, completamento, scontrino medio, periodo). Chi legge solo questa sezione deve già avere il quadro.
2. **Top performance** — dove si concentra il valore: classifiche per categoria, geografia, tempo. Sempre top-N ordinati, mai tabelle complete.
3. **Problemi** — cancellazioni, anomalie, outlier. La sezione che giustifica decisioni correttive.
4. **Insight** — le letture trasversali: trend, correlazioni, concentrazione. Qui i numeri diventano affermazioni verificabili ("il calo è di volume, non di prezzo").

## Scelte tecniche che diventano scelte editoriali

- **Definire le metriche prima di calcolarle**: "tasso di completamento" = righe shipped / righe totali. Legittimo anche ordini unici shipped / ordini unici totali — darebbe un numero diverso. Il report deve dichiarare la definizione, perché il lettore non può indovinarla.
- **`nunique()` per gli ordini, `size` per le righe**, coerentemente in tutto il report (la distinzione della teoria 1.2 qui paga: 120.378 ordini vs 128.975 righe).
- **Annotare i limiti dei dati dentro il report**: marzo e giugno parziali, missing di Amount concentrati nei cancellati. Un numero senza la sua avvertenza è una trappola per chi lo riusa.
- **Funzioni di supporto** (qui `sezione()`): anche in uno script di analisi, l'organizzazione del codice in blocchi riutilizzabili è ciò che separa uno script usa-e-getta da uno strumento ripetibile.

## Il principio di concentrazione

Due numeri del report meritano attenzione metodologica: le prime 2 categorie generano ~77% del fatturato, e in stati come Telangana una sola città fa l'80% del totale. È la distribuzione di Pareto che ricorre in quasi tutti i dati commerciali. Implicazione analitica: le medie globali descrivono male un sistema così concentrato — quasi ogni metrica andrebbe letta "per le 2-3 categorie che contano" separatamente dalla coda.

## Un giudizio onesto sul formato

Un report testuale via `print()` è il formato giusto per un esercizio e per log riproducibili, ma in produzione le stesse aggregazioni alimenterebbero un notebook con grafici o una dashboard interattiva. Ciò che rimane invariato è il lavoro pandas sottostante: la qualità di una dashboard dipende dal groupby che la alimenta, non dal grafico che la veste.
