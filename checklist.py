import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).parent / "checklist_data.json"


def load_items():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_items(items):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)


def add_item(text):
    items = load_items()
    items.append({"text": text, "done": False})
    save_items(items)
    print(f"Added: {text}")


def list_items():
    items = load_items()
    if not items:
        print("No items yet.")
        return
    for i, item in enumerate(items, start=1):
        mark = "x" if item["done"] else " "
        print(f"[{mark}] {i}. {item['text']}")


def done_item(index):
    items = load_items()
    idx = index - 1
    if idx < 0 or idx >= len(items):
        print(f"No item at index {index}")
        return
    items[idx]["done"] = True
    save_items(items)
    print(f"Marked done: {items[idx]['text']}")


def main():
    if len(sys.argv) < 2:
        print("Usage: checklist.py <add|list|done> [args]")
        return

    command = sys.argv[1]
    if command == "add" and len(sys.argv) > 2:
        add_item(" ".join(sys.argv[2:]))
    elif command == "list":
        list_items()
    elif command == "done" and len(sys.argv) > 2:
        done_item(int(sys.argv[2]))
    else:
        print("Usage: checklist.py <add|list|done> [args]")


if __name__ == "__main__":
    main()
