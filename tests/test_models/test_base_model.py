#!/usr/bin/python3
"""Unit tests for the BaseModel class."""
import os
import time
import unittest
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Test cases for BaseModel."""

    def tearDown(self):
        """Remove file.json if created during tests."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_init(self):
        """Test BaseModel initialization."""
        bm = BaseModel()
        self.assertIsInstance(bm.id, str)
        self.assertIsInstance(bm.created_at, datetime)
        self.assertIsInstance(bm.updated_at, datetime)

    def test_save(self):
        """Test BaseModel save() updates updated_at and saves to file.json."""
        bm = BaseModel()
        old_updated = bm.updated_at
        time.sleep(0.01)
        bm.save()
        self.assertNotEqual(old_updated, bm.updated_at)
        self.assertTrue(os.path.exists("file.json"))

    def test_to_dict(self):
        """Test BaseModel to_dict() method."""
        bm = BaseModel()
        d = bm.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertEqual(d["id"], bm.id)


if __name__ == "__main__":
    unittest.main()
