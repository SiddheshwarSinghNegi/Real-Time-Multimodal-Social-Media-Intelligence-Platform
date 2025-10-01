# Real-Time Multimodal Social Media Intelligence Platform

A production-style, cloud-native project for **real-time ingestion** and **multimodal AI** (text/audio/image/video) with **FastAPI + Flask** services, **Kafka + Flink** streaming, **Redis + DynamoDB**, an **Angular** dashboard, and full **observability** (Prometheus, Grafana, OpenTelemetry, ELK).

> Local demo uses Docker Compose; cloud deployment targets Kubernetes/ArgoCD. OAuth2/JWT (Keycloak) middleware included in the API; dev mode allows anonymous (`ALLOW_ANON=true`).

## Architecture (Mermaid)
```mermaid
flowchart LR
  subgraph Frontend
    NG[Angular Dashboard]
  end
  subgraph Backend
    API[FastAPI Core API] --> REDIS[(Redis)]
    API --> DDB[(DynamoDB)]
    TRENDS[Flask Trend Svc] --> API
    MODEL[FastAPI Model Svc] --> API
  end
  subgraph Streaming
    K[Kafka] <--> FLINK[Flink Jobs]
  end
  subgraph Vector
    PC[Pinecone]
  end
  subgraph Observability
    PROM[Prometheus] --> GRAF[Grafana]
    OTEL[OpenTelemetry]
    ELK[Elasticsearch+Kibana]
  end
  NG <-- REST/GraphQL --> API
  API --> K
  FLINK --> DDB
  FLINK --> S3[(S3)]
  MODEL --> PC
```

## Quick Start (Local)
```bash
cp .env.example .env
docker compose -f infrastructure/docker-compose.yml up -d

# Frontend:   http://localhost:4200
# FastAPI:    http://localhost:8000/docs
# Flask:      http://localhost:8001/health
# Model API:  http://localhost:8002/health
# Prometheus: http://localhost:9090
# Grafana:    http://localhost:3000 (admin/admin)
# Keycloak:   http://localhost:8089 (admin/admin)
```

## Sample API Calls
```bash
curl -X POST http://localhost:8000/api/v1/ingest/event \
  -H "content-type: application/json" \
  -d '{"user_id":"u1","content":"This is awesome!","media_type":"text"}'

curl -X POST http://localhost:8000/api/v1/predict/text \
  -H "content-type: application/json" \
  -d '{"text":"Great product 👍"}'
```
