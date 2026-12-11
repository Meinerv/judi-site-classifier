
import sys
from pathlib import Path

# Menambahkan root proyek ke Python path
PROJECT_ROOT = Path(__file__).resolve().parents[4]

MODEL_SERVICE_PATH = PROJECT_ROOT / "model" / "service"

sys.path.insert(0, str(MODEL_SERVICE_PATH))

from predictor import prediksi_url


def proses_scan(url):
    hasil = prediksi_url(url)

    return {
        "url": url,
        "hasil": hasil["hasil"],
        "label": hasil["label"],
        "probabilitas": hasil["probabilitas"]
    }
