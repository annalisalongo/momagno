
import streamlit as st
from datetime import date
import pandas as pd

st.set_page_config(page_title="Piano alimentare Chiara", page_icon="🥗", layout="wide")

INFO = {
    "nome": "Chiara Sperilli",
    "durata": "3 settimane",
    "data_piano": "29/11/2024",
    "medico": "Dr.ssa G. Lattermann",
}

GUIDA = {
    "acqua_mattina": "Prima di colazione: 1-2 bicchieri di acqua con zenzero.",
    "bevande": "Caffè amaro consentito.",
    "acqua_giorno": "Durante il giorno: almeno 2 litri di acqua oligominerale o altre bevande senza calorie.",
    "masticazione": "Mangiare lentamente e masticare bene. La sazietà arriva dopo circa 20 minuti.",
    "pasto_libero": "1 pasto a settimana libero.",
    "attivita": "Attività fisica annotata sul foglio: corpo libero.",
}

COLAZIONE = {
    "A": [
        "1 yogurt bianco intero (125 g)",
        "2 cucchiai di fiocchi di avena",
        "1 kiwi oppure 1-2 prugne",
        "5 mandorle",
    ],
    "B": [
        "50 g di pane integrale oppure 2 Wasa",
        "40 g di prosciutto / bresaola / fesa, oppure 1 uovo",
        "Un po' di verdura cruda",
    ],
}

PRANZO = {
    "A": [
        "60 g circa di pasta / orzo / farro / quinoa",
        "Oppure 60 g circa di riso integrale / riso venere",
        "Aggiungere una quota proteica magra",
        "Dalle note: carne / pesce / pollame in porzione ridotta",
        "Oppure legumi secchi 60 g circa (circa 130 g cotti)",
        "Verdura / insalata",
        "1 cucchiaio abbondante di olio (= circa 3 cucchiaini)",
    ],
    "B": [
        "Carne / pesce / pollame circa 120 g",
        "Oppure legumi cotti circa 200-240 g",
        "Oppure salmone affumicato / sgombro circa 90 g",
        "Oppure 2 uova",
        "Verdura / insalata",
        "1 cucchiaio di olio (= circa 3 cucchiaini)",
        "1 Wasa oppure 25 g di pane",
    ],
}

MERENDA = {
    "A": [
        "5 mandorle oppure 2 noci",
        "1 frutto",
    ],
    "B": [
        "20 g di parmigiano",
    ],
}

CENA = [
    "Carne / pesce / pollame circa 120 g",
    "Oppure 2 uova",
    "Verdura / insalata",
    "1 cucchiaio di olio (= circa 3 cucchiaini)",
    "2 Wasa",
]

NOTE_SPECIALI = [
    "Pesarsi il 30/11 e il 09/12 e inviare aggiornamento via SMS (annotazione sul foglio).",
    "Per fame nervosa / stress compare una nota sulla Rhodiola cps (LongLife): 1 a colazione e 1 a cena.",
    "È presente anche una nota su integrazione di Vitamina D nei mesi invernali; il nome esatto del prodotto è poco leggibile in foto, quindi va verificato sul foglio originale.",
]

