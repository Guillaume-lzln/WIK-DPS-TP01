from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/ping")
def ping(request: Request):
    return request.headers

@app.api_route("/{path_name:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
def not_found(path_name: str):
    return JSONResponse(
        status_code=404,
        content={}
    )
