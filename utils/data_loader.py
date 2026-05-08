"""
测试数据加载器

支持从 YAML / JSON 文件加载测试数据，用于数据驱动测试。
"""

import json
from pathlib import Path
from typing import Any

import yaml

from utils.logger import logger

# 数据文件目录
DATA_DIR = Path(__file__).resolve().parent.parent / "tests" / "data"


def load_yaml(filename: str) -> Any:
    """
    加载 YAML 格式的测试数据

    Args:
        filename: YAML 文件名（相对于 tests/data 目录）

    Returns:
        解析后的 Python 对象

    Raises:
        FileNotFoundError: 文件不存在
    """
    filepath = DATA_DIR / filename
    if not filepath.exists():
        raise FileNotFoundError(f"测试数据文件不存在: {filepath}")

    logger.debug(f"加载 YAML 数据: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_json(filename: str) -> Any:
    """
    加载 JSON 格式的测试数据

    Args:
        filename: JSON 文件名（相对于 tests/data 目录）

    Returns:
        解析后的 Python 对象

    Raises:
        FileNotFoundError: 文件不存在
    """
    filepath = DATA_DIR / filename
    if not filepath.exists():
        raise FileNotFoundError(f"测试数据文件不存在: {filepath}")

    logger.debug(f"加载 JSON 数据: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)
