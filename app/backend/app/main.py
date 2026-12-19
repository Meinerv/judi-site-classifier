from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.routes.scan import router as scan_router
from app.services.model_client import ModelServiceError, check_model_ready

app = FastAPI(
    title="JudiGuard API",
    description="API klasifikasi website terindikasi judi online",
    version="1.0.0"
)

# Konfigurasi komunikasi dengan frontend React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(scan_router)

@app.get("/")
def halaman_utama():
    return {
        "message": "Selamat datang di JudiGuard API",
        "status": "Backend berjalan"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "JudiGuard"
    }


@app.get("/ready")
def readiness_check():
    try:
        check_model_ready()
    except ModelServiceError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    return {"status": "ready", "application": "JudiGuard"}
