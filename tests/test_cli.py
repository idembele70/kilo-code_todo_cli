import tempfile
from pathlib import Path
import sys
import os
from io import StringIO

import pytest

from todo_cli.cli.main import main


def run_cli(args, path):
    """Helper to run CLI with captured stdout/stderr."""
    old_stdout = sys.stdout
    old_stderr = sys.stderr
    old_env = os.environ.get("TODO_FILE")
    sys.stdout = StringIO()
    sys.stderr = StringIO()
    os.environ["TODO_FILE"] = str(path)
    try:
        exit_code = main(args)
        stdout = sys.stdout.getvalue()
        stderr = sys.stderr.getvalue()
    finally:
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        if old_env is not None:
            os.environ["TODO_FILE"] = old_env
        else:
            os.environ.pop("TODO_FILE", None)
    return exit_code, stdout, stderr


def test_cli_add_affiche_confirmation():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        exit_code, stdout, stderr = run_cli(["add", "Tâche valide"], path)
        assert exit_code == 0
        assert "Tâche ajoutée : 1 | [ ] Tâche valide" in stdout
        assert stderr == ""


def test_cli_list_affiche_les_taches():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        run_cli(["add", "Tâche un"], path)
        run_cli(["add", "Tâche deux"], path)
        exit_code, stdout, stderr = run_cli(["list"], path)
        assert exit_code == 0
        assert "1 | [ ] Tâche un" in stdout
        assert "2 | [ ] Tâche deux" in stdout
        assert stderr == ""


def test_cli_done_marque_tache_terminee():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        run_cli(["add", "Tâche à faire"], path)
        exit_code, stdout, stderr = run_cli(["done", "1"], path)
        assert exit_code == 0
        assert "Tâche 1 | [x] Tâche à faire" in stdout
        assert stderr == ""

        # Vérifier que le toggle fonctionne (done -> not done)
        exit_code, stdout, stderr = run_cli(["done", "1"], path)
        assert exit_code == 0
        assert "Tâche 1 | [ ] Tâche à faire" in stdout


def test_cli_delete_supprime_tache():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        run_cli(["add", "Tâche à supprimer"], path)
        exit_code, stdout, stderr = run_cli(["delete", "1"], path)
        assert exit_code == 0
        assert "Tâche 1 supprimée : Tâche à supprimer" in stdout
        assert stderr == ""

        # Vérifier que la liste est vide
        exit_code, stdout, stderr = run_cli(["list"], path)
        assert exit_code == 0
        assert "Aucune tâche." in stdout


def test_cli_done_id_inexistant_code_sortie_1():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        exit_code, stdout, stderr = run_cli(["done", "999"], path)
        assert exit_code == 1
        assert "Tâche N°999 introuvable" in stderr
        assert stdout == ""


def test_cli_delete_id_inexistant_code_sortie_1():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        exit_code, stdout, stderr = run_cli(["delete", "999"], path)
        assert exit_code == 1
        assert "Tâche N°999 introuvable" in stderr
        assert stdout == ""