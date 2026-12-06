#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""todo-cli: a tiny command-line to-do list.

Problem: you want to keep a simple to-do list in the terminal without
installing an app or creating an account anywhere.
"""

import argparse
import json
import os
import sys

DEFAULT_FILE = os.path.expanduser("~/.todo.json")


def load(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save(path, tasks):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def list_tasks(path):
    tasks = load(path)
    if not tasks:
        print("No tasks. Add one with: todo-cli.py add \"Buy milk\"")
        return 0
    for task in tasks:
        mark = "[x]" if task["done"] else "[ ]"
        print(f"{task['id']:>3}. {mark} {task['text']}")
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="A tiny command-line to-do list.")
    parser.add_argument("--file", default=DEFAULT_FILE,
                        help="task file (default: ~/.todo.json)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a task")
    p_add.add_argument("text", help="task description")

    p_done = sub.add_parser("done", help="mark a task done")
    p_done.add_argument("id", type=int, help="task number")

    p_del = sub.add_parser("remove", help="delete a task")
    p_del.add_argument("id", type=int, help="task number")

    sub.add_parser("list", help="list all tasks")
    sub.add_parser("clear", help="delete all done tasks")

    args = parser.parse_args()
    tasks = load(args.file)

    if args.command == "add":
        next_id = max((t["id"] for t in tasks), default=0) + 1
        tasks.append({"id": next_id, "text": args.text, "done": False})
        save(args.file, tasks)
        print(f"Added #{next_id}: {args.text}")
    elif args.command == "list":
        return list_tasks(args.file)
    elif args.command == "done":
        for task in tasks:
            if task["id"] == args.id:
                task["done"] = True
                save(args.file, tasks)
                print(f"Done #{args.id}: {task['text']}")
                return 0
        print(f"Error: no task #{args.id}", file=sys.stderr)
        return 1
    elif args.command == "remove":
        kept = [t for t in tasks if t["id"] != args.id]
        if len(kept) == len(tasks):
            print(f"Error: no task #{args.id}", file=sys.stderr)
            return 1
        save(args.file, kept)
        print(f"Removed task #{args.id}")
    elif args.command == "clear":
        kept = [t for t in tasks if not t["done"]]
        save(args.file, kept)
        print(f"Cleared {len(tasks) - len(kept)} done task(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
