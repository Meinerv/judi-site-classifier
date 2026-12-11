from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.scan import router as scan_router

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
