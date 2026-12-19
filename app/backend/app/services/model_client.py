import json
import os
from urllib.error import URLError
from urllib.request import Request, urlopen

ML_SERVICE_URL = os.getenv("ML_SERVICE_URL", "").rstrip("/")


class ModelServiceError(RuntimeError):
    pass


def check_model_ready():
    if ML_SERVICE_URL:
        try:
            with urlopen(f"{ML_SERVICE_URL}/ready", timeout=2) as response:
                if response.status != 200:
                    raise ModelServiceError("Layanan model belum siap.")
        except (OSError, URLError) as error:
            raise ModelServiceError("Layanan model belum siap.") from error


def predict_remote(url):
    request = Request(
        f"{ML_SERVICE_URL}/predict",
        data=json.dumps({"url": url}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=10) as response:
            return json.load(response)
    except (OSError, URLError, ValueError) as error:
        raise ModelServiceError("Layanan model gagal memberikan prediksi.") from error
