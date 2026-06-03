import uvicorn

PING_LISTEN_PORT = 8000

uvicorn.run("app:app", host="127.0.0.1", port=PING_LISTEN_PORT)