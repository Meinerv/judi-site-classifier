
import sys
from pathlib import Path

from app.services.model_client import ML_SERVICE_URL, predict_remote

if not ML_SERVICE_URL:
    # Pertahankan mode pengembangan lokal tanpa server model terpisah.
    project_root = Path(__file__).resolve().parents[4]
    sys.path.insert(0, str(project_root / "model" / "service"))
    from predictor import prediksi_url


def proses_scan(url):
    hasil = predict_remote(url) if ML_SERVICE_URL else prediksi_url(url)

    return {
        "url": url,
        "hasil": hasil["hasil"],
        "label": hasil["label"],
        "probabilitas": hasil["probabilitas"]
    }
