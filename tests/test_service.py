import tempfile
from pathlib import Path

import pytest

from todo_cli.service.todo import (
    add_task,
    list_tasks,
    mark_done,
    delete_task,
    clear_tasks,
)


def test_add_task_genere_id_auto_increment():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        t1 = add_task(str(path), "Tâche un")
        t2 = add_task(str(path), "Tâche deux")
        t3 = add_task(str(path), "Tâche trois")
        assert t1["id"] == 1
        assert t2["id"] == 2
        assert t3["id"] == 3


def test_add_task_titre_vide_rejete():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        with pytest.raises(ValueError, match=r"Titre invalide : le titre ne peut pas être vide"):
            add_task(str(path), "")
        with pytest.raises(ValueError, match=r"Titre invalide : le titre ne peut pas être vide"):
            add_task(str(path), "   ")


def test_add_task_titre_avec_chiffre_rejete():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        with pytest.raises(ValueError, match=r"Titre invalide : le titre ne doit pas contenir de chiffre"):
            add_task(str(path), "Tâche 1")
        with pytest.raises(ValueError, match=r"Titre invalide : le titre ne doit pas contenir de chiffre"):
            add_task(str(path), "Tâche2")


def test_add_task_titre_avec_espaces_bord_rejete():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        with pytest.raises(ValueError, match=r"Titre invalide : le titre ne doit pas contenir d'espace avant ou après"):
            add_task(str(path), " Tâche")
        with pytest.raises(ValueError, match=r"Titre invalide : le titre ne doit pas contenir d'espace avant ou après"):
            add_task(str(path), "Tâche ")


def test_add_task_titre_valide_accepte():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        task = add_task(str(path), "Tâche valide")
        assert task["id"] == 1
        assert task["title"] == "Tâche valide"
        assert task["done"] is False
        assert "created_at" in task


def test_mark_done_tache_inexistante_leve_erreur():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        with pytest.raises(ValueError, match=r"Tâche N°999 introuvable"):
            mark_done(str(path), 999)


def test_delete_task_tache_inexistante_leve_erreur():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        with pytest.raises(ValueError, match=r"Tâche N°999 introuvable"):
            delete_task(str(path), 999)


def test_list_tasks_retourne_toutes_les_taches():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        add_task(str(path), "Tâche un")
        add_task(str(path), "Tâche deux")
        tasks = list_tasks(str(path))
        assert len(tasks) == 2
        assert tasks[0]["title"] == "Tâche un"
        assert tasks[1]["title"] == "Tâche deux"


def test_clear_tasks_supprime_plusieurs_taches():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        t1 = add_task(str(path), "Tâche un")
        t2 = add_task(str(path), "Tâche deux")
        t3 = add_task(str(path), "Tâche trois")
        deleted = clear_tasks(str(path), [t1["id"], t3["id"]])
        assert len(deleted) == 2
        assert deleted[0]["id"] == t1["id"]
        assert deleted[1]["id"] == t3["id"]
        remaining = list_tasks(str(path))
        assert len(remaining) == 1
        assert remaining[0]["id"] == t2["id"]


def test_clear_tasks_tache_inexistante_leve_erreur():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "tasks.json"
        add_task(str(path), "Tâche un")
        with pytest.raises(ValueError, match=r"Tâche N°999 introuvable"):
            clear_tasks(str(path), [1, 999])