STAGIONALITA = {
    "Gennaio": {
        "Verdura": "Barbabietole, bietole, coste, topinambur, broccoli, carciofi, cardi, carote, sedano e sedano rapa, cavolfiore, cavolo verza e cappuccio, insalate invernali, porri, rape, zucca.",
        "Frutta": "Arance, mandarini, pompelmi, cedri, kiwi, limoni, pere, mele, mele cotogne, melograno.",
    },
    "Febbraio": {
        "Verdura": "Barbabietole, coste, broccoli, carciofi, carote, cavolfiore, cavolo verza, insalate invernali, porro, catalogna, radicchio, rapanelli, spinaci, sedano.",
        "Frutta": "Arance, mandaranci, clementine, pompelmi, cedri, kiwi, limoni, pere, mele.",
    },
    "Marzo": {
        "Verdura": "Asparagi, agretti, carciofi, carote, cavolfiore, cavolo verza, puntarelle, insalate primaverili, aglio fresco.",
        "Frutta": "Arance, mandaranci, clementine, pompelmi, cedri, kiwi, limoni, pere, mele.",
    },
    "Aprile": {
        "Verdura": "Asparagi, agretti, carciofi, carote, cavolfiore, cavolo verza, puntarelle, insalate primaverili, luppolo, cipollotti, aglio fresco, fave, piselli.",
        "Frutta": "Fragole, nespole, arance, mandaranci, clementine, pompelmi, cedri, kiwi, limoni, pere, mele.",
    },
    "Maggio": {
        "Verdura": "Asparagi, carote, cavolo verza, puntarelle, insalate primaverili, cipollotti, aglio fresco, fave, piselli, fagiolini, cipolle.",
        "Frutta": "Ciliegie, fragole, nespole, kiwi, pompelmi, pere, mele.",
    },
    "Giugno": {
        "Verdura": "Zucchine, melanzane, peperoni, cicorie, valeriana, rucola, lattuga, grumolo, cipollotti, aglio fresco, fave, piselli, fagiolini, cipolle.",
        "Frutta": "Pesche, albicocche, ciliegie, amarene, fragole, nespole, susine, meloni, anguria.",
    },
    "Luglio": {
        "Verdura": "Zucchine, melanzane, peperoni, pomodori, cetrioli, cicorie, sedano, fave, ceci, lenticchie, fagioli, piselli, fagiolini, rapanelli, bietole, carote, cipolle.",
        "Frutta": "Pesche, albicocche, ciliegie, fragole, nespole, susine, meloni, anguria, fichi, lamponi, more, ribes, mirtilli, pere.",
    },
    "Agosto": {
        "Verdura": "Zucchine, zucche, melanzane, peperoni, pomodori, cetrioli, sedano, ceci, lenticchie, fagioli, fagiolini, rapanelli, bietole, carote, cicorie, patate, cipolle.",
        "Frutta": "Pesche, fragole, albicocche, nespole, susine, meloni, anguria, fichi, uva, pere, mirtilli.",
    },
    "Settembre": {
        "Verdura": "Broccoli, zucchine, zucche, melanzane, peperoni, pomodori, rapanelli, bietole, carote, cicorie, finocchi, patate, cipolle.",
        "Frutta": "Fichi, fichi d'india, pere, mele, pesche, susine, uva, uva spina.",
    },
    "Ottobre": {
        "Verdura": "Broccoli, cavolfiori, cavoli, cavolini di Bruxelles, zucchine, zucche, melanzane, peperoni, bietole, carote, cicorie, patate, porri, zucche.",
        "Frutta": "Pere, mele, uva, limoni, castagne.",
    },
    "Novembre": {
        "Verdura": "Broccoli, cavolfiori, cavoli, cavolini di Bruxelles, zucchine, zucche, melanzane, peperoni, bietole, carote, cicorie, patate, porri, zucche, radicchio, spinaci.",
        "Frutta": "Pere, mele, uva, limoni, castagne, arance, mandaranci, mandarini, cedri, cachi, kiwi.",
    },
    "Dicembre": {
        "Verdura": "Broccoli, cavolfiori, cavoli, cavolini di Bruxelles, zucchine, zucche, melanzane, peperoni, bietole, cicorie, patate, porri, zucche, radicchio, spinaci, carciofi, cardi, sedano.",
        "Frutta": "Pere, mele, uva, limoni, arance, mandaranci, mandarini, pompelmi, cedri, kiwi.",
    },
}

EQUIVALENZE = {
    "Proteine magre": [
        "Carne / pesce / pollame ≈ 120 g",
        "2 uova",
        "Legumi cotti ≈ 200-240 g",
        "Salmone affumicato / sgombro ≈ 90 g",
    ],
    "Carboidrati": [
        "Pasta / orzo / farro / quinoa ≈ 60 g",
        "Riso integrale / riso venere ≈ 60 g",
        "1 Wasa oppure 25 g pane",
        "2 Wasa per la cena",
    ],
    "Grassi": [
        "1 cucchiaio di olio = circa 3 cucchiaini",
    ],
}

