# Checklist

A simple command-line checklist manager written in Python.

## Usage

```bash
python checklist.py add "Buy milk"
python checklist.py list
python checklist.py done 1
```

## Commands

- `add <text>` — add a new item to the checklist
- `list` — show all items
- `done <index>` — mark an item as done

## Running tests

```bash
python -m unittest discover -s tests
```
