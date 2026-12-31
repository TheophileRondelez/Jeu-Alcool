import streamlit as st
import random

# --- CONFIGURATION MOBILE ---
st.set_page_config(
    page_title="Apéro à 3",
    page_icon="🍻",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# CSS pour optimiser l'affichage sur téléphone (gros boutons, texte centré)
st.markdown("""
    <style>
    .stButton > button {
        width: 100%;
        height: 60px;
        font-size: 20px !important;
        font-weight: bold;
        border-radius: 12px;
        margin-top: 10px;
        margin-bottom: 10px;
    }
    .big-card {
        background-color: #1E1E1E;
        color: #FFFFFF;
        padding: 30px 20px;
        border-radius: 15px;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
        border: 2px solid #FF4B4B;
        margin: 20px 0;
    }
    .word-card {
        background-color: #262730;
        color: #00FFAA;
        padding: 40px 20px;
        border-radius: 15px;
        text-align: center;
        font-size: 32px;
        font-weight: bold;
        border: 2px solid #00FFAA;
        margin: 20px 0;
    }
    .impostor-card {
        background-color: #3D0000;
        color: #FF4B4B;
        padding: 40px 20px;
        border-radius: 15px;
        text-align: center;
        font-size: 28px;
        font-weight: bold;
        border: 2px solid #FF4B4B;
        margin: 20px 0;
    }
    h1, h2, h3 {
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# --- DONNÉES DES JEUX ---

THEMES_IMPOSTEUR = {
    "🍻 Soirée & Alcool": ["Bière", "Shot de Tequila", "Gueule de bois", "Mojito", "Vodka Redbull", "Barman", "Happy Hour", "Jägerbomb", "Vin rouge", "Bouncer"],
    "🎬 Films & Séries": ["Harry Potter", "Star Wars", "Game of Thrones", "Le Seigneur des Anneaux", "South Park", "Titanic", "Shrek", "Breaking Bad", "Batman", "Peaky Blinders"],
    "🍔 Bouffe & Fast-Food": ["Poutine", "Kebab", "Pizza Ananas", "Sushi", "Tacos", "Burger", "Pâtes carbo", "Frites", "Raclette", "Chocolatine / Pain au chocolat"],
    "🔞 Trash & Gênant": ["Ex toxique", "Tinder", "Walk of shame", "Nude", "Gueule de bois", "Vomito", "Plan cul", "Message bourré", "Capote", "Strip-tease"],
    "🌍 Lieux": ["Montréal", "Paris", "Tokyo", "Prison", "Boîte de nuit", "Aéroport", "Plage", "Hôpital", "Camping", "Toilettes de bar"],
    "🎲 Aléatoire (Mix)": []
}
# Remplir le mode aléatoire avec tous les autres mots
THEMES_IMPOSTEUR["🎲 Aléatoire (Mix)"] = [w for k, v in THEMES_IMPOSTEUR.items() if k != "🎲 Aléatoire (Mix)" for w in v]

QUESTIONS_JE_NAI_JAMAIS = [
    "Je n'ai jamais envoyé un message à mon ex en étant bourré.",
    "Je n'ai jamais vomi à cause de l'alcool dans un lieu public.",
    "Je n'ai jamais fait semblant d'être sobre devant quelqu'un.",
    "Je n'ai jamais oublié une partie entière de ma soirée (trou noir).",
    "Je n'ai jamais embrassé quelqu'un dont je ne connaissais pas le prénom.",
    "Je n'ai jamais menti pour éviter de venir à une soirée.",
    "Je n'ai jamais bu un verre en cachette pour aller plus vite.",
    "Je n'ai jamais perdu mon téléphone ou mes clés en soirée.",
    "Je n'ai jamais dragué la personne à côté de moi.",
    "Je n'ai jamais fini une soirée avec un inconnu.",
    "Je n'ai jamais stalké quelqu'un sur les réseaux pendant plus d'une heure.",
    "Je n'ai jamais fait pipi dans un endroit ultra improbable en étant bourré.",
    "Je n'ai jamais regretté un tatouage, une coupe de cheveux ou un achat bourré.",
    "Je n'ai jamais volé un verre ou un objet dans un bar."
]

QUESTIONS_QUI_POURRAIT = [
    "Qui est le plus susceptible de finir en garde à vue ce soir ?",
    "Qui est le plus susceptible d'envoyer un message à son ex ce soir ?",
    "Qui est le plus susceptible de s'endormir en premier ?",
    "Qui est le plus susceptible de draguer le barman / la serveuse ?",
    "Qui est le plus susceptible de perdre son téléphone ce soir ?",
    "Qui est le plus susceptible de dire une énorme connerie et d'assumer ?",
    "Qui est le plus susceptible de survivre le moins longtemps dans un film d'horreur ?",
    "Qui est le plus susceptible de dépenser tout son argent au bar ?",
    "Qui est le plus susceptible de se faire recaler d'une boîte ?",
    "Qui est le plus susceptible de devenir millionnaire par pur coup de chance ?",
    "Qui est le plus susceptible de tomber amoureux en 24h ?",
    "Qui est le plus susceptible de faire un karaoké gênant en public ?"
]

DEFIS_APERO = [
    "Bois 3 gorgées sans utiliser tes mains.",
    "Fais un compliment ultra sincère au joueur à ta gauche, sinon bois 2 gorgées.",
    "Montre la dernière photo de ta galerie ou bois 4 gorgées.",
    "Envoie un '?' à la 3ème personne dans tes messages récents, ou finis ton verre.",
    "Parle avec un accent ridicule pendant les 2 prochains tours. 1 gorgée à chaque oubli.",
    "Distribue 4 gorgées comme tu veux.",
    "Bois autant de gorgées que de lettres dans ton prénom (max 5).",
    "Choisis un mot interdit. Le premier qui le dit boit 2 gorgées.",
    "Chifoumi contre le joueur à ta droite : le perdant boit 3 gorgées.",
    "Tout le monde boit 2 gorgées !"
]

# --- INITIALISATION DU STATE ---
if "page" not in st.session_state:
    st.session_state.page = "menu"
if "players" not in st.session_state:
    st.session_state.players = ["Joueur 1", "Joueur 2", "Joueur 3"]

# Variables spécifiques à l'Imposteur
if "imp_step" not in st.session_state:
    st.session_state.imp_step = "setup" # setup, pass, reveal, play, result
if "imp_index" not in st.session_state:
    st.session_state.imp_index = 0
if "imp_word" not in st.session_state:
    st.session_state.imp_word = ""
if "imp_who" not in st.session_state:
    st.session_state.imp_who = ""
if "imp_theme" not in st.session_state:
    st.session_state.imp_theme = ""

# --- FONCTION DE NAVIGATION ---
def go_to(page_name):
    st.session_state.page = page_name
    st.rerun()

# ==========================================
# PAGE 1 : MENU PRINCIPAL
# ==========================================
if st.session_state.page == "menu":
    st.title("🍻 Apéro à 3")
    st.write("---")

    with st.expander("👥 Modifier les prénoms des joueurs", expanded=False):
        p1 = st.text_input("Joueur 1", value=st.session_state.players[0])
        p2 = st.text_input("Joueur 2", value=st.session_state.players[1])
        p3 = st.text_input("Joueur 3", value=st.session_state.players[2])
        if st.button("Sauvegarder les prénoms"):
            st.session_state.players = [p1 or "Joueur 1", p2 or "Joueur 2", p3 or "Joueur 3"]
            st.success("Prénoms mis à jour !")

    st.subheader("Choisis ton jeu :")

    if st.button("🕵️ Jeu de l'Imposteur"):
        st.session_state.imp_step = "setup"
        go_to("imposteur")

    if st.button("🍺 Je n'ai jamais..."):
        st.session_state.current_q = random.choice(QUESTIONS_JE_NAI_JAMAIS)
        go_to("je_nai_jamais")

    if st.button("👉 Qui pourrait..."):
        st.session_state.current_qp = random.choice(QUESTIONS_QUI_POURRAIT)
        go_to("qui_pourrait")

    if st.button("🎲 Action ou Gorgée"):
        st.session_state.current_defi = random.choice(DEFIS_APERO)
        st.session_state.current_player = random.choice(st.session_state.players)
        go_to("defis")

# ==========================================
# PAGE 2 : JEU DE L'IMPOSTEUR
# ==========================================
elif st.session_state.page == "imposteur":
    st.title("🕵️ L'Imposteur")

    if st.session_state.imp_step == "setup":
        st.write("Un joueur est l'imposteur et n'a pas le mot. À vous de le démasquer !")
        theme = st.selectbox("Choisis un thème :", list(THEMES_IMPOSTEUR.keys()))
        
        if st.button("🚀 Lancer la partie"):
            st.session_state.imp_theme = theme
            st.session_state.imp_word = random.choice(THEMES_IMPOSTEUR[theme])
            st.session_state.imp_who = random.choice(st.session_state.players)
            st.session_state.imp_index = 0
            st.session_state.imp_step = "pass"
            st.rerun()

    elif st.session_state.imp_step == "pass":
        current_p = st.session_state.players[st.session_state.imp_index]
        st.markdown(f"<div class='big-card'>Passe le téléphone à :<br><br>👉 {current_p}</div>", unsafe_allow_html=True)
        st.caption(f"Thème : {st.session_state.imp_theme}")
        
        if st.button("👁️ Voir mon rôle"):
            st.session_state.imp_step = "reveal"
            st.rerun()

    elif st.session_state.imp_step == "reveal":
        current_p = st.session_state.players[st.session_state.imp_index]
        st.subheader(f"Rôle de {current_p}")

        if current_p == st.session_state.imp_who:
            st.markdown("<div class='impostor-card'>🕵️ TU ES L'IMPOSTEUR !<br><span style='font-size:16px;'>Fais semblant de connaître le mot.</span></div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='word-card'>{st.session_state.imp_word}</div>", unsafe_allow_html=True)

        if st.button("🙈 Cacher et passer au suivant"):
            st.session_state.imp_index += 1
            if st.session_state.imp_index >= 3:
                st.session_state.imp_step = "play"
            else:
                st.session_state.imp_step = "pass"
            st.rerun()

    elif st.session_state.imp_step == "play":
        st.markdown("<div class='big-card'>🗣️ À vous de jouer !<br><br><span style='font-size:18px; font-weight:normal;'>Chacun donne un mot ou un indice à tour de rôle.<br>Votez ensuite pour éliminer l'imposteur.</span></div>", unsafe_allow_html=True)
        st.caption(f"Thème : {st.session_state.imp_theme}")

        if st.button("🚨 Révéler l'imposteur et le mot"):
            st.session_state.imp_step = "result"
            st.rerun()

    elif st.session_state.imp_step == "result":
        st.markdown(f"""
        <div class='big-card'>
            L'imposteur était :<br>
            <span style='color:#FF4B4B; font-size:32px;'>{st.session_state.imp_who}</span><br><br>
            Le mot était :<br>
            <span style='color:#00FFAA; font-size:28px;'>{st.session_state.imp_word}</span>
        </div>
        """, unsafe_allow_html=True)
        st.info("🍻 **Gage :** Si l'imposteur est démasqué, il boit 4 gorgées. S'il a réussi à s'en sortir, les deux autres boivent 3 gorgées chacun !")

        if st.button("🔄 Rejouer une manche"):
            st.session_state.imp_step = "setup"
            st.rerun()

    st.write("---")
    if st.button("⬅️ Retour au menu"):
        go_to("menu")

# ==========================================
# PAGE 3 : JE N'AI JAMAIS
# ==========================================
elif st.session_state.page == "je_nai_jamais":
    st.title("🍺 Je n'ai jamais...")
    st.markdown(f"<div class='big-card'>{st.session_state.current_q}</div>", unsafe_allow_html=True)
    st.caption("Ceux qui l'ont déjà fait boivent 2 gorgées !")

    if st.button("➡️ Question suivante"):
        st.session_state.current_q = random.choice(QUESTIONS_JE_NAI_JAMAIS)
        st.rerun()

    if st.button("⬅️ Retour au menu"):
        go_to("menu")

# ==========================================
# PAGE 4 : QUI POURRAIT
# ==========================================
elif st.session_state.page == "qui_pourrait":
    st.title("👉 Qui pourrait...")
    st.markdown(f"<div class='big-card'>{st.session_state.current_qp}</div>", unsafe_allow_html=True)
    st.caption("À 3, pointez quelqu'un du doigt. Le plus désigné boit 2 gorgées !")

    if st.button("➡️ Question suivante"):
        st.session_state.current_qp = random.choice(QUESTIONS_QUI_POURRAIT)
        st.rerun()

    if st.button("⬅️ Retour au menu"):
        go_to("menu")

# ==========================================
# PAGE 5 : ACTION OU GORGÉE
# ==========================================
elif st.session_state.page == "defis":
    st.title("🎲 Action ou Gorgée")
    st.subheader(f"Pour : {st.session_state.current_player}")
    st.markdown(f"<div class='big-card'>{st.session_state.current_defi}</div>", unsafe_allow_html=True)

    if st.button("➡️ Défi suivant"):
        st.session_state.current_defi = random.choice(DEFIS_APERO)
        st.session_state.current_player = random.choice(st.session_state.players)
        st.rerun()

    if st.button("⬅️ Retour au menu"):
        go_to("menu")
