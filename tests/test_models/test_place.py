#!/usr/bin/python3
"""Unit tests for the Place class."""
import unittest
from models.base_model import BaseModel
from models.place import Place


class TestPlace(unittest.TestCase):
    """Test cases for the Place model."""

    def test_inheritance(self):
        """Test that Place inherits from BaseModel."""
        place = Place()
        self.assertIsInstance(place, BaseModel)

    def test_attributes(self):
        """Test default attributes of Place."""
        place = Place()
        self.assertEqual(place.city_id, "")
        self.assertEqual(place.user_id, "")
        self.assertEqual(place.name, "")
        self.assertEqual(place.description, "")
        self.assertEqual(place.number_rooms, 0)
        self.assertEqual(place.number_bathrooms, 0)
        self.assertEqual(place.max_guest, 0)
        self.assertEqual(place.price_by_night, 0)
        self.assertEqual(place.latitude, 0.0)
        self.assertEqual(place.longitude, 0.0)
        self.assertEqual(place.amenity_ids, [])

    def test_to_dict(self):
        """Test dictionary representation of Place."""
        place = Place()
        place.name = "Cozy Cabin"
        d = place.to_dict()
        self.assertEqual(d["__class__"], "Place")
        self.assertEqual(d["name"], "Cozy Cabin")


if __name__ == "__main__":
    unittest.main()
