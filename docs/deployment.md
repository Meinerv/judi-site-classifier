# Deployment JudiGuard ke Minikube

## 1. Siapkan cluster

Jalankan dari root repositori dengan Docker aktif. Untuk profil baru, alokasikan minimal dua CPU dan sekitar 3 GiB RAM sebagai titik awal pengujian. Script memakai `kubectl` yang disediakan Minikube agar versinya sesuai dengan cluster. Variabel dari shell atau argumen `make` mengesampingkan nilai `.env`.

```bash
test -f .env || cp .env.example .env
minikube start --driver=docker --cpus=2 --memory=3072
minikube addons enable metrics-server
```

Untuk profil lain, atur `MINIKUBE_PROFILE` di `.env` atau melalui shell. Namespace bawaan aplikasi adalah `judiguard`. [Driver Docker Minikube](https://minikube.sigs.k8s.io/docs/drivers/docker/)

## 2. Build image dan pilih sumbernya

**Image lokal.** Jalankan `make build VERSION=v1.0.0`. Saat `IMAGE_SOURCE=local`, script deploy memuat tiga image dari Docker host ke runtime Minikube. [Panduan pemuatan image Minikube](https://minikube.sigs.k8s.io/docs/commands/image/)

**Docker Hub.** Isi `REGISTRY` dengan namespace Docker Hub milik Anda. Untuk GHCR, gunakan `ghcr.io/<pemilik>` dengan nama pemilik huruf kecil. Sebagai contoh, pilih salah satu pasangan perintah login dan pengaturan berikut.

```bash
# Docker Hub
docker login
export REGISTRY=docker.io/nama-akun

# GHCR (GHCR_TOKEN sudah tersedia di environment)
printf '%s' "$GHCR_TOKEN" | docker login ghcr.io -u nama-akun --password-stdin
export REGISTRY=ghcr.io/nama-akun
```

```bash
export VERSION=v1.0.0
make build
make push
export IMAGE_SOURCE=registry
```

Gunakan tag versi yang sama untuk build, push, dan deploy. Naikkan tag ketika isi image berubah agar Kubernetes membuat rollout baru. Untuk `IMAGE_SOURCE=registry`, pastikan image dapat ditarik oleh cluster. Image privat memerlukan `imagePullSecrets` pada Pod atau ServiceAccount di namespace tujuan. Workflow **Build and publish images** di GitHub Actions juga bisa dipicu manual dengan opsi publikasi ke GHCR.

## 3. Deploy dan akses aplikasi

```bash
make deploy VERSION=v1.0.0
make verify
minikube service frontend-app -n judiguard --url
```

Script menunggu rollout database, model, backend, lalu frontend sebelum menerapkan HPA. Secret PostgreSQL bawaan berisi nilai contoh yang dikodekan dengan base64. Untuk memasok Secret sendiri, set `DATABASE_SECRET_FILE` ke manifest `database-config` di luar repositori. PostgreSQL membaca kredensial inisialisasi saat membuat data di PVC. Untuk merotasi kredensial pada PVC yang sudah berisi data, ubah akun di PostgreSQL dan sesuaikan Secret.

Atur konfigurasi container Kubernetes di ConfigMap masing-masing layanan. Jika hanya ConfigMap yang berubah, jalankan `kubectl --context minikube -n judiguard rollout restart deployment/<nama-deployment>` agar pod baru membaca variabel environment terbaru.

Perintah `minikube service` mencetak URL frontend. Biarkan prosesnya berjalan bila Minikube membuka tunnel. Alternatifnya, jalankan perintah berikut di satu terminal dan akses `http://127.0.0.1:8080` dari terminal lain.

```bash
kubectl --context minikube -n judiguard port-forward service/frontend-app 8080:80
```

```bash
curl -fsS http://127.0.0.1:8080/api/ready
curl -fsS http://127.0.0.1:8080/api/scan/ \
  -H 'Content-Type: application/json' -d '{"url":"example.com"}'
```

Untuk percobaan manual, muat image lokal dengan tag bawaan `v1.0.0`, lalu gunakan `-R` agar `kubectl` membaca subfolder. Gunakan nama profil yang sama untuk Minikube dan konteks `kubectl`. [Referensi kubectl apply](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_apply/)

```bash
for service in ml-model-service backend-api frontend-app; do
  minikube image load --daemon "$service:v1.0.0"
done
kubectl --context minikube create namespace judiguard --dry-run=client -o yaml \
  | kubectl --context minikube apply -f -
kubectl --context minikube -n judiguard apply -R -f k8s/
make verify
```

## 4. Verifikasi probe dan HPA

`make verify` memeriksa rollout, kondisi `Ready` tiap pod, Metrics API, dan kondisi `ScalingActive` pada HPA. HPA mengatur 1–4 replika model dengan target CPU 65% dari request `250m`. Request memori model adalah `256Mi`, dengan limit `500m` CPU dan `512Mi` memori. Tunggu hingga metrics-server mempunyai sampel CPU. [Referensi Metrics API Kubernetes](https://kubernetes.io/docs/tasks/debug/debug-cluster/resource-metrics-pipeline/)

```bash
kubectl --context minikube -n judiguard get hpa ml-model-service --watch
kubectl --context minikube -n judiguard top pods
```

Contoh baris HPA saat idle. Nilai CPU aktual bergantung pada beban.

```text
NAME               REFERENCE                     TARGETS       MINPODS   MAXPODS   REPLICAS
ml-model-service   Deployment/ml-model-service   cpu: 2%/65%   1         4         1
```

## 5. Uji self-healing

Jalankan pada cluster Minikube pengujian. Script menghapus satu pod model yang `Ready`, lalu menunggu pod dengan UID baru siap menerima request. Selama penggantian pod dengan satu replika, backend dapat berstatus belum siap sampai model kembali.

```bash
make test-self-healing
```

Keluaran menampilkan pod lama yang dihapus dan pod pengganti yang siap.

```text
pod "ml-model-service-7d5dfb4564-qrjz2" deleted
Self-healing berhasil: ml-model-service-7d5dfb4564-qrjz2 diganti oleh ml-model-service-7d5dfb4564-2cmhb (Ready).
```

Ulangi `make verify` dan permintaan `/api/scan/` untuk mengecek layanan setelah pemulihan.

## Diagnosis node yang belum siap

Jika `make deploy` berhenti menunggu kondisi `Ready`, periksa `kubectl --context minikube get nodes` dan `minikube logs`. Pada WSL, pesan `fsnotify watcher init: too many open files` di log `kube-proxy` dapat menandakan batas instance inotify tercapai. Periksa batasnya dengan `sysctl fs.inotify.max_user_instances` dan selesaikan masalah di host sebelum mengulangi deployment.
