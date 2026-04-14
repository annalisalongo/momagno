import streamlit as st
from datetime import date

st.set_page_config(page_title="La tua dieta", page_icon="🥗", layout="wide")

# ---------------- EXTRA FEATURES ----------------
if "palestra" not in st.session_state:
    st.session_state.palestra = {}

# ---------------- PALESTRA FLAG ----------------
st.divider()
st.subheader("🏋️ Attività")

palestra_today = st.toggle("Allenamento oggi", key="palestra_toggle")

if palestra_today:
    st.success("🔥 Ottimo! Hai fatto palestra")
else:
    st.info("Riposo o attività leggera")

st.divider()

BREAKFAST = [
    "Caffè / tè 200 ml (oppure 50 ml caffè d'orzo)",
    "Yogurt",
    "Kiwi",
    "5 mandorle",
]

PLAN = {
    "Settimana 1": {
        "Lunedì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Fragole 150 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Insalatona pollo e verdure",
                "Insalata di cetrioli",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Fragole 150 g", "Yogurt bianco intero 125 g"],
            "Cena": [
                "Riso integrale agli asparagi",
                "Melanzane al pomodoro",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Insalatona pollo e verdure": [
                    "Petto di pollo 150 g",
                    "Cipolle 30 g",
                    "Peperoni rossi 45 g",
                    "Finocchi 45 g",
                    "Lattuga 45 g",
                    "Pomodori 75 g",
                    "Carote 45 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Insalata di cetrioli": [
                    "Cetrioli 150 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Riso integrale agli asparagi": [
                    "Riso integrale 80 g",
                    "Brodo vegetale 160 g",
                    "Asparagi di campo 55 g",
                    "Cipolle 5 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Melanzane al pomodoro": [
                    "Melanzane 200 g",
                    "Pomodori pelati 60 g",
                    "Aglio fresco",
                    "Prezzemolo",
                    "Olio extravergine di oliva q.b.",
                ],
            },
        },
        "Martedì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Fragole 150 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Insalatona greca",
                "Valerianella 150 g",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Bruschetta aglio e olio"],
            "Cena": [
                "Involtini di platessa",
                "Zucchine brasate al pomodoro",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Insalatona greca": [
                    "Lattuga 120 g",
                    "Olive nere 25 g",
                    "Pomodori 70 g",
                    "Feta 120 g",
                    "Succo di limone 5 g",
                    "Cipolle 25 g",
                    "Peperoni rossi 60 g",
                    "Cetrioli 35 g",
                    "Origano e pepe nero",
                    "Olio extravergine di oliva q.b.",
                ],
                "Bruschetta aglio e olio": [
                    "Pane di frumento tostato 50 g",
                    "Aglio fresco",
                    "Olio extravergine di oliva q.b.",
                ],
                "Involtini di platessa": [
                    "Platessa 170 g",
                    "Tonno al naturale 35 g",
                    "Prezzemolo",
                    "Aglio fresco",
                    "Olio extravergine di oliva q.b.",
                ],
                "Zucchine brasate al pomodoro": [
                    "Zucchine verdi 200 g",
                    "Pomodori 160 g",
                    "Olio extravergine di oliva q.b.",
                ],
            },
        },
        "Mercoledì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Banane 150 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Frittata con zucchine",
                "Cetrioli con pomodori",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Mandorle 20 g", "Cioccolato fondente 20 g"],
            "Cena": [
                "Pasta fredda polpo e rucola",
                "Melanzane grigliate",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Frittata con zucchine": [
                    "Uovo intero 120 g",
                    "Zucchine verdi 120 g",
                    "Parmigiano q.b.",
                    "Olio extravergine di oliva q.b.",
                ],
                "Cetrioli con pomodori": [
                    "Cetrioli 200 g",
                    "Pomodori 100 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Pasta fredda polpo e rucola": [
                    "Pasta alimentare 80 g",
                    "Polpo 40 g",
                    "Rucola",
                    "Prezzemolo",
                    "Olio extravergine di oliva 15 g",
                ],
                "Melanzane grigliate": [
                    "Melanzane 200 g",
                    "Aglio fresco 10 g",
                    "Sale fino",
                ],
            },
        },
        "Giovedì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Albicocche 200 g"],
            "Pranzo": [
                "Prosciutto crudo e melone",
                "Insalata mista",
                "Gallette di grano saraceno 20 g",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Yogurt bianco intero 125 g", "Fragole 150 g"],
            "Cena": [
                "Pomodori ripieni di riso",
                "Rucola, finocchi e olive",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Prosciutto crudo e melone": [
                    "Prosciutto crudo magro 80 g",
                    "Melone 240 g",
                ],
                "Insalata mista": [
                    "Lattuga 150 g",
                    "Finocchi 45 g",
                    "Pomodori 75 g",
                    "Ravanelli 15 g",
                ],
                "Pomodori ripieni di riso": [
                    "Pomodori",
                    "Riso brillato",
                    "Prezzemolo",
                    "Aglio fresco",
                    "Basilico in foglie",
                    "Parmigiano",
                    "Olio extravergine di oliva q.b.",
                ],
                "Rucola, finocchi e olive": [
                    "Finocchi 200 g",
                    "Olive nere 20 g",
                    "Rucola 100 g",
                ],
            },
        },
        "Venerdì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Albicocche 200 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Caprese",
                "Agretti lessati 200 g",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Bruschetta con bresaola"],
            "Cena": [
                "Tonno alla griglia",
                "Asparagi olio e limone",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Caprese": [
                    "Mozzarella 100 g",
                    "Pomodori 200 g",
                    "Basilico in foglie",
                    "Olio extravergine di oliva q.b.",
                ],
                "Bruschetta con bresaola": [
                    "Pane di frumento tostato 50 g",
                    "Bresaola 10 g",
                    "Aglio fresco",
                    "Olio extravergine di oliva q.b.",
                ],
                "Tonno alla griglia": [
                    "Tonno 160 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Asparagi olio e limone": [
                    "Asparagi di campo 200 g",
                    "Succo di limone 10 g",
                    "Olio extravergine di oliva q.b.",
                ],
            },
        },
        "Sabato": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Ciliegie 150 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Petto di tacchino ai ferri 150 g",
                "Asparagi olio e limone",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Mandorle 20 g", "Cioccolato fondente 20 g"],
            "Cena": [
                "Pizza vegetariana senza mozzarella 250 g",
        "Nota: nelle ultime foto alcuni piatti della settimana 2 sono stati aggiunti senza lista ingredienti completa dedicata.",
                "Zucchine grigliate 200 g",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Asparagi olio e limone": [
                    "Asparagi di campo 200 g",
                    "Succo di limone 10 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Zucchine grigliate": [
                    "Zucchine verdi 200 g",
                ],
            },
        },
        "Domenica": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Ciliegie 150 g"],
            "Pranzo": [
                "Pasta fredda fagiolini e cozze",
                "Teglia di verdure al forno",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Gelato misto"],
            "Cena": [
                "Tagliata con rucola",
                "Peperoni grigliati",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Pasta fredda fagiolini e cozze": [
                    "Pasta alimentare 80 g",
                    "Fagiolini 55 g",
                    "Cozze o mitili 25 g",
                    "Prezzemolo",
                    "Basilico in foglie",
                    "Olio extravergine di oliva q.b.",
                ],
                "Teglia di verdure al forno": [
                    "Pomodori 200 g",
                    "Melanzane 60 g",
                    "Peperoni rossi 40 g",
                    "Cipolle 80 g",
                    "Zucchine verdi 60 g",
                    "Prezzemolo",
                    "Olio extravergine di oliva q.b.",
                ],
                "Gelato misto": [
                    "Gelato al fiordilatte oppure gelato alla frutta",
                ],
                "Tagliata con rucola": [
                    "Vitello magro 140 g",
                    "Rucola 85 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Peperoni grigliati": [
                    "Peperoni rossi 200 g",
                    "Olio extravergine di oliva q.b.",
                ],
            },
        },
    },
    "Settimana 2": {
        "Lunedì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Melone 200 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Petto di pollo al limone",
                "Cetrioli con pomodori",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Noci 20 g", "Cioccolato fondente 20 g"],
            "Cena": [
                "Riso rosso integrale 80 g",
                "Peperonata",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Petto di pollo al limone": [
                    "Petto di pollo 160 g",
                    "Prezzemolo",
                    "Succo di limone 10 g",
                ],
                "Cetrioli con pomodori": [
                    "Cetrioli 200 g",
                    "Pomodori 100 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Peperonata": [
                    "Peperoni rossi 200 g",
                    "Cipolle 40 g",
                    "Pomodori pelati 200 g",
                    "Olio extravergine di oliva q.b.",
                ],
            },
        },
        "Martedì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Melone 200 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Fagioli con sedano",
                "Insalata mista",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": [
                "Frullato ai frutti di bosco",
                "Nota manoscritta: spuntino 1 frutta / spuntino 2 crackers + parmigiano",
            ],
            "Cena": [
                "Orata al cartoccio",
                "Insalata rossa al cartoccio",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Fagioli con sedano": [
                    "Fagioli borlotti freschi 150 g",
                    "Sedano 30 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Insalata mista": [
                    "Lattuga 200 g",
                    "Finocchi 60 g",
                    "Succo di limone 10 g",
                    "Pomodori 100 g",
                    "Carote 60 g",
                ],
                "Orata al cartoccio": [
                    "Orata 160 g",
                    "Pomodori 65 g",
                    "Olive nere 10 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Insalata rossa al cartoccio": [
                    "Trevigiana 200 g",
                    "Cipollotto 20 g",
                    "Olive nere 20 g",
                    "Sale fino 20 g",
                    "Indivia belga 100 g",
                    "Semi di finocchio",
                    "Pepe nero",
                    "Olio extravergine di oliva q.b.",
                ],
            },
        },

        "Mercoledì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Banane 150 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Uovo sodo 120 g",
                "Giardiniera di verdura",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Bruschetta aglio e olio"],
            "Cena": [
                "Penne integrali gamberi e zucchine",
                "Zucchine grigliate 200 g",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Giardiniera di verdura": [
                    "Carote 200 g",
                    "Cetrioli 80 g",
                    "Sedano 40 g",
                    "Finocchi 60 g",
                    "Pomodori 80 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Bruschetta aglio e olio": [
                    "Pane di frumento tostato 50 g",
                    "Aglio fresco",
                    "Olio extravergine di oliva q.b.",
                ],
                "Penne integrali gamberi e zucchine": [
                    "Pasta integrale 80 g",
                    "Peperoni rossi 30 g",
                    "Prezzemolo",
                    "Gamberi 25 g",
                    "Zucchine verdi 30 g",
                    "Olio extravergine di oliva q.b.",
                ],
                "Zucchine grigliate": [
                    "Zucchine verdi 200 g",
                ],
            },
        },
        "Giovedì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Pesche 200 g"],
            "Pranzo": [
                "Insalatina speck e mele",
                "Cetrioli 200 g",
                "Gallette di grano saraceno 20 g",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": [
                "Cioccolato fondente 20 g",
                "Noci 20 g",
                "Nota manoscritta: spuntino 1 frutto / dopo cena crackers + parmigiano",
            ],
            "Cena": [
                "Riso integrale in insalata",
                "Agretti lessati 200 g",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Insalatina speck e mele": [
                    "Mele (senza buccia) 100 g",
                    "Scamorza 50 g",
                    "Indivia belga 80 g",
                    "Rucola 100 g",
                    "Speck 40 g",
                    "Pinoli 10 g",
                    "Succo di limone 5 g",
                    "Senape 5 g",
                    "Olio extravergine di oliva q.b.",
                    "Sale fino q.b.",
                ],
                "Riso integrale in insalata": [
                    "Riso integrale",
                    "Mozzarella",
                    "Piselli freschi",
                    "Pomodori",
                    "Cetriolini sottaceto",
                    "Uovo intero",
                    "Prosciutto cotto magro",
                    "Peperoni rossi",
                    "Tonno al naturale",
                    "Olio extravergine di oliva 5 g",
                ],
            },
        },
        "Venerdì": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Pesche 200 g"],
            "Pranzo": [
                "Gallette di grano saraceno 20 g",
                "Hamburger di tacchino ai ferri 130 g",
                "Insalata mista",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Frullato fragola e banana"],
            "Cena": [
                "Sogliola alla pizzaiola",
                "Asparagi olio e limone",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Insalata mista": [
                    "Verdure miste come da piano",
                    "Olio extravergine di oliva q.b.",
                ],
                "Sogliola alla pizzaiola": [
                    "Sogliola",
                    "Pomodori 60 g",
                    "Aglio fresco",
                    "Origano",
                    "Sale fino",
                    "Olio extravergine di oliva q.b.",
                ],
                "Asparagi olio e limone": [
                    "Asparagi di campo 200 g",
                    "Succo di limone 10 g",
                    "Olio extravergine di oliva q.b.",
                ],
            },
        },
        "Sabato": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Anguria 200 g"],
            "Pranzo": [
                "Minestrone freddo di verdure",
                "Bresaola condita",
                "Insalata di rucola 150 g",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Bruschetta con bresaola"],
            "Cena": [
                "Pizza vegetariana senza mozzarella 300 g",
                "Zucchine grigliate 200 g",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Minestrone freddo di verdure": [
                    "Patate",
                    "Sedano",
                    "Parmigiano",
                    "Prezzemolo",
                    "Pomodori",
                    "Piselli freschi",
                    "Zucchine verdi",
                    "Carote",
                    "Basilico in foglie",
                    "Fagioli borlotti freschi",
                    "Olio extravergine di oliva q.b.",
                ],
                "Bresaola condita": [
                    "Bresaola 80 g",
                    "Succo di limone 5 g",
                    "Pepe nero",
                    "Olio extravergine di oliva q.b.",
                ],
                "Bruschetta con bresaola": [
                    "Pane di frumento tostato 50 g",
                    "Bresaola 10 g",
                    "Aglio fresco",
                    "Olio extravergine di oliva q.b.",
                ],
                "Zucchine grigliate": [
                    "Zucchine verdi 200 g",
                ],
            },
        },
        "Domenica": {
            "Colazione": BREAKFAST,
            "Spuntino mattina": ["Anguria 200 g"],
            "Pranzo": [
                "Spaghetti integrali vongole e pomodoro",
                "Funghi champignons 200 g",
                "Acqua oligominerale 400 ml",
            ],
            "Spuntino pomeriggio": ["Gelato misto"],
            "Cena": [
                "Coscia di pollo arrosto 160 g",
                "Melanzane grigliate aglio e olio",
                "Acqua oligominerale 400 ml",
            ],
            "Ricette": {
                "Spaghetti integrali vongole e pomodoro": [
                    "Pasta integrale",
                    "Vongole",
                    "Pomodoro",
                ],
                "Gelato misto": [
                    "Gelato misto",
                ],
                "Melanzane grigliate aglio e olio": [
                    "Melanzane",
                    "Aglio fresco",
                    "Olio extravergine di oliva q.b.",
                ],
            },
        },
    },
}

