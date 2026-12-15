from datetime import datetime, timezone

from ..storage.json_store import load_tasks, save_tasks


def _next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def _validate_title(title):
    if not title or not title.strip():
        raise ValueError("Titre invalide : le titre ne peut pas être vide")
    if title != title.strip():
        raise ValueError("Titre invalide : le titre ne doit pas contenir d'espace avant ou après")
    for char in title:
        if char.isdigit():
            raise ValueError("Titre invalide : le titre ne doit pas contenir de chiffre")
    return title.strip()


def add_task(path, title):
    _validate_title(title)
    tasks = load_tasks(path)
    task = {
        "id": _next_id(tasks),
        "title": title.strip(),
        "done": False,
        "created_at": datetime.now(timezone.utc).date().isoformat(),
    }
    tasks.append(task)
    save_tasks(path, tasks)
    return task


def list_tasks(path):
    return load_tasks(path)


def mark_done(path, task_id):
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            save_tasks(path, tasks)
            return task
    raise ValueError(f"Tâche N°{task_id} introuvable")


def delete_task(path, task_id):
    tasks = load_tasks(path)
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted = tasks.pop(index)
            save_tasks(path, tasks)
            return deleted
    raise ValueError(f"Tâche N°{task_id} introuvable")


def clear_tasks(path, task_ids):
    tasks = load_tasks(path)
    deleted = []
    for task_id in task_ids:
        for index, task in enumerate(tasks):
            if task["id"] == task_id:
                deleted.append(tasks.pop(index))
                break
        else:
            raise ValueError(f"Tâche N°{task_id} introuvable")
    save_tasks(path, tasks)
    return deleted
