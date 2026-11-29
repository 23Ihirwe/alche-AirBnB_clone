#!/usr/bin/python3
"""Unit tests for the HBNBCommand console interpreter."""
import os
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage
from models.engine.file_storage import FileStorage


class TestHBNBCommand(unittest.TestCase):
    """Test cases for console commands and error handling."""

    def setUp(self):
        """Reset storage before each test."""
        FileStorage._FileStorage__objects.clear()

    def tearDown(self):
        """Remove test file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_quit_and_eof(self):
        """Test quit and EOF commands exit cleanly."""
        with patch("sys.stdout", new=StringIO()):
            self.assertTrue(HBNBCommand().onecmd("quit"))
            self.assertTrue(HBNBCommand().onecmd("EOF"))

    def test_create_and_show(self):
        """Test creating and showing a BaseModel instance."""
        with patch("sys.stdout", new=StringIO()) as f:
            HBNBCommand().onecmd("create BaseModel")
            obj_id = f.getvalue().strip()
        self.assertTrue(len(obj_id) > 0)

        with patch("sys.stdout", new=StringIO()) as f:
            HBNBCommand().onecmd("show BaseModel {}".format(obj_id))
            output = f.getvalue().strip()
        self.assertIn(obj_id, output)

    def test_missing_class_errors(self):
        """Test error messages when class name is missing or invalid."""
        with patch("sys.stdout", new=StringIO()) as f:
            HBNBCommand().onecmd("create")
            self.assertEqual(f.getvalue().strip(), "** class name missing **")

        with patch("sys.stdout", new=StringIO()) as f:
            HBNBCommand().onecmd("create MyModel")
            self.assertEqual(
                f.getvalue().strip(), "** class doesn't exist **"
            )


if __name__ == "__main__":
    unittest.main()
