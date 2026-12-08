# app.py - [5] Gradio - Separate Browser UI for ELI
# Run: python app.py  (or in Colab: run this cell last)
# Built by Joshua Escala - UP Cebu - MS Computer Science Student
from eli_core import classify

LINK_AMO_LAT = "https://saliksik.upd.edu.ph/journals/AR-26/article/kQrfh8X2V3035A_XW3VLK3DZb7UbjL2bz88ZlIThOBliqNge"
LINK_AMINI = "https://linguistics.upd.edu.ph/wp-content/uploads/2024/07/11-A-Grammatical-Sketch-of-the-Bantayanon-Variety-of-Madridejos.pdf"
LINK_LAYAGUE = "https://bantayanon.ph/documents/Layague-2016-Bantayanon-English-nga-Diksyonaryo.pdf"

def check_lang(sentence):
    if not sentence.strip():
        return "Type a sentence first.", "", "", ""
    r = classify(sentence)
    gloss_text = "\n".join([f"{w} = {m}" for w, m in r["gloss"]])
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
    evidence = (
        f"Linawis distinctive: {r['evidence']['distinctive_layague']}\n"
        f"Cebuano markers: {r['evidence']['cebuano']}\n"
        f"Pronouns: {r['evidence']['pronouns']}"
    )
    return r["label"], gloss_text, scores_text, evidence

def build_demo():
    import gradio as gr
    with gr.Blocks(title="ELI - Escala Linawis Identifier", theme=gr.themes.Soft()) as demo:
        gr.Markdown("""
        # ELI
        ### Escala Linawis Identifier — Linawis / Cebuano Language Identifier + Dictionary Gloss
        *Rule-based system. Gloss only, not full translation — to avoid mistranslation.*
        """)
        with gr.Row():
            with gr.Column(scale=2):
                sentence = gr.Textbox(label="Enter Sentence", placeholder="Type Linawis or Cebuano sentence here... e.g. Amon lat ni siya", value="Amon lat ni siya", lines=2)
                with gr.Row():
                    check_btn2 = gr.Button("Check Language", variant="primary")
                    clear_btn = gr.Button("Clear")
                gr.Examples(
                    examples=[["Ara ka dira?"],["Nanu mina?"],["Hain ka?"],["Diin ka?"],["Bwas na lang kita magkita"],["Kakyop pa ko niabot"],["Sara nalang kita mangaon"],["Kalina pa ko diri"],["Amini ang akon gusto"],["Amo ini ang imo?"],["Naa ka diha?"],["Unsa na?"],["Asa ka?"],["Asa ka gikan?"],["Ugma na lang ta magkita"],["Gahapon pa ko niabot"],["Karon na ta magkaon"],["Ganina pa ko dinhi"],["Mao ni ang akoa gusto"],["Mao ni ang imoha?"],["hain kaman karon?"],["asa man ka sara?"],["kabudlay man ani"],["kakapoy man nakon"]],
                    inputs=sentence,
                    label="Try the test sets — Linawis (10) • Cebuano (10) • Mixed (4) = 24 sentences"
                )
            with gr.Column(scale=2):
                label_out = gr.Textbox(label="Predicted Language", interactive=False)
                gloss_out = gr.Textbox(label="Gloss (Dictionary Lookup)", lines=6, interactive=False)
                scores_out = gr.Textbox(label="Scores", lines=7, interactive=False)
                evidence_out = gr.Textbox(label="Evidence", lines=3, interactive=False)
        check_btn2.click(fn=check_lang, inputs=sentence, outputs=[label_out, gloss_out, scores_out, evidence_out])
        clear_btn.click(fn=lambda: ("", "", "", ""), outputs=[label_out, gloss_out, scores_out, evidence_out])
        with gr.Accordion("Sources & Citations", open=False):
            gr.Markdown(f"""
            **This system is grounded on verified sources only.**

            1. **Baran (2024), Amo Lat** — *A Sketch of Second Position Discourse Particles in Linawis, the Madridejos Variety of Bantayanon.* The Archive 5(1), Table 36 p.160 — Particle system used for classification.
            [View Source]({LINK_AMO_LAT})

            2. **Baran (2023), Amini ang Linawis** — *UP Working Papers in Linguistics 2(2)* — Grammar description of Linawis.
            [View Source]({LINK_AMINI})

            3. **Layague (2016), Bantayanon-English nga Diksyonaryo** — Bantayanon lexicon used for dictionary lookup / gloss.
            [View Source]({LINK_LAYAGUE})

            **Key pair used in evaluation:** `kapoy (Cebuano) = budlay (Linawis)` / `kakapoy = kabudlay`
            """)
        gr.Markdown("""
        <div style='text-align:center;color:#6b7280;font-size:12px;margin-top:12px'>
        Built by Joshua Escala • UP Cebu • MS Computer Science Student<br>
        ELI — Escala Linawis Identifier • NLU Project
        </div>
        """)
    return demo

if __name__ == "__main__":
    demo = build_demo()
    demo.launch(share=True)
