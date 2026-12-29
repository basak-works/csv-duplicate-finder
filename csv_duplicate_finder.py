"""Find duplicate rows in a CSV file. Usage: python csv_duplicate_finder.py data.csv"""
import csv
import sys
from collections import Counter


def find_duplicates(path):
    with open(path, newline='', encoding='utf-8') as f:
        rows = [tuple(row) for row in csv.reader(f)]
    counts = Counter(rows)
    return [(row, n) for row, n in counts.items() if n > 1]


def main():
    if len(sys.argv) != 2:
        print('Usage: python csv_duplicate_finder.py <file.csv>')
        return 2
    duplicates = find_duplicates(sys.argv[1])
    if not duplicates:
        print('No duplicate rows found.')
        return 0
    for row, count in duplicates:
        print(f'{count}x: {row}')
    print(f'Total duplicate row groups: {len(duplicates)}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
