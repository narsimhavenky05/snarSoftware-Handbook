# Containers, CI/CD and infrastructure cheatsheet

## Containers
```sh
docker build -t demo:local .
docker run --rm -p 127.0.0.1:8080:8080 demo:local
docker ps
docker logs CONTAINER
docker inspect CONTAINER
```
Use non-root users, minimal trusted images, pinned dependencies, health checks and environment-specific config. Never bake tokens into build layers.
## Kubernetes concepts
Pod runs containers; Deployment reconciles replicas; Service provides stable discovery; Ingress/Gateway routes; ConfigMap stores non-secret config; Secret requires access control and encryption strategy; requests/limits guide scheduling and constraints. Readiness removes unready endpoints, liveness restarts failed process, startup protects slow startup.
## Pipeline
Checkout → lockfile install → lint/type → test → build → scan → publish artifact → stage → approval/gates → deploy → smoke and telemetry → rollback. Avoid untrusted PR workflows with write credentials.
## IaC
Plan → review changes → apply authorized environment → detect drift. Separate production state, restrict access, lock concurrent writes and test recovery.
