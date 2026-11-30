# Module01/ex01 — Event Counter

## Objective

Build a Python program that reads events from a text file, counts each distinct event, and displays the results in alphabetical order.

## Mandatory Requirements

- Implement a function named `summarize(events)`.
- Count each distinct event using a dictionary.
- Return the event counts.
- Read the file path from command-line arguments.
- Display the results in alphabetical order.
- Handle missing files and invalid arguments.
- Produce no output for an empty file.

## Files

- `summary.py` — Main program and event counting function.
- `reader.py` — Reused file reader from Module01/ex00.
- `events.txt` — Sample input file.
- `README.md` — Project documentation.

## How It Works

1. Receive the file path using `sys.argv`.
2. Read the events using `read_events()`.
3. Pass the list of events to `summarize()`.
4. Create a dictionary to store event names and their counts.
5. Increase the count if the event already exists.
6. Add the event with a value of 1 if it does not exist.
7. Return the dictionary.
8. Sort the event names using `sorted()`.
9. Display each event and its count.

## Usage

Run the following command from the `module01` directory:

`python3 ex01/summary.py ex01/events.txt`

## Example Output

`CRITICAL:1 DEBUG:2 ERROR:3 INFO:3 SUCCESS:1 WARN:3`

## Error Handling

### Missing file

`python3 ex01/summary.py missing.txt`

Output: `file not found`

Exit code: `1`

### Invalid arguments

`python3 ex01/summary.py`

Output: `invalid input`

Exit code: `1`

### Empty file

The program produces no output.

## Import Test

Run the following command from the `ex01` directory:

`python3 -c "from summary import summarize"`

Expected behavior: no output.

The main guard prevents command-line logic from running when the function is imported.

## Learning Outcomes

- Python dictionaries.
- Keys and values.
- Counting dynamic events.
- Sorting dictionary keys.
- Command-line arguments.
- Importing and reusing functions.
- Exception handling.
- Main guard.
- Formatting output using f-strings.

## Conclusion

This exercise demonstrates how to count and organize events using dictionaries while reusing code from previous exercises.
