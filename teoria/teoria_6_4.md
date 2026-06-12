# Teoria 6.4 — Pivot, contingenza e correlazioni

## In sintesi

Tre strumenti per incrociare dimensioni: `pivot_table` (metrica aggregata su griglia righe×colonne), `crosstab` (conteggi o quote di combinazioni categoriali) e `corr()` (forza della relazione lineare tra variabili). Più la potenza cresce, più cresce il rischio di leggere nei numeri cose che non ci sono — questo esercizio è tanto tecnica quanto disciplina interpretativa.

## pivot_table: groupby con reshape

```python
pd.pivot_table(df, values="Amount", index="Category", columns="mese",
               aggfunc="sum", fill_value=0)
```

Equivale a `groupby(["Category","mese"]).sum()` seguito da `unstack()`: stessa informazione, layout a matrice — il formato in cui l'occhio coglie i pattern riga per riga. `fill_value=0` distingue "combinazione senza vendite" da NaN; corretto per somme, da evitare per medie (uno zero non è una media mancante).

## crosstab: contingenza e composizione

`pd.crosstab(A, B)` conta le combinazioni di due categoriali. Due estensioni lo rendono uno strumento d'analisi vero:

- `values=` + `aggfunc=` lo trasformano in pivot pesato (qui: fatturato invece di conteggi);
- `normalize="columns"` (o `"index"`, o `True`) converte in proporzioni: la **composizione percentuale** di ogni colonna. È la mossa che permette di confrontare mesi con volumi diversi: le quote risultano in gran parte stabili (Set ~47-54%, kurta ~25-28%), con un'eccezione leggibile — Western Dress passa dal 10,2% di aprile al 16,6% di giugno, l'unico vero spostamento di mix del trimestre.

Nel codice gli Status vengono prima compressi in macro-classi con `str.extract(regex)`: 13 livelli incrociati con 9 categorie produrrebbero una tabella illeggibile. Ridurre la cardinalità prima dell'incrocio è una scelta di design del report.

## corr(): cosa misura e cosa no

`corr()` calcola il coefficiente di Pearson: r ∈ [−1, 1], misura solo relazioni **lineari**. Tre avvertenze, tutte concrete in questo esercizio:

1. **Il livello di aggregazione cambia la domanda**: Amount-Qty riga per riga (r≈0,07: quasi nulla — la maggior parte degli ordini ha Qty=1) è una domanda diversa da prezzo-cancellazione a livello di categoria. Correlazioni su dati aggregati sono in genere più alte che sui dati grezzi (effetto di aggregazione / fallacia ecologica: ciò che vale per i gruppi può non valere per gli individui).
2. **n conta**: la correlazione fatturato-ordini mensile usa 4 punti. Con n=4 anche r=0,99 ha un intervallo di confidenza enorme: il numero va riportato come descrittivo, mai come evidenza.
3. **Correlazione ≠ causa**: fatturato e ordini correlano perché il primo è quasi una funzione del secondo (stesso prezzo medio). Una correlazione alta tra X e Y non dice nulla sulla direzione, né esclude una terza variabile che guida entrambe.

La regola che riassume il livello 6: ogni numero prodotto da un incrocio di dimensioni va accompagnato da *quante osservazioni lo sostengono* e da *quale meccanismo potrebbe spiegarlo*. Senza queste due righe, una tabella pivot è solo decorazione.
