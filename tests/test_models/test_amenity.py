#!/usr/bin/python3
"""Unit tests for the Amenity class."""
import unittest
from models.base_model import BaseModel
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Test cases for the Amenity model."""

    def test_inheritance(self):
        """Test that Amenity inherits from BaseModel."""
        amenity = Amenity()
        self.assertIsInstance(amenity, BaseModel)

    def test_attributes(self):
        """Test default attributes of Amenity."""
        amenity = Amenity()
        self.assertTrue(hasattr(amenity, "name"))
        self.assertEqual(amenity.name, "")
        self.assertIsInstance(amenity.name, str)

    def test_to_dict(self):
        """Test dictionary representation of Amenity."""
        amenity = Amenity()
        amenity.name = "WiFi"
        d = amenity.to_dict()
        self.assertEqual(d["__class__"], "Amenity")
        self.assertEqual(d["name"], "WiFi")


if __name__ == "__main__":
    unittest.main()
