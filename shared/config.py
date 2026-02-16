"""Load env and optional YAML config for services."""
import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

# Load .env from repo root when running from any service
_root = Path(__file__).resolve().parents[1]
load_dotenv(_root / ".env")


def get_env(key: str, default: str = "") -> str:
    return os.environ.get(key, default)


def get_env_int(key: str, default: int = 0) -> int:
    try:
        return int(os.environ.get(key, str(default)))
    except ValueError:
        return default