def checklist_blocco(titolo: str, voci: list[str], key_prefix: str):
    st.markdown(f"### {titolo}")
    for i, voce in enumerate(voci):
        st.checkbox(voce, key=f"{key_prefix}_{i}")

def card_opzione(lettera: str, elementi: list[str]):
    with st.container(border=True):
        st.markdown(f"#### Opzione {lettera}")
        for e in elementi:
            st.write(f"• {e}")

st.title("🥗 Piano alimentare")
st.caption("Versione rifatta seguendo le ultime foto.")

c1, c2, c3 = st.columns(3)
c1.metric("Paziente", INFO["nome"])
c2.metric("Durata", INFO["durata"])
c3.metric("Data", INFO["data_piano"])

st.info(
    "Le foto sono state seguite il più possibile. "
    "Dove la grafia non era chiarissima ho preferito una formulazione prudente."
)



MENU_SETTIMANE = {
    "Settimana 1": [
        ("Lunedì", "Yogurt + avena + kiwi + mandorle", "Riso integrale + pollo + zucchine", "Frutto + mandorle", "Orata + insalata + wasa"),
        ("Martedì", "Pane + bresaola + verdure", "Farro + tonno + pomodori", "Parmigiano", "Uova + zucchine + wasa"),
        ("Mercoledì", "Yogurt + avena + prugne", "Tacchino + insalata + wasa", "Frutto + noci", "Merluzzo + finocchi + wasa"),
        ("Giovedì", "Pane + fesa + cetrioli", "Quinoa + ceci + verdure", "Parmigiano", "Pollo + melanzane + wasa"),
        ("Venerdì", "Yogurt + avena + kiwi", "Sgombro + insalata + wasa", "Frutto + mandorle", "Sogliola + peperoni + wasa"),
        ("Sabato", "Pane + prosciutto + verdure", "Pasta integrale + gamberi", "Frutto + noci", "Carne + zucchine + wasa"),
        ("Domenica", "Yogurt + avena", "Orzo + legumi + verdure", "Parmigiano", "Uova + spinaci + wasa"),
    ],
    "Settimana 2": [
        ("Lunedì", "Pane + prosciutto + finocchi", "Riso venere + pollo + zucchine", "Frutto + mandorle", "Branzino + insalata + wasa"),
        ("Martedì", "Yogurt + avena + kiwi", "Legumi + verdure + wasa", "Parmigiano", "Tacchino + carote + wasa"),
        ("Mercoledì", "Pane + bresaola + verdure", "Quinoa + tonno + pomodori", "Frutto + noci", "Uova + zucchine + wasa"),
        ("Giovedì", "Yogurt + avena + prugne", "Pasta integrale + verdure", "Parmigiano", "Pollo + insalata + wasa"),
        ("Venerdì", "Pane + fesa + cetrioli", "Salmone + insalata + wasa", "Frutto + mandorle", "Merluzzo + broccoli + wasa"),
        ("Sabato", "Yogurt + avena + kiwi", "Farro + ceci + rucola", "Frutto + noci", "Tacchino + melanzane + wasa"),
        ("Domenica", "Pane + prosciutto + verdure", "Riso integrale + pollo + verdure", "Parmigiano", "Pesce + insalata + wasa"),
    ],
}


tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    ["Oggi", "Schema completo", "Planner", "Stagionalità", "Note", "Menù 2 settimane"]
)

with tab1:
    st.subheader("Schermata rapida")
    st.write(GUIDA["acqua_mattina"])
    st.write(GUIDA["bevande"])

    colazione = st.radio("Colazione", ["A", "B"], horizontal=True)
    checklist_blocco("Colazione", COLAZIONE[colazione], "oggi_colazione")

    pranzo = st.radio("Pranzo", ["A", "B"], horizontal=True)
    checklist_blocco("Pranzo", PRANZO[pranzo], "oggi_pranzo")

    merenda = st.radio("Merenda", ["A", "B"], horizontal=True)
    checklist_blocco("Merenda", MERENDA[merenda], "oggi_merenda")

    checklist_blocco("Cena", CENA, "oggi_cena")
    st.text_area("Note della giornata", height=120)

