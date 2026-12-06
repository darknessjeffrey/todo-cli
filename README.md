# todo-cli

## The problem
You want to keep a simple to-do list in the terminal without installing an app or creating an account anywhere.

## What it does
A tiny command-line to-do list stored in a JSON file. Add tasks, list them, mark them done, remove them, and clear finished ones.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 todo-cli.py add "Buy milk"
python3 todo-cli.py list
python3 todo-cli.py done 1
python3 todo-cli.py remove 2
python3 todo-cli.py clear
```

Tasks are stored in `~/.todo.json` by default (use `--file` to change it).

## Example output
```
$ python3 todo-cli.py add "Buy milk"
Added #1: Buy milk

$ python3 todo-cli.py list
  1. [ ] Buy milk
```

## License
MIT
