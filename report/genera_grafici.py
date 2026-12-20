"""Genera i grafici dei risultati (docs/img/*.png) dall'Amazon Sale Report.

Le definizioni sono quelle dell'esercizio 7.1 (esercizi/esercizio_7_1.py), cosi' i
numeri dei grafici coincidono con quelli del report testuale:

- valore degli ordini = somma di `Amount` (INR) su tutte le righe, comprese quelle
  cancellate; le righe con `Amount` mancante (circa 6%) non entrano nelle somme;
- cancellata = `Status` contiene "Cancelled";
- premium = `Amount` sopra il 75° percentile (le righe senza importo contano come non premium);
- stato = `ship-state` in maiuscolo e senza spazi ai bordi.

Uso (dalla radice del repository):
    pip install -r requirements.txt
    python report/genera_grafici.py                  # scrive in docs/img/
    python report/genera_grafici.py --out /tmp/img   # scrive altrove

Richiede il CSV in datasets/ (vedi README, sezione Setup).
"""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "datasets" / "Amazon Sale Report.csv"
OUT_DEFAULT = ROOT / "docs" / "img"

FONTE = "Fonte: Amazon Sale Report (autore originale ANil, via Kaggle), 31/03-29/06/2022"
# Palette: blu = serie principale, arancio = seconda serie, grigi per testo e griglia.
BLU, ARANCIO = "#257de0", "#f47230"
TESTO, TESTO_SEC, GRIGLIA = "#191919", "#666666", "#e5e5e5"
SFONDO_ETICHETTA = dict(facecolor="white", edgecolor="none", pad=1.5)


def it(n, dec=0):
    """Numero con separatori italiani: 1234567.8 -> '1.234.568'."""
    s = f"{n:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def carica():
    df = pd.read_csv(CSV, low_memory=False)
    df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y", errors="coerce")
    df["is_cancelled"] = df["Status"].str.contains("Cancelled", na=False)
    df["ship-state"] = df["ship-state"].str.upper().str.strip()
    df["is_premium"] = df["Amount"] > df["Amount"].quantile(0.75)
    return df


def figura(titolo, sottotitolo, altezza=5.0):
    fig, ax = plt.subplots(figsize=(9, altezza), dpi=150)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    for lato in ("top", "right", "left"):
        ax.spines[lato].set_visible(False)
    ax.spines["bottom"].set_color(GRIGLIA)
    ax.tick_params(length=0, colors=TESTO_SEC, labelsize=9)
    fig.text(0.02, 0.965, titolo, ha="left", va="top", fontsize=13, fontweight="bold", color=TESTO)
    fig.text(0.02, 0.915, sottotitolo, ha="left", va="top", fontsize=9.5, color=TESTO_SEC)
    fig.text(0.02, 0.015, FONTE, ha="left", va="bottom", fontsize=7.5, color=TESTO_SEC)
    return fig, ax


def salva(fig, cartella, nome):
    percorso = cartella / nome
    fig.savefig(percorso, facecolor="white")
    plt.close(fig)
    return percorso


def griglia_x(ax):
    ax.xaxis.grid(True, color=GRIGLIA, linewidth=0.8)
    ax.xaxis.set_major_formatter(lambda v, _: it(v, 0 if float(v).is_integer() else 1))  # decimali con la virgola
    ax.set_axisbelow(True)


