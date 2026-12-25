import json
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="[%(asctime)s]: %(message)s")
logger = logging.getLogger(__name__)

project_name = "data_science_project"

list_of_files = [
    ".github/workflows/.gitkeep",
    f"src/{project_name}/__init__.py",
    f"src/{project_name}/components/__init__.py",
    f"src/{project_name}/utils/__init__.py",
    f"src/{project_name}/utils/common.py",
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/config/configuration.py",
    f"src/{project_name}/pipeline/__init__.py",
    f"src/{project_name}/entity/__init__.py",
    f"src/{project_name}/entity/config_entity.py",
    f"src/{project_name}/constants/__init__.py",
    "config/config.yaml",
    "params.yaml",
    "schema.yaml",
    "main.py",
    "Dockerfile",
    "research/research.ipynb",
    "templates/index.html",
    "app.py",
]

EMPTY_NOTEBOOK = {"cells": [], "metadata": {}, "nbformat": 4, "nbformat_minor": 5}

for file in list_of_files:
    filepath = Path(file)
    filedir = filepath.parent

    if not filedir.exists():
        filedir.mkdir(parents=True)
        logger.info(f"Creating directory {filedir} for the file : {filepath.name}")

    if not filepath.exists():
        if filepath.suffix == ".ipynb":
            filepath.write_text(json.dumps(EMPTY_NOTEBOOK, indent=1) + "\n")
        else:
            filepath.touch()
        logger.info(f"Creating empty file: {filepath}")
    else:
        logger.info(f"{filepath} already exists")