INGREDIENTS = {
    "Weekend + Settimana 2 (foto aggiunte)": [
        "Pane integrale 280 g",
        "Pane di frumento tostato 100 g",
        "Gallette di grano saraceno 120 g",
        "Pasta alimentare 160 g",
        "Riso integrale 80 g",
        "Cioccolato fondente 40 g",
        "Marmellata alla frutta light 35 g",
        "Olio extravergine di oliva 142 g",
        "Pomodori pelati 60 g",
        "Brodo vegetale 160 g",
        "Succo di limone 20 g + 5 g",
        "Acqua oligominerale 5,6 kg",
        "Bresaola 10 g",
        "Prosciutto crudo magro 80 g",
        "Yogurt bianco intero 250 g",
        "Mozzarella 100 g",
        "Parmigiano 5 g",
        "Ricotta vaccina 140 g",
        "Feta 120 g",
        "Vitello magro 140 g",
        "Petto di tacchino 150 g",
        "Petto di pollo 150 g",
        "Cozze o mitili 25 g",
        "Polpo 40 g",
        "Tonno 160 g",
        "Platessa 170 g",
        "Tonno al naturale 35 g",
        "Albicocche 400 g",
        "Banane 150 g",
        "Ciliegie 300 g",
        "Fragole 600 g",
        "Melone 240 g",
        "Mandorle 40 g",
        "Olive nere 45 g",
        "Aglio fresco 10 g",
        "Asparagi di campo 455 g",
        "Carote 290 g",
        "Cetrioli 315 g",
        "Cipolle 385 g",
        "Finocchi 140 g",
        "Lattuga 290 g",
        "Melanzane 315 g",
        "Peperoni rossi 460 g",
        "Pomodori 345 g",
        "Zucchine verdi 880 g",
        "Ravanelli 15 g",
        "Rucola 200 g",
        "Agretti 200 g",
        "Valerianella 150 g",
        "Fagiolini 55 g",
        "Uovo intero 120 g",
        "Pizza vegetariana senza mozzarella 250 g",
        "Nota: nelle ultime foto alcuni piatti della settimana 2 sono stati aggiunti senza lista ingredienti completa dedicata.",
    ]
}

