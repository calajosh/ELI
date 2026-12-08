import re
import streamlit as st

st.set_page_config(
    page_title="ELI — Escala Linawis Identifier",
    page_icon="ELI",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ============================================================
# LIGHT MODE + GREEN BUTTONS
# ============================================================
st.markdown("""
<style>
  :root { color-scheme: light; }
  .stApp {
    background-color: #F4FFF7 !important;
    color: #13302B !important;
  }
  [data-testid="stHeader"], [data-testid="stToolbar"] {
    background-color: #F4FFF7 !important;
  }
  h1, h2, h3, p, label, span, div {
    color: #13302B !important;
  }
  [data-testid="stTextInput"] input {
    background-color: #FFFFFF !important;
    color: #13302B !important;
    border: 2px solid #008A86 !important;
    border-radius: 12px !important;
    font-size: 18px !important;
    padding: 12px !important;
  }
  /* ALL BUTTONS = GREEN, WALAY RED */
  [data-testid="stButton"] button,
  .stButton > button,
  button[kind="primary"],
  button[kind="secondary"] {
    background-color: #008A86 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    font-size: 18px !important;
    font-weight: 700 !important;
    padding: 12px 20px !important;
    width: 100% !important;
    box-shadow: none !important;
  }
  [data-testid="stButton"] button:hover,
  .stButton > button:hover {
    background-color: #006B67 !important;
    color: #FFFFFF !important;
    border: none !important;
  }
  [data-testid="stButton"] button:focus,
  [data-testid="stButton"] button:active {
    background-color: #008A86 !important;
    color: #FFFFFF !important;
    border: none !important;
    box-shadow: 0 0 0 2px #22C0C7 !important;
    outline: none !important;
  }
  /* Suggestion buttons - white + green border */
  [data-testid="stButton"] button[key^="ex_"] {
    background-color: #FFFFFF !important;
    color: #008A86 !important;
    border: 1.5px solid #008A86 !important;
    border-radius: 999px !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    padding: 8px 12px !important;
  }
  [data-testid="stButton"] button[key^="ex_"]:hover {
    background-color: #008A86 !important;
    color: #FFFFFF !important;
  }
  .result-card {
    background-color: #FFFFFF;
    border: 2px solid #008A86;
    border-radius: 16px;
    padding: 20px;
    margin: 16px 0;
  }
  .result-label {
    font-size: 32px;
    font-weight: 900;
    color: #008A86;
    margin: 0;
  }
  .result-gloss {
    font-size: 18px;
    line-height: 1.6;
    margin-top: 12px;
  }
  .result-evidence {
    font-size: 14px;
    color: #555555;
    margin-top: 10px;
  }
  .footer {
    font-size: 13px;
    color: #666666;
    text-align: center;
    margin-top: 24px;
  }
</style>
""", unsafe_allow_html=True)

# ============================================================
# ELI CORE - Rule-based, gloss only
# ============================================================
LINAWIS_WORDS = {
    "ara", "nanu", "mina", "hain", "diin", "dira", "diri", "didto",
    "bwas", "kakyop", "sara", "kalina", "amini", "akon", "amon", "imo",
    "nag", "kaman", "nakon", "budlay", "kabudlay", "man"
}

CEBUANO_WORDS = {
    "unsa", "asa", "naa", "ugma", "gahapon", "karon", "ganina",
    "akoa", "amoa", "imoha", "diha", "dinhi", "kapoy", "kakapoy", "ani"
}

# Gloss dictionary - verified only
GLOSS = {
    "hain": "where (Linawis)",
    "nanu": "what (Linawis)",
    "mina": "that / what (Linawis particle)",
    "diin": "where / where from (Linawis)",
    "dira": "there (Linawis)",
    "diri": "here (Linawis)",
    "didto": "there (Linawis)",
    "bwas": "tomorrow (Linawis)",
    "kakyop": "yesterday (Linawis)",
    "sara": "now (Linawis)",
    "kalina": "earlier (Linawis)",
    "amini": "like that (Linawis)",
    "akon": "mine (Linawis)",
    "amon": "ours (Linawis)",
    "imo": "yours (Linawis)",
    "nakon": "for me / my (Linawis)",
    "budlay": "tired / difficult (Linawis)",
    "kabudlay": "tiredness / difficulty (Linawis)",
    "kaman": "you (Linawis particle)",
    "man": "also / particle (Linawis)",
    "nag": "particle (Linawis)",
    "ara": "there is / particle (Linawis)",
    "unsa": "what (Cebuano)",
    "asa": "where (Cebuano)",
    "naa": "there is (Cebuano)",
    "ugma": "tomorrow (Cebuano)",
    "gahapon": "yesterday (Cebuano)",
    "karon": "now (Cebuano)",
    "ganina": "earlier (Cebuano)",
    "akoa": "mine (Cebuano)",
    "amoa": "ours (Cebuano)",
    "imoha": "yours (Cebuano)",
    "diha": "there (Cebuano)",
    "dinhi": "here (Cebuano)",
    "kapoy": "tired (Cebuano)",
    "kakapoy": "tiredness (Cebuano)",
    "ani": "like this (Cebuano)",
    "ka": "you",
    "ko": "I",
    "ta": "we",
    "na": "already / particle",
    "pa": "still / particle",
    "lang": "only / just",
    "kaayo": "very",
    "moadto": "to go",
}

def tokenize(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-zñ ]", " ", text)
    return [t for t in text.split() if t]

def classify(text):
    tokens = tokenize(text)
    lin = [t for t in tokens if t in LINAWIS_WORDS]
    ceb = [t for t in tokens if t in CEBUANO_WORDS]
    lin_score = len(set(lin))
    ceb_score = len(set(ceb))

    if lin_score > 0 and ceb_score > 0:
        label = "MIXED"
    elif lin_score > 0:
        label = "LINAWIS"
    elif ceb_score > 0:
        label = "CEBUANO"
    else:
        label = "UNCERTAIN"

    scores = f"Linawis: {lin_score} | Cebuano: {ceb_score}"
    evidence = f"Linawis words: {', '.join(sorted(set(lin))) or 'none'} | Cebuano words: {', '.join(sorted(set(ceb))) or 'none'}"
    return label, scores, evidence

def build_gloss(text):
    tokens = tokenize(text)
    parts = []
    for t in tokens:
        meaning = GLOSS.get(t, "-")
        parts.append(f"<b>{t}</b>: {meaning}")
    return "<br>".join(parts)

# ============================================================
# UI
# ============================================================
st.markdown("## ELI")
st.markdown("**Escala Linawis Identifier — Linawis / Cebuano Language Identifier + Dictionary Gloss**")
st.markdown("Rule-based system. Gloss only, not full translation.")
st.divider()

# Init session state
if "eli_input" not in st.session_state:
    st.session_state["eli_input"] = ""
if "just_clicked" not in st.session_state:
    st.session_state["just_clicked"] = False

# --- 1. INPUT ---
user_text = st.text_input(
    "Enter a sentence",
    placeholder="Pananglitan: Hain ka?",
    key="eli_input"
)

analyze = st.button("Identify", type="primary")

# --- 2. RESULT PLACEHOLDER (ALWAYS ABOVE SUGGESTIONS) ---
result_slot = st.empty()

# --- 3. SHOW RESULT ---
if user_text.strip() and (analyze or st.session_state.get("just_clicked")):
    label, scores, evidence = classify(user_text)
    gloss = build_gloss(user_text)

    with result_slot.container():
        st.markdown(f"""
        <div class="result-card">
          <p class="result-label">{label}</p>
          <p><b>{user_text}</b></p>
          <div class="result-gloss">{gloss}</div>
          <div class="result-evidence">
            Scores: {scores}<br>
            Evidence: {evidence}
          </div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("See scores + evidence"):
            st.write("Scores:", scores)
            st.write("Evidence:", evidence)

    st.session_state["just_clicked"] = False

# --- 4. SUGGESTIONS (BELOW RESULT) ---
st.markdown("### Try an example")
st.markdown("Tap one — result will appear above.")

examples = [
    "Hain ka?", "Nanu mina?", "Diin ka?", "Bwas na lang",
    "Kakyop pa ko didto", "Sara na ta moadto", "Kalina pa ko diri",
    "Amini na lang", "Akon na ini", "Budlay kaayo",
    "Unsa na?", "Asa ka?", "Ugma na lang", "Gahapon pa ko didto",
    "Karon na ta moadto", "Ganina pa ko dinhi", "Ani na lang",
    "Akoa na ni", "Kapoy kaayo", "Naa ka diha?",
    "Kakapoy man nakon", "Kabudlay man ani",
    "Hain kaman karon?", "Nanu man ka diha?",
]

cols = st.columns(2)
for i, ex in enumerate(examples):
    col = cols[i % 2]
    with col:
        if st.button(ex, key=f"ex_{i}"):
            st.session_state["eli_input"] = ex
            st.session_state["just_clicked"] = True
            st.rerun()

# --- FOOTER ---
st.divider()
st.markdown("**ELI — Escala Linawis Identifier • NLU Project**")
st.markdown("Built by Joshua Escala • UP Cebu • MS Computer Science Student")
with st.expander("Sources"):
    st.markdown("""
    - Baran (2024) Amo Lat — [View PDF](https://saliksik.upd.edu.ph/journals/AR-26/article/kQrfh8X2V3035A_XW3VLK3DZb7UbjL2bz88ZlIThOBliqNge)
    - Baran (2023) Amini ang Linawis — [View PDF](https://linguistics.upd.edu.ph/wp-content/uploads/2024/07/11-A-Grammatical-Sketch-of-the-Bantayanon-Variety-of-Madridejos.pdf)
    - Layague (2016) Bantayanon-English nga Diksyonaryo — [View PDF](https://bantayanon.ph/documents/Layague-2016-Bantayanon-English-nga-Diksyonaryo.pdf)
    """)
