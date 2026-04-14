
import streamlit as st
from datetime import date, datetime
import pandas as pd

st.set_page_config(page_title="Piano alimentare", layout="wide")

# ---------------- MENU ----------------
MENU = {
    "Settimana 1": [
        ("Lunedì","Yogurt + avena + kiwi + mandorle","Riso + pollo + zucchine","Frutto + mandorle","Orata + insalata + wasa"),
        ("Martedì","Pane + bresaola","Farro + tonno","Parmigiano","Uova + zucchine + wasa"),
        ("Mercoledì","Yogurt + avena","Tacchino + insalata","Frutto + noci","Merluzzo + finocchi + wasa"),
        ("Giovedì","Pane + fesa","Quinoa + ceci","Parmigiano","Pollo + melanzane + wasa"),
        ("Venerdì","Yogurt + avena","Sgombro + insalata","Frutto + mandorle","Sogliola + peperoni + wasa"),
        ("Sabato","Pane + prosciutto","Pasta + gamberi","Frutto + noci","Carne + zucchine + wasa"),
        ("Domenica","Yogurt","Orzo + legumi","Parmigiano","Uova + spinaci + wasa"),
    ],
    "Settimana 2": [
        ("Lunedì","Pane + prosciutto","Riso venere + pollo","Frutto + mandorle","Branzino + insalata + wasa"),
        ("Martedì","Yogurt + avena","Legumi + verdure","Parmigiano","Tacchino + carote + wasa"),
        ("Mercoledì","Pane + bresaola","Quinoa + tonno","Frutto + noci","Uova + zucchine + wasa"),
        ("Giovedì","Yogurt + avena","Pasta + verdure","Parmigiano","Pollo + insalata + wasa"),
        ("Venerdì","Pane + fesa","Salmone + insalata","Frutto + mandorle","Merluzzo + broccoli + wasa"),
        ("Sabato","Yogurt + avena","Farro + ceci","Frutto + noci","Tacchino + melanzane + wasa"),
        ("Domenica","Pane + prosciutto","Riso + pollo","Parmigiano","Pesce + insalata + wasa"),
    ],
}

giorni = ["Lunedì","Martedì","Mercoledì","Giovedì","Venerdì","Sabato","Domenica"]

# ---------------- LOGICA OGGI ----------------
oggi_idx = datetime.today().weekday()  # 0 lunedì
oggi_nome = giorni[oggi_idx]

# ---------------- UI ----------------
tab1, tab2 = st.tabs(["Oggi (automatico)", "Menù completo + spesa"])

with tab1:
    st.title("🍽️ Cosa mangiare oggi")

    settimana = st.selectbox("Settimana attuale", list(MENU.keys()))
    giorno_menu = MENU[settimana][oggi_idx]

    st.subheader(giorno_menu[0])
    st.write("**Colazione:**", giorno_menu[1])
    st.write("**Pranzo:**", giorno_menu[2])
    st.write("**Merenda:**", giorno_menu[3])
    st.write("**Cena:**", giorno_menu[4])

with tab2:
    settimana = st.selectbox("Scegli settimana", list(MENU.keys()), key="menu")

    st.subheader("Menù settimanale")

    spesa = []

    for giorno in MENU[settimana]:
        with st.container(border=True):
            st.markdown(f"### {giorno[0]}")
            st.write("Colazione:", giorno[1])
            st.write("Pranzo:", giorno[2])
            st.write("Merenda:", giorno[3])
            st.write("Cena:", giorno[4])

            spesa.extend(giorno[1].split(" + "))
            spesa.extend(giorno[2].split(" + "))
            spesa.extend(giorno[3].split(" + "))
            spesa.extend(giorno[4].split(" + "))

    st.subheader("🛒 Lista della spesa automatica")

    spesa_pulita = sorted(list(set([s.strip() for s in spesa])))
    for item in spesa_pulita:
        st.write("•", item)

