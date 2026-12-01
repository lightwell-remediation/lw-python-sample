"""Application entry point.

Bootstraps the FastAPI application and registers API routers.
"""

from fastapi import FastAPI

from lw_python_poc.api.greetings import router as greetings_router

app = FastAPI(title="Lightwell Python POC", version="0.1.0")
app.include_router(greetings_router)
