import sys
import os
import csv


def list_files_in_directory(directory):
    try:
        files = os.listdir(directory)
        print("Files in directory:")
        for f in files:
            print(f)
    except Exception as e:
        print(f"Could not list directory contents: {e}")


def read_csv(src_path):
    data = []
    try:
        with open(src_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                data.append(row)
        return data
    except Exception as e:
        print(f"Error reading file {src_path}: {e}")
        sys.exit(1)


def write_csv(dst_path, data):
    try:
        with open(dst_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerows(data)
        print(f"\nModified CSV saved to: {dst_path}")
    except Exception as e:
        print(f"Error writing file {dst_path}: {e}")
        sys.exit(1)


def apply_changes(data, changes):
    for change in changes:
        try:
            parts = change.split(',')
            if len(parts) != 3:
                raise ValueError(f"Invalid change format: '{change}'. Expected 'col,row,value'.")

            col, row, value = int(parts[0]), int(parts[1]), parts[2]

            if row < 0 or row >= len(data):
                raise IndexError(f"Row {row} is out of range.")
            if col < 0 or col >= len(data[row]):
                raise IndexError(f"Column {col} is out of range.")

            data[row][col] = value
        except Exception as e:
            print(f"Skipping change '{change}': {e}")


def display_csv(data):
    print("\nModified CSV content:")
    for row in data:
        print(','.join(row))


def main():
    if len(sys.argv) < 3:
        print("Usage: python reader.py <src> <dst> <change1> <change2> ...")
        sys.exit(1)

    src_path = sys.argv[1]
    dst_path = sys.argv[2]
    changes = sys.argv[3:]

    if not os.path.isfile(src_path):
        print(f"Error: Source file '{src_path}' does not exist or is not a file.")
        directory = os.path.dirname(src_path) or '.'
        list_files_in_directory(directory)
        sys.exit(1)

    data = read_csv(src_path)

    apply_changes(data, changes)

    display_csv(data)
    write_csv(dst_path, data)


if __name__ == "__main__":
    main()
