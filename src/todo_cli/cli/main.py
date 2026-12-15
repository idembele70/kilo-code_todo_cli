import argparse
import os
import sys

from ..service.todo import add_task, list_tasks, mark_done, delete_task, clear_tasks


def _default_path():
    return os.environ.get("TODO_FILE", "data/tasks.json")


def _format_task(task):
    status = "x" if task["done"] else " "
    return f"{task['id']} | [{status}] {task['title']}"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Gestionnaire de tâches todo")
    parser.add_argument("--file", default=_default_path(), help="Chemin du fichier de données (défaut: data/tasks.json)")
    subparsers = parser.add_subparsers(dest="command")

    parser_add = subparsers.add_parser("add", help="Ajouter une tâche")
    parser_add.add_argument("title", help="Titre de la tâche")

    subparsers.add_parser("list", help="Lister les tâches")

    parser_done = subparsers.add_parser("done", help="Marquer une tâche comme terminée")
    parser_done.add_argument("id", type=int, help="ID de la tâche")

    parser_delete = subparsers.add_parser("delete", help="Supprimer une tâche")
    parser_delete.add_argument("id", type=int, help="ID de la tâche")

    parser_clear = subparsers.add_parser("clear", help="Supprimer plusieurs tâches")
    parser_clear.add_argument("ids", type=int, nargs="+", help="IDs des tâches à supprimer")

    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 1

    path = args.file

    try:
        if args.command == "add":
            task = add_task(path, args.title)
            print(f"Tâche ajoutée : {task['id']} | [ ] {task['title']}")
        elif args.command == "list":
            tasks = list_tasks(path)
            if not tasks:
                print("Aucune tâche.")
            else:
                for task in tasks:
                    print(_format_task(task))
        elif args.command == "done":
            task = mark_done(path, args.id)
            status = "x" if task["done"] else " "
            print(f"Tâche {task['id']} | [{status}] {task['title']}")
        elif args.command == "delete":
            task = delete_task(path, args.id)
            print(f"Tâche {task['id']} supprimée : {task['title']}")
        elif args.command == "clear":
            deleted = clear_tasks(path, args.ids)
            for task in deleted:
                print(f"Tâche {task['id']} supprimée : {task['title']}")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
