from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="Sample Custom API",
    version="1.0.0",
    docs_url="/"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


from applications.controllers.test import test_router
app.include_router(test_router, prefix="/api", tags=["test"])

from applications.controllers.health import health_router
app.include_router(health_router, prefix="/api", tags=["health"])

from applications.controllers.employee import employee_router
app.include_router(employee_router, prefix="/api", tags=["employee"])