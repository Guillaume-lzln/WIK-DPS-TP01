# TP1 - Service WEB

Application  FastAPI pour renvoyer les headers sur l'endpoint `/ping` et retourner une réponse 404 pour toutes les autres routes.

## Structure

- `app.py` : l'API avec FastAPI.
- `run.py` : démarrage avec uvicorn.

## Endpoints

- `GET /ping` : renvoie les headers de la requête en JSON.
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
