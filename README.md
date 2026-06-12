# pandas-amazon-sales-lab

Percorso pratico di **data cleaning e analisi dati con pandas**: 23 esercizi progressivi su un dataset e-commerce reale (Amazon Sale Report, ~129.000 righe), con codice eseguito e verificato, output reali, teoria applicata e guide di riferimento. In italiano.

> **About (per la sezione GitHub):**
> *Data cleaning e analisi con pandas: 23 esercizi progressivi su un dataset e-commerce reale (129K righe), con codice verificato, output, teoria e guide. In italiano.*
> Topics suggeriti: `pandas` `python` `data-analysis` `data-cleaning` `exercises` `learning-by-doing` `italian`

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

## Struttura del repository

```
pandas-amazon-sales-lab/
├── esercizi/        # 23 script Python commentati, con output verificato in coda
├── teoria/          # 23 schede di teoria applicata (una per esercizio)
├── docs/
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

Vendite di abbigliamento su Amazon India, periodo 31/03/2022 – 29/06/2022. Il dataset è volutamente "sporco" — missing values, etichette incoerenti, colonne spurie, stati ordine multipli — ed è questo a renderlo didatticamente prezioso: ogni esercizio affronta problemi che i dataset reali presentano davvero. Licenza e attribuzione del dataset: vedi la pagina Kaggle.

## Licenza

Codice e materiale didattico: licenza MIT (vedi `LICENSE`). Il dataset non è ridistribuito in questo repository ed è soggetto alla licenza della fonte Kaggle.

---

*Materiale sviluppato come percorso di apprendimento pandas su dati reali — Pietro Cammise ([Auticad](https://github.com/Auticad)).*
