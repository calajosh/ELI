import re
import streamlit as st

st.set_page_config(
    page_title="ELI — Escala Linawis Identifier",
    page_icon="ELI",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# MINIMALIST PROFESSIONAL - LIGHT MODE
# ============================================================
st.markdown("""
<style>
  :root { color-scheme: light; }
  .stApp { background-color: #FFFFFF !important; color: #1A1A1A !important; }
  [data-testid="stHeader"], [data-testid="stToolbar"] { background-color: #FFFFFF !important; }
  .block-container {
    max-width: 1100px !important;
    padding-top: 32px !important;
    padding-left: 24px !important;
    padding-right: 24px !important;
  }
  h1, h2, h3, p, label, span, div {
    color: #1A1A1A !important;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
  }
  .subtitle { color: #666666 !important; font-size: 15px !important; margin-top: -8px !important; }
  [data-testid="stTextInput"] input {
    background-color: #FFFFFF !important;
    color: #1A1A1A !important;
    border: 1px solid #D9D9D9 !important;
    border-radius: 8px !important;
    font-size: 16px !important;
    padding: 12px 14px !important;
  }
  [data-testid="stTextInput"] input:focus {
    border-color: #0F766E !important;
    box-shadow: 0 0 0 1px #0F766E !important;
    outline: none !important;
  }
  /* ONLY Identify is green */
  [data-testid="stButton"] button[kind="primary"] {
    background-color: #0F766E !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    padding: 10px 24px !important;
    width: auto !important;
    min-width: 140px !important;
  }
  [data-testid="stButton"] button[kind="primary"]:hover {
    background-color: #0B5E56 !important;
    color: #FFFFFF !important;
  }
  /* Suggestions - minimalist white / gray */
  [data-testid="stButton"] button[key^="ex_"] {
    background-color: #FFFFFF !important;
    color: #1A1A1A !important;
    border: 1px solid #E5E5E5 !important;
    border-radius: 8px !important;
    font-size: 14px !important;
    font-weight: 400 !important;
    padding: 8px 12px !important;
    width: 100% !important;
    text-align: left !important;
    box-shadow: none !important;
  }
  [data-testid="stButton"] button[key^="ex_"]:hover {
    background-color: #F5F5F5 !important;
    color: #1A1A1A !important;
    border-color: #D9D9D9 !important;
  }
  .result-card {
    background-color: #FFFFFF;
    border: 1px solid #E5E5E5;
    border-left: 4px solid #0F766E;
    border-radius: 8px;
    padding: 20px 22px;
    margin: 16px 0;
  }
  .result-label { font-size: 28px; font-weight: 700; color: #0F766E; margin: 0; letter-spacing: -0.5px; }
  .result-gloss { font-size: 15px; line-height: 1.7; margin-top: 12px; color: #333333; }
  .result-evidence { font-size: 13px; color: #888888; margin-top: 12px; border-top: 1px solid #F0F0F0; padding-top: 10px; }
  .section-title { font-size: 16px; font-weight: 600; margin-bottom: 4px; }
  .section-hint { font-size: 13px; color: #888888; margin-bottom: 12px; }
  .footer { font-size: 12px; color: #999999; text-align: center; margin-top: 32px; border-top: 1px solid #F0F0F0; padding-top: 16px; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# ELI CORE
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
GLOSS = {
    "hain": "where (Linawis)", "nanu": "what (Linawis)",
    "mina": "that / what (Linawis particle)", "diin": "where / where from (Linawis)",
    "dira": "there (Linawis)", "diri": "here (Linawis)", "didto": "there (Linawis)",
    "bwas": "tomorrow (Linawis)", "kakyop": "yesterday (Linawis)",
    "sara": "now (Linawis)", "kalina": "earlier (Linawis)",
    "amini": "like that (Linawis)", "akon": "mine (Linawis)",
    "amon": "ours (Linawis)", "imo": "yours (Linawis)",
    "nakon": "for me / my (Linawis)", "budlay": "tired / difficult (Linawis)",
    "kabudlay": "tiredness / difficulty (Linawis)", "kaman": "you (Linawis particle)",
    "man": "also / particle (Linawis)", "nag": "particle (Linawis)",
    "ara": "there is / particle (Linawis)",
    "unsa": "what (Cebuano)", "asa": "where (Cebuano)", "naa": "there is (Cebuano)",
    "ugma": "tomorrow (Cebuano)", "gahapon": "yesterday (Cebuano)",
    "karon": "now (Cebuano)", "ganina": "earlier (Cebuano)",
    "akoa": "mine (Cebuano)", "amoa": "ours (Cebuano)", "imoha": "yours (Cebuano)",
    "diha": "there (Cebuano)", "dinhi": "here (Cebuano)",
    "kapoy": "tired (Cebuano)", "kakapoy": "tiredness (Cebuano)",
    "ani": "like this (Cebuano)",
    "ka": "you", "ko": "I", "ta": "we", "na": "already / particle",
    "pa": "still / particle", "lang": "only / just", "kaayo": "very", "moadto": "to go",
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
# CALLBACK - FIX FOR StreamlitWidgetAlreadyInstantiatedError
# Kini ra ang pwede mo-usab sa textbox, dili ang if st.button:
# ============================================================
def pick_example(ex):
    st.session_state["eli_input"] = ex
    st.session_state["just_clicked"] = True

# ============================================================
# UI
# ============================================================
if "eli_input" not in st.session_state:
    st.session_state["eli_input"] = ""
if "just_clicked" not in st.session_state:
    st.session_state["just_clicked"] = False

st.markdown("## ELI")
st.markdown('<p class="subtitle">Escala Linawis Identifier — Linawis / Cebuano Language Identifier + Dictionary Gloss<br>Rule-based system. Gloss only, not full translation.</p>', unsafe_allow_html=True)
st.divider()

left, right = st.columns([2, 1], gap="large")

# ---------- LEFT: Input + Result ----------
with left:
    user_text = st.text_input(
        "Enter a sentence",
        placeholder="Pananglitan: Hain ka?",
        key="eli_input"
    )
    analyze = st.button("Identify", type="primary")

    result_slot = st.empty()

    if user_text.strip() and (analyze or st.session_state.get("just_clicked")):
        label, scores, evidence = classify(user_text)
        gloss = build_gloss(user_text)
        with result_slot.container():
            st.markdown(f"""
            <div class="result-card">
              <p class="result-label">{label}</p>
              <p><b>{user_text}</b></p>
              <div class="result-gloss">{gloss}</div>
              <div class="result-evidence">Scores: {scores}<br>Evidence: {evidence}</div>
            </div>
            """, unsafe_allow_html=True)
            with st.expander("See scores + evidence"):
                st.write("Scores:", scores)
                st.write("Evidence:", evidence)
        st.session_state["just_clicked"] = False

    st.markdown('<div class="footer">ELI — Escala Linawis Identifier • NLU Project<br>Built by Joshua Escala • UP Cebu • MS Computer Science Student</div>', unsafe_allow_html=True)
    with st.expander("Sources"):
        st.markdown("""
        - Baran (2024) Amo Lat — [View PDF](https://saliksik.upd.edu.ph/journals/AR-26/article/kQrfh8X2V3035A_XW3VLK3DZb7UbjL2bz88ZlIThOBliqNge)
        - Baran (2023) Amini ang Linawis — [View PDF](https://linguistics.upd.edu.ph/wp-content/uploads/2024/07/11-A-Grammatical-Sketch-of-the-Bantayanon-Variety-of-Madridejos.pdf)
        - Layague (2016) Bantayanon-English nga Diksyonaryo — [View PDF](https://bantayanon.ph/documents/Layague-2016-Bantayanon-English-nga-Diksyonaryo.pdf)
        """)

# ---------- RIGHT: Examples ----------
with right:
    st.markdown('<p class="section-title">Try an example</p>', unsafe_allow_html=True)
    st.markdown('<p class="section-hint">Tap one — result will appear on the left (PC) / above (phone).</p>', unsafe_allow_html=True)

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
    for i, ex in enumerate(examples):
        # KEY FIX: on_click callback, walay direct assignment sa session_state dinhi
        st.button(ex, key=f"ex_{i}", on_click=pick_example, args=(ex,))
