import json
import os


def load_tasks(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        content = f.read().strip()
        if not content:
            return []
        try:
            data = json.loads(content)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Fichier {path} corrompu (JSON invalide)") from exc
        if not isinstance(data, list):
            raise ValueError(f"Fichier {path} corrompu (JSON invalide)")
        return data


def save_tasks(path, tasks):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
