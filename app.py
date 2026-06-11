import streamlit as st
import random

# ── PAGE CONFIG ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Murder Mystery Detective",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── DETECTIVE THEME ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Dark parchment background */
    .stApp { background-color: #1a1207; color: #e8d5a3; }
    section[data-testid="stSidebar"] { background-color: #120d05; border-right: 2px solid #8b6914; }
    section[data-testid="stSidebar"] * { color: #e8d5a3 !important; }

    /* Headings */
    h1, h2, h3 { color: #d4a017 !important; font-family: Georgia, serif !important; }
    h1 { text-shadow: 0 0 20px #d4a01755; letter-spacing: 2px; }

    /* Cards */
    .suspect-card {
        background: linear-gradient(135deg, #2a1f0e, #1e1608);
        border: 1px solid #8b6914;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.5);
    }
    .suspect-card.interrogated { border-color: #c0392b; }
    .clue-box {
        background: #2a1f0e;
        border-left: 4px solid #d4a017;
        padding: 10px 14px;
        margin: 6px 0;
        border-radius: 0 6px 6px 0;
        font-style: italic;
        color: #e8d5a3;
    }
    .contradiction-box {
        background: #2a0e0e;
        border-left: 4px solid #c0392b;
        padding: 10px 14px;
        margin: 6px 0;
        border-radius: 0 6px 6px 0;
        color: #f5a9a9;
    }
    .score-display {
        font-size: 2rem;
        font-weight: bold;
        color: #d4a017;
        text-align: center;
    }
    .verdict-box {
        border: 2px solid #d4a017;
        border-radius: 8px;
        padding: 20px;
        text-align: center;
        margin-top: 20px;
    }
    .verdict-correct { background: #0a2010; border-color: #27ae60; }
    .verdict-wrong   { background: #200a0a; border-color: #c0392b; }
    .crime-scene-box {
        background: #2a1f0e;
        border: 1px solid #8b6914;
        border-radius: 8px;
        padding: 18px;
        margin-bottom: 20px;
        font-size: 1.05rem;
        line-height: 1.7;
    }
    div[data-testid="stButton"] button {
        background-color: #2a1f0e;
        color: #d4a017;
        border: 1px solid #8b6914;
        border-radius: 6px;
    }
    div[data-testid="stButton"] button:hover {
        background-color: #3d2e14;
        border-color: #d4a017;
    }
    .tag {
        display: inline-block;
        background: #3d2e14;
        color: #d4a017;
        border-radius: 4px;
        padding: 2px 8px;
        font-size: 0.82rem;
        margin: 2px;
    }
    .red-tag {
        background: #3d1414;
        color: #f5a9a9;
    }
    hr { border-color: #8b6914 !important; }
    .stTextInput input, .stSelectbox select, div[data-baseweb="select"] {
        background-color: #2a1f0e !important;
        color: #e8d5a3 !important;
        border-color: #8b6914 !important;
    }
    .stMarkdown p { color: #e8d5a3; }
    .stExpander { border-color: #8b6914 !important; }
    summary { color: #d4a017 !important; }
</style>
""", unsafe_allow_html=True)

# ── DATA POOLS ──────────────────────────────────────────────────────────────────
FIRST_NAMES = [
    "Eleanor", "Marcus", "Vivienne", "Dorian", "Celeste",
    "Roland", "Isadora", "Leopold", "Miriam", "Sebastian",
    "Constance", "Algernon", "Beatrice", "Reginald", "Ophelia",
]
LAST_NAMES = [
    "Blackwell", "Hargrove", "Ashford", "Pemberton", "Whitmore",
    "Thornton", "Caldwell", "Ravenswood", "Sinclair", "Dunmore",
    "Foxley", "Cresthaven", "Moorfield", "Aldgate", "Vanthorpe",
]
PROFESSIONS = [
    "art dealer", "retired colonel", "socialite", "private banker",
    "novelist", "antiques collector", "physician", "diplomat",
    "opera singer", "wine merchant", "clockmaker", "cartographer",
]
LOCATIONS = [
    "the garden", "the library", "the drawing room", "the wine cellar",
    "the study", "the kitchen", "the attic", "the ballroom",
    "the conservatory", "the billiard room",
]
WEAPONS = [
    "a letter opener", "a glass paperweight", "a poisoned decanter",
    "a silver candlestick", "a carved walking cane", "a marble chess piece",
    "a decorative vase", "a fireplace poker",
]
MOTIVES = [
    "stood to inherit the victim's entire estate",
    "had a long-running feud over a forged painting",
    "was being blackmailed by the victim over a past scandal",
    "lost a substantial fortune to the victim in a rigged card game",
    "blamed the victim for the ruin of a family member",
    "was promised a role in the victim's will and then cut out entirely",
    "discovered the victim had been spreading dangerous lies about them",
    "was owed a large sum the victim refused to repay",
]
SETTINGS = [
    ("Ashford Manor", "The grand manor sits shrouded in fog on a stormy autumn evening. The iron gates are locked from the inside. A scream echoed through the halls at midnight, and by morning, the master of the house lay dead."),
    ("Dunmore Estate", "The old estate has been locked down since the body was found at dawn on the drawing room floor. No one may leave. The local constable has asked everyone to remain until a detective arrives."),
    ("Ravenswood Lodge", "During a private dinner party at this remote hunting lodge, a guest was found dead between courses. The storm has cut off all roads. The killer is still at the table."),
    ("Pemberton Hall", "At a weekend retreat in the countryside, one guest never made it to breakfast. The doors are bolted, and the telephone lines are dead. Someone here knows the truth."),
]
DRINK_TYPES = ["brandy", "whiskey", "fine wine", "port", "cognac"]

# ── HELPERS ─────────────────────────────────────────────────────────────────────
def random_name(used: set) -> str:
    for _ in range(100):
        name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        if name not in used:
            return name
    return "Unknown Person"


def generate_alibi(name: str, location: str) -> str:
    first = name.split()[0]
    templates = [
        f"I was in {location} all evening. I never left — not even once.",
        f"Ask anyone present — I spent the entire night in {location}.",
        f"I was in {location} reading by candlelight. I heard nothing unusual.",
        f"I retired early to {location}. I have absolutely nothing to do with this.",
        f"My whereabouts are clear: I was in {location} the entire time. Check with the staff.",
        f"You can verify it yourself — {first} was in {location} and never strayed.",
    ]
    return random.choice(templates)


def generate_game() -> dict:
    used_names: set = set()

    # Victim
    victim_name = random_name(used_names)
    used_names.add(victim_name)
    victim = {
        "name": victim_name,
        "profession": random.choice(PROFESSIONS),
    }

    # Suspects
    suspects = []
    shuffled_professions = random.sample(PROFESSIONS, 3)
    for i in range(3):
        name = random_name(used_names)
        used_names.add(name)
        location = random.choice(LOCATIONS)
        suspects.append({
            "name": name,
            "profession": shuffled_professions[i],
            "alibi_location": location,
            "motive": random.choice(MOTIVES),
            "alibi": generate_alibi(name, location),
        })

    # Murderer index
    murderer_index = random.randint(0, 2)
    murderer = suspects[murderer_index]

    # Setting
    setting_name, setting_desc = random.choice(SETTINGS)
    weapon = random.choice(WEAPONS)
    drink = random.choice(DRINK_TYPES)

    # Clues list
    clues = _generate_clues(suspects, murderer_index, victim, drink)

    # Contradictions dict keyed by suspect index
    contradictions = _generate_contradictions(suspects, murderer_index)

    return {
        "victim": victim,
        "suspects": suspects,
        "murderer_index": murderer_index,
        "setting_name": setting_name,
        "setting_desc": setting_desc,
        "weapon": weapon,
        "clues": clues,
        "contradictions": contradictions,
    }


def _generate_clues(suspects: list, murderer_index: int, victim: dict, drink: str) -> list:
    murderer = suspects[murderer_index]
    m_first = murderer["name"].split()[0]
    m_last  = murderer["name"].split()[1]
    v_first = victim["name"].split()[0]
    clues = []

    # Clues that implicate the murderer (factual)
    clues.append(
        f"A monogrammed handkerchief bearing the initials '{m_first[0]}.{m_last[0]}.' "
        f"was discovered beneath the victim's hand."
    )
    clues.append(
        f"A half-empty glass of {drink} was left at the scene — the same vintage "
        f"{m_first} had been drinking earlier in the evening."
    )
    clues.append(
        f"Staff report that {m_first} was seen leaving their room shortly before the "
        f"estimated time of death, heading toward the victim's wing."
    )

    # Misleading clues (point at other suspects)
    others = [s for i, s in enumerate(suspects) if i != murderer_index]
    for s in others:
        s_first = s["name"].split()[0]
        clues.append(
            f"A note found in {v_first}'s coat pocket mentions '{s_first}' — "
            f"the full context was torn away."
        )

    # Generic atmosphere clues
    clues.append(
        f"The crime scene shows signs of a brief struggle: an overturned chair and a "
        f"shattered crystal glass."
    )
    clues.append(
        f"The victim's personal diary was left open; the most recent entry is dated "
        f"three days ago and the following page has been torn out."
    )
    clues.append(
        f"A muddy boot print was found near the door — the tread matches a men's size 10."
    )

    random.shuffle(clues)
    return clues


def _generate_contradictions(suspects: list, murderer_index: int) -> dict:
    murderer = suspects[murderer_index]
    m_first  = murderer["name"].split()[0]
    m_loc    = murderer["alibi_location"]

    # Primary contradiction: murderer's alibi is false
    primary = {
        "found": False,
        "text": (
            f"**Contradiction found!** {murderer['name']} claims to have spent the "
            f"entire evening in {m_loc} — yet staff placed someone matching {m_first}'s "
            f"description near the victim's wing around midnight. Their alibi does not hold."
        ),
        "points": 30,
        "is_key": True,
    }

    # Secondary contradiction: an innocent suspect's alibi has a small inconsistency
    other_indices = [i for i in range(3) if i != murderer_index]
    red_herring_idx = random.choice(other_indices)
    rh = suspects[red_herring_idx]
    rh_first = rh["name"].split()[0]
    rh_loc   = rh["alibi_location"]
    alt_loc  = random.choice([l for l in LOCATIONS if l != rh_loc])

    secondary = {
        "found": False,
        "text": (
            f"**Contradiction found!** {rh['name']} claims to have been in {rh_loc}, "
            f"but another guest recalls briefly seeing {rh_first} in {alt_loc}. "
            f"This inconsistency seems minor and may have an innocent explanation."
        ),
        "points": 10,
        "is_key": False,
    }

    return {
        murderer_index: primary,
        red_herring_idx: secondary,
    }


def init_session():
    if "game" not in st.session_state:
        st.session_state.game = generate_game()
        st.session_state.score = 0
        st.session_state.interrogated = []   # list of suspect indices
        st.session_state.game_over = False
        st.session_state.verdict = None      # "correct" | "wrong"
        st.session_state.accused_index = None


def new_game():
    for key in ["game", "score", "interrogated", "game_over", "verdict", "accused_index"]:
        if key in st.session_state:
            del st.session_state[key]
    st.rerun()


# ── MAIN ─────────────────────────────────────────────────────────────────────────
init_session()

game          = st.session_state.game
victim        = game["victim"]
suspects      = game["suspects"]
murderer_idx  = game["murderer_index"]
clues         = game["clues"]
contradictions = game["contradictions"]

# ─── SIDEBAR ─────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔍 Detective's Dossier")
    st.markdown("---")

    st.markdown(f'<div class="score-display">⭐ {st.session_state.score}</div>', unsafe_allow_html=True)
    st.caption("Detective Score")
    st.markdown("---")

    st.markdown("### 📋 Case Status")
    interrogated_count = len(st.session_state.interrogated)
    st.progress(interrogated_count / 3, text=f"{interrogated_count}/3 suspects interrogated")

    if interrogated_count > 0:
        st.markdown("**Interrogated:**")
        for idx in st.session_state.interrogated:
            st.markdown(f"- {suspects[idx]['name'].split()[0]}")

    st.markdown("---")

    # Clues panel
    with st.expander(f"🗂️ Clue Dossier  ({len(clues)} clues)", expanded=True):
        for i, clue in enumerate(clues):
            st.markdown(f'<div class="clue-box">🗒️ {clue}</div>', unsafe_allow_html=True)

    st.markdown("---")

    # Contradictions found
    found_any = any(v["found"] for v in contradictions.values())
    if found_any:
        st.markdown("### ⚡ Contradictions Uncovered")
        for idx, con in contradictions.items():
            if con["found"]:
                st.markdown(f'<div class="contradiction-box">{con["text"]}</div>', unsafe_allow_html=True)
        st.markdown("---")

    st.markdown("### 🎮 Controls")
    if st.button("🔄 New Case", use_container_width=True):
        new_game()

    if st.session_state.game_over:
        st.markdown("---")
        if st.button("🏆 Play Again", use_container_width=True):
            new_game()


# ─── MAIN CONTENT ─────────────────────────────────────────────────────────────
st.markdown(f"# 🕯️ {game['setting_name']} — Murder Investigation")
st.markdown("---")

# Crime scene card
st.markdown("### 🏚️ Crime Scene Report")
st.markdown(f"""
<div class="crime-scene-box">
<b>Location:</b> {game['setting_name']}<br>
<b>Victim:</b> {victim['name']} — a <em>{victim['profession']}</em><br>
<b>Cause of Death:</b> Struck down with {game['weapon']}<br><br>
{game['setting_desc']}
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ─── SUSPECT CARDS ───────────────────────────────────────────────────────────
st.markdown("### 🪪 Suspects")

cols = st.columns(3)
for i, suspect in enumerate(suspects):
    with cols[i]:
        already_interrogated = i in st.session_state.interrogated
        card_class = "suspect-card interrogated" if already_interrogated else "suspect-card"

        st.markdown(f"""
<div class="{card_class}">
  <h3>🕵️ {suspect['name']}</h3>
  <span class="tag">{suspect['profession'].title()}</span>
  {'<span class="tag red-tag">⚠️ Interrogated</span>' if already_interrogated else ''}
  <hr>
  <b>Motive:</b><br>
  <em>{suspect['motive'].capitalize()}</em>
</div>
""", unsafe_allow_html=True)

        if not st.session_state.game_over:
            btn_label = "Re-interrogate" if already_interrogated else "🔎 Interrogate"
            if st.button(btn_label, key=f"interrogate_{i}", use_container_width=True):
                if i not in st.session_state.interrogated:
                    st.session_state.interrogated.append(i)
                    st.session_state.score += 5
                # Reveal contradiction if one exists for this suspect
                if i in contradictions and not contradictions[i]["found"]:
                    contradictions[i]["found"] = True
                    st.session_state.score += contradictions[i]["points"]
                    game["contradictions"] = contradictions
                st.rerun()

        # Show alibi if interrogated
        if already_interrogated:
            with st.expander("📜 Alibi Statement", expanded=True):
                st.markdown(f"*\"{suspect['alibi']}\"*")
            # Show contradiction if found
            if i in contradictions and contradictions[i]["found"]:
                con = contradictions[i]
                st.markdown(f'<div class="contradiction-box">{con["text"]}<br><em>+{con["points"]} points</em></div>', unsafe_allow_html=True)

st.markdown("---")

# ─── ACCUSATION ───────────────────────────────────────────────────────────────
if not st.session_state.game_over:
    st.markdown("### ⚖️ Make Your Accusation")

    if len(st.session_state.interrogated) < 1:
        st.info("💡 Interrogate at least one suspect before making an accusation.")
    else:
        suspect_names = [s["name"] for s in suspects]
        accused_name  = st.selectbox(
            "Who is the murderer?",
            options=["— Select a suspect —"] + suspect_names,
            key="accusation_select",
        )
        if accused_name != "— Select a suspect —":
            accused_idx = suspect_names.index(accused_name)
            col_accuse, _ = st.columns([1, 2])
            with col_accuse:
                if st.button("⚖️ Make Final Accusation", type="primary", use_container_width=True):
                    st.session_state.accused_index = accused_idx
                    st.session_state.game_over     = True
                    if accused_idx == murderer_idx:
                        st.session_state.score += 50
                        st.session_state.verdict = "correct"
                    else:
                        st.session_state.score  = max(0, st.session_state.score - 20)
                        st.session_state.verdict = "wrong"
                    st.rerun()

# ─── VERDICT ──────────────────────────────────────────────────────────────────
if st.session_state.game_over and st.session_state.verdict:
    murderer = suspects[murderer_idx]
    accused  = suspects[st.session_state.accused_index]

    if st.session_state.verdict == "correct":
        st.markdown(f"""
<div class="verdict-box verdict-correct">
  <h2>🎉 Case Solved!</h2>
  <p>Outstanding detective work. <strong>{murderer['name']}</strong> was indeed the murderer.<br>
  They <em>{murderer['motive']}</em> and used {game['weapon']} to silence the victim forever.</p>
  <div class="score-display">Final Score: ⭐ {st.session_state.score}</div>
</div>
""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
<div class="verdict-box verdict-wrong">
  <h2>❌ Wrong Accusation</h2>
  <p>You accused <strong>{accused['name']}</strong>, but they were innocent.<br>
  The true killer was <strong>{murderer['name']}</strong> — who <em>{murderer['motive']}</em>.</p>
  <div class="score-display">Final Score: ⭐ {max(0, st.session_state.score)}</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🔄 Start New Investigation", use_container_width=True):
            new_game()
