#!/usr/bin/env python3

import os
import argparse


def find_largest_file(start_path):
    largest_file = None
    largest_size = -1

    for root, dirs, files in os.walk(start_path):
        for name in files:
            filepath = os.path.join(root, name)
            try:
                size = os.path.getsize(filepath)
                if size > largest_size:
                    largest_size = size
                    largest_file = filepath
            except (OSError, PermissionError):
                # Skip files that can't be accessed
                continue

    return largest_file, largest_size


def format_size(size_bytes):
    """Convert bytes into a human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} PB"


def main():
    parser = argparse.ArgumentParser(
        description="Find the largest file in a directory and its subdirectories."
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="Directory to search (default: current directory)"
    )

    args = parser.parse_args()
    directory = args.directory

    if not os.path.isdir(directory):
        print(f"Error: '{directory}' is not a valid directory.")
        return

    largest_file, largest_size = find_largest_file(directory)

    if largest_file:
        print("Largest file found:")
        print(f"Filename : {os.path.basename(largest_file)}")
        print(f"Path     : {os.path.abspath(largest_file)}")
        print(f"Size     : {format_size(largest_size)}")
    else:
        print("No files found.")


if __name__ == "__main__":
    main()