import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(
    page_title="Notenübersicht Klasse 10",
    page_icon="📚",
    layout="wide"
)

# -----------------------------
# Schülerdaten
# -----------------------------
schueler_name = "Maximilian Becker"
klasse = "10a"
schule = "Gymnasium Nord"

# -----------------------------
# Fächer
# -----------------------------
faecher = sorted([
    "Biologie", "Chemie", "Deutsch", "Englisch", "Französisch",
    "Geographie", "Geschichte", "Informatik", "Kunst",
    "Latein", "Mathematik", "Musik", "Physik",
    "Religion", "Sport", "WiPo"
])

hauptfaecher = [
    "Deutsch",
    "Mathematik",
    "Englisch",
    "Latein",
    "Französisch"
]

np.random.seed(10)

# -----------------------------
# Funktionen
# -----------------------------
def note_generieren(mittelwert, streuung=0.7):
    return int(np.clip(round(np.random.normal(mittelwert, streuung)), 1, 6))


def halbjahr_erstellen(shift=0.0):
    daten = []

    for fach in faecher:
        muendlich = note_generieren(2.5 + shift)
        tests = note_generieren(2.8 + shift)
        sonstiges = note_generieren(2.6 + shift)

        if fach in hauptfaecher:
            schriftlich = note_generieren(2.9 + shift)

            gesamt = round(
                muendlich * 0.5 +
                schriftlich * 0.4 +
                tests * 0.1,
                2
            )
        else:
            schriftlich = np.nan

            gesamt = round(
                muendlich * 0.7 +
                tests * 0.3,
                2
            )

        daten.append([
            fach,
            muendlich,
            schriftlich,
            tests,
            sonstiges,
            gesamt
        ])

    return pd.DataFrame(
        daten,
        columns=[
            "Fach",
            "Mündlich",
            "Schriftlich",
            "Tests",
            "Sonstige Leistungen",
            "Endnote"
        ]
    )


# -----------------------------
# Daten erzeugen
# -----------------------------
df_hj1 = halbjahr_erstellen(0.1)
df_hj2 = halbjahr_erstellen(-0.2)

avg1 = round(df_hj1["Endnote"].mean(), 2)
avg2 = round(df_hj2["Endnote"].mean(), 2)
gesamt = round((avg1 + avg2) / 2, 2)

best1 = df_hj1.loc[df_hj1["Endnote"].idxmin()]
worst1 = df_hj1.loc[df_hj1["Endnote"].idxmax()]

best2 = df_hj2.loc[df_hj2["Endnote"].idxmin()]
worst2 = df_hj2.loc[df_hj2["Endnote"].idxmax()]

# -----------------------------
# Header
# -----------------------------
st.title("📚 Notenübersicht Gymnasium")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Schüler", schueler_name)

with col2:
    st.metric("Klasse", klasse)

with col3:
    st.metric("Datum", datetime.today().strftime("%d.%m.%Y"))

st.caption(f"Schule: {schule}")

st.divider()

# -----------------------------
# Halbjahr 1
# -----------------------------
st.subheader("1. Halbjahr")

st.dataframe(
    df_hj1,
    use_container_width=True,
    hide_index=True
)

c1, c2, c3 = st.columns(3)

c1.metric("Durchschnitt", avg1)
c2.metric("Bestes Fach", best1["Fach"])
c3.metric("Schwächstes Fach", worst1["Fach"])

# -----------------------------
# Halbjahr 2
# -----------------------------
st.divider()

st.subheader("2. Halbjahr")

st.dataframe(
    df_hj2,
    use_container_width=True,
    hide_index=True
)

c4, c5, c6 = st.columns(3)

c4.metric("Durchschnitt", avg2)
c5.metric("Bestes Fach", best2["Fach"])
c6.metric("Schwächstes Fach", worst2["Fach"])

# -----------------------------
# Gesamtauswertung
# -----------------------------
st.divider()

st.subheader("Gesamtauswertung")

if gesamt <= 2.0:
    bewertung = "Sehr gute Leistungen"
elif gesamt <= 3.0:
    bewertung = "Gute Leistungen"
elif gesamt <= 4.0:
    bewertung = "Ausreichende Leistungen"
else:
    bewertung = "Verbesserungsbedarf"

st.success(
    f"Gesamtdurchschnitt: {gesamt} — {bewertung}"
)

st.info(
    """
    Die Leistungen zeigen insgesamt eine stabile Entwicklung.
    Besonders positiv fällt die kontinuierliche Mitarbeit
    in mehreren Kernfächern auf. Durch regelmäßige Vorbereitung
    können einzelne Leistungen weiter verbessert werden.
    Die Versetzung erscheint derzeit nicht gefährdet.
    """
)
