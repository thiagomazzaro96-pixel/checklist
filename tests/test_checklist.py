import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent))

import checklist


class ChecklistTests(unittest.TestCase):
    def setUp(self):
        self.tmp_file = Path(__file__).parent / "tmp_checklist_data.json"
        self.patcher = patch.object(checklist, "DATA_FILE", self.tmp_file)
        self.patcher.start()

    def tearDown(self):
        self.patcher.stop()
        if self.tmp_file.exists():
            self.tmp_file.unlink()

    def test_add_item(self):
        checklist.add_item("Buy milk")
        items = checklist.load_items()
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["text"], "Buy milk")
        self.assertFalse(items[0]["done"])

    def test_load_items_missing_file(self):
        self.assertEqual(checklist.load_items(), [])

    def test_save_and_load_roundtrip(self):
        checklist.save_items([{"text": "Test", "done": True}])
        items = checklist.load_items()
        self.assertEqual(items, [{"text": "Test", "done": True}])

    def test_done_item_marks_correct_item(self):
        checklist.add_item("Buy milk")
        checklist.add_item("Walk the dog")
        checklist.done_item(1)
        items = checklist.load_items()
        self.assertTrue(items[0]["done"])
        self.assertFalse(items[1]["done"])

    def test_done_item_invalid_index_is_noop(self):
        checklist.add_item("Buy milk")
        checklist.done_item(5)
        items = checklist.load_items()
        self.assertFalse(items[0]["done"])


if __name__ == "__main__":
    unittest.main()
