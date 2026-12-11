
from pydantic import BaseModel, field_validator
from urllib.parse import urlparse


class ScanRequest(BaseModel):
    url: str

    @field_validator("url")
    @classmethod
    def validasi_url(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("URL tidak boleh kosong")

        if not value.startswith(("http://", "https://")):
            value = "https://" + value

        parsed = urlparse(value)

        if (
            parsed.scheme not in ["http", "https"]
            or not parsed.hostname
            or "." not in parsed.hostname
        ):
            raise ValueError("Format URL tidak valid")

        return value


class ScanResponse(BaseModel):
    url: str
    hasil: str
    label: int
    probabilitas: dict[str, float]
