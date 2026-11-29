#!/usr/bin/python3
"""Unit tests for the BaseModel class."""
import unittest
from datetime import datetime
from time import sleep
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Test cases for BaseModel attributes and methods."""

    def test_init_attributes(self):
        """Test default attributes upon initialization."""
        model = BaseModel()
        self.assertIsInstance(model.id, str)
        self.assertIsInstance(model.created_at, datetime)
        self.assertIsInstance(model.updated_at, datetime)

    def test_unique_ids(self):
        """Test that two instances receive unique IDs."""
        m1 = BaseModel()
        m2 = BaseModel()
        self.assertNotEqual(m1.id, m2.id)

    def test_str_representation(self):
        """Test the __str__ output format."""
        model = BaseModel()
        expected = "[BaseModel] ({}) {}".format(model.id, model.__dict__)
        self.assertEqual(str(model), expected)

    def test_save_updates_timestamp(self):
        """Test that save() updates updated_at."""
        model = BaseModel()
        old_updated = model.updated_at
        sleep(0.01)
        model.save()
        self.assertGreater(model.updated_at, old_updated)

    def test_to_dict(self):
        """Test dictionary serialization of BaseModel."""
        model = BaseModel()
        model.name = "My First Model"
        model.my_number = 89
        d = model.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertEqual(d["name"], "My First Model")
        self.assertEqual(d["my_number"], 89)
        self.assertEqual(d["created_at"], model.created_at.isoformat())
        self.assertEqual(d["updated_at"], model.updated_at.isoformat())


if __name__ == "__main__":
    unittest.main()
