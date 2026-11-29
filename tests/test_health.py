"""/health reports whether patches run, and on which backend (TASK-5.39)."""

import importlib
import sys

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def health(tmp_path, monkeypatch):
    monkeypatch.setenv("ALLOWED_ORIGIN", "http://localhost")
    monkeypatch.setenv("CHAT_API_KEYS", "test-key")
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'api.db'}")
    monkeypatch.delitem(sys.modules, "main", raising=False)
    main = importlib.import_module("main")
    yield lambda: TestClient(main.app).get("/health").json()
    sys.modules.pop("main", None)


def test_patch_execution_is_off_by_default(health, monkeypatch):
    monkeypatch.delenv("PD_SANDBOX_BACKEND", raising=False)
    body = health()
    assert body["status"] == "ok"
    assert body["patch_execution"] == {"enabled": False, "backend": None}


def test_the_modal_backend_is_reported(health, monkeypatch):
    monkeypatch.setenv("PD_SANDBOX_BACKEND", "modal")
    assert health()["patch_execution"] == {"enabled": True, "backend": "modal"}
