
from fastapi import APIRouter, HTTPException
from app.schemas.scan import ScanRequest, ScanResponse
from app.services.scan_service import proses_scan

router = APIRouter(
    prefix="/scan",
    tags=["URL Classification"]
)


@router.post("/", response_model=ScanResponse)
def periksa_url(request: ScanRequest):
    try:
        hasil = proses_scan(request.url)
        return hasil

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Gagal melakukan klasifikasi: {str(error)}"
        )
