# JudiGuard — Sistem Klasifikasi Situs Judi Online Berbasis Machine Learning

JudiGuard merupakan aplikasi web berbasis Machine Learning yang digunakan untuk mengidentifikasi potensi situs judi online berdasarkan URL yang dimasukkan pengguna. Sistem menggunakan model Random Forest untuk melakukan klasifikasi dan menampilkan hasil prediksi beserta probabilitasnya.

Proyek ini dikembangkan sebagai implementasi konsep **Sistem Operasi**, khususnya pengelolaan proses, CPU, memori, I/O, containerization, dan orchestration menggunakan Docker serta Kubernetes.

---

## 1. Fitur Utama

- **URL Classification** — Mengidentifikasi URL yang berpotensi terindikasi sebagai situs judi online.
- **Machine Learning Prediction** — Menggunakan model Random Forest untuk menghasilkan prediksi.
- **Probability Score** — Menampilkan probabilitas hasil klasifikasi.
- **REST API** — Menghubungkan frontend dengan model melalui backend FastAPI.
- **Containerization** — Menjalankan aplikasi dalam container menggunakan Docker.
- **Container Orchestration** — Mengelola layanan menggunakan Kubernetes.
- **Auto Scaling** — Mengatur jumlah replika model berdasarkan penggunaan CPU.
- **Self-Healing** — Mengganti Pod yang mengalami kegagalan secara otomatis.

## 2. Teknologi yang Digunakan

| Komponen | Teknologi |
|---|---|
| Frontend | React.js, Vite |
| Backend | Python, FastAPI |
| Machine Learning | Random Forest, Scikit-learn |
| Web Server / Reverse Proxy | Nginx |
| Containerization | Docker |
| Multi-container Management | Docker Compose |
| Orchestration | Kubernetes |
| Local Kubernetes | Minikube |
| Resource Monitoring | Metrics Server |
| Version Control | Git, GitHub |

## 3. Arsitektur Sistem

Aplikasi terdiri dari tiga layanan utama yang dijalankan menggunakan container.

1. **Frontend:** Menyediakan antarmuka pengguna untuk memasukkan URL dan melihat hasil klasifikasi.
2. **Backend:** Menerima permintaan dari frontend, memvalidasi URL, dan menghubungkan permintaan dengan layanan Machine Learning.
3. **Machine Learning Model:** Memproses URL dan menghasilkan label klasifikasi beserta probabilitas prediksi.

Nginx digunakan sebagai reverse proxy untuk meneruskan permintaan API ke backend FastAPI.

Alur sistem:

```text
        USER
         |
         v
     FRONTEND
      (React)
         |
         v
       NGINX
         |
         v
      BACKEND
      (FastAPI)
         |
         v
    ML MODEL SERVICE
      (Random Forest)
         |
         v
   PREDICTION RESULT
         |
         v
    FRONTEND RESULT
```

## 4. Struktur Direktori

```text
JudiGuard/
│
├── app/
│   ├── backend/
│   │   └── app/
│   │       ├── routes/
│   │       ├── schemas/
│   │       └── services/
│   │
│   └── frontend/
│       ├── public/
│       └── src/
│           ├── assets/
│           ├── components/
│           ├── pages/
│           ├── services/
│           └── styles/
│
├── docker/
│   └── docker-compose.yml
│
├── k8s/
│   ├── autoscaling/
│   ├── backend/
│   ├── frontend/
│   └── model/
│
├── mlops/
│   ├── mlflow/
│   ├── monitoring/
│   └── versioning/
│
├── model/
│   ├── artifacts/
│   │   └── model_judol_rf.pkl
│   ├── service/
│   └── src/
│
├── docs/
│   ├── installation.md
│   └── deployment.md
│
├── .env.example
├── Makefile
└── README.md
```

## 5. Persiapan Lingkungan

Sebelum menjalankan aplikasi, pastikan perangkat telah memiliki:

- Docker Engine atau Docker Desktop.
- Docker Compose.
- Bash dan GNU Make.
- Git.
- curl.
- Minikube dan kubectl untuk deployment Kubernetes.

Pastikan Docker berjalan dengan baik melalui perintah:

```bash
docker version
docker compose version
```

Periksa apakah bagian Server pada output `docker version` sudah tersedia.

