import os
from abc import ABC, abstractmethod
from datetime import datetime
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

# --------- Config ---------
INSTANCE_ID = os.environ.get("HOSTNAME")

app = FastAPI()
START_TIME = datetime.utcnow()


# --------- Class ---------
class CounterStore(ABC):
    @abstractmethod
    def increment(self) -> int:
        pass

    @abstractmethod
    def get_count(self) -> int:
        pass


class InMemoryCounterStore(CounterStore):
    def __init__(self):
        self._count = 0

    def increment(self) -> int:
        self._count += 1
        return self._count

    def get_count(self) -> int:
        return self._count

nb_request: CounterStore = InMemoryCounterStore()


# --------- API ENDPOINTS ---------
@app.get("/stats")
def stats():
    """Return statistics about the API instance.

    Returns:
        nb_requests: The total number of requests received by the API instance.
        uptime: The duration since the API instance started.
        instance_id: The unique identifier of the API instance.
    """
    nb_request.increment()
    uptime = datetime.utcnow() - START_TIME
    return {
        "nb_requests": nb_request.get_count(),
        "uptime": str(uptime),
        "instance_id": INSTANCE_ID
    }


@app.get("/ping")
def ping(request: Request):
    """Return requests headers.

    Args:
        request (Request): The HTTP request object.

    Returns:
        The headers of the HTTP request.
    """
    nb_request.increment()
    return {
        "headers": dict(request.headers),
        "instance_id": INSTANCE_ID
    }


@app.api_route("/{path_name:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
def not_found(path_name: str):
    """Return a 404 error for not found endpoints.

    Args:
        path_name (str): The path that was not found.

    Returns:
        status_code: 404
    """
    nb_request.increment()
    return JSONResponse(
        status_code=404,
        content={}
    )
