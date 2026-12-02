import os
import re
import glob
import math
from collections import Counter
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)

# Lokasi folder tempat file Random_Forest.py berada
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# ==========================================
# TAHAP 1: BERSIHKAN & GABUNGKAN DATASET
# ==========================================
def bersihkan_domain(teks):
    if not isinstance(teks, str):
        return ""
    teks = teks.strip().lower()
    if teks.startswith("#") or teks.startswith("!") or teks == "":
        return ""
    if "," in teks:
        teks = teks.split(",")[-1].strip()
    teks = re.sub(r"^(0\.0\.0\.0|127\.0\.0\.1)\s+", "", teks)
    teks = teks.replace("||", "").replace("^", "")
    teks = re.sub(r"^https?://", "", teks)
    teks = re.sub(r"^www\.", "", teks)
    teks = teks.split("/")[0].strip()

    if "." in teks and " " not in teks and len(teks) > 3:
        return teks
    return ""

# Otomatis cari domains.txt, judol-guard.txt, dan top-1m.csv di seluruh folder & subfolder
file_judol_list = (
    glob.glob("**/domains.txt", recursive=True)
    + glob.glob("**/judol-guard.txt", recursive=True)
)
file_aman_list = glob.glob("**/top-1m.csv", recursive=True)

judol_set = set()
for filepath in file_judol_list:
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            domain = bersihkan_domain(line)
            if domain:
                judol_set.add(domain)
    print(f"[OK] Membaca {filepath} -> Total unik judol: {len(judol_set)}")

df_judol = pd.DataFrame(list(judol_set), columns=["url"])
df_judol["label"] = 1

aman_list = []
if file_aman_list:
    FILE_AMAN = file_aman_list[0]
    df_raw_aman = pd.read_csv(FILE_AMAN, header=None, names=["rank", "url"])
    for raw_url in df_raw_aman["url"]:
        domain = bersihkan_domain(str(raw_url))
        if domain and domain not in judol_set:
            aman_list.append(domain)
        if len(aman_list) >= len(df_judol):
            break
    print(f"[OK] Membaca {FILE_AMAN} -> Berhasil mengambil {len(aman_list)} domain aman.")
else:
    print("[ERROR] File top-1m.csv tidak ditemukan di folder maupun subfolder!")
    exit()

df_aman = pd.DataFrame(aman_list, columns=["url"])
df_aman["label"] = 0

df_clean = pd.concat([df_judol, df_aman], ignore_index=True)
df_clean.drop_duplicates(subset=["url"], inplace=True)
df_clean.dropna(inplace=True)
df_clean = df_clean.sample(frac=1, random_state=42).reset_index(drop=True)

output_csv = os.path.join(SCRIPT_DIR, "dataset_judol_clean.csv")
df_clean.to_csv(output_csv, index=False)
print(f"\n[SAVED] {output_csv} ({len(df_clean)} baris)")

# ==========================================
# TAHAP 2: EKSTRAKSI FITUR URL
# ==========================================
KEYWORDS_JUDOL = [
    "slot", "gacor", "togel", "judol", "judi", "bet", "casino", "poker",
    "jackpot", "maxwin", "zeus", "pragmatic", "jp", "wd", "depo", "sbobet",
    "bandar", "agen", "hoki", "cuan", "angka", "4d", "88", "777", "99"
]
SUSPICIOUS_TLDS = {".xyz", ".site", ".online", ".win", ".bet", ".top", ".vip", ".club", ".live", ".icu"}

def hitung_entropi(teks):
    if not teks:
        return 0.0
    counts = Counter(teks)
    panjang = len(teks)
    return -sum((c / panjang) * math.log2(c / panjang) for c in counts.values())

def ekstrak_fitur_url(url):
    url = str(url).lower()
    panjang_url = len(url)
    jumlah_angka = sum(c.isdigit() for c in url)
    jumlah_huruf = sum(c.isalpha() for c in url)
    jumlah_hyphen = url.count("-")
    jumlah_titik = url.count(".")
    rasio_angka = jumlah_angka / panjang_url if panjang_url > 0 else 0
    entropi = hitung_entropi(url)
    is_suspicious_tld = int(any(url.endswith(tld) for tld in SUSPICIOUS_TLDS))
    jumlah_keyword = sum(1 for kw in KEYWORDS_JUDOL if kw in url)
    return pd.Series([
        panjang_url, jumlah_angka, jumlah_huruf, jumlah_hyphen,
        jumlah_titik, rasio_angka, entropi, is_suspicious_tld, jumlah_keyword
    ])

FEATURE_NAMES = [
    "panjang_url", "jumlah_angka", "jumlah_huruf", "jumlah_hyphen",
    "jumlah_titik", "rasio_angka", "entropi", "is_suspicious_tld", "jumlah_keyword"
]

print("\nMengekstrak fitur URL...")
X = df_clean["url"].apply(ekstrak_fitur_url)
X.columns = FEATURE_NAMES
y = df_clean["label"]

# ==========================================
# TAHAP 3: TRAINING SKLEARN RANDOM FOREST
# ==========================================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Melatih model Random Forest (sklearn)...")
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=15,
    random_state=42,
    n_jobs=-1
)
model.fit(X_train, y_train)

# ==========================================
# TAHAP 4: EVALUASI & SIMPAN .PKL
# ==========================================
y_pred = model.predict(X_test)

print("\n=== HASIL EVALUASI MODEL ===")
print(f"Accuracy  : {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision : {precision_score(y_test, y_pred):.4f}")
print(f"Recall    : {recall_score(y_test, y_pred):.4f}")
print(f"F1-Score  : {f1_score(y_test, y_pred):.4f}")
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Non-Judol (0)", "Judol (1)"]))

output_pkl = os.path.join(SCRIPT_DIR, "model_judol_rf.pkl")
joblib.dump(model, output_pkl)
print(f"[SAVED] Model berhasil disimpan ke '{output_pkl}'!")