# Teoria 6.2 — Analisi geografica e qualità delle chiavi

## In sintesi

Un'analisi per area geografica è affidabile quanto le sue chiavi di raggruppamento. Questo esercizio combina tre tecniche — normalizzazione delle stringhe, `apply()` per metriche non standard, groupby a doppia chiave per le città — e una regola statistica: mai fidarsi di percentuali calcolate su basi piccole.

## Normalizzare prima di raggruppare

`groupby` aggrega *etichette*, non luoghi: `Goa`, `GOA` e `goa` sono tre gruppi distinti. La normalizzazione minima è

```python
df["ship-state"].str.upper().str.strip()
```

che unifica maiuscole e spazi. Non risolve tutto (abbreviazioni come `RJ` per Rajasthan, refusi come `Punjab/Mohali/Zirakpur` richiedono mapping manuali), ma elimina la frammentazione più grossolana. In un dataset reale questa pulizia vale più di qualsiasi raffinatezza statistica successiva: i totali per stato cambiano in modo misurabile.

## apply() sui gruppi per metriche non standard

La "top 3 categorie per stato" non è un'aggregazione predefinita. `groupby()["Category"].apply(f)` passa a `f` la Series di ogni gruppo; la funzione può restituire qualsiasi cosa — qui una stringa costruita con `value_counts().head(3)`. Flessibilità massima, velocità minima: `apply` esegue Python puro per ogni gruppo. Regola pratica: prima tutte le metriche possibili con `agg()` (ottimizzato), poi `apply()` solo per ciò che `agg` non sa fare, e si uniscono i risultati per indice.

## La doppia chiave per le città

`groupby(["ship-city", "ship-state"])` invece della sola città: in India (come ovunque) esistono città omonime in stati diversi, e la chiave singola le fonderebbe. La quota della città sul fatturato del proprio stato — calcolata con `map()` del fatturato statale sulla colonna stato — aggiunge il contesto: Bengaluru da sola genera oltre metà del fatturato del Karnataka, mentre il Maharashtra è più distribuito tra Mumbai, Pune e Thane.

## Il filtro sulla base minima

Nel punto 2 il filtro `pct_premium > 30` è accompagnato da `n_ordini >= 100`. Senza, la classifica sarebbe dominata da territori con 5-20 ordini, dove un singolo ordine sposta la percentuale di punti interi. È la stessa logica dell'intervallo di confidenza: una proporzione stimata su n piccolo ha varianza alta, e ordinare per quella proporzione seleziona sistematicamente il rumore (un fenomeno noto come *small sample bias* nelle classifiche). La soglia esatta (100, 500, 1000) è una scelta; dichiararla nel codice è l'obbligo.
