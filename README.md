# NPResult

A Python program for displaying and fetching NEB and SEE examination results.

## Features

- Interactive menu for selecting result types
- Fetch SEE results from the official NTC website
- Save results to CSV and JSON formats
- Colorful console interface with ASCII art banner

## Installation

1. Clone or download the project files.
2. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

## Usage

1. Prepare your input CSV file named `symbole.csv` with the following format:
   - Column 1: Symbol Number
   - Column 2: Student Name
   - Column 3+: Date of Birth parts (e.g., year, month, day in separate columns or combined)

   Example:
   ```
   Symbol,Name,DOB
   12345678A,John Doe,2005-01-01
   ```

2. Run the main program:

   ```
   python main.py
   ```

3. Select an option from the menu:
   - 1: NEB Result (currently not implemented)
   - 2: SEE Result (fetches and displays SEE results)
   - 3: Exit

## Output Files

- `see_results_output.csv`: Summary CSV with one row per student
- `see_ledger_output.csv`: Detailed CSV with one row per subject
- `all_see_results.json`: JSON file with all fetched data

## Customization

- Update the personal information in `main.py` banner function (name, Facebook, website, GitHub)
- Modify colors and design in the banner and menu

## Dependencies

- requests
- beautifulsoup4
- urllib3
- colorama

## Note

This program fetches data from external websites. Ensure you comply with their terms of service and use responsibly.