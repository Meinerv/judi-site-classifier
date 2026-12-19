#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."

env_file=.env.example
if [[ -f .env ]]; then
    env_file=.env
fi

compose() {
    docker compose --env-file "$env_file" -f docker/docker-compose.yml "$@"
}

fail() {
    printf '%s\n' "$*" >&2
    exit 1
}

image_for() {
    local service=$1 images image
    images=$(compose config --images "$service")
    while IFS= read -r image; do
        if [[ ${image##*/} == "$service:"* ]]; then
            printf '%s\n' "$image"
            return
        fi
    done <<< "$images"
    fail "Image untuk $service tidak ditemukan di konfigurasi Compose."
}

load_cluster_config() {
    local settings setting
    settings=$(compose config --environment)
    while IFS= read -r setting; do
        case "$setting" in
            MINIKUBE_PROFILE=*) MINIKUBE_PROFILE=${setting#*=} ;;
            NAMESPACE=*) NAMESPACE=${setting#*=} ;;
            IMAGE_SOURCE=*) IMAGE_SOURCE=${setting#*=} ;;
            TIMEOUT_SECONDS=*) TIMEOUT_SECONDS=${setting#*=} ;;
            DATABASE_SECRET_FILE=*) DATABASE_SECRET_FILE=${setting#*=} ;;
        esac
    done <<< "$settings"

    MINIKUBE_PROFILE=${MINIKUBE_PROFILE:-minikube}
    NAMESPACE=${NAMESPACE:-judiguard}
    IMAGE_SOURCE=${IMAGE_SOURCE:-local}
    TIMEOUT_SECONDS=${TIMEOUT_SECONDS:-180}
    DATABASE_SECRET_FILE=${DATABASE_SECRET_FILE:-k8s/database/secret.yaml}
    [[ $TIMEOUT_SECONDS =~ ^[1-9][0-9]*$ ]] || fail 'TIMEOUT_SECONDS harus bilangan bulat positif.'
    timeout="${TIMEOUT_SECONDS}s"
}

kube() {
    minikube -p "$MINIKUBE_PROFILE" kubectl -- --context "$MINIKUBE_PROFILE" -n "$NAMESPACE" "$@"
}

deploy() {
    local model_image backend_image frontend_image image
    model_image=$(image_for ml-model-service)
    backend_image=$(image_for backend-api)
    frontend_image=$(image_for frontend-app)

    kube wait --for=condition=Ready "node/$MINIKUBE_PROFILE" --timeout="$timeout"
    case "$IMAGE_SOURCE" in
        local)
            for image in "$model_image" "$backend_image" "$frontend_image"; do
                docker image inspect "$image" >/dev/null || fail "Image $image belum dibuat. Jalankan make build."
            done
            for image in "$model_image" "$backend_image" "$frontend_image"; do
                minikube -p "$MINIKUBE_PROFILE" image load --daemon "$image"
            done
            ;;
        registry)
            [[ $frontend_image == */* ]] || fail 'Isi REGISTRY dengan namespace Docker Hub atau GHCR.'
            ;;
        *) fail 'IMAGE_SOURCE harus local atau registry.' ;;
    esac

    minikube -p "$MINIKUBE_PROFILE" addons enable metrics-server
    kube create namespace "$NAMESPACE" --dry-run=client -o yaml | kube apply -f -
    kube apply -f k8s/frontend/configmap.yaml -f k8s/backend/configmap.yaml \
        -f k8s/model/configmap.yaml -f "$DATABASE_SECRET_FILE"

    kube apply -f k8s/database/storage.yaml -f k8s/database/service.yaml -f k8s/database/deployment.yaml
    kube rollout status deployment/database --timeout="$timeout"
    deploy_app model ml-model-service "$model_image"
    deploy_app backend backend-api "$backend_image"
    deploy_app frontend frontend-app "$frontend_image"
    kube apply -f k8s/autoscaling/hpa.yaml
}

deploy_app() {
    local directory=$1 name=$2 image=$3 patch
    printf -v patch '{"spec":{"template":{"spec":{"containers":[{"name":"%s","image":"%s"}]}}}}' "$name" "$image"
    kube apply -f "k8s/$directory/service.yaml"
    # Render the manifest even when the selected image already matches its default.
    kube patch --local --type=strategic -f "k8s/$directory/deployment.yaml" -p "$patch" -o yaml | kube apply -f -
    kube rollout status "deployment/$name" --timeout="$timeout"
}

verify() {
    local name
    for name in database ml-model-service backend-api frontend-app; do
        kube rollout status "deployment/$name" --timeout="$timeout"
        kube wait --for=condition=Ready pod -l "app.kubernetes.io/name=$name" --timeout="$timeout"
    done
    kube get pods,services
    kube wait --for=condition=Available apiservice/v1beta1.metrics.k8s.io --timeout="$timeout"
    kube wait --for=condition=ScalingActive hpa/ml-model-service --timeout="$timeout"
    kube get hpa ml-model-service
    kube top pods
}

test_self_healing() {
    local selector='app.kubernetes.io/name=ml-model-service'
    local columns='{range .items[*]}{.metadata.name}{" "}{.metadata.uid}{" "}{.status.conditions[?(@.type=="Ready")].status}{"\n"}{end}'
    local before pods name uid ready original='' deadline

    kube rollout status deployment/ml-model-service --timeout="$timeout"
    before=$(kube get pods -l "$selector" -o "jsonpath=$columns")
    while read -r name uid ready; do
        if [[ $ready == True ]]; then
            original=$name
            break
        fi
    done <<< "$before"
    [[ -n $original ]] || fail 'Tidak ada pod model berstatus Ready untuk diuji.'

    kube delete pod "$original" --timeout="$timeout"
    deadline=$((SECONDS + TIMEOUT_SECONDS))
    while (( SECONDS < deadline )); do
        pods=$(kube get pods -l "$selector" -o "jsonpath=$columns")
        while read -r name uid ready; do
            if [[ $ready == True && $before != *" $uid "* ]]; then
                printf 'Self-healing berhasil: %s diganti oleh %s (Ready).\n' "$original" "$name"
                kube get pod "$name"
                return
            fi
        done <<< "$pods"
        sleep 2
    done
    kube get pods -l "$selector"
    fail 'Pod pengganti belum Ready sebelum batas waktu.'
}

case "${1:-}" in
    build) compose build ;;
    push)
        image=$(image_for frontend-app)
        [[ $image == */* ]] || fail 'Isi REGISTRY sebelum menjalankan make push.'
        compose push
        ;;
    deploy) load_cluster_config; deploy ;;
    verify) load_cluster_config; verify ;;
    test-self-healing) load_cluster_config; test_self_healing ;;
    *) fail 'Penggunaan: mlops/deploy.sh {build|push|deploy|verify|test-self-healing}' ;;
esac
