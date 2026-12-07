from typing import Annotated, Any

from fastapi import Body, FastAPI

from __version__ import __version__

app = FastAPI(
    title="Przykładowy Projekt FastAPI, do testów workflow na GitHub, domyślny branch --> dev.",
    description="Prosta testowa aplikacja z konfiguracją pyproject.toml",
    version=__version__,
)


@app.get("/")
def read_root():
    """Główny endpoint zwracający powitanie."""
    return {
        "message": "Witaj w  projekcie FastAPI!",
        "status": "sukces",
        "code": 200,
        "service": "pse",
    }


@app.get("/health")
def health():
    """Liveness probe for Compose, CI, and local smoke checks."""
    return {"status": "ok", "version": __version__, "service": "pse"}


@app.get("/version")
def version():
    """Return package version for smoke tests."""
    return {"version": __version__, "service": "pse"}


@app.post("/echo")
def echo(payload: Annotated[Any, Body()]) -> Any:
    """Return echo"""
    return payload