SECTIONS = ["Colazione", "Spuntino mattina", "Pranzo", "Spuntino pomeriggio", "Cena"]

if "checks" not in st.session_state:
    st.session_state.checks = {}

st.title("🥗 La tua app dieta")
st.caption("Ho aggiunto anche il weekend, la seconda settimana e i nuovi giorni extra dalle ultime foto.")

col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
with col1:
    selected_week = st.selectbox("Settimana", list(PLAN.keys()))
with col2:
    selected_day = st.selectbox("Giorno", list(PLAN[selected_week].keys()))
with col3:
    show_recipes = st.toggle("Mostra ricette", value=True)
with col4:
    compact = st.toggle("Vista compatta", value=False)

day_data = PLAN[selected_week][selected_day]

meal_count = sum(len(day_data[section]) for section in SECTIONS)
done_count = sum(
    1
    for section in SECTIONS
    for idx, _ in enumerate(day_data[section])
    if st.session_state.checks.get(f"{selected_week}-{selected_day}-{section}-{idx}", False)
)
progress = 0 if meal_count == 0 else done_count / meal_count
st.progress(progress, text=f"Completato: {done_count}/{meal_count} elementi")

left, right = st.columns([1.3, 0.9])
with left:
    for section in SECTIONS:
        with st.container(border=True):
            st.subheader(section)
            for idx, item in enumerate(day_data[section]):
                key = f"{selected_week}-{selected_day}-{section}-{idx}"
                st.checkbox(item, key=key)