def grafico_categorie(df, cartella):
    """Valore degli ordini per categoria, diviso tra righe cancellate e non."""
    tab = df.groupby(["Category", "is_cancelled"])["Amount"].sum().unstack(fill_value=0)
    tab["tot"] = tab.sum(axis=1)
    tab = tab.sort_values("tot", ascending=False)
    top, altre = tab.head(5), tab.iloc[5:]
    righe = list(top.index) + [f"Altre {len(altre)} categorie"]
    non_canc = list(top[False]) + [altre[False].sum()]
    canc = list(top[True]) + [altre[True].sum()]
    tot = [a + b for a, b in zip(non_canc, canc)]
    y = range(len(righe))[::-1]

    fig, ax = figura("Valore degli ordini per categoria",
                     "Milioni di INR; in arancio la parte relativa a righe cancellate")
    gap = 0.12  # 2 px circa di stacco tra i segmenti
    ax.barh(y, [v / 1e6 for v in non_canc], height=0.6, color=BLU, label="Righe non cancellate")
    ax.barh(y, [v / 1e6 for v in canc], height=0.6, color=ARANCIO, label="Righe cancellate",
            left=[v / 1e6 + gap for v in non_canc])
    for yi, t, c in zip(y, tot, canc):
        ax.text(t / 1e6 + 0.8, yi, f"{it(t / 1e6, 1)} M ({it(c / t * 100, 1)}% cancellato)",
                va="center", fontsize=9, color=TESTO)
    ax.set_yticks(list(y))
    ax.set_yticklabels(righe, fontsize=10, color=TESTO)
    ax.set_xlim(0, max(tot) / 1e6 * 1.38)
    ax.xaxis.set_major_formatter(lambda v, _: it(v))
    griglia_x(ax)
    ax.legend(loc="lower right", frameon=False, fontsize=9, labelcolor=TESTO)
    fig.subplots_adjust(left=0.2, right=0.97, top=0.84, bottom=0.1)
    return salva(fig, cartella, "valore_per_categoria.png")


def grafico_stati(df, cartella):
    serie = df.groupby("ship-state")["Amount"].sum().nlargest(10).sort_values()
    fig, ax = figura("Primi 10 stati per valore degli ordini", "Milioni di INR, tutte le righe con importo")
    ax.barh(serie.index, serie / 1e6, height=0.6, color=BLU)
    for yi, v in enumerate(serie):
        ax.text(v / 1e6 + 0.15, yi, f"{it(v / 1e6, 1)} M", va="center", fontsize=9, color=TESTO)
    ax.set_xlim(0, serie.max() / 1e6 * 1.15)
    ax.xaxis.set_major_formatter(lambda v, _: it(v))
    ax.tick_params(axis="y", labelsize=9.5, labelcolor=TESTO)
    griglia_x(ax)
    fig.subplots_adjust(left=0.2, right=0.97, top=0.84, bottom=0.1)
    return salva(fig, cartella, "top_stati.png")


def dati_giornalieri(df):
    """Valore per giorno da aprile a giugno (il 31/03 e' l'unico giorno di marzo)."""
    d = df[df["Date"] >= "2022-04-01"].groupby("Date")["Amount"].sum()
    media = d.iloc[:-1].rolling(7).mean()  # l'ultimo giorno e' incompleto: non entra nella media
    return d, media