Pastikan juga file model berikut tersedia:

```text
model/artifacts/model_judol_rf.pkl
```

Model menggunakan Scikit-learn versi 1.9.0 sesuai versi yang digunakan ketika artefak model disimpan.

## 6. Tahapan Pengerjaan Proyek

### Tahap 1 — Persiapan Proyek

1. Membuat repository GitHub.
2. Menyiapkan struktur direktori frontend, backend, model, Docker, dan Kubernetes.
3. Menyiapkan environment pengembangan.
4. Memastikan seluruh dependensi yang diperlukan tersedia.

### Tahap 2 — Pengembangan Machine Learning

1. Menyiapkan dataset untuk klasifikasi URL.
2. Melakukan preprocessing data.
3. Melatih model klasifikasi Random Forest.
4. Melakukan evaluasi performa model.
5. Menyimpan model dalam format `.pkl`.
6. Menyiapkan layanan model agar dapat menerima permintaan prediksi.

### Tahap 3 — Pengembangan Backend

1. Membuat REST API menggunakan FastAPI.
2. Membuat endpoint untuk menerima URL.
3. Menghubungkan backend dengan layanan Machine Learning.
4. Mengembalikan hasil klasifikasi dan probabilitas dalam format JSON.
5. Melakukan pengujian endpoint menggunakan curl.

### Tahap 4 — Pengembangan Frontend

1. Membuat antarmuka menggunakan React.js dan Vite.
2. Membuat halaman utama untuk memasukkan URL.
3. Menghubungkan frontend dengan backend melalui API.
4. Menampilkan hasil klasifikasi dan probabilitas prediksi.
5. Melakukan pengujian integrasi frontend dan backend.

### Tahap 5 — Containerization dengan Docker

1. Membuat Dockerfile untuk masing-masing layanan.
2. Mengatur komunikasi antarlayanan.
3. Membuat konfigurasi Docker Compose.
4. Mengatur Nginx sebagai reverse proxy.
5. Menjalankan seluruh layanan dalam container.
6. Memastikan aplikasi dapat diakses melalui localhost.

### Tahap 6 — Orchestration dengan Kubernetes

1. Menyiapkan cluster Kubernetes menggunakan Minikube.
2. Membuat konfigurasi Deployment dan Service untuk setiap layanan.
3. Mengatur namespace aplikasi.
4. Menerapkan konfigurasi menggunakan kubectl.
5. Memastikan seluruh Pod berjalan dalam kondisi Ready.
6. Mengakses aplikasi melalui Minikube Service atau Port Forwarding.

### Tahap 7 — Pengujian dan Monitoring

1. Menguji endpoint kesehatan dan readiness.
2. Memantau penggunaan CPU dan memori setiap Pod.
3. Mengaktifkan Metrics Server.
4. Menguji Horizontal Pod Autoscaler (HPA).
5. Melakukan pengujian self-healing dengan menghapus salah satu Pod.
6. Memastikan Kubernetes dapat membuat Pod pengganti secara otomatis.

## 7. Cara Menjalankan Aplikasi Secara Lokal

Jalankan perintah berikut dari root repository.

**1. Siapkan file environment**

```bash
test -f .env || cp .env.example .env
```

**2. Validasi konfigurasi Docker Compose**

```bash
docker compose --env-file .env -f docker/docker-compose.yml config --quiet
```

**3. Build dan jalankan aplikasi**

```bash
docker compose --env-file .env -f docker/docker-compose.yml up --build --wait
```

**4. Periksa status container**

```bash
docker compose --env-file .env -f docker/docker-compose.yml ps
```

**5. Akses aplikasi**

Buka browser dan kunjungi:

```text
http://localhost:8080
```

Masukkan URL yang ingin diperiksa, misalnya:

```text
example.com
instagram.com
youtube.com
```

### Pengujian API

Periksa endpoint kesehatan:

```bash
curl -fsS http://localhost:8080/api/health
```

Periksa endpoint readiness:

```bash
curl -fsS http://localhost:8080/api/ready
```

Uji klasifikasi URL:

```bash
curl -fsS http://localhost:8080/api/scan/ 
  -H 'Content-Type: application/json' 
  -d '{"url":"example.com"}'
```

