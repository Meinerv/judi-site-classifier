from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    url: str = Field(min_length=1)


class PredictResponse(BaseModel):
    hasil: str
    label: int
    probabilitas: dict[str, float]
