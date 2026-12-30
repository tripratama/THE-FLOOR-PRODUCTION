"""Read-only static canon and repo consistency audit (Python standard library only)."""
from pathlib import Path
import csv, hashlib, re, urllib.parse
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "MASTER/THE_FLOOR_ARC_01_MENARA_IBLIS_NASKAH_LENGKAP_V1.md"
s = SCRIPT.read_text(encoding="utf-8")
assert hashlib.sha256(SCRIPT.read_bytes()).hexdigest() == "bbf00eaead1a1c6804e93e8af6ed5c61c109b5d6ea7e027b38b2fcfb7b62ab71"
story = s[s.index("# EPISODE 01"):s.index("# Audit produksi")]
eps = re.findall(r"^# EPISODE (\d\d) — ", story, re.M)
assert eps == [f"{i:02}" for i in range(1,13)]
headers = list(re.finditer(r"^### (E\d\dS\d\d) — (.+)$", story, re.M))
expected = [f"E{e:02}S{n:02}" for e in range(1,13) for n in range(1,13)]
assert [m[1] for m in headers] == expected
scenes = {}
for i,m in enumerate(headers):
    b = story[m.end():headers[i+1].start() if i+1<len(headers) else len(story)]
    assert re.findall(r"^- (\d\d–\d\ds) \|", b, re.M) == ["00–10s","10–20s","20–30s"], m[1]
    scenes[m[1]] = b
pairs = re.findall(r"「([^」]+)」 / “([^”]+)”", story)
assert len(pairs) == 377
assert len(re.findall("「",story)) == len(pairs) == len(re.findall("」",story))
cards = re.findall(r"\[Name card ([A-Z]+) \|",story)
assert len(cards) == len(set(cards)) == 16
for i in range(1,13):
    assert ("TO BE CONTINUED" in scenes[f"E{i:02}S12"]) == (i<12)
    assert ("END OF ARC I" in scenes[f"E{i:02}S12"]) == (i==12)
for jp,id,where in [
    ("黄昏の斬撃、第一歩、満月！","Tebasan Senja.. Langkah Pertama : Bulan Purnama!",["E04S09","E05S09","E07S08","E11S05"]),
    ("黄昏の斬撃、第二歩、地獄神！","Tebasan Senja.. Langkah Kedua : Dewa Neraka!",["E10S09","E11S08"]),
    ("黄昏の斬撃、第三歩、次元を裂く刃！","Tebasan Senja.. Langkah Ketiga : Pembelah Dimensi!",["E12S06"]),
]:
    assert [k for k,v in scenes.items() if jp in v] == where
    assert all(scenes[k].count(jp)==1 and id in scenes[k] for k in where)
assert len(re.findall("黄昏の斬撃、[一二三第]",story)) == 7
assert [m[1] for m in re.finditer(r"^#### (OP01-[ABC]) —",s,re.M)] == ["OP01-A","OP01-B","OP01-C"]
assert 144*30==4320 and 3*30==90 and 12*(360+90)==5400
with (ROOT/"CONTINUITY/SCENE_STATUS.tsv").open() as f:
    rows=list(csv.DictReader(f,delimiter="\t"))
assert [r["target"] for r in rows] == ["ARC01/"+x for x in expected+["OP01-A","OP01-B","OP01-C"]]
# At sync, rows must not claim completion; future approved progress may update them.
assert all(r["status"]=="NOT_STARTED" and r["approved_file"]==r["last_frame"]=="-" for r in rows)
roster = (ROOT/"VISUAL_REFERENCE_PACK/ARC01_VILLAIN_ROSTER.md").read_text()
for n,name in enumerate(["RAKAN","BRAKKA","KAIRN","ZERATH","DARGUS","GAZAN","VORGAN"],1):
    p=ROOT/f"VISUAL_REFERENCE_PACK/ARC01_VILLAINS/L{n:02}_{name}.jpg"
    assert p.is_file() and p.name in roster
for name in ["ORVAK","ZAREK"]:
    assert (ROOT/f"VISUAL_REFERENCE_PACK/ARC01_VILLAINS/{name}.jpg").is_file()
old_names=["VILLAIN_REFERENCE_FLOOR_06-10","VILLAIN_REFERENCE_FLOOR_01-05","TITLE_EPISODE_01_MALAM_DESA_TERBAKAR","METHOD_AUDIT_R18"]
for p in ROOT.rglob("*"):
    assert not any(n in p.name for n in old_names), p
    if p.suffix==".md" and p != SCRIPT:
        contents=p.read_text()
        for link in re.findall(r"\]\(([^)]+)\)",contents):
            if "://" in link or link.startswith("#"):continue
            path=urllib.parse.unquote(link.split("#")[0])
            if path: assert (p.parent/path).exists(), (p,link)
# Primary method agreement checks (static; not render evidence).
master=(ROOT/"MASTER/THE_FLOOR_MASTER_PRODUKSI_TERPADU.md").read_text()
skill=(ROOT/"MASTER/Skill THE FLOOR Video Production.md").read_text()
method=(ROOT/"MASTER/THE_FLOOR_METODE_GENERATE.md").read_text()
for doc in [master,skill,method]:
    for lock in ["PORTABLE_IMAGE_MODE","Lightweight 3-Image Fallback","Stickman Identity Lock","Targeted Reference Input Lock","Offscreen Speaker Lock","Audio Isolation Lock","Silent Reference Input Lock","Audio Loudness & Dialogue Clarity Lock","-14 LUFS","-1 dBTP","1280×720"]:
        assert lock.lower() in doc.lower(), lock
    assert "20.0.0" in doc and "6.0.0" in doc
    assert "extension" in doc and "previous_video" in doc
    assert "zero video" in doc.lower()
    assert "E01S01" in doc and "OP01-A" in doc
    assert "skin" in doc.lower() or "kulit" in doc.lower()
    assert "30" in doc and "90" in doc
assert "METODE UTAMA / SOP PRODUKSI ARC01" in method
assert "metode utama, bukan opsi cadangan" in master
assert "as primary method, not fallback" in skill
assert "175" not in master and "1/6" not in master and "175" not in skill and "1/6" not in skill
for p in [ROOT/"README.md",ROOT/"ACCESS_TEST.md",ROOT/"CONTINUITY/CURRENT_CHECKPOINT.md",ROOT/"CONTINUITY/01_SCENE_HANDOFF_TEMPLATE.md"]:
    doc=p.read_text()
    assert "20.0.0" in doc and "6.0.0" in doc,p
    assert "19.0.1" not in doc and "5.0.1" not in doc,p
with (ROOT/"ASSET_MANIFEST.tsv").open() as f:
    assets=list(csv.DictReader(f,delimiter="\t"))
assert {r["path"] for r in assets} == {str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and p.name!="ASSET_MANIFEST.tsv"}
for r in assets:
    b=(ROOT/r["path"]).read_bytes()
    assert len(b)==int(r["bytes"]) and hashlib.sha256(b).hexdigest()==r["sha256"],r["path"]
print("PASS: exact V1.2 hash; 12 episodes; 144 scenes / 432 time windows; 377 JP-ID dialogues; 16 unique cards; 7 canonical skill calls; 11 cliffhangers + END OF ARC I; 3 opening clips; 147 initial status rows; 9 guardian/support crops; primary method and locks consistent in static checks; internal links and manifest integrity.")
