from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
import importlib
import pkgutil
from pathlib import Path

app = FastAPI(title="Proyecto FastAPI Backend")

origins = [
    os.getenv("FRONTEND_ORIGIN", "http://localhost:5173"),
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ruta donde están los routers
ROUTES_PACKAGE = "app.api.v1.routes"

def include_routers_from_package(app: FastAPI, package: str):
    package_path = Path(__file__).parent / Path(*package.split("."))
    for _, module_name, is_pkg in pkgutil.iter_modules([str(package_path)]):
        if not is_pkg:
            full_module_name = f"{package}.{module_name}"
            module = importlib.import_module(full_module_name)
            router = getattr(module, "router", None)
            if router:
                prefix = f"/api/v1/{module_name}"
                app.include_router(router, prefix=prefix)
                print(f"Router incluido: {full_module_name} con prefijo {prefix}")

include_routers_from_package(app, ROUTES_PACKAGE)

@app.get("/")
async def root():
    return {"message": "Backend FastAPI funcionando correctamente"}