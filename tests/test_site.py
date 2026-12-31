import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ["pt", "en", "es"]
SLUGS = ["sus", "inss", "pix", "cadunico", "alertas", "mei", "onibus", "creche", "rural"]


def load(lang):
    return json.loads((ROOT / "content" / f"{lang}.json").read_text(encoding="utf-8"))


def test_content_parity():
    ref = None
    for lang in LANGS:
        data = load(lang)
        slugs = [p["slug"] for p in data["problems"]]
        assert slugs == SLUGS, (lang, slugs)
        if ref is None:
            ref = data
        for p in data["problems"]:
            for key in ("name", "headline", "pain", "solves", "not"):
                assert p[key].strip(), (lang, p["slug"], key)
            assert p["evidence"], (lang, p["slug"])
            for e in p["evidence"]:
                assert e["text"].strip() and e["source"].strip()
            proj = p["project"]
            assert proj["site"].startswith("https://scorpioncodebr.github.io/")
            assert proj["repo"].startswith("https://github.com/ScorpionCodeBr/")
            assert isinstance(proj["tests"], int) and proj["tests"] > 0
            assert "%" in proj["ruler"]


def test_cross_language_facts_match():
    datas = {lang: load(lang) for lang in LANGS}
    for i, slug in enumerate(SLUGS):
        rulers = {datas[l]["problems"][i]["project"]["ruler"] for l in LANGS}
        tests = {datas[l]["problems"][i]["project"]["tests"] for l in LANGS}
        sites = {datas[l]["problems"][i]["project"]["site"] for l in LANGS}
        assert len(rulers) == 1 and len(tests) == 1 and len(sites) == 1, slug


def test_key_numbers_kept_exact():
    pt = json.dumps(load("pt"), ensure_ascii=False)
    for needle in [
        "1,9 milhão", "5,7 milhões", "23,08%", "R$ 4,5 milhões", "43,4%",
        "4.319.336", "69,8%", "13,4%",
        "24 milhões", "R$ 29 bilhões", "44%", "R$ 696 milhões", "R$ 7,77 bilhões",
        "11.294.149", "45,2%", "2/2026",
        "73.701", "1,83%", "5,9%", "478", "183",
        "1.121.419", "R$ 81 mil", "R$ 110 mil", "R$ 140 mil", "238/2026",
        "62%", "35%", "13%", "15.432/2026",
        "826.371", "30,6%", "48,4%", "14.851/2024",
        "8,3 milhões", "1,3 milhão", "R$ 400/t", "R$ 702/t", "R$ 566,31/t",
    ]:
        assert needle in pt, needle


def test_gtfs_law_precision():
    # The law mandates publishing the supply; it does NOT name GTFS.
    for lang in LANGS:
        data = load(lang)
        bus = data["problems"][6]
        joined = " ".join(e["text"] for e in bus["evidence"])
        assert "15.432/2026" in joined
        assert "GTFS" in joined


def test_build_generates_all_pages():
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_site.py")],
                   check=True, cwd=ROOT)
    assert (ROOT / "index.html").exists()
    for lang in LANGS:
        assert (ROOT / lang / "index.html").exists()
        for slug in SLUGS:
            f = ROOT / lang / f"{slug}.html"
            assert f.exists(), f
            text = f.read_text(encoding="utf-8")
            assert "github.com/ScorpionCodeBr/" in text
            assert "scorpioncodebr.github.io/" in text


def test_no_personal_data():
    banned = ["ále" + "sson", "ale" + "sson"]
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts and path.suffix in (".json", ".py", ".md", ".html"):
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
            for word in banned:
                assert word not in text, (path, word)
