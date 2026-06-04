import uvicorn

PING_LISTEN_PORT = 8080

uvicorn.run("app:app", host="0.0.0.0", port=PING_LISTEN_PORT)