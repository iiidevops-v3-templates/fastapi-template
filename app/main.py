from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="FastAPI App")


class Health(BaseModel):
    status: str


class Greeting(BaseModel):
    message: str


@app.get("/health")
def health() -> Health:
    """The container's health check calls this."""
    return Health(status="ok")


@app.get("/hello")
def hello(name: Annotated[str, Query(min_length=1, max_length=50)] = "World") -> Greeting:
    """An example: replace it with your own endpoints."""
    return Greeting(message=f"Hello, {name}!")
