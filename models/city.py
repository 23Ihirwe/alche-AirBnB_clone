#!/usr/bin/python3
"""Defines the City class inheriting from BaseModel."""
from models.base_model import BaseModel


class City(BaseModel):
    """Represents a City in the AirBnB clone application."""
    state_id = ""
    name = ""
