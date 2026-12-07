JSON Error Summary
Project Overview
This program reads events from a JSON file, counts how many ERROR
events belong to each service, and writes the summary to another JSON
file.
What the Program Does
1. Reads the input and output file paths from command-line arguments.
2. Loads the input JSON file.
3. Checks that the top-level JSON data is a list.
4. Checks that every item in the list is a dictionary.
5. Checks that every event contains both level and service keys.
6. Counts only events whose level is ERROR, grouping the counts by
   service.
7. Writes the resulting dictionary to the output JSON file.
8. Handles a missing input file and invalid JSON syntax with error
   messages and a non-zero exit status.
Python Concepts Used
- argparse --- defines the required --input and --output
  command-line arguments.
- Functions --- separates reading and writing into json_reader()
  and json_writer().
- json.load() --- reads and parses JSON data from the input
  file.
- json.dump() --- writes the summary dictionary as JSON to the
  output file.
- Dictionaries --- stores the number of ERROR events for each
  service.
- Loops and conditional statements --- inspect each event and
  update the appropriate count.
- isinstance() --- checks that the loaded data is a list and
  that each event is a dictionary.
- Exception handling --- handles FileNotFoundError and
  json.JSONDecodeError.
- sys.exit(1) --- stops the program when an error is detected.
Requirements
- Python 3
- An input file containing valid JSON
Usage
Run the program from the terminal:
python3 summary.py --input input.json --output output.json
Replace input.json with the path to your input file and output.json
with the path where you want the summary to be saved.
Example
Input (input.json)
[
  {"service": "web", "level": "ERROR"},
  {"service": "web", "level": "ERROR"},
  {"service": "api", "level": "INFO"},
  {"service": "api", "level": "ERROR"}
]
Output (output.json)
{
  "web": 2,
  "api": 1
}
Only events with the level ERROR are counted. Other levels, such as
INFO, are ignored.
Current Validation and Error Handling
The program currently checks:
- The top-level JSON value is a list.
- Every item in the list is a dictionary.
- Every event contains the level and service keys.
- The input file exists.
- The input file contains valid JSON syntax.
When one of the checked conditions fails, the program prints an error
message and exits with status code 1.
Project Structure
.
├── summary.py
├── README.md
├── input.json
└── output.json
input.json and output.json are example file names used in the
command. Your actual input and output files may have different names or
locations.
