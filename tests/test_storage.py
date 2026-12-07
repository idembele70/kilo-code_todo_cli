import json
import os
import tempfile
from pathlib import Path

import pytest

from todo_cli.storage.json_store import load_tasks, save_tasks


def test_load_tasks_fichier_absent_retourne_liste_vide():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        result = load_tasks(str(path))
        assert result == []


def test_load_tasks_fichier_corrompu_leve_erreur():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        path.write_text("{ invalid json", encoding="utf-8")
        with pytest.raises(ValueError, match=r"Fichier .* corrompu \(JSON invalide\)"):
            load_tasks(str(path))


def test_save_tasks_cree_fichier_et_rechargement_coherent():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        tasks = [{"id": 1, "title": "Test", "done": False, "created_at": "2024-01-01T00:00:00"}]
        save_tasks(str(path), tasks)
        assert path.exists()
        reloaded = load_tasks(str(path))
        assert reloaded == tasks