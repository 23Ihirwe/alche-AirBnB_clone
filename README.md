# AirBnB Clone - The Console

## Description
First stage of the AirBnB clone web application, implementing backend data storage and a command-line interpreter (`console.py`) to manage objects via JSON serialization (`file.json`).

## Command Interpreter
The interpreter (`console.py`) lets you create, view, update, and delete model instances (`BaseModel`, `User`, `State`, `City`, `Amenity`, `Place`, `Review`).

## How to Start
* Interactive mode: `./console.py`
* Non-interactive mode: `echo "help" | ./console.py`

## How to Use
* `create <class>` - Creates a new instance and prints its ID
* `show <class> <id>` - Prints the string representation of an instance
* `destroy <class> <id>` - Deletes an instance
* `all [class]` - Prints all instances (or all of a specific class)
* `update <class> <id> <attr> "<val>"` - Updates an instance attribute
* `quit` or `EOF` - Exits the console

## Examples
```text
\$ ./console.py
(hbnb) create BaseModel
49faff9a-6318-451f-87b6-910505c55907
(hbnb) show BaseModel 49faff9a-6318-451f-87b6-910505c55907
[BaseModel] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', ...}
(hbnb) quit
```
