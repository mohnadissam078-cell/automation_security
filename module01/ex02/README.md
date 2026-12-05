# CSV Service Report

## About the Project

A Python project that reads service data from a CSV file, counts how many times each service appears, and generates a summary report in a new CSV file.

The project uses Python's built-in `csv` module to read and write CSV files, and reuses a separate `summarize()` function to calculate the service counts.

## Features

- Read data from a CSV file using `csv.DictReader`.
- Validate that the required columns (`service` and `status`) exist.
- Count occurrences of each service.
- Sort services alphabetically.
- Generate a report using `csv.DictWriter`.
- Handle missing files and invalid input.

## Input Format

The input CSV file must contain the following columns:

```csv
service,status
web,ok
api,fail
web,fail
database,ok
api,ok
```

## Output Format

The generated report contains each service and its total number of occurrences:

```csv
service,count
api,2
database,1
web,2
```

## How It Works

1. Open and read the input CSV file.
2. Check that the required columns exist.
3. Extract the service names from the CSV rows.
4. Pass the service list to the `summarize()` function.
5. Sort the services alphabetically.
6. Write the results into `report.csv`.

## Error Handling

The program handles:
- Empty input files.
- Missing required columns.
- Files that cannot be found.

## Technologies

- Python 3
- CSV Module
- Python Modules and Functions
- File Handling
- Exception Handling

## Running the Project

Run the Python script:

```bash
python3 report.py
```

## Learning Objectives

This project practices working with CSV files, importing functions from other modules, processing dictionaries and lists, sorting data, and handling file-related errors.
