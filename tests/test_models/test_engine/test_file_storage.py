#!/usr/bin/python3
"""Unit tests for the FileStorage class."""
import os
import unittest
from models import storage
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestFileStorage(unittest.TestCase):
    """Test cases for FileStorage serialization and deserialization."""

    def tearDown(self):
        """Remove test file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_all_returns_dict(self):
        """Test that all() returns a dictionary."""
        self.assertIsInstance(storage.all(), dict)

    def test_new_and_save_and_reload(self):
        """Test storing, saving to JSON, and reloading an instance."""
        model = BaseModel()
        model.name = "Test Storage"
        model.save()
        self.assertTrue(os.path.exists("file.json"))

        key = "BaseModel.{}".format(model.id)
        FileStorage._FileStorage__objects.clear()
        storage.reload()
        self.assertIn(key, storage.all())
        self.assertEqual(storage.all()[key].name, "Test Storage")


if __name__ == "__main__":
    unittest.main()
