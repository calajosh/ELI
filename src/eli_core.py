# eli_core.py - [1] Source Code lang
# ELI - Escala Linawis Identifier
# Built by Joshua Escala - UP Cebu - MS Computer Science Student
import csv, re, unicodedata
from pathlib import Path
BASE = Path("/content")
CIT_AMO_LAT = "Baran (2024), Amo Lat, The Archive 5(1), Table 36 p.160"
CIT_AMINI = "Baran (2023), Amini ang Linawis, UPWPL 2(2)"
CIT_LAYAGUE = "Layague (2016), Bantayanon-English nga Diksyonaryo"
def normalize(text: str) -> str:
    text = text.lower().strip()
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = text.replace("=", " ").replace("-", " ")
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()
def split_variants(raw: str):
    out = []
    for part in str(raw).split("/"):
        part = part.strip()
        if not part: continue
        is_weak = any(m in part for m in ["(ceb)", "(hil)", "(war)", "ceb", "hil"])
        form = part.split()[0] if part.split() else ""
        form = form.replace("[", "").replace("]", "").replace("=", "").replace("(", "").replace(")", "")
        form = normalize(form)
        if form and len(form) >= 2: out.append((form, is_weak))
    return out
def load_forms(basename: str):
    xlsx_path = BASE / f"{basename}.xlsx"
    csv_path = BASE / f"{basename}.csv"
    if not xlsx_path.exists() and not csv_path.exists():
        alt = Path("data"); xlsx_path = alt / f"{basename}.xlsx"; csv_path = alt / f"{basename}.csv"
    rows=[]; data=[]
    if xlsx_path.exists():
        import openpyxl; wb=openpyxl.load_workbook(xlsx_path, data_only=True); ws=wb.active
        all_rows=list(ws.iter_rows(values_only=True)); header=[str(c).strip().lower() if c else "" for c in all_rows[0]]
        start=1 if ("feature_type" in header or "bantayanon" in header or "example" in header) else 0
        if start==0: header=["feature_type","example","description","source_page","usage_note"]
        for r in all_rows[start:]:
            r=list(r)+[""]*(len(header)-len(r)); data.append(dict(zip(header,[v or "" for v in r])))
    elif csv_path.exists():
        import csv as cm
        with open(csv_path, encoding="utf-8", errors="ignore") as f: all_rows=list(cm.reader(f))
        header=[str(c).strip().lower() if c else "" for c in all_rows[0]]
        start=1 if ("feature_type" in header or "bantayanon" in header or "example" in header) else 0
        if start==0: header=["feature_type","example","description","source_page","usage_note"]
        for r in all_rows[start:]:
            r=list(r)+[""]*(len(header)-len(r)); data.append(dict(zip(header,[v or "" for v in r])))
    else:
        print(f"Missing: {basename}.xlsx or {basename}.csv"); return []
    for row in data:
        form_raw=row.get("example","") or row.get("bantayanon","") or row.get("form","") or row.get("feature","") or ""
        category=row.get("feature_type","") or row.get("category","") or row.get("type","") or ""
        if "layague" in basename and not category: category="dictionary_entry"
        desc=row.get("description","") or row.get("english_gloss","") or row.get("meaning","") or ""
        page=row.get("source_page","") or row.get("page","") or ""; note=row.get("usage_note","") or row.get("note","") or row.get("source","") or ""
        for form,weak in split_variants(form_raw): rows.append({"form":form,"category":category,"desc":desc,"page":page,"note":note,"weak":weak})
    print(f"{basename}: loaded {len(rows)} forms"); return rows
AMO_LAT=load_forms("linawis_amo_lat_features_baran2024"); AMINI=load_forms("linawis_amini_features_baran2023"); LAYAGUE=load_forms("bantayanon_english_features_layague2016")
PRONOUN_STRONG={"amon","akon","imo","ikaw","kita"}
def tokenize(s): return normalize(s).split()
SHARED_PARTICLES={"na","pa","lang","ba","ka","da","ga","ya","kay","ta","sa","di","ni","si","ang","ug","ko","mo","siya"}
DISTINCTIVE_PARTICLES={"lat","man","mang","gayod","gayud","sara","baya","lagi","ngayan","kunta","daa","bal","ay","oy","no","a","e","intawon","pala","gani","gyud","pod","sad"}
DISTINCTIVE_LAYAGUE_WORDS={"ara":"there is / has (Cebuano: naa)","nanu":"what (Cebuano: unsa)","mina":"that (Cebuano: na / kana)","hain":"where (Cebuano: asa)","diin":"where from (Cebuano: asa gikan)","dira":"there (Cebuano: diha)","diri":"here (Cebuano: dinhi)","didto":"there far (same as Cebuano - weak marker)","bwas":"tomorrow (Cebuano: ugma)","kakyop":"yesterday (Cebuano: gahapon)","sara":"now (Cebuano: karon)","kalina":"earlier (Cebuano: ganina)","amini":"like that (Cebuano: ana / ingon ana)","akon":"mine (Cebuano: akoa)","amon":"ours (Cebuano: amoa)","imo":"yours (Cebuano: imoha)","nakon":"to me / my (Cebuano: nako)","nag":"progressive marker","kaman":"ka + man","budlay":"tired / difficult (Cebuano: kapoy / lisod)","kabudlay":"tiredness / difficulty (Cebuano: kakapoy / kalisod)"}
CEBUANO_MARKERS={"unsa":"what","asa":"where","naa":"there is","ugma":"tomorrow","gahapon":"yesterday","karon":"now","ganina":"earlier","akoa":"mine","amoa":"ours","imoha":"yours","diha":"there","dinhi":"here","kapoy":"tired (Linawis: budlay)","kakapoy":"tiredness (Linawis: kabudlay)","ani":"this"}
def build_gloss(tokens, particle_hits, distinct_layague_hits):
    particle_map={f:d for f,d,_,_ in particle_hits}; layague_map={r["form"]:r["desc"] for r in LAYAGUE}; distinct_map=dict(distinct_layague_hits); gloss=[]
    for t in tokens:
        if t in distinct_map: gloss.append((t,distinct_map[t]))
        elif t in CEBUANO_MARKERS: gloss.append((t,CEBUANO_MARKERS[t]))
        elif t in particle_map:
            d=particle_map[t]; gloss.append((t,"particle (see Baran 2024)") if d.startswith("Example") else (t,d.split(".")[0]+"."))
        elif t in layague_map and layague_map[t]: gloss.append((t,layague_map[t]))
        else: gloss.append((t,"-"))
    return gloss
