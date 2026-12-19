# Instalasi Lokal JudiGuard

## Prasyarat

- Docker Engine atau Docker Desktop dengan plugin Docker Compose. Pastikan `docker version` menampilkan bagian **Server** dan `docker compose version` berhasil.
- Bash dan GNU Make untuk target otomatis. Jika Make belum tersedia, jalankan `bash mlops/deploy.sh <target>`.
- `curl` untuk smoke test melalui terminal. Untuk Kubernetes, siapkan Minikube dan `kubectl` dengan versi yang kompatibel dengan cluster. [Dokumentasi driver Docker Minikube](https://minikube.sigs.k8s.io/docs/drivers/docker/)
- Pastikan `model/artifacts/model_judol_rf.pkl` tersedia dari checkout. Image model memakai scikit-learn 1.9.0 sesuai versi yang tersimpan di artefak.

## Jalankan Docker Compose

Jalankan perintah berikut dari root repositori. Pertahankan file `.env` lokal jika sudah ada.

```bash
test -f .env || cp .env.example .env
docker compose --env-file .env -f docker/docker-compose.yml config --quiet
docker compose --env-file .env -f docker/docker-compose.yml up --build --wait
docker compose --env-file .env -f docker/docker-compose.yml ps
```

Buka `http://localhost:8080` dan masukkan `example.com`. Halaman hasil menampilkan label dan probabilitas klasifikasi. Nginx meneruskan `/api/` ke FastAPI. Backend mengambil prediksi dari model melalui jaringan internal. Compose menjalankan ketiga layanan aplikasi. PostgreSQL tersedia pada deployment Kubernetes untuk integrasi database berikutnya.

## Verifikasi dan hentikan layanan

```bash
curl -fsS http://localhost:8080/api/health
curl -fsS http://localhost:8080/api/ready
curl -fsS http://localhost:8080/api/scan/ \
  -H 'Content-Type: application/json' -d '{"url":"example.com"}'
```

Endpoint kesehatan dan readiness mengembalikan HTTP 200. Respons prediksi berisi `url`, `hasil`, `label`, dan `probabilitas`. Jika port 8080 sedang dipakai, ubah `FRONTEND_PORT` di `.env` dan sesuaikan URL pengujian.

```bash
docker compose --env-file .env -f docker/docker-compose.yml logs --tail=100
docker compose --env-file .env -f docker/docker-compose.yml down
```

Lanjutkan ke [panduan deployment](deployment.md) untuk publikasi image dan pengujian Kubernetes.
