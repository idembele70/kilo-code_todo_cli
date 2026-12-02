# Plan : application CLI Python « todo »

## Contexte
Application CLI en Python avec 4 commandes (`add`, `list`, `done`, `delete`) stockant les tâches dans `tasks.json`. Ce plan est uniquement de conception — aucun code source ne doit être écrit ici.

## Décisions proposées
- Framework CLI : `argparse` (stdlib).
- Layout : `src/` avec sous-packages par domaine (layout modulaire, option 3).
- Fichier de données : `data/tasks.json` (dossier `data/` créé à la racine s'il n'existe pas).
- Schéma d'une tâche : `{"id": int, "title": str, "done": bool, "created_at": str (ISO 8601)}`.
- ID : entier auto-incrémenté (`max(id) + 1`, ou `1` si vide).
- `done` bascule l'état (`True` ↔ `False`).

## Structure des fichiers
```
todo_cli/
├── data/
│   └── tasks.json          # fichier de données (créé au premier run)
├── pyproject.toml
├── README.md
├── tests/
│   ├── __init__.py
│   ├── test_storage.py
│   ├── test_service.py
│   └── test_cli.py
└── src/
    └── todo_cli/
        ├── __init__.py
        ├── cli/
        │   ├── __init__.py
        │   └── main.py          # argparse + affichage
        ├── service/
        │   ├── __init__.py
        │   └── todo.py          # logique métier
        └── storage/
            ├── __init__.py
            └── json_store.py    # persistance JSON
```

## Fonctions

`src/todo_cli/storage/json_store.py` (persistance uniquement)
- `load_tasks(path) -> list[dict]` : lit le JSON. Fichier absent → `[]`. JSON corrompu → `ValueError`.
- `save_tasks(path, tasks)` : écrit le JSON (pretty-print), crée le fichier si absent.

`src/todo_cli/service/todo.py` (logique métier uniquement, sans affichage)
- `add_task(path, title) -> dict` : valide le titre (non vide, sans chiffre, sans espace avant/après), génère l'id, ajoute, sauvegarde, retourne la tâche. En cas de rejet, lève `ValueError` avec le motif précis (ex: `"Titre invalide : ..."`).
- `list_tasks(path) -> list[dict]` : retourne toutes les tâches.
- `mark_done(path, task_id) -> dict` : bascule `done`, lève si id introuvable.
- `delete_task(path, task_id) -> dict` : supprime la tâche, lève si id introuvable.

`src/todo_cli/cli/main.py` (affichage + argparse uniquement)
- `main(argv=None) -> int` : argparse avec sous-commandes `add <titre>`, `list`, `done <id>`, `delete <id>`. Appelle le service, affiche sur stdout, erreurs sur stderr. Code de sortie `0` succès, `1` erreur.

## Gestion des erreurs
1. Numéro de tâche inexistant (`done`/`delete`) : message `Tâche N°{id} introuvable`, code `1`, fichier non modifié.
2. Fichier absent : traité comme liste vide au chargement ; créé à l'écriture (non bloquant).
3. Fichier JSON corrompu : `ValueError` `Fichier {path} corrompu (JSON invalide)`, code `1`, pas d'écrasement.
4. Titre vide (`add`) : rejet avec message précis, code `1`.
5. Titre contenant un chiffre (`add`) : rejet avec message précis, code `1`.
6. Titre avec espace avant ou après (`add`) : rejet avec message précis, code `1`.
7. Id non entier : géré par `argparse type=int` ou message explicite, code `1`.

## Tests pytest (`tests/`)
`test_storage.py`
- `test_load_tasks_fichier_absent_retourne_liste_vide`
- `test_load_tasks_fichier_corrompu_leve_erreur`
- `test_save_tasks_cree_fichier_et_rechargement_coherent`

`test_service.py`
- `test_add_task_genere_id_auto_increment`
- `test_add_task_titre_vide_rejete`
- `test_add_task_titre_avec_chiffre_rejete`
- `test_add_task_titre_avec_espaces_bord_rejete`
- `test_add_task_titre_valide_accepte`
- `test_mark_done_tache_inexistante_leve_erreur`
- `test_delete_task_tache_inexistante_leve_erreur`
- `test_list_tasks_retourne_toutes_les_taches`

`test_cli.py` (invocation de `main` avec capture de stdout/stderr et code de sortie)
- `test_cli_add_affiche_confirmation`
- `test_cli_list_affiche_les_taches`
- `test_cli_done_marque_tache_terminee`
- `test_cli_delete_supprime_tache`
- `test_cli_done_id_inexistant_code_sortie_1`
- `test_cli_delete_id_inexistant_code_sortie_1`

## Validation
- `pytest` : tous les tests passent.
- `python -m todo_cli.cli.main --help` fonctionne (ou `todo` via entry point après `pip install -e .`).
- Scénarios manuels : premier run sans `data/tasks.json`, `data/tasks.json` corrompu, id inexistant.

## Questions ouvertes (recommandations incluses)
1. `done` bascule true/false ou ne met qu'à true ? → **Bascule** (décidé, confirmé).
2. Affichage `list` : texte simple `ID | [ ] titre` ? → **Oui** (décidé, confirmé).

