# NotesDevOps — full DevOps cycle

Учебный проект: сервис заметок, проведённый через весь DevOps-путь —
от исходного кода до деплоя в Kubernetes с мониторингом.

## Что внутри

- Простой сервис заметок (Основная страничка + healthz)
- Dockerfile, docker-compose
- Kubernetes (minikube)
- Terraform — инфраструктура
- Ansible — конфигурация серверов
- Prometheus + Grafana — мониторинг

## Стек

| Слой | Технологии |
|---|---|
| Контейнеризация | Docker, Docker Compose |
| Оркестрация | Kubernetes (minikube) |
| IaC | Terraform |
| Configuration management | Ansible |
| Мониторинг | Prometheus, Grafana |

## Этапы

1. **Локально** — приложение запускается как есть
2. **Docker** — упаковано в образы
3. **Compose** — backend + frontend + db одной командой
4. **Kubernetes** — деплой в minikube, манифесты в `k8s/`
5. **Terraform** — поднятие инфраструктуры (`terraform/`)
6. **Ansible** — настройка серверов (`ansible/`)
7. **Monitoring** — Prometheus + Grafana

## Запуск

<по шагам, по папкам>

## Чему научился

<2-3 абзаца своими словами>

## Статус

Учебный проект. Сделан в рамках курса по DevOps, дорабатывается по мере интереса.
