#!/usr/bin/env python3

import sys as s
from typing import IO


# s.argv[0] returns full path not filename, check if linux is the same
# either a better alternative shall be seek or prepare explanation
if __name__ == '__main__':
    if len(s.argv) != 2:
        print(f"Usage: {s.argv[0]} <file>\n")
        s.exit()
    print("=== Cyber Archivess Recovery ===")
    file_view: str = s.argv[1]
    print(f"Accessing file '{file_view}'")
    try:
        fd: IO[str] = open(file_view, 'r')
        fd_read: str = fd.read(-1)
        print(f"---\n\n{fd_read}\n\n---")
        fd.close()
        print(f"File '{file_view}' closed.")
        print("\nTransform data:")
        new_read: str = ''.join(i if i != '\n' else '#' + i for i in fd_read)
        new_read += '#'
        print(f"---\n\n{new_read}\n\n---")
        file_view = input("Enter new file name (or empty): ").strip()
        if file_view == "":
            print("Not saving data.")
        else:
            print(f"Saving data to '{file_view}'")
            fd = open(file_view, 'w')
            fd.write(new_read)
            fd.close()
            print(f"Data saved in file '{file_view}'.")
    except (FileNotFoundError,
            PermissionError,
            IsADirectoryError
            ) as e:
        print(f"Error opening file '{file_view}': {e}")
    except Exception as e:
        print(f"Unknown File Error: {e}")
    finally:
        print("")
