import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Notenübersicht – Gymnasium Klasse 10", layout="wide")

# -----------------------------
# Grunddaten
# -----------------------------
schueler_name = "Maximilian Becker"

faecher = sorted([
    "Biologie", "Chemie", "Deutsch", "Englisch", "Französisch", "Geographie",
    "Geschichte", "Informatik", "Kunst", "Latein", "Mathematik", "Musik",
    "Physik", "Religion", "Sport", "WiPo"
])

hauptfaecher = ["Deutsch", "Mathematik", "Latein", "Französisch", "Englisch"]

np.random.seed(10)

def realistische_note(mu, sigma=0.6):
    return int(np.clip(round(np.random.normal(mu, sigma)), 1, 6))

def erstelle_halbjahr(mu_shift=0.0):
    daten = []
    for fach in faecher:
        muendlich = realistische_note(2.6 + mu_shift)
        tests = realistische_note(2.8 + mu_shift)
        sonstige = realistische_note(2.7 + mu_shift)

        if fach in hauptfaecher:
            schriftlich = realistische_note(2.9 + mu_shift)
            gesamt = round(
                0.6 * muendlich +
                0.3 * schriftlich +
                0.1 * tests, 2
            )
        else:
            schriftlich = np.nan
            gesamt = round(
                0.7 * muendlich +
                0.3 * tests, 2
            )

        daten.append([
            fach, muendlich, schriftlich, tests, sonstige, gesamt
        ])

    df = pd.DataFrame(
        daten,
        columns=[
            "Fach",
            "Mündliche Note",
            "Schriftliche Arbeiten",
            "Tests / Anderes",
            "Sonstige Leistungen",
            "Gesamtnote"
        ]
    )
    return df

# -----------------------------
# Daten erzeugen
# -----------------------------
df_hj1 = erstelle_halbjahr(0.0)
df_hj2 = erstelle_halbjahr(-0.2)

durchschnitt_hj1 = round(df_hj1["Gesamtnote"].mean(), 2)
durchschnitt_hj2 = round(df_hj2["Gesamtnote"].mean(), 2)
gesamt_durchschnitt = round((durchschnitt_hj1 + durchschnitt_hj2) / 2, 2)

bestes_fach_hj1 = df_hj1.loc[df_hj1["Gesamtnote"].idxmin()]
schlechtestes_fach_hj1 = df_hj1.loc[df_hj1["Gesamtnote"].idxmax()]

bestes_fach_hj2 = df_hj2.loc[df_hj2["Gesamtnote"].idxmin()]
schlechtestes_fach_hj2 = df_hj2.loc[df_hj2["Gesamtnote"].idxmax()]

# -----------------------------
# Anzeige
# -----------------------------
st.title("Notenübersicht – Klasse 10 (Gymnasium)")
st.subheader(f"Schüler: {schueler_name}")

st.markdown("### 1. Halbjahr")
st.dataframe(df_hj1, use_container_width=True)

st.markdown(
    f"**Durchschnittsnote 1. Halbjahr:** {durchschnitt_hj1}  \n"
    f"**Bestes Fach:** {bestes_fach_hj1['Fach']} ({bestes_fach_hj1['Gesamtnote']})  \n"
    f"**Schwächstes Fach:** {schlechtestes_fach_hj1['Fach']} ({schlechtestes_fach_hj1['Gesamtnote']})"
)

st.markdown("---")

st.markdown("### 2. Halbjahr")
st.dataframe(df_hj2, use_container_width=True)

st.markdown(
    f"**Durchschnittsnote 2. Halbjahr:** {durchschnitt_hj2}  \n"
    f"**Bestes Fach:** {bestes_fach_hj2['Fach']} ({bestes_fach_hj2['Gesamtnote']})  \n"
    f"**Schwächstes Fach:** {schlechtestes_fach_hj2['Fach']} ({schlechtestes_fach_hj2['Gesamtnote']})"
)

st.markdown("---")

st.markdown(f"### Gesamtdurchschnitt Schuljahr: **{gesamt_durchschnitt}**")

st.markdown(
    """
    **Leistungs- und Versetzungseinschätzung:**
    Die schulischen Leistungen zeigen über das Schuljahr hinweg eine insgesamt stabile bis leicht positive Entwicklung.
    Die mündliche Mitarbeit ist überwiegend zuverlässig und bildet eine tragfähige Grundlage für den Lernerfolg.
    In einzelnen Fächern besteht noch gezieltes Verbesserungspotenzial, insbesondere durch kontinuierliche Vorbereitung
    und strukturierte Wiederholung der Inhalte.
    Die Versetzung in die nächsthöhere Jahrgangsstufe ist auf Grundlage der vorliegenden Leistungen nicht gefährdet.
    """
)
