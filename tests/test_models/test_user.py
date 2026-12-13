#!/usr/bin/python3
"""Unit tests for the User class."""
import unittest
from models.base_model import BaseModel
from models.user import User


class TestUser(unittest.TestCase):
    """Test cases for the User model."""

    def test_inheritance(self):
        """Test that User inherits from BaseModel."""
        user = User()
        self.assertIsInstance(user, BaseModel)

    def test_email(self):
        """Test default email attribute of User."""
        user = User()
        self.assertTrue(hasattr(user, "email"))
        self.assertEqual(user.email, "")
        self.assertIsInstance(user.email, str)

    def test_password(self):
        """Test default password attribute of User."""
        user = User()
        self.assertTrue(hasattr(user, "password"))
        self.assertEqual(user.password, "")
        self.assertIsInstance(user.password, str)

    def test_first_name(self):
        """Test default first_name attribute of User."""
        user = User()
        self.assertTrue(hasattr(user, "first_name"))
        self.assertEqual(user.first_name, "")
        self.assertIsInstance(user.first_name, str)

    def test_last_name(self):
        """Test default last_name attribute of User."""
        user = User()
        self.assertTrue(hasattr(user, "last_name"))
        self.assertEqual(user.last_name, "")
        self.assertIsInstance(user.last_name, str)


if __name__ == "__main__":
    unittest.main()
