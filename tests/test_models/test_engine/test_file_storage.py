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
        """Reset storage state before each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")
        FileStorage._FileStorage__objects = {}

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_file_path(self):
        """Test __file_path private class attribute."""
        self.assertEqual(FileStorage._FileStorage__file_path, "file.json")
        self.assertIsInstance(FileStorage._FileStorage__file_path, str)

    def test_objects(self):
        """Test __objects private class attribute."""
        fs = FileStorage()
        self.assertIsInstance(fs._FileStorage__objects, dict)
        self.assertEqual(fs._FileStorage__objects, {})

    def test_all(self):
        """Test all() returns dictionary __objects."""
        fs = FileStorage()
        self.assertIs(fs.all(), fs._FileStorage__objects)

    def test_new(self):
        """Test new() adds object to __objects with <class>.<id> key."""
        fs = FileStorage()
        bm = BaseModel()
        fs.new(bm)
        key = "BaseModel.{}".format(bm.id)
        self.assertIn(key, fs.all())
        self.assertIs(fs.all()[key], bm)

    def test_save(self):
        """Test save() writes serialized __objects to file.json."""
        fs = FileStorage()
        bm = BaseModel()
        fs.new(bm)
        fs.save()
        self.assertTrue(os.path.exists("file.json"))
        with open("file.json", "r", encoding="utf-8") as f:
            self.assertIn("BaseModel.{}".format(bm.id), f.read())

    def test_reload(self):
        """Test reload() deserializes file.json and ignores missing file."""
        fs = FileStorage()
        fs.reload()
        self.assertEqual(fs.all(), {})

        bm = BaseModel()
        bm.name = "ReloadTest"
        fs.new(bm)
        fs.save()

        FileStorage._FileStorage__objects = {}
        fs.reload()
        key = "BaseModel.{}".format(bm.id)
        self.assertIn(key, fs.all())
        self.assertEqual(fs.all()[key].name, "ReloadTest")


if __name__ == "__main__":
    unittest.main()
