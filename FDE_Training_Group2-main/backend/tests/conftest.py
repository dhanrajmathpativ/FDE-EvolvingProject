from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from sdc.config import REPO_ROOT, Settings
from sdc.main import create_app
from sdc.services.desk import DeskService


@pytest.fixture
def data_dir() -> Path:
    return REPO_ROOT / "data"


@pytest.fixture
def client(data_dir: Path) -> TestClient:
    """A fresh app (and fresh in-memory desk) per test."""
    return TestClient(create_app(Settings(app_name="Test API", data_dir=data_dir)))


@pytest.fixture
def desk(data_dir: Path) -> DeskService:
    return DeskService.from_data_dir(data_dir)
