import re
import math
import joblib
from pathlib import Path
from collections import Counter
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "artifacts" / "model_judol_rf.pkl"

KEYWORDS_JUDOL = [
    "slot", "gacor", "togel", "judol", "judi", "bet", "casino", "poker",
    "jackpot", "maxwin", "zeus", "pragmatic", "jp", "wd", "depo", "sbobet",
    "bandar", "agen", "hoki", "cuan", "angka", "4d", "88", "777", "99"
]

SUSPICIOUS_TLDS = {
    ".xyz", ".site", ".online", ".win", ".bet",
    ".top", ".vip", ".club", ".live", ".icu"
}

FEATURE_NAMES = [
    "panjang_url",
    "jumlah_angka",
    "jumlah_huruf",
    "jumlah_hyphen",
    "jumlah_titik",
    "rasio_angka",
    "entropi",
    "is_suspicious_tld",
    "jumlah_keyword"
]


def bersihkan_domain(teks):
    teks = str(teks).strip().lower()
    teks = re.sub(r"^https?://", "", teks)
    teks = re.sub(r"^www\.", "", teks)
    teks = teks.split("/")[0].split("?")[0].strip()
    return teks


def hitung_entropi(teks):
    if not teks:
        return 0.0
    counts = Counter(teks)
    panjang = len(teks)
    return -sum((c / panjang) * math.log2(c / panjang) for c in counts.values())


def ekstrak_fitur_url(url):
    # Mengambil domain intinya saja (contoh: google.com)
    url = bersihkan_domain(url)

    panjang_url = len(url)
    jumlah_angka = sum(c.isdigit() for c in url)
    jumlah_huruf = sum(c.isalpha() for c in url)
    jumlah_hyphen = url.count("-")
    jumlah_titik = url.count(".")
    rasio_angka = jumlah_angka / panjang_url if panjang_url > 0 else 0
    entropi = hitung_entropi(url)
    is_suspicious_tld = int(any(url.endswith(tld) for tld in SUSPICIOUS_TLDS))
    jumlah_keyword = sum(1 for kw in KEYWORDS_JUDOL if kw in url)

    fitur = [
        panjang_url,
        jumlah_angka,
        jumlah_huruf,
        jumlah_hyphen,
        jumlah_titik,
        rasio_angka,
        entropi,
        is_suspicious_tld,
        jumlah_keyword
    ]

    return pd.DataFrame([fitur], columns=FEATURE_NAMES)


if not MODEL_PATH.exists():
    raise FileNotFoundError(f"File model tidak ditemukan: {MODEL_PATH}")

model = joblib.load(MODEL_PATH)


def prediksi_url(url):
    fitur = ekstrak_fitur_url(url)
    hasil = int(model.predict(fitur)[0])
    probabilitas = model.predict_proba(fitur)[0]

    return {
        "label": hasil,
        "hasil": "Terindikasi Judi Online" if hasil == 1 else "Non-Judi Online",
        "probabilitas": {
            "non_judol": round(float(probabilitas[0]), 4),
            "judol": round(float(probabilitas[1]), 4)
        }
    }