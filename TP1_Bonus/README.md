# TP1 - Service WEB

Application  FastAPI pour renvoyer les headers sur l'endpoint `/ping` et retourner une réponse 404 pour toutes les autres routes.

## Structure

- `app.py` : l'API avec FastAPI.
- `run.py` : démarrage avec uvicorn.
- `requirements.txt` : dépendances Python.

## Endpoints

- `GET /ping` : renvoie les headers de la requête en JSON.
- `GET /stats` : renvoie les stats de l'instance de l'API :
    - nb_requests: The total number of requests received by the API instance.  
    - uptime: The duration since the API instance started.  
    - instance_id: The unique identifier of the API instance.  
- `GET|POST|PUT|DELETE|PATCH /{path}` : renvoie une réponse 404 pour toute autre route.

## Exécution

1. Installer les dépendances depuis `requirements.txt` :

```bash
pip install -r requirements.txt
```

2. Configuration de l'application 
```py
PING_LISTEN_PORT = 8000
```

3. Lancer l'application :

```bash
python run.py
```

4. Accéder à l'API :

- `http://127.0.0.1:8000/ping`
- `http://localhost:8080/stats`

4. Accéder à la doc de l'API :

- `http://127.0.0.1:8000/docs`
