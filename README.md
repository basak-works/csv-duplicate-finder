# csv-duplicate-finder

Small Python CLI to find and report duplicate rows in CSV files - no dependencies.

## Usage

```bash
python csv_duplicate_finder.py data.csv
```

Output lists each duplicate row group with its count, or reports that no duplicate rows were found.

## How it works

Rows are read with Python's built-in `csv` module, counted with `collections.Counter`, and groups with a count above 1 are printed. Requires Python 3.8+.
