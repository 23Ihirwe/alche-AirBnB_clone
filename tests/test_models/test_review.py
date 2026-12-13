#!/usr/bin/python3
"""Unit tests for the Review class."""
import unittest
from models.base_model import BaseModel
from models.review import Review


class TestReview(unittest.TestCase):
    """Test cases for the Review model."""

    def test_inheritance(self):
        """Test that Review inherits from BaseModel."""
        review = Review()
        self.assertIsInstance(review, BaseModel)

    def test_attributes(self):
        """Test default attributes of Review."""
        review = Review()
        self.assertEqual(review.place_id, "")
        self.assertEqual(review.user_id, "")
        self.assertEqual(review.text, "")
        self.assertIsInstance(review.place_id, str)
        self.assertIsInstance(review.user_id, str)
        self.assertIsInstance(review.text, str)

    def test_to_dict(self):
        """Test dictionary representation of Review."""
        review = Review()
        review.text = "Great stay!"
        d = review.to_dict()
        self.assertEqual(d["__class__"], "Review")
        self.assertEqual(d["text"], "Great stay!")


if __name__ == "__main__":
    unittest.main()