def grafico_andamento(df, cartella):
    d, media = dati_giornalieri(df)
    fig, ax = figura("Valore giornaliero degli ordini, aprile - giugno 2022",
                     "Migliaia di INR al giorno; il 29/06, ultimo giorno del file, ha un valore molto più basso")
    ax.plot(d.index, d / 1e3, color=BLU, alpha=0.35, linewidth=1.2)
    ax.plot(media.index, media / 1e3, color=BLU, linewidth=2.2)
    ultimo = d.index[-1]
    ax.plot([ultimo], [d.iloc[-1] / 1e3], marker="o", markersize=7, markerfacecolor="white",
            markeredgecolor=ARANCIO, markeredgewidth=2)
    ax.annotate(f"29/06: {it(d.iloc[-1] / 1e3)} k\n(probabilmente incompleto)",
                (ultimo, d.iloc[-1] / 1e3), xytext=(-110, -38), textcoords="offset points",
                fontsize=8.5, color=TESTO, arrowprops=dict(arrowstyle="-", color=TESTO_SEC, lw=0.8))
    ax.text(d.index[1], 1290, "Valore giornaliero (linea chiara)", fontsize=9, color=TESTO_SEC)
    ax.text(d.index[1], 1215, "Media mobile a 7 giorni (linea scura, senza il 29/06)", fontsize=9,
            color=BLU, fontweight="bold")
    ax.set_ylim(0, 1350)
    ax.yaxis.grid(True, color=GRIGLIA, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(lambda v, _: it(v))
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%d/%m"))
    fig.subplots_adjust(left=0.09, right=0.97, top=0.84, bottom=0.1)
    return salva(fig, cartella, "andamento_giornaliero.png")


def grafico_cancellazioni(df, cartella):
    g = df.groupby("Category").agg(n=("is_cancelled", "size"), tasso=("is_cancelled", "mean"))
    g = g[g["n"] >= 100].sort_values("tasso")
    media = df["is_cancelled"].mean() * 100
    fig, ax = figura("Tasso di cancellazione per categoria",
                     "% di righe d'ordine cancellate; categorie con almeno 100 righe")
    ax.barh(g.index, g["tasso"] * 100, height=0.6, color=BLU)
    for yi, v in enumerate(g["tasso"] * 100):
        ax.text(v + 0.2, yi, f"{it(v, 1)}%", va="center", fontsize=9, color=TESTO, bbox=SFONDO_ETICHETTA)
    ax.axvline(media, color=TESTO_SEC, linewidth=1, linestyle=(0, (4, 3)))
    ax.text(media + 0.15, len(g) - 0.45, f"Tutte le categorie: {it(media, 1)}%", fontsize=8.5,
            color=TESTO_SEC, va="bottom")
    ax.set_xlim(0, g["tasso"].max() * 100 * 1.32)
    ax.tick_params(axis="y", labelsize=9.5, labelcolor=TESTO)
    griglia_x(ax)
    fig.subplots_adjust(left=0.2, right=0.97, top=0.84, bottom=0.1)
    return salva(fig, cartella, "tasso_cancellazione.png")


def grafico_premium(df, cartella):
    top5 = df.groupby("ship-state")["Amount"].sum().nlargest(5).index
    prem = (df[df["ship-state"].isin(top5)].groupby("ship-state")["is_premium"].mean() * 100).sort_values()
    media = df["is_premium"].mean() * 100
    soglia = df["Amount"].quantile(0.75)
    fig, ax = figura("Quota di righe premium nei 5 stati principali",
                     f"% di righe con importo sopra il 75o percentile ({it(soglia)} INR); "
                     "le righe senza importo contano come non premium",
                     altezza=4.2)
    ax.barh(prem.index, prem, height=0.55, color=BLU)
    for yi, v in enumerate(prem):
        ax.text(v + 0.3, yi, f"{it(v, 1)}%", va="center", fontsize=9, color=TESTO, bbox=SFONDO_ETICHETTA)
    ax.axvline(media, color=TESTO_SEC, linewidth=1, linestyle=(0, (4, 3)))
    ax.text(media + 0.2, len(prem) - 0.45, f"Tutti gli stati: {it(media, 1)}%", fontsize=8.5,
            color=TESTO_SEC, va="bottom")
    ax.set_xlim(0, prem.max() * 1.2)
    ax.tick_params(axis="y", labelsize=9.5, labelcolor=TESTO)
    griglia_x(ax)
    fig.subplots_adjust(left=0.2, right=0.97, top=0.8, bottom=0.12)
    return salva(fig, cartella, "quota_premium.png")


def riepilogo(df):
    """Stampa i numeri citati nel README (stesse definizioni dei grafici)."""
    d, _ = dati_giornalieri(df)
    ultimo = d.index[-1]
    mesi = d.groupby(d.index.month).agg(["sum", "count", "mean"])
    giu_completi = d[(d.index.month == 6) & (d.index < ultimo)]
    rif = d.loc[ultimo - pd.Timedelta(days=7):ultimo - pd.Timedelta(days=1)].mean()
    canc = df.loc[df["is_cancelled"], "Amount"].sum()
    print("\nNUMERI PER IL README")
    print(f"- righe: {it(len(df))}; con Amount mancante: {it(df['Amount'].isna().sum())} "
          f"({it(df['Amount'].isna().mean() * 100, 1)}%)")
    print(f"- valore ordini totale: {it(df['Amount'].sum())} INR; di cui su righe cancellate: "
          f"{it(canc)} INR ({it(canc / df['Amount'].sum() * 100, 1)}%)")
    for m, r in mesi.iterrows():
        print(f"- mese {m}: totale {it(r['sum'])}, giorni {int(r['count'])}, media/giorno {it(r['mean'])}")
    print(f"- giugno senza il {ultimo.date()}: media/giorno {it(giu_completi.mean())}")
    print(f"- {ultimo.date()}: {it(d.iloc[-1])} INR; media dei 7 giorni precedenti: {it(rif)} INR")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, default=OUT_DEFAULT, help="cartella di output (default docs/img)")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    df = carica()
    for f in (grafico_categorie, grafico_stati, grafico_andamento, grafico_cancellazioni, grafico_premium):
        print("scritto:", f(df, args.out))
    riepilogo(df)


if __name__ == "__main__":
    main()
