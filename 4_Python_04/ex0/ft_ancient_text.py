#!/usr/bin/env python3

import sys as s
from typing import IO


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
    except (FileNotFoundError,
            PermissionError,
            IsADirectoryError
            ) as e:
        print(f"Error opening file '{file_view}': {e}")
    except Exception as e:
        print(f"Unknown File Error: {e}")
    finally:
        print("")
