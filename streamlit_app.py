# streamlit_app.py - ELI for Streamlit Cloud (libre + auto-sync sa GitHub)
# Built by Joshua Escala - UP Cebu - MS Computer Science Student
# Run locally: streamlit run streamlit_app.py
# Run on Cloud: Main file = streamlit_app.py
import streamlit as st
from src.eli_core import classify

LINK_AMO_LAT = "https://saliksik.upd.edu.ph/journals/AR-26/article/kQrfh8X2V3035A_XW3VLK3DZb7UbjL2bz88ZlIThOBliqNge"
LINK_AMINI = "https://linguistics.upd.edu.ph/wp-content/uploads/2024/07/11-A-Grammatical-Sketch-of-the-Bantayanon-Variety-of-Madridejos.pdf"
LINK_LAYAGUE = "https://bantayanon.ph/documents/Layague-2016-Bantayanon-English-nga-Diksyonaryo.pdf"

st.set_page_config(page_title="ELI - Escala Linawis Identifier", page_icon="📖", layout="wide")

st.title("ELI")
st.subheader("Escala Linawis Identifier — Linawis / Cebuano Language Identifier + Dictionary Gloss")
st.caption("Rule-based system. Gloss only, not full translation — to avoid mistranslation.")

# --- Examples ---
examples = [
    "Ara ka dira?", "Nanu mina?", "Hain ka?", "Diin ka?",
    "Bwas na lang kita magkita", "Kakyop pa ko niabot",
    "Sara nalang kita mangaon", "Kalina pa ko diri",
    "Amini ang akon gusto", "Amo ini ang imo?",
    "Naa ka diha?", "Unsa na?", "Asa ka?", "Asa ka gikan?",
    "Ugma na lang ta magkita", "Gahapon pa ko niabot",
    "Karon na ta magkaon", "Ganina pa ko dinhi",
    "Mao ni ang akoa gusto", "Mao ni ang imoha?",
    "hain kaman karon?", "asa man ka sara?",
    "kabudlay man ani", "kakapoy man nakon",
]

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### Enter Sentence")
    sentence = st.text_area("Enter Sentence", value="Amon lat ni siya", height=80, label_visibility="collapsed", placeholder="Type Linawis or Cebuano sentence here... e.g. Amon lat ni siya")
    check = st.button("Check Language", type="primary", use_container_width=True)
    st.markdown("**Try the test sets — Linawis (10) • Cebuano (10) • Mixed (4) = 24 sentences**")
    # Example buttons in 2 columns
    for i in range(0, len(examples), 2):
        c1, c2 = st.columns(2)
        with c1:
            if st.button(examples[i], key=f"ex{i}", use_container_width=True):
                sentence = examples[i]
                check = True
        with c2:
            if i + 1 < len(examples):
                if st.button(examples[i+1], key=f"ex{i+1}", use_container_width=True):
                    sentence = examples[i+1]
                    check = True

with col2:
    st.markdown("### Result")
    if check and sentence.strip():
        r = classify(sentence)
        # Color badge
        color_map = {"LINAWIS": "blue", "LIKELY LINAWIS": "lightblue", "CEBUANO": "green", "MIXED": "orange", "UNCERTAIN": "gray"}
        color = color_map.get(r["label"], "gray")
        st.markdown(f"**Predicted Language:** :{color}[{r['label']}]")
        st.markdown("**Gloss (Dictionary Lookup)**")
        gloss_text = "\n".join([f"{w} = {m}" for w, m in r["gloss"]])
        st.text(gloss_text)
        st.markdown("**Scores**")
        s = r["scores"]
        scores_text = (
            f"Particle (Baran 2024): {s['particle_amo_lat_2024']}\n"
            f"Grammar (Baran 2023): {s['grammar_amini_2023']}\n"
            f"Lexicon (Layague 2016): {s['lexicon_layague_2016']}\n"
            f"Pronoun Bonus: {s['pronoun_bonus']}\n"
            f"Distinctive Linawis: {s['distinctive_layague']}\n"
            f"------------------------\n"
            f"Total: {s['total']}"
        )
        st.text(scores_text)
        st.markdown("**Evidence**")
        st.text(f"Linawis distinctive: {r['evidence']['distinctive_layague']}\nCebuano markers: {r['evidence']['cebuano']}\nPronouns: {r['evidence']['pronouns']}")
    elif check:
        st.warning("Type a sentence first.")
    else:
        st.info("Type a sentence and click Check Language, or click an example on the left.")

# --- Sources ---
with st.expander("Sources & Citations"):
    st.markdown("**This system is grounded on verified sources only.**")
    st.markdown(f"1. **Baran (2024), Amo Lat** — *A Sketch of Second Position Discourse Particles in Linawis, the Madridejos Variety of Bantayanon.* The Archive 5(1), Table 36 p.160 — Particle system used for classification.\n\n[View Source]({LINK_AMO_LAT})")
    st.markdown(f"2. **Baran (2023), Amini ang Linawis** — *UP Working Papers in Linguistics 2(2)* — Grammar description of Linawis.\n\n[View Source]({LINK_AMINI})")
    st.markdown(f"3. **Layague (2016), Bantayanon-English nga Diksyonaryo** — Bantayanon lexicon used for dictionary lookup / gloss.\n\n[View Source]({LINK_LAYAGUE})")
    st.markdown("**Key pair used in evaluation:** `kapoy (Cebuano) = budlay (Linawis)` / `kakapoy = kabudlay`")

st.markdown("---")
st.markdown("<div style='text-align:center;color:#6b7280;font-size:12px'>Built by Joshua Escala • UP Cebu • MS Computer Science Student<br>ELI — Escala Linawis Identifier • NLU Project</div>", unsafe_allow_html=True)