with right:
    with st.container(border=True):
        st.subheader("Panoramica giorno")
        for section in SECTIONS:
            items = day_data[section]
            if compact:
                st.markdown(f"**{section}:** " + " · ".join(items))
            else:
                st.markdown(f"**{section}**")
                for item in items:
                    st.write(f"- {item}")

    if show_recipes:
        with st.container(border=True):
            st.subheader("Ricette / piatti")
            for recipe, ingredients in day_data["Ricette"].items():
                with st.expander(recipe):
                    for ing in ingredients:
                        st.write(f"- {ing}")

st.divider()

with st.expander("📅 Vista completa"):
    for week_name, week_data in PLAN.items():
        st.markdown(f"## {week_name}")
        cols = st.columns(len(week_data))
        for i, (day, data) in enumerate(week_data.items()):
            with cols[i]:
                st.markdown(f"### {day}")
                for section in SECTIONS:
                    st.markdown(f"**{section}**")
                    for item in data[section]:
                        st.caption(f"• {item}")

with st.expander("🛒 Lista spesa indicativa"):
    shopping = []
    for week_data in PLAN.values():
        for day in week_data.values():
            for meal in SECTIONS:
                shopping.extend(day[meal])
            for recipe_ings in day["Ricette"].values():
                shopping.extend(recipe_ings)

    seen = set()
    cleaned = []
    for item in shopping:
        label = item.strip().lower()
        if label not in seen:
            seen.add(label)
            cleaned.append(item)

    st.write("Lista indicativa ricavata da tutto il piano inserito finora.")
    for item in cleaned:
        st.write(f"- {item}")

with st.expander("📄 Ingredienti necessari dalle ultime foto"):
    for title, items in INGREDIENTS.items():
        st.markdown(f"### {title}")
        for item in items:
            st.write(f"- {item}")

    seen = set()
    cleaned = []
    for item in shopping:
        label = item.strip().lower()
        if label not in seen:
            seen.add(label)
            cleaned.append(item)

    



st.caption(f"Aggiornato il {date.today().strftime('%d/%m/%Y')}")
