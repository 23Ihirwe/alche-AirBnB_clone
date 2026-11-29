# AirBnB Clone - The Console

## Description
This repository contains the first phase of the AirBnB clone project. It implements a command-line interpreter (`console.py`) to create, retrieve, update, and destroy AirBnB objects using JSON file serialization (`file.json`).

## Project Files
- `console.py`: The entry point of the command interpreter.
- `models/base_model.py`: Base class defining common attributes (`id`, `created_at`, `updated_at`) and methods (`save`, `to_dict`).
- `models/engine/file_storage.py`: Handles serialization of instances to a JSON file and deserialization back to instances.
- `models/`: Subclasses inheriting from `BaseModel` (`User`, `State`, `City`, `Amenity`, `Place`, `Review`).
- `tests/`: Unit tests validating all classes and storage methods.

## How to Start It
Interactive mode:
    ./console.py

Non-interactive mode:
    echo "help" | ./console.py

## Commands & Examples
- `create <class>`: Creates a new instance and prints its ID.
- `show <class> <id>`: Prints the string representation of an instance.
- `destroy <class> <id>`: Deletes an instance based on class name and ID.
- `all [class]`: Prints string representations of all instances (or of a specific class).
- `update <class> <id> <attribute> "<value>"`: Updates an attribute of an instance.
- `quit` / `EOF`: Exits the console.

Example session:
    (hbnb) create BaseModel
    3aa5babc-efb6-4041-bfe9-3cc9727588f8
    (hbnb) show BaseModel 3aa5babc-efb6-4041-bfe9-3cc9727588f8
    [BaseModel] (3aa5babc-efb6-4041-bfe9-3cc9727588f8) {'id': '3aa5babc-efb6-4041-bfe9-3cc9727588f8', ...}
    (hbnb) quit
