import streamlit as st
import random

# --- CONFIGURATION MOBILE ---
st.set_page_config(
    page_title="Apéro à 3",
    page_icon="🍻",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# CSS optimisé pour téléphone
st.markdown("""
    <style>
    .stButton > button {
        width: 100%;
        height: 58px;
        font-size: 19px !important;
        font-weight: bold;
        border-radius: 12px;
        margin-top: 8px;
        margin-bottom: 8px;
    }
    .big-card {
        background-color: #1E1E1E;
        color: #FFFFFF;
        padding: 28px 18px;
        border-radius: 15px;
        text-align: center;
        font-size: 22px;
        font-weight: bold;
        border: 2px solid #FF4B4B;
        margin: 18px 0;
        line-height: 1.4;
    }
    .word-card {
        background-color: #262730;
        color: #00FFAA;
        padding: 36px 18px;
        border-radius: 15px;
        text-align: center;
        font-size: 30px;
        font-weight: bold;
        border: 2px solid #00FFAA;
        margin: 18px 0;
    }
    .impostor-card {
        background-color: #3D0000;
        color: #FF4B4B;
        padding: 36px 18px;
        border-radius: 15px;
        text-align: center;
        font-size: 26px;
        font-weight: bold;
        border: 2px solid #FF4B4B;
        margin: 18px 0;
    }
    .vs-card {
        background-color: #1A1C24;
        color: #FFD166;
        padding: 20px 15px;
        border-radius: 15px;
        text-align: center;
        font-size: 20px;
        font-weight: bold;
        border: 2px solid #FFD166;
        margin: 10px 0;
    }
    .dice-card {
        background-color: #1E293B;
        color: #38BDF8;
        padding: 30px 15px;
        border-radius: 15px;
        text-align: center;
        font-size: 55px;
        font-weight: bold;
        border: 2px solid #38BDF8;
        margin: 18px 0;
    }
    h1, h2, h3 {
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# --- DONNÉES DES JEUX ---

THEMES_IMPOSTEUR = {
    "🍻 Soirée & Alcool": [
        "Bière", "Shot de Tequila", "Gueule de bois", "Mojito", "Vodka Redbull",
        "Barman", "Happy Hour", "Jägerbomb", "Vin rouge", "Videur",
        "Bierpong", "After", "Pinte", "Rhum-Coca", "Cocktail sans alcool"
    ],
    "🎬 Films & Séries": [
        "Harry Potter", "Star Wars", "Game of Thrones", "Le Seigneur des Anneaux", "South Park",
        "Titanic", "Shrek", "Breaking Bad", "Batman", "Peaky Blinders",
        "Naruto", "Spider-Man", "The Boys", "Pirates des Caraïbes", "Matrix"
    ],
    "🍔 Bouffe & Fast-Food": [
        "Poutine", "Kebab", "Pizza Ananas", "Sushi", "Tacos",
        "Burger", "Pâtes carbo", "Frites", "Raclette", "Pain au chocolat",
        "Couscous", "Crêpe", "Nuggets", "Hot-dog", "Fondue"
    ],
    "🔞 Trash & Gênant": [
        "Ex toxique", "Tinder", "Walk of shame", "Nude", "Vomito",
        "Plan cul", "Message bourré", "Capote", "Strip-tease", "Blackout",
        "Râteau", "Ghosting", "Cuck", "Sex-toy", "Coup d'un soir"
    ],
    "🌍 Lieux": [
        "Montréal", "Paris", "Tokyo", "Prison", "Boîte de nuit",
        "Aéroport", "Plage", "Hôpital", "Camping", "Toilettes de bar",
        "Ascenseur", "Stade de foot", "Cimetière", "Bibliothèque", "Sauna"
    ],
    "🎮 Jeux Vidéo": [
        "Minecraft", "GTA V", "FIFA / EA FC", "Fortnite", "Pokémon",
        "Mario Kart", "Call of Duty", "League of Legends", "Among Us", "Zelda",
        "Hearthstone", "Clash Royale", "Tetris", "Elden Ring", "Sims"
    ],
    "⚽ Sport": [
        "Football", "UFC / MMA", "Tennis", "Basket", "Natation",
        "Formule 1", "Boxe", "Rugby", "Escalade", "Pétanque",
        "Billard", "Ski", "Escrime", "Golf", "Ping-pong"
    ],
    "🎲 Aléatoire (Mix)": []
}
THEMES_IMPOSTEUR["🎲 Aléatoire (Mix)"] = [
    w for k, v in THEMES_IMPOSTEUR.items() if k != "🎲 Aléatoire (Mix)" for w in v
]

QUESTIONS_JE_NAI_JAMAIS = [
    "Je n'ai jamais envoyé un message à mon ex en étant bourré.",
    "Je n'ai jamais vomi à cause de l'alcool dans un lieu public.",
    "Je n'ai jamais fait semblant d'être sobre devant quelqu'un.",
    "Je n'ai jamais oublié une partie entière de ma soirée (trou noir).",
    "Je n'ai jamais embrassé quelqu'un dont je ne connaissais pas le prénom.",
    "Je n'ai jamais menti pour éviter de venir à une soirée.",
    "Je n'ai jamais bu un verre en cachette pour aller plus vite.",
    "Je n'ai jamais perdu mon téléphone ou mes clés en soirée.",
    "Je n'ai jamais dragué quelqu'un déjà en couple.",
    "Je n'ai jamais fini une soirée chez un inconnu.",
    "Je n'ai jamais stalké quelqu'un sur les réseaux pendant plus d'une heure.",
    "Je n'ai jamais fait pipi dans un endroit ultra improbable en étant bourré.",
    "Je n'ai jamais regretté un tatouage, une coupe de cheveux ou un achat bourré.",
    "Je n'ai jamais volé un verre ou un objet dans un bar.",
    "Je n'ai jamais envoyé un message destiné à une personne à une autre personne (et paniqué).",
    "Je n'ai jamais pleuré devant un film ou une série.",
    "Je n'ai jamais triché à un jeu d'alcool.",
    "Je n'ai jamais fait semblant de connaître quelqu'un qui me disait bonjour.",
    "Je n'ai jamais mangé un truc tombé par terre après la règle des 5 secondes.",
    "Je n'ai jamais dormi dans les transports en commun et raté mon arrêt.",
    "Je n'ai jamais inventé une excuse bidon pour quitter un date.",
    "Je n'ai jamais eu un crush sur un prof ou un collègue.",
    "Je n'ai jamais fouillé dans le téléphone de quelqu'un.",
    "Je n'ai jamais annulé un plan à la dernière minute juste par flemme."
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
    "Qui est le plus susceptible de faire un karaoké gênant en public ?",
    "Qui est le plus susceptible de partir en voyage sur un coup de tête demain ?",
    "Qui est le plus susceptible de se tromper de prénom au pire moment ?",
    "Qui est le plus susceptible de commander un kebab à 5h du mat et de s'endormir avant de le finir ?",
    "Qui est le plus susceptible de survivre sur une île déserte ?",
    "Qui est le plus susceptible de se faire bloquer par une célébrité ?",
    "Qui est le plus susceptible d'oublier l'anniversaire de ses meilleurs potes ?",
    "Qui est le plus susceptible de lancer une bagarre (ou de calmer le jeu) ?",
    "Qui est le plus susceptible de mentir dans un jeu de vérité ?"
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
    "Tout le monde boit 2 gorgées !",
    "Laisse le joueur à ta gauche lire le dernier message que tu as reçu (sinon 4 gorgées).",
    "Fais 10 pompes ou bois 3 gorgées.",
    "T'as plus le droit de dire 'oui' ou 'non' pendant 5 minutes. 1 gorgée par erreur.",
    "Imite un autre joueur à table. S'ils ne devinent pas qui c'est, tu bois 3 gorgées.",
    "Choisis un binôme : pendant 2 tours, quand tu bois, il boit aussi.",
    "Cite 5 capitales européennes en 10 secondes ou bois 3 gorgées.",
    "Invente une règle valable jusqu'à la fin de la partie.",
    "Échange ton verre avec le joueur à ta droite jusqu'à la fin du tour."
]

TU_PREFERES = [
    ("Ne plus jamais boire de bière", "Ne plus jamais boire d'alcool fort"),
    ("Avoir une gueule de bois de 3 jours à chaque soirée", "Devoir rentrer à 22h à chaque soirée"),
    ("Que ton historique Google soit projeté devant tes parents", "Que tes DM Instagram soient lus à voix haute ici"),
    ("Sortir avec ton ex pendant 6 mois", "Ne plus jamais avoir de date pendant 2 ans"),
    ("Parler tout le temps en criant", "Parler tout le temps en chuchotant"),
    ("Manger une pizza à l'ananas froide tous les jours", "Manger des pâtes sans sel ni sauce pendant 1 an"),
    ("Perdre ton téléphone", "Perdre ton portefeuille avec toutes tes cartes"),
    ("Vivre dans un pays où il fait -20°C toute l'année", "Vivre dans un pays où il fait +42°C toute l'année"),
    ("Avoir le hoquet dès que tu parles à quelqu'un qui te plaît", "Roter à chaque fois que tu finis une phrase"),
    ("Gagner 1 million mais ne plus jamais voir tes potes", "Rester au même niveau financier mais avoir des potes en or"),
    ("Être le plus drôle de la pièce mais personne ne te prend au sérieux", "Être respecté mais zéro humour"),
    ("Revivre la pire soirée de ta vie", "Oublier la meilleure soirée de ta vie"),
    ("Avoir toujours une chaussette mouillée", "Avoir toujours un caillou dans ta chaussure"),
    ("Savoir exactement quand tu vas mourir", "Savoir exactement comment tu vas mourir")
]

VERITES = [
    "Quelle est la chose la plus honteuse que tu aies faite en étant bourré ?",
    "Quel est le plus gros mensonge que tu aies dit à tes parents ?",
    "Qui est la personne dans cette pièce que tu appellerais en premier pour cacher un corps ?",
    "Quel est ton pire date et pourquoi ?",
    "As-tu déjà eu des sentiments pour quelqu'un que tu n'aurais pas dû ?",
    "Quelle est la somme d'argent la plus stupide que tu aies dépensée ?",
    "Note ton niveau de charme sur 10 en toute honnêteté.",
    "Quel est le truc le plus bizarre que tu fais quand tu es tout seul ?",
    "As-tu déjà volé quelque chose ? Si oui, quoi ?",
    "Quel est le secret que tu n'as jamais dit à personne ici ?",
    "Si tu devais supprimer une application de ton téléphone à vie, laquelle garderais-tu en dernier ?",
    "Quelle est la pire chose que tu aies dite dans le dos d'un ami ?",
    "Qui a le meilleur style dans ce groupe ? Et le pire ?",
    "Quel est ton plus gros regret de ces 12 derniers mois ?",
    "As-tu déjà envoyé un message que tu as regretté instantanément ?"
]

# --- FONCTION ANTI-RÉPÉTITION ---
def draw_unique(key, source_list):
    pool_key = f"pool_{key}"
    if pool_key not in st.session_state or len(st.session_state[pool_key]) == 0:
        st.session_state[pool_key] = source_list.copy()
        random.shuffle(st.session_state[pool_key])
    return st.session_state[pool_key].pop()

# --- INITIALISATION DU STATE ---
if "page" not in st.session_state:
    st.session_state.page = "menu"
if "players" not in st.session_state:
    st.session_state.players = ["Joueur 1", "Joueur 2", "Joueur 3"]

if "imp_step" not in st.session_state:
    st.session_state.imp_step = "setup"
if "imp_index" not in st.session_state:
    st.session_state.imp_index = 0
if "imp_word" not in st.session_state:
    st.session_state.imp_word = ""
if "imp_who" not in st.session_state:
    st.session_state.imp_who = ""
if "imp_theme" not in st.session_state:
    st.session_state.imp_theme = ""

if "dice_value" not in st.session_state:
    st.session_state.dice_value = None
if "dice_rule" not in st.session_state:
    st.session_state.dice_rule = ""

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
        st.session_state.current_q = draw_unique("jnj", QUESTIONS_JE_NAI_JAMAIS)
        go_to("je_nai_jamais")

    if st.button("👉 Qui pourrait..."):
        st.session_state.current_qp = draw_unique("qp", QUESTIONS_QUI_POURRAIT)
        go_to("qui_pourrait")

    if st.button("⚖️ Tu préfères..."):
        st.session_state.current_tp = draw_unique("tp", TU_PREFERES)
        go_to("tu_preferes")

    if st.button("🤫 Vérité ou Gorgée"):
        st.session_state.current_verite = draw_unique("verite", VERITES)
        st.session_state.current_player = random.choice(st.session_state.players)
        go_to("verite")

    if st.button("🎲 Action ou Gorgée"):
        st.session_state.current_defi = draw_unique("defi", DEFIS_APERO)
        st.session_state.current_player = random.choice(st.session_state.players)
        go_to("defis")

    if st.button("🎰 Le Dé des Gorgées"):
        st.session_state.dice_value = None
        st.session_state.dice_rule = "Appuie sur lancer le dé !"
        st.session_state.current_player = random.choice(st.session_state.players)
        go_to("de_gorgees")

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
        st.session_state.current_q = draw_unique("jnj", QUESTIONS_JE_NAI_JAMAIS)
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
        st.session_state.current_qp = draw_unique("qp", QUESTIONS_QUI_POURRAIT)
        st.rerun()

    if st.button("⬅️ Retour au menu"):
        go_to("menu")

# ==========================================
# PAGE 5 : TU PRÉFÈRES
# ==========================================
elif st.session_state.page == "tu_preferes":
    st.title("⚖️ Tu préfères...")
    opt_a, opt_b = st.session_state.current_tp
    st.markdown(f"<div class='vs-card'>🅰️ {opt_a}</div>", unsafe_allow_html=True)
    st.markdown("<div style='text-align:center; font-size:20px; font-weight:bold;'>OU</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='vs-card'>🅱️ {opt_b}</div>", unsafe_allow_html=True)
    st.caption("À 3, votez ! Celui qui est seul dans son camp (minorité) boit 2 gorgées. Égalité = tout le monde boit 1 gorgée.")

    if st.button("➡️ Dilemme suivant"):
        st.session_state.current_tp = draw_unique("tp", TU_PREFERES)
        st.rerun()

    if st.button("⬅️ Retour au menu"):
        go_to("menu")

# ==========================================
# PAGE 6 : VÉRITÉ OU GORGÉE
# ==========================================
elif st.session_state.page == "verite":
    st.title("🤫 Vérité ou Gorgée")
    st.subheader(f"Pour : {st.session_state.current_player}")
    st.markdown(f"<div class='big-card'>{st.session_state.current_verite}</div>", unsafe_allow_html=True)
    st.caption("Réponds honnêtement ou bois 4 gorgées !")

    if st.button("➡️ Vérité suivante"):
        st.session_state.current_verite = draw_unique("verite", VERITES)
        st.session_state.current_player = random.choice(st.session_state.players)
        st.rerun()

    if st.button("⬅️ Retour au menu"):
        go_to("menu")

# ==========================================
# PAGE 7 : ACTION OU GORGÉE
# ==========================================
elif st.session_state.page == "defis":
    st.title("🎲 Action ou Gorgée")
    st.subheader(f"Pour : {st.session_state.current_player}")
    st.markdown(f"<div class='big-card'>{st.session_state.current_defi}</div>", unsafe_allow_html=True)

    if st.button("➡️ Défi suivant"):
        st.session_state.current_defi = draw_unique("defi", DEFIS_APERO)
        st.session_state.current_player = random.choice(st.session_state.players)
        st.rerun()

    if st.button("⬅️ Retour au menu"):
        go_to("menu")

# ==========================================
# PAGE 8 : LE DÉ DES GORGÉES
# ==========================================
elif st.session_state.page == "de_gorgees":
    st.title("🎰 Le Dé des Gorgées")
    st.subheader(f"Tour de : {st.session_state.current_player}")

    dice_emojis = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}
    rules = {
        1: "Tu bois 1 gorgée.",
        2: "Tu distribues 2 gorgées à qui tu veux.",
        3: "Le joueur à ta gauche boit 2 gorgées.",
        4: "Tournée générale : tout le monde boit 2 gorgées !",
        5: "Le joueur à ta droite boit 3 gorgées.",
        6: "Jackpot ! Tu es immunisé au prochain tour et tu distribues 4 gorgées."
    }

    display_dice = dice_emojis[st.session_state.dice_value] if st.session_state.dice_value else "🎲"
    st.markdown(f"<div class='dice-card'>{display_dice}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='big-card'>{st.session_state.dice_rule}</div>", unsafe_allow_html=True)

    if st.button("🎲 Lancer le dé"):
        val = random.randint(1, 6)
        st.session_state.dice_value = val
        st.session_state.dice_rule = rules[val]
        st.session_state.current_player = random.choice(st.session_state.players)
        st.rerun()

    if st.button("⬅️ Retour au menu"):
        go_to("menu")
