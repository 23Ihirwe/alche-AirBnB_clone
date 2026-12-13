#!/usr/bin/python3
"""Unit tests for the State class."""
import unittest
from models.base_model import BaseModel
from models.state import State


class TestState(unittest.TestCase):
    """Test cases for the State model."""

    def test_inheritance(self):
        """Test that State inherits from BaseModel."""
        state = State()
        self.assertIsInstance(state, BaseModel)

    def test_attributes(self):
        """Test default attributes of State."""
        state = State()
        self.assertTrue(hasattr(state, "name"))
        self.assertEqual(state.name, "")
        self.assertIsInstance(state.name, str)

    def test_to_dict(self):
        """Test dictionary representation of State."""
        state = State()
        state.name = "California"
        d = state.to_dict()
        self.assertEqual(d["__class__"], "State")
        self.assertEqual(d["name"], "California")


if __name__ == "__main__":
    unittest.main()
