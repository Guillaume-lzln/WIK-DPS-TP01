# TP2 - Service WEB Conteneurisé

Application FastAPI conteneurisée avec Docker pour renvoyer les headers sur l'endpoint `/ping` et retourner une réponse 404 pour toutes les autres routes.

## Structure

- `app.py` : l'API avec FastAPI.
- `run.py` : démarrage avec uvicorn.
- `Dockerfile` : image Docker de l'application.
- `requirements.txt` : dépendances Python.

## Endpoints

- `GET /ping` : renvoie les headers de la requête en JSON.
- `GET /stats` : renvoie les stats de l'instance de l'API :
    - nb_requests: The total number of requests received by the API instance.  
    - uptime: The duration since the API instance started.  
    - instance_id: The unique identifier of the API instance.  
- `GET|POST|PUT|DELETE|PATCH /{path}` : renvoie une réponse 404 pour toute autre route.

## Exécution avec Docker

1. Builder et lancer le conteneur :

```bash
docker build -t wik-dps-tp02
docker run -d -p 8080:8080 --name wik-dps-tp02 IMAGE_ID
```

2. Accéder à l'API :

- `http://localhost:8080/ping`
- `http://localhost:8080/stats`

3. Accéder à la doc interactive de l'API :

- `http://localhost:8080/docs`

