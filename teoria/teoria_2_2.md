# Teoria 2.2 — Strategie di gestione dei missing values

## In sintesi

Non esiste una strategia unica per i missing: si sceglie colonna per colonna in base al ruolo del dato. Le tre mosse di questo esercizio — eliminare (`dropna`), imputare condizionatamente (`df.loc[maschera] = valore`), riempire con una costante (`fillna`) — coprono i casi più comuni.

## I tre strumenti

### dropna(subset=[...])

Elimina le righe con NaN nelle colonne indicate. Si usa quando il dato mancante rende la riga **inutilizzabile**: un ordine senza `Order ID` non è aggregabile né tracciabile. Senza `subset`, `dropna()` elimina ogni riga con almeno un NaN ovunque — su questo dataset cancellerebbe quasi tutto (il 69% delle righe non ha `fulfilled-by`). Errore classico.

### Assegnazione condizionale con df.loc

`df.loc[maschera, "colonna"] = valore` modifica solo le celle dove la maschera è `True`. È la forma corretta per imputazioni **guidate dalla logica di business**: qui "cancellato + importo mancante = importo 0" è una regola di dominio, non una scelta statistica. Usare sempre `.loc` in scrittura: la forma concatenata `df[maschera]["colonna"] = valore` opera su una copia e genera il `SettingWithCopyWarning` senza modificare nulla.

### fillna(valore)

Sostituisce tutti i NaN della Series con una costante (o con media/mediana/moda, o con `ffill`/`bfill` per serie temporali). Idempotente: se non ci sono NaN non fa nulla — per questo va bene applicarlo a `Qty` anche se qui è già completa.

## Il punto metodologico: non imputare alla cieca

Dopo le tre operazioni restano ~2.700 `Amount` NaN su ordini *non* cancellati (in gran parte resi e sostituzioni). Imputarli a 0 sarebbe sbagliato: sono transazioni realmente avvenute di cui non conosciamo l'importo, e azzerarle deprimerebbe artificialmente il fatturato medio. Lasciarli NaN è una decisione, non una dimenticanza: i metodi di aggregazione li escluderanno correttamente.

Due principi da portarsi via: ogni imputazione introduce un'ipotesi sui dati, e va documentata; la strategia giusta dipende dal *perché* il dato manca (vedi teoria 2.1 sul meccanismo dei missing).
