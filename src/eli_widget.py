# eli_widget.py - [4] Interactive (Colab Widget)
# Run this cell in Colab after eli_core + eli_eval
from eli_core import classify
from eli_eval import run_all_ui  # noqa - ensures helpers loaded

def show_widget():
    import ipywidgets as widgets
    from IPython.display import display, HTML, clear_output
    COLORS = {"LINAWIS": "#1d4ed8", "LIKELY LINAWIS": "#60a5fa", "CEBUANO": "#15803d", "MIXED": "#ea580c", "UNCERTAIN": "#6b7280"}
    def label_badge(label):
        c = COLORS.get(label, "#6b7280")
        return f"<span style='background:{c};color:white;padding:3px 10px;border-radius:12px;font-weight:bold;font-size:12px'>{label}</span>"
    def gloss_html(gloss):
        parts = []
        for w, m in gloss:
            parts.append(f"<b>{w}</b> = <i>-</i>" if m == "-" else f"<b>{w}</b> = {m}")
        return "<br>".join(parts)
    sentence_box = widgets.Text(value='Amon lat ni siya', placeholder='Type Linawis or Cebuano sentence here', description='Sentence:', layout=widgets.Layout(width='80%'))
    check_btn = widgets.Button(description='Check Language', button_style='success')
    out = widgets.Output()
    def on_click(b):
        with out:
            clear_output()
            s = sentence_box.value.strip()
            if not s:
                print("Type a sentence first."); return
            r = classify(s)
            display(HTML(f"<div style='font-family:Arial,sans-serif;background:white;border:1px solid #e5e7eb;border-radius:8px;padding:16px'><div style='font-size:18px'><b>{s}</b></div><div style='margin:8px 0'>{label_badge(r['label'])}</div><div><b>Gloss:</b><br>{gloss_html(r['gloss'])}</div><div style='margin-top:10px;color:#4b5563;font-size:13px'>Scores: {r['scores']}<br>Cebuano: {r['evidence']['cebuano']} | Linawis: {r['evidence']['distinctive_layague']}</div></div>"))
    check_btn.on_click(on_click)
    display(sentence_box, check_btn, out)

# In Colab, just call show_widget() in the cell
# show_widget()
