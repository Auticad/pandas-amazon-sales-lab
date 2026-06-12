# Teoria 1.3 — Esplorazione delle variabili categoriali

## In sintesi

Le colonne categoriali (Status, Category, Size, ship-state) si esplorano con due strumenti: `unique()` per vedere *quali* valori esistono, `value_counts()` per vedere *quanto pesano*. Da qui emergono subito anomalie, squilibri e problemi di qualità dei dati.

## unique() — l'inventario dei valori

Restituisce un array con i valori distinti, nell'ordine di prima apparizione (include `NaN` se presente). Serve a rispondere a "che cosa può contenere questa colonna?".

Su `Status` rivela un dettaglio importante di questo dataset: non esiste un solo valore "Shipped", ma una famiglia di stati (`Shipped`, `Shipped - Delivered to Buyer`, `Shipped - Returned to Seller`, ecc.). Conseguenza pratica: nei filtri non basta `== "Shipped"`, serve `str.contains("Shipped")` — lo userai dal Livello 3 in poi.

## value_counts() — la distribuzione di frequenza

Conta le occorrenze di ogni valore e ordina in modo decrescente. Tre parametri utili:

- `normalize=True` → proporzioni invece di conteggi (moltiplica per 100 per le percentuali);
- `dropna=False` → include i NaN nel conteggio (di default li esclude, e questo può nascondere dati mancanti);
- `.head(n)` in coda → top-n immediata.

## Perché contare prima di analizzare

La distribuzione di frequenza è diagnostica, non solo descrittiva:

1. **Squilibrio delle classi**: se 3 categorie su 9 coprono il 90% delle righe, le statistiche aggregate saranno dominate da quelle — e le categorie rare avranno stime poco affidabili.
2. **Valori sporchi**: `value_counts()` su `ship-state` fa emergere varianti dello stesso stato scritte in modo diverso (es. maiuscole/minuscole, abbreviazioni) — un problema reale di questo dataset, da gestire in fase di pulizia.
3. **Granularità**: contare le righe non equivale a contare gli ordini (vedi teoria 1.2); per classifiche "per ordine" servirebbe `groupby("Category")["Order ID"].nunique()`.

L'esplorazione categoriale è il punto in cui un dataset smette di essere una tabella anonima e inizia a raccontare come è fatto il business: qui, vendite di abbigliamento indiano dominate da Set e kurta, concentrate in pochi stati grandi (Maharashtra, Karnataka).
