from app.db import Base

import os
import importlib

# Importar dinámicamente todos los módulos en esta carpeta (todos los archivos .py excepto __init__.py)
models_dir = os.path.dirname(__file__)
for filename in os.listdir(models_dir):
    if filename.endswith(".py") and filename != "__init__.py":
        module_name = f".{filename[:-3]}"
        importlib.import_module(module_name, package=__name__)