Respons prediksi berisi informasi URL, hasil klasifikasi, label, dan probabilitas.

### Menghentikan Aplikasi

Untuk melihat log container:

```bash
docker compose --env-file .env -f docker/docker-compose.yml logs --tail=100
```

Untuk menghentikan seluruh layanan:

```bash
docker compose --env-file .env -f docker/docker-compose.yml down
```

## 8. Deployment Menggunakan Kubernetes

### 8.1 Persiapan Cluster

Pastikan Docker Desktop sudah berjalan.

Siapkan file environment:

```bash
test -f .env || cp .env.example .env
```

Jalankan Minikube:

```bash
minikube start --driver=docker --cpus=2 --memory=3072
```

Aktifkan Metrics Server:

```bash
minikube addons enable metrics-server
```

### 8.2 Build Image

Untuk menggunakan image lokal:

```bash
make build VERSION=v1.0.0
```

Jika menggunakan Docker Hub atau GHCR, atur registry dan lakukan autentikasi terlebih dahulu.

Contoh Docker Hub:

```bash
docker login
export REGISTRY=docker.io/nama-akun
```

Build dan push image:

```bash
export VERSION=v1.0.0
make build
make push
export IMAGE_SOURCE=registry
```

### 8.3 Deploy Aplikasi

Jalankan perintah:

```bash
make deploy VERSION=v1.0.0
```

Verifikasi deployment:

```bash
make verify
```

Akses aplikasi:

```bash
minikube service frontend-app -n judiguard --url
```

Alternatif menggunakan port forwarding:

```bash
kubectl --context minikube -n judiguard 
  port-forward service/frontend-app 8080:80
```

Kemudian buka `http://127.0.0.1:8080`.

## 9. Monitoring dan Pengujian Sistem Operasi

Pengujian dilakukan untuk mengamati bagaimana sistem mengelola resource ketika aplikasi dijalankan dalam lingkungan container dan Kubernetes.

### 9.1 CPU Management

Mengamati penggunaan CPU setiap Pod:

```bash
kubectl --context minikube -n judiguard top pods
```

Pengujian berkaitan dengan CPU request, CPU limit, dan mekanisme throttling pada container.

### 9.2 Memory Management

Mengamati penggunaan memori setiap Pod:

```bash
kubectl --context minikube -n judiguard top pods
```

Pengujian berkaitan dengan alokasi memori, memory request, memory limit, serta mekanisme OOM Killer ketika container melewati batas memori.

### 9.3 Horizontal Pod Autoscaler

Memantau proses autoscaling:

```bash
kubectl --context minikube -n judiguard 
  get hpa ml-model-service --watch
```

Konfigurasi HPA pada layanan model:

- Minimum replika: 1.
- Maksimum replika: 4.
- Target penggunaan CPU: 65% dari CPU request.
- CPU request: 250m.
- Memory request: 256Mi.
- CPU limit: 500m.
- Memory limit: 512Mi.

### 9.4 Self-Healing

Jalankan pengujian self-healing:

```bash
make test-self-healing
```

Pengujian dilakukan dengan menghapus salah satu Pod model yang berstatus Ready. Kubernetes kemudian diharapkan membuat Pod pengganti hingga kembali Ready.

Setelah pengujian, lakukan verifikasi:

```bash
make verify
```

## 10. Dokumentasi Tambahan

Panduan lebih lengkap mengenai instalasi dan deployment tersedia pada direktori `docs/`.

- [Panduan Instalasi Lokal](docs/installation.md)
- [Panduan Deployment Kubernetes](docs/deployment.md)

## 11. Catatan

- Pastikan Docker Desktop berjalan sebelum menjalankan Docker Compose maupun Minikube dengan driver Docker.
- Jalankan perintah dari root repository.
- Pertahankan file `.env` lokal dan jangan mengunggah informasi rahasia ke GitHub.
- Gunakan versi image yang konsisten antara proses build, push, dan deployment.
- Tunggu hingga seluruh Pod berstatus Ready sebelum melakukan pengujian.
- Penggunaan resource dapat berbeda bergantung pada spesifikasi perangkat dan beban aplikasi.

---

**JudiGuard — Machine Learning Based Online Gambling Website Classification System.**
