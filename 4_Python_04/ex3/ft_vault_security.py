#!/usr/bin/env python3

def secure_archive(file_name: str,
                   action: str = 'r',
                   content: str = "") -> tuple[bool, str]:
    action.lower().strip()
    if not (action == 'r' or action == 'w'):
        action = 'r'
    try:
        with open(file_name, action) as fd:
            if action == 'r':
                content = fd.read()
            elif action == 'w':
                fd.write(content)
                content = 'Content successfully written to file'
            return (True, content)
    except (FileNotFoundError,
            PermissionError,
            IsADirectoryError
            ) as e:
        content = e.__str__()
    return (False, content)


if __name__ == '__main__':
    print("=== Cyber Archives Security ===")
    title: str = "\nUsing 'secure_archive' to "
    print(f"{title} read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print(f"{title} read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))
    print(f"{title} read from a regular file:")
    print(secure_archive("ancient_fragment.txt"))
    print(f"{title} write previous content to a new file:")
    bruh = secure_archive("ancient_fragment.txt")[1]
    print(secure_archive("new_fragment.txt", 'w', bruh))
