# pandas-amazon-sales-lab

Percorso pratico di **data cleaning e analisi dati con pandas**: 23 esercizi progressivi su un dataset e-commerce pubblico (Amazon Sale Report, ~129.000 righe), con codice eseguito e verificato, output reali, teoria applicata e guide di riferimento. In italiano.

## Cosa contiene

Ogni esercizio è una coppia codice + teoria: lo script risolve la traccia con commenti passo-passo e riporta in coda l'**output reale dell'esecuzione**; il file di teoria spiega i concetti applicati e gli insight emersi dai dati.

| Livello | Tema | Esercizi |
|---|---|---|
| 1 | Lettura e ispezione | 1.1 – 1.3 |
| 2 | Missing values | 2.1 – 2.3 |
| 3 | Filtri, outlier, errori logici | 3.1 – 3.4 |
| 4 | Date e feature engineering | 4.1 – 4.3 |
| 5 | GroupBy e aggregazioni | 5.1 – 5.4 |
| 6 | Analisi temporali, geografiche, cross-dimensionali | 6.1 – 6.4 |
| 7 | Report dashboard e pipeline di pulizia | 7.1 – 7.2 |

## Risultati

Il report dell'esercizio 7.1 e i grafici qui sotto (generati da `report/genera_grafici.py`) mostrano che cosa emerge dal dataset dopo la pulizia. Il «valore degli ordini» è la somma di `Amount` in INR su tutte le righe con importo, **comprese quelle cancellate**: non è fatturato incassato.

| Indicatore | Valore |
|---|---|
| Righe / ordini unici | 128.975 / 120.378 |
| Valore degli ordini | 78,6 milioni di INR, di cui 6,9 milioni (8,8%) su righe cancellate |
| Periodo | 31/03/2022 – 29/06/2022 |
| Peso di Set e kurta | 77,0% del valore (39,2 e 21,3 milioni) |
| Righe cancellate | 14,2% del totale; per categoria da 12,0% (Top) a 14,6% (Set) |

![Valore degli ordini per categoria](docs/img/valore_per_categoria.png)

![Primi 10 stati per valore degli ordini](docs/img/top_stati.png)

![Valore giornaliero degli ordini da aprile a giugno 2022](docs/img/andamento_giornaliero.png)

![Tasso di cancellazione per categoria](docs/img/tasso_cancellazione.png)

![Quota di righe premium nei 5 stati principali](docs/img/quota_premium.png)

### Come leggere questi numeri

- **Il calo di giugno è più piccolo di quanto sembri.** Il totale mensile scende del 9,1% (maggio) e del 10,7% (giugno), ma i mesi hanno 30, 31 e 29 giorni di dati. In media giornaliera il calo è −12,0% da aprile a maggio e solo −4,5% da maggio a giugno (−2,8% senza il 29/06, il cui valore, 412 mila INR, è molto sotto i circa 711 mila dei sette giorni precedenti e sembra incompleto).
- **Marzo è un solo giorno** (31/03): non entra in nessun confronto di trend.
- **`Amount` manca in 7.795 righe (6,0%).** Quasi tutte (7.566) sono righe cancellate, quindi l'assenza ha una spiegazione di business; queste righe non entrano nelle somme. La pipeline di pulizia (esercizio 7.2) pone a 0 solo quelle con stato «Cancelled»; le altre (229, in prevalenza spedite) restano mancanti.
- **Le categorie cancellano in modo simile** (12–15%): le differenze sono piccole e non bastano, da sole, a indicare un problema di una categoria.
- **«Premium»** significa importo sopra il 75° percentile (788 INR). Uttar Pradesh ha la quota più alta tra i primi cinque stati (27,5%, contro 22,4% su tutte le righe), ma è un'osservazione descrittiva su tre mesi di dati, non una causa.
- **Correlazione tra `Amount` e `Qty` quasi nulla (0,067):** il 90% delle righe ha quantità 1 e il 10% quantità 0, quasi sempre su righe cancellate (12.701 su 12.807); la quantità quindi non spiega le differenze di importo.

Per rigenerare i grafici, con il CSV in `datasets/`:

```bash
python report/genera_grafici.py
```

---

## Struttura del repository

```
pandas-amazon-sales-lab/
├── esercizi/        # 23 script Python commentati, con output verificato in coda
├── teoria/          # 23 schede di teoria applicata (una per esercizio)
├── report/
│   └── genera_grafici.py   # genera i 5 grafici dei risultati in docs/img/
├── docs/
│   ├── img/                            # grafici della sezione Risultati
│   ├── esercizi_pandas.md              # le tracce originali
│   ├── guida_pandas.md                 # guida ai 4 obiettivi formativi del corso
│   ├── guida_preprocessing_pandas.html # cheat sheet preprocessing (da scheda cartacea)
│   └── sintesi_esercizi.md             # documento unico: traccia + codice + teoria
├── datasets/
│   └── url.txt      # link per scaricare il dataset (il CSV non è nel repo)
├── requirements.txt
├── setup_windows.bat / setup_unix.sh   # creazione ambiente virtuale
└── README.md
```

## Setup

Requisiti: Python 3.10+.

### 1. Clona il repository

```bash
git clone https://github.com/Auticad/pandas-amazon-sales-lab.git
cd pandas-amazon-sales-lab
```

### 2. Crea l'ambiente virtuale

Windows:

```bat
setup_windows.bat
```

macOS / Linux:

```bash
bash setup_unix.sh
```

In alternativa, manualmente:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

L'ambiente virtuale (`.venv/`) è escluso dal versionamento via `.gitignore`: non si committa mai, si ricrea da `requirements.txt`.

### 3. Scarica il dataset

Il CSV (68 MB) non è incluso nel repository. Scarica **Amazon Sale Report.csv** dal dataset Kaggle indicato in `datasets/url.txt`:

https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data

e copialo in `datasets/Amazon Sale Report.csv`.

### 4. Esegui un esercizio

```bash
python esercizi/esercizio_1_1.py
```

Ogni script è autonomo: carica il dataset, risolve la traccia e stampa i risultati. L'output atteso è riportato come commento in coda allo script stesso, quindi puoi confrontare la tua esecuzione con quella verificata.

## Percorso di studio consigliato

1. Leggi la traccia in `docs/esercizi_pandas.md` e prova a risolverla da solo.
2. Confronta con lo script in `esercizi/` ed esegui il codice.
3. Leggi la scheda corrispondente in `teoria/` per i concetti e le insidie.
4. Usa `docs/guida_pandas.md` come mappa d'insieme e `docs/sintesi_esercizi.md` per il ripasso.

## Note sul dataset

Vendite di abbigliamento su Amazon India, periodo 31/03/2022 – 29/06/2022. Il dataset è volutamente "sporco" — missing values, etichette incoerenti, colonne spurie, stati ordine multipli — ed è questo a renderlo didatticamente prezioso: ogni esercizio affronta problemi che i dataset reali presentano davvero. 

**Fonte e attribuzione.** Dataset «Unlock Profits with E-commerce Sales Data», pubblicato su [Kaggle](https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data); come indicato nella sua descrizione, l'autore originale dei dati è ANil ([data.world/anilsharma87](https://data.world/anilsharma87)). Il file non è incluso in questo repository: va scaricato dalla fonte.

## Licenza

Codice e materiale didattico: licenza MIT (vedi `LICENSE`). Il dataset non è ridistribuito in questo repository e resta soggetto alle condizioni indicate dalla fonte.

---

*Materiale sviluppato come percorso di apprendimento pandas su dati reali — Pietro Cammise ([Auticad](https://github.com/Auticad)).*
