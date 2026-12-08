# eli_eval.py - [2] + [3] Text + UI Tables
# Run: python -m src.eli_eval  OR  python eli_eval.py (if in src/)
# Updated to Paagi 2: from src.eli_core import ...
from src.eli_core import classify, tests_linawis, tests_cebuano, tests_mixed

def run_set(name, sentences, expected):
    print(f"\n=== {name} (expected: {expected}) ===")
    correct = 0
    for s in sentences:
        r = classify(s)
        ok = "[CORRECT]" if r['label'] == expected else "[WRONG]"
        if r['label'] == expected: correct += 1
        print(f"{ok} {s} -> {r['label']} | Gloss: {r['gloss']}")
    print(f"{name}: {correct}/{len(sentences)} correct")
    return correct

def run_all_text():
    c1 = run_set("LINAWIS", tests_linawis, "LINAWIS")
    c2 = run_set("CEBUANO", tests_cebuano, "CEBUANO")
    c3 = run_set("MIXED", tests_mixed, "MIXED")
    print(f"\nOVERALL: {c1+c2+c3}/24 Correct")
    return c1+c2+c3

def run_all_ui():
    from IPython.display import display, HTML
    COLORS = {"LINAWIS": "#1d4ed8", "LIKELY LINAWIS": "#60a5fa", "CEBUANO": "#15803d", "MIXED": "#ea580c", "UNCERTAIN": "#6b7280"}
    def label_badge(label):
        c = COLORS.get(label, "#6b7280")
        return f"<span style='background:{c};color:white;padding:3px 10px;border-radius:12px;font-weight:bold;font-size:12px'>{label}</span>"
    def gloss_html(gloss):
        parts = []
        for w, m in gloss:
            parts.append(f"<b>{w}</b> = <i>-</i>" if m == "-" else f"<b>{w}</b> = {m}")
        return "<br>".join(parts)
    def run_set_ui(name, sentences, expected):
        rows = ""; correct = 0
        for s in sentences:
            r = classify(s); ok = r['label'] == expected
            if ok: correct += 1
            mark = "[CORRECT]" if ok else "[WRONG]"; mark_color = "#15803d" if ok else "#dc2626"
            rows += f"<tr><td style='padding:8px;border-bottom:1px solid #e5e7eb'><b>{s}</b></td><td style='padding:8px;border-bottom:1px solid #e5e7eb;text-align:center'>{label_badge(r['label'])}</td><td style='padding:8px;border-bottom:1px solid #e5e7eb'>{gloss_html(r['gloss'])}</td><td style='padding:8px;border-bottom:1px solid #e5e7eb;text-align:center;color:{mark_color};font-weight:bold'>{mark}</td></tr>"
        display(HTML(f"<div style='font-family:Arial,sans-serif;margin:16px 0'><h3>{name} — Expected: {expected} — <span style='color:#1d4ed8'>{correct}/{len(sentences)} Correct</span></h3><table style='width:100%;border-collapse:collapse;background:white'><tr style='background:#f3f4f6'><th style='padding:8px;text-align:left'>Sentence</th><th style='padding:8px'>Predicted</th><th style='padding:8px;text-align:left'>Gloss</th><th style='padding:8px'>Result</th></tr>{rows}</table></div>"))
        return correct, len(sentences)
    total_correct = 0; total_n = 0
    for name, sents, exp in [("LINAWIS", tests_linawis, "LINAWIS"), ("CEBUANO", tests_cebuano, "CEBUANO"), ("MIXED", tests_mixed, "MIXED")]:
        c, n = run_set_ui(name, sents, exp); total_correct += c; total_n += n
    display(HTML(f"<div style='font-family:Arial,sans-serif;background:#eff6ff;padding:12px 16px;border-radius:8px'><b>OVERALL: {total_correct}/{total_n} Correct</b> — ELI (Baran 2024 + Baran 2023 + Layague 2016)</div>"))
    return total_correct, total_n

if __name__ == "__main__":
    run_all_text()
