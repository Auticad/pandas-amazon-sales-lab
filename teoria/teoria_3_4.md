# Teoria 3.4 — Errori logici e regole di validazione

## In sintesi

Gli errori logici sono violazioni di regole di dominio: quantità negative, importi negativi, combinazioni impossibili (Qty=0 con importo positivo). A differenza degli outlier — valori estremi ma plausibili — gli errori logici sono *certamente* sbagliati o incoerenti, e si individuano con condizioni booleane, non con la statistica.

## Outlier vs errori logici

| | Outlier (3.3) | Errore logico (3.4) |
|---|---|---|
| Definizione | estremo rispetto alla distribuzione | viola una regola del dominio |
| Metodo | statistico (sigma, IQR) | regole booleane esplicite |
| Certezza | sospetto, da valutare | violazione oggettiva |
| Azione tipica | dipende dall'analisi | correggere o rimuovere |

## Costruire le regole di validazione

Ogni regola è una maschera booleana che marca le righe sospette:

```python
err1 = (df["Qty"] == 0) & (df["Amount"] > 0)   # combinazione incoerente
err2 = df["Amount"] < 0                          # valore impossibile
err3 = df["Qty"] < 0                             # valore impossibile
errori = err1 | err2 | err3                      # unione in OR
df_pulito = df[~errori]
```

Tenere le maschere **separate** (e non un'unica condizione gigante) permette di produrre il report per tipo di errore: in una pipeline professionale sapere *quanti* record viola *quale* regola vale quanto la pulizia stessa.

Avvertenza sul report: le maschere possono sovrapporsi (una riga può violare due regole), quindi la somma dei conteggi per tipo può superare il totale dell'unione. Il numero di righe effettivamente rimosse è `errori.sum()`, non la somma dei singoli conteggi.

## Il contesto prima della cancellazione

I 5.136 record con `Qty=0` e `Amount>0` di questo dataset hanno tutti `Status = "Cancelled"`: sono ordini annullati che conservano l'importo originale a sistema. Capirlo cambia la decisione possibile:

- per un'analisi del **fatturato effettivo** → rimuoverli (o azzerarne l'Amount) è corretto;
- per un'analisi delle **cancellazioni** (es. fatturato perso, esercizio 6.3) → sono proprio i dati che servono, e cancellarli distruggerebbe l'analisi.

La lezione metodologica: "errore logico" è sempre relativo a una definizione di coerenza che dipende dall'uso dei dati. La regola va dichiarata, applicata e documentata — mai applicata in silenzio.
