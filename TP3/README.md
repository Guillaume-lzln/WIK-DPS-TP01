# TP3 - Service WEB Scalable avec Reverse-Proxy

Application FastAPI scalable avec Docker Compose utilisant un reverse-proxy Nginx pour distribuer les requêtes entre 4 répliques du service.

## Structure

- `app.py` : l'API avec FastAPI.
- `run.py` : démarrage avec uvicorn sur le port 8080.
- `Dockerfile` : image Docker de l'application.
- `docker-compose.yml` : orchestration avec 4 répliques et reverse-proxy Nginx.
- `nginx.conf` : configuration du reverse-proxy avec load balancing.
- `requirements.txt` : dépendances Python.

## Endpoints

- `GET /ping` : renvoie les headers de la requête en JSON.
- `GET /stats` : renvoie les stats de l'instance de l'API :
    - nb_requests: The total number of requests received by the API instance.  
    - uptime: The duration since the API instance started.  
    - instance_id: The unique identifier of the API instance.  
- `GET|POST|PUT|DELETE|PATCH /{path}` : renvoie une réponse 404 pour toute autre route.

## Architecture

```
Hôte (localhost:8080)
  ↓
Reverse-proxy Nginx (port 8080)
  ↓ (least_conn load balancing)
  ├→ app-1:8080
  ├→ app-2:8080
  ├→ app-3:8080
  └→ app-4:8080
```

## Exécution avec Docker

1. Builder et lancer les conteneurs :

```bash
docker compose up -d --build
```

2. Accéder à l'API via le proxy :

- `http://localhost:8080/ping`
- `http://localhost:8080/stats`

3. Accéder à la doc interactive de l'API :

- `http://localhost:8080/docs`