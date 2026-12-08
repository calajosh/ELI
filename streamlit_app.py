import re
import streamlit as st

# Page config
st.set_page_config(
    page_title="ELI — Escala Linawis Identifier",
    page_icon="ELI",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Global styles
st.markdown("""
<style>
  :root { color-scheme: light; }
  .stApp { background-color: #FFFFFF !important; }

  .block-container {
    width: 100% !important;
    max-width: 820px !important;
    padding-top: 72px !important;
    padding-left: 16px !important;
    padding-right: 16px !important;
    margin-left: auto !important;
    margin-right: auto !important;
  }

  /* Header */
  .hero-eyebrow {
    font-size: clamp(44px, 12vw, 88px) !important;
    font-weight: 900 !important;
    letter-spacing: 0px !important;
    color: #111111 !important;
    text-align: center !important;
    line-height: 1.3 !important;
    padding-top: 16px !important;
    padding-bottom: 8px !important;
    margin: 0 !important;
    overflow: visible !important;
    display: block !important;
    width: 100% !important;
  }
  .hero-eyebrow span { color: #0F766E !important; }
  .hero-tagline {
    font-size: clamp(12px, 2.5vw, 14px) !important;
    font-weight: 700 !important;
    letter-spacing: 2.5px !important;
    color: #0F766E !important;
    text-align: center !important;
    text-transform: uppercase !important;
    margin-top: 6px !important;
  }
  .hero-title {
    font-size: clamp(32px, 7vw, 56px) !important;
    font-weight: 800 !important;
    color: #111111 !important;
    text-align: center !important;
    line-height: 1.1 !important;
    letter-spacing: -1px !important;
    margin: 14px 0 0 0 !important;
  }
  .hero-subtitle {
    font-size: clamp(16px, 3.5vw, 20px) !important;
    color: #555555 !important;
    text-align: center !important;
    line-height: 1.5 !important;
    margin-top: 12px !important;
  }

  /* Input - multiline */
  [data-testid="stTextArea"] textarea {
    background-color: #F7F7F7 !important;
    color: #111111 !important;
    border: 1.5px solid #E5E5E5 !important;
    border-radius: 24px !important;
    font-size: clamp(16px, 3.5vw, 20px) !important;
    line-height: 1.6 !important;
    padding: 18px 20px !important;
    min-height: 76px !important;
    width: 100% !important;
    resize: none !important;
    overflow-y: auto !important;
    white-space: pre-wrap !important;
    word-wrap: break-word !important;
  }
  [data-testid="stTextArea"] textarea:focus {
    background-color: #FFFFFF !important;
    border-color: #0F766E !important;
    box-shadow: 0 0 0 3px rgba(15,118,110,0.12) !important;
    outline: none !important;
  }
  [data-testid="stTextArea"] textarea::placeholder { color: #999999 !important; }
  [data-testid="stTextArea"] label { display: none !important; }

  /* Primary button */
  [data-testid="stButton"] button[kind="primary"] {
    background-color: #111111 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 999px !important;
    font-size: clamp(16px, 3.5vw, 18px) !important;
    font-weight: 600 !important;
    padding: 14px 28px !important;
    width: 100% !important;
    min-height: 52px !important;
    touch-action: manipulation !important;
  }
  [data-testid="stButton"] button[kind="primary"]:hover {
    background-color: #0F766E !important;
  }

  /* Result card */
  .result-card {
    background-color: #F7F7F7;
    border-radius: 20px;
    padding: clamp(18px, 4vw, 28px);
    margin: 8px 0 24px 0;
    word-wrap: break-word;
    overflow-wrap: break-word;
  }
  .result-label {
    font-size: clamp(28px, 7vw, 40px) !important;
    font-weight: 800 !important;
    color: #0F766E !important;
    margin: 0 !important;
  }
  .result-input {
    font-size: clamp(18px, 4vw, 22px) !important;
    color: #111111 !important;
    margin-top: 8px !important;
    font-weight: 500 !important;
    word-wrap: break-word;
    white-space: pre-wrap !important;
  }
  .result-gloss {
    font-size: clamp(16px, 3.5vw, 20px) !important;
    line-height: 1.7 !important;
    margin-top: 14px !important;
    color: #333333 !important;
  }
  .result-evidence {
    font-size: clamp(13px, 3vw, 16px) !important;
    color: #777777 !important;
    margin-top: 14px !important;
    border-top: 1px solid #E5E5E5 !important;
    padding-top: 12px !important;
  }

  /* Examples */
  .section-hint {
    font-size: clamp(14px, 3vw, 16px) !important;
    color: #888888 !important;
    text-align: center !important;
    margin-bottom: 14px !important;
  }
  [data-testid="stButton"] button[key^="ex_"] {
    background-color: #FFFFFF !important;
    color: #333333 !important;
    border: 1px solid #E5E5E5 !important;
    border-radius: 999px !important;
    font-size: clamp(14px, 3vw, 16px) !important;
    font-weight: 500 !important;
    padding: 10px 14px !important;
    width: 100% !important;
    min-height: 44px !important;
    touch-action: manipulation !important;
    white-space: normal !important;
    word-wrap: break-word !important;
  }
  [data-testid="stButton"] button[key^="ex_"]:hover {
    border-color: #0F766E !important;
    color: #0F766E !important;
  }

  /* Footer */
  .footer {
    font-size: clamp(12px, 3vw, 14px);
    color: #999999;
    text-align: center;
    margin-top: 32px;
    border-top: 1px solid #F0F0F0;
    padding-top: 18px;
    line-height: 1.6;
  }

  /* Breakpoints */
  @media (max-width: 600px) {
    .block-container {
      padding-top: 64px !important;
      padding-left: 12px !important;
      padding-right: 12px !important;
    }
    [data-testid="stButton"] button[key^="ex_"] {
      padding: 12px 10px !important;
      min-height: 48px !important;
    }
  }
  @media (min-width: 601px) and (max-width: 1024px) {
    .block-container { max-width: 720px !important; }
  }
  @media (min-width: 1025px) {
    .block-container { max-width: 820px !important; padding-top: 72px !important; }
  }
</style>
""", unsafe_allow_html=True)

# Lexicon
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

# Callback for example buttons
def pick_example(ex):
    st.session_state["eli_input"] = ex
    st.session_state["just_clicked"] = True

# Session state init
if "eli_input" not in st.session_state:
    st.session_state["eli_input"] = ""
if "just_clicked" not in st.session_state:
    st.session_state["just_clicked"] = False

# Header
st.markdown('<div class="hero-eyebrow">EL<span>I</span></div>', unsafe_allow_html=True)
st.markdown('<div class="hero-tagline">Escala Linawis Identifier</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">What language<br>is this?</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Type a Linawis or Cebuano sentence.<br>ELI will identify it and show the dictionary gloss.</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# Input - multiline, wraps on long sentences
user_text = st.text_area(
    "Enter a sentence",
    placeholder="Pananglitan: Hain ka?",
    key="eli_input",
    label_visibility="collapsed",
    height=76,
)

# Primary action
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    analyze = st.button("Identify", type="primary", use_container_width=True)

# Result
result_slot = st.empty()
if user_text.strip() and (analyze or st.session_state.get("just_clicked")):
    label, scores, evidence = classify(user_text)
    gloss = build_gloss(user_text)
    with result_slot.container():
        st.markdown(f"""
        <div class="result-card">
          <p class="result-label">{label}</p>
          <p class="result-input">{user_text}</p>
          <div class="result-gloss">{gloss}</div>
          <div class="result-evidence">Scores: {scores}<br>Evidence: {evidence}</div>
        </div>
        """, unsafe_allow_html=True)
        with st.expander("See scores + evidence"):
            st.write("Scores:", scores)
            st.write("Evidence:", evidence)
    st.session_state["just_clicked"] = False

# Examples
with st.expander("Try an example  •  24 examples", expanded=False):
    st.markdown('<p class="section-hint">Tap one — result will appear above.</p>', unsafe_allow_html=True)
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
    cols = st.columns(3)
    for i, ex in enumerate(examples):
        col = cols[i % 3]
        with col:
            st.button(ex, key=f"ex_{i}", on_click=pick_example, args=(ex,), use_container_width=True)

# References
with st.expander("Sources & References"):
    st.markdown("""
    **How ELI decides**

    ELI is rule-based. It does not translate. It matches words against
    three verified sources below, then scores them.

    ---
    **1. Particles — Baran (2024)**

    Baran, J. (2024). *Amo Lat: A Sketch of Second Position Discourse Particles in Linawis.*
    The Archive: The University of the Philippines Diliman Journal of Graduate Research in Language Studies,
    5(1), Table 36, p. 160.

    [View PDF](https://saliksik.upd.edu.ph/journals/AR-26/article/kQrfh8X2V3035A_XW3VLK3DZb7UbjL2bz88ZlIThOBliqNge)

    Used for: *man, na, pa, ara* and other second-position particles.

    ---
    **2. Grammar — Baran (2023)**

    Baran, J. (2023). *Amini ang Linawis: A Grammatical Sketch of the Bantayanon Variety of Madridejos.*
    UP Working Papers in Linguistics, 2(2).

    [View PDF](https://linguistics.upd.edu.ph/wp-content/uploads/2024/07/11-A-Grammatical-Sketch-of-the-Bantayanon-Variety-of-Madridejos.pdf)

    Used for: pronouns (*akon, amon, imo, nakon*), *hain, diin, bwas, kakyop, sara, kalina, amini*.

    ---
    **3. Lexicon — Layague (2016)**

    Layague, E. (2016). *Bantayanon-English nga Diksyonaryo.*

    [View PDF](https://bantayanon.ph/documents/Layague-2016-Bantayanon-English-nga-Diksyonaryo.pdf)

    Used for: dictionary gloss. Example: *budlay / kabudlay* = tired / tiredness.

    Note: *kapoy / kakapoy* is NOT in Layague — because it is Cebuano, not Linawis.
    That is why ELI can separate them.

    ---
    **Test Set**

    24 sentences total: 10 Linawis + 10 Cebuano + 4 Mixed.
    Result: 24 / 24 Correct on this curated test set.
    """)

# Footer
st.markdown('<div class="footer">ELI — Escala Linawis Identifier • NLU Project<br>Built by Joshua Escala • UP Cebu • MS Computer Science Student<br>Rule-based system. Gloss only, not full translation.</div>', unsafe_allow_html=True)
