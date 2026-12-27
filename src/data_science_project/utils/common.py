import json
import os
from pathlib import Path
from typing import Any

import joblib
import yaml
from box import ConfigBox
from box.exceptions import BoxValueError
from ensure import ensure_annotations

from data_science_project import logger


@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """Read a YAML file and return its contents as a ConfigBox.

    Args:
        path_to_yaml (Path): Path to the YAML file.

    Raises:
        ValueError: If the YAML file is empty.
        FileNotFoundError: If the file does not exist.
        yaml.YAMLError: If the file contains invalid YAML.

    Returns:
        ConfigBox: File contents, with keys accessible as attributes.
    """

    try:
        with open(path_to_yaml) as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"yaml file: {path_to_yaml} loaded successfully")
            return ConfigBox(content)
    except BoxValueError as e:
        raise ValueError("yaml file is empty") from e


@ensure_annotations
def create_directories(path_to_directories: list, verbose=True):
    """Create each directory in a list, including any missing parents.

    Directories that already exist are left unchanged.

    Args:
        path_to_directories (list): Paths of the directories to create.
        verbose (bool, optional): Whether to log each directory. Defaults to True.
    """

    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        if verbose:
            logger.info(f"created directory at: {path}")


@ensure_annotations
def save_json(path: Path, data: dict):
    """save json data

    Args:
        path (Path): path to json file
        data (dict): data to be saved in json file
    """

    with open(path, "w") as f:
        json.dump(data, f, indent=4)

    logger.info(f"json file saved at: {path}")


@ensure_annotations
def load_json(path: Path) -> ConfigBox:
    """load json files data

    Args:
        path (Path): path to json file

    Returns:
        ConfigBox: data as class attributes instead of dict
    """

    with open(path) as f:
        content = json.load(f)

    logger.info(f"json file loaded successfully from: {path}")
    return ConfigBox(content)


@ensure_annotations
def save_bin(data: object, path: Path):
    """Save data to a binary file using joblib.

    Args:
        data (object): Object to save, such as a trained model.
        path (Path): Path of the binary file to create.
    """

    joblib.dump(value=data, filename=path)
    logger.info(f"binary file saved at: {path}")


def load_bin(path: Path) -> Any:
    """Load an object from a binary file using joblib.

    Args:
        path (Path): Path to the binary file.

    Returns:
        Any: Object stored in the file.
    """

    data = joblib.load(path)
    logger.info(f"binary file loaded from: {path}")
    return data
