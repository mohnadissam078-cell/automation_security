# Module 01 / Exercise 00 — Event Reader

## Overview

This project is a Python program that reads events from a text file, removes unnecessary whitespace, ignores empty lines, and returns the events as a list.

The program is designed to be reusable in other Python projects.

## Objectives

- Read text files using `pathlib`.
- Clean and process file content.
- Create reusable functions.
- Handle command-line arguments.
- Handle errors properly.
- Understand the Main Guard.

## Project Structure

```text
ex00/
├── reader.py
├── README.md
└── fixtures/
    └── events.txt
```

## How It Works

1. Receive the file path using `sys.argv`.
2. Read the file using `Path.read_text()`.
3. Split the content using `splitlines()`.
4. Remove unnecessary whitespace using `strip()`.
5. Ignore empty lines.
6. Add valid events to a list using `append()`.
7. Return the list of events.

## Usage

Run the program:

```bash
python3 reader.py fixtures/events.txt
```

Output:

```text
['INFO', 'WARN', 'ERROR', 'INFO', 'DEBUG', 'ERROR', 'WARN', 'SUCCESS', 'DEBUG', 'INFO', 'CRITICAL', 'WARN', 'ERROR']
```

## Error Handling

If the file does not exist:

```bash
python3 reader.py missing.txt
```

Output:

```text
file not found
```

If no file path is provided:

```bash
python3 reader.py
```

Output:

```text
invalid input
```

Both errors return exit code `1`.

## Main Guard

```python
if __name__ == "__main__":
    main()
```

The Main Guard ensures that the `main()` function runs automatically only when the file is executed directly.

It allows other Python programs to import `read_events()` without automatically executing `main()`.

## Reusability

The function can be imported into another Python file:

```python
from reader import read_events

events = read_events("fixtures/events.txt")
print(events)
```

## Test Results

| Test | Expected Result | Status |
|---|---|---|
| Valid file | List of cleaned events | PASS |
| Missing file | Error message and exit code 1 | PASS |
| Missing argument | Error message and exit code 1 | PASS |
| Import function | No automatic output | PASS |

## Skills Learned

- Python functions
- File handling
- Lists and loops
- String manipulation
- Return values
- Command-line arguments
- Exception handling
- Exit codes
- Main Guard
- Code reusability

## Requirements

- Python 3
- No external libraries required.

## Project Status

Completed — All four tests passed successfully.
