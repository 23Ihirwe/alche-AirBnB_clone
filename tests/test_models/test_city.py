#!/usr/bin/python3
"""Unit tests for the City class."""
import unittest
from models.base_model import BaseModel
from models.city import City


class TestCity(unittest.TestCase):
    """Test cases for the City model."""

    def test_inheritance(self):
        """Test that City inherits from BaseModel."""
        city = City()
        self.assertIsInstance(city, BaseModel)

    def test_attributes(self):
        """Test default attributes of City."""
        city = City()
        self.assertTrue(hasattr(city, "state_id"))
        self.assertTrue(hasattr(city, "name"))
        self.assertEqual(city.state_id, "")
        self.assertEqual(city.name, "")
        self.assertIsInstance(city.state_id, str)
        self.assertIsInstance(city.name, str)

    def test_to_dict(self):
        """Test dictionary representation of City."""
        city = City()
        city.name = "San Francisco"
        d = city.to_dict()
        self.assertEqual(d["__class__"], "City")
        self.assertEqual(d["name"], "San Francisco")


if __name__ == "__main__":
    unittest.main()
