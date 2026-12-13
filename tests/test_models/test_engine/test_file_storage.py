#!/usr/bin/python3
"""Unit tests for the FileStorage class."""
import os
import unittest
from models import storage
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestFileStorage(unittest.TestCase):
    """Test cases for FileStorage."""

    def setUp(self):
        """Clean up file.json before each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_private_attributes(self):
        """Test __file_path and __objects private class attributes."""
        self.assertEqual(FileStorage._FileStorage__file_path, "file.json")
        self.assertIsInstance(FileStorage._FileStorage__file_path, str)
        self.assertIsInstance(FileStorage._FileStorage__objects, dict)

    def test_all(self):
        """Test all() returns dictionary of stored objects."""
        self.assertIsInstance(storage.all(), dict)

    def test_new_and_save_and_reload(self):
        """Test new(), save(), and reload() methods."""
        bm = BaseModel()
        bm.name = "TestModel"
        storage.new(bm)
        key = "BaseModel.{}".format(bm.id)
        self.assertIn(key, storage.all())
        storage.save()
        self.assertTrue(os.path.exists("file.json"))
        FileStorage._FileStorage__objects = {}
        storage.reload()
        self.assertIn(key, storage.all())


if __name__ == "__main__":
    unittest.main()