with tab2:
    st.subheader("Schema completo")
    st.markdown("### Regole generali")
    for testo in GUIDA.values():
        st.write(f"• {testo}")

    st.markdown("### Colazione")
    a, b = st.columns(2)
    with a:
        card_opzione("A", COLAZIONE["A"])
    with b:
        card_opzione("B", COLAZIONE["B"])

    st.markdown("### Pranzo")
    a, b = st.columns(2)
    with a:
        card_opzione("A", PRANZO["A"])
    with b:
        card_opzione("B", PRANZO["B"])

    st.markdown("### Merenda")
    a, b = st.columns(2)
    with a:
        card_opzione("A", MERENDA["A"])
    with b:
        card_opzione("B", MERENDA["B"])

    st.markdown("### Cena")
    with st.container(border=True):
        for voce in CENA:
            st.write(f"• {voce}")

    st.markdown("### Equivalenze utili")
    for titolo, items in EQUIVALENZE.items():
        with st.expander(titolo):
            for item in items:
                st.write(f"• {item}")

with tab3:
    st.subheader("Planner giornaliero")
    giorno = st.date_input("Data", value=date.today(), format="DD/MM/YYYY")
    colazione = st.selectbox("Scelta colazione", ["A", "B"])
    pranzo = st.selectbox("Scelta pranzo", ["A", "B"])
    merenda = st.selectbox("Scelta merenda", ["A", "B"])

    df = pd.DataFrame(
        {
            "Pasto": ["Colazione", "Pranzo", "Merenda", "Cena"],
            "Scelta": [colazione, pranzo, merenda, "Schema cena"],
            "Dettaglio": [
                " | ".join(COLAZIONE[colazione]),
                " | ".join(PRANZO[pranzo]),
                " | ".join(MERENDA[merenda]),
                " | ".join(CENA),
            ],
        }
    )
    st.dataframe(df, use_container_width=True, hide_index=True)

    acqua = st.slider("Litri di acqua", 0.0, 3.5, 1.5, 0.1)
    fame = st.slider("Fame nervosa / stress", 0, 10, 3)
    energia = st.slider("Energia", 0, 10, 6)

    riepilogo = {
        "data": giorno.strftime("%d/%m/%Y"),
        "colazione": colazione,
        "pranzo": pranzo,
        "merenda": merenda,
        "acqua_litri": acqua,
        "fame_nervosa": fame,
        "energia": energia,
    }
    st.download_button(
        "Scarica riepilogo",
        data=pd.Series(riepilogo).to_json(force_ascii=False, indent=2),
        file_name=f"riepilogo_{giorno.isoformat()}.json",
        mime="application/json",
    )

with tab4:
    st.subheader("Frutta e verdura di stagione")
    mese = st.selectbox("Mese", list(STAGIONALITA.keys()))
    st.write(f"**Verdura:** {STAGIONALITA[mese]['Verdura']}")
    st.write(f"**Frutta:** {STAGIONALITA[mese]['Frutta']}")

    tabella = pd.DataFrame(
        [{"Mese": m, "Verdura": v["Verdura"], "Frutta": v["Frutta"]} for m, v in STAGIONALITA.items()]
    )
    st.dataframe(tabella, use_container_width=True, hide_index=True)

with tab5:
    st.subheader("Note dal foglio")
    for nota in NOTE_SPECIALI:
        st.write(f"• {nota}")

    st.checkbox("Ho bevuto almeno 2 litri oggi")
    st.checkbox("Ho mangiato lentamente")
    st.checkbox("Ho tenuto conto del pasto libero")
    st.text_area("Altre note", height=140)

with tab6:
    st.subheader("Menù 2 settimane")

    settimana = st.selectbox("Scegli settimana", list(MENU_SETTIMANE.keys()))

    for giorno, colazione, pranzo, merenda, cena in MENU_SETTIMANE[settimana]:
        with st.container(border=True):
            st.markdown(f"### {giorno}")
            st.write(f"**Colazione:** {colazione}")
            st.write(f"**Pranzo:** {pranzo}")
            st.write(f"**Merenda:** {merenda}")
            st.write(f"**Cena:** {cena}")