def classify(sentence: str):
    tokens=tokenize(sentence); token_set=set(tokens); seen=set(); particle_hits=[]
    for r in AMO_LAT:
        if r["form"] in token_set and r["form"] not in seen:
            seen.add(r["form"]); w=0.5 if r["weak"] else 1.0
            if r["form"] in SHARED_PARTICLES: w=0.5
            particle_hits.append((r["form"],r["desc"],w,r["page"]))
    seen2=set(); amini_hits=[]
    for r in AMINI:
        if r["form"] in token_set and "particle" in r["category"].lower() and r["form"] not in seen2:
            seen2.add(r["form"]); w=0.5 if r["weak"] else 1.0
            if r["form"] in SHARED_PARTICLES: w=0.5
            amini_hits.append((r["form"],r["desc"],w,r["page"]))
    layague_hits=[(r["form"],r["desc"],1.0,r["page"]) for r in LAYAGUE if r["form"] in token_set and len(r["form"])>2]
    pronoun_hits=[t for t in tokens if t in PRONOUN_STRONG]
    distinct_layague_hits=[(t,DISTINCTIVE_LAYAGUE_WORDS[t]) for t in tokens if t in DISTINCTIVE_LAYAGUE_WORDS]
    distinct_layague_score=len(distinct_layague_hits)*2; cebuano_hits=[t for t in tokens if t in CEBUANO_MARKERS]; has_cebuano=len(cebuano_hits)>=1
    particle_score=sum(w for _,_,w,_ in particle_hits); amini_score=sum(w for _,_,w,_ in amini_hits); layague_score=len(layague_hits); pronoun_score=len(pronoun_hits)*2
    distinct_forms={f for f,_,_,_ in particle_hits}|{f for f,_,_,_ in amini_hits}; has_distinct=bool(distinct_forms & DISTINCTIVE_PARTICLES) or len(distinct_layague_hits)>=1; has_linawis=has_distinct; total=particle_score+amini_score+min(layague_score,3)+pronoun_score+distinct_layague_score
    if len(tokens)==1 and len(distinct_layague_hits)==1: label="LINAWIS"
    elif has_linawis and has_cebuano and len(tokens)>2: label="MIXED"
    elif has_distinct and (pronoun_score>0 or len(distinct_layague_hits)>=1): label="LINAWIS"
    elif has_distinct: label="LIKELY LINAWIS"
    elif not has_distinct: label="CEBUANO"
    else: label="UNCERTAIN"
    gloss=build_gloss(tokens,particle_hits,distinct_layague_hits)
    return {"sentence":sentence,"label":label,"gloss":gloss,"scores":{"particle_amo_lat_2024":particle_score,"grammar_amini_2023":amini_score,"lexicon_layague_2016":layague_score,"pronoun_bonus":pronoun_score,"distinctive_layague":distinct_layague_score,"total":total},"evidence":{"particles":particle_hits[:10],"amini":amini_hits[:5],"layague":layague_hits[:5],"pronouns":pronoun_hits,"distinctive_layague":distinct_layague_hits,"cebuano":cebuano_hits},"citations":[CIT_AMO_LAT,CIT_AMINI,CIT_LAYAGUE]}
tests_linawis=["Ara ka dira?","Nanu mina?","Hain ka?","Diin ka?","Bwas na lang kita magkita","Kakyop pa ko niabot","Sara nalang kita mangaon","Kalina pa ko diri","Amini ang akon gusto","Amo ini ang imo?"]
tests_cebuano=["Naa ka diha?","Unsa na?","Asa ka?","Asa ka gikan?","Ugma na lang ta magkita","Gahapon pa ko niabot","Karon na ta magkaon","Ganina pa ko dinhi","Mao ni ang akoa gusto","Mao ni ang imoha?"]
tests_mixed=["hain kaman karon?","asa man ka sara?","kabudlay man ani","kakapoy man nakon"]
