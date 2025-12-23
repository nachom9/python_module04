#!/usr/bin/env python3

def error_checker(filename: str) -> None:
    """
    Attempts to access an archive file and handles crisis scenarios.
    """
    try:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")
        with open(filename, 'r') as file:
            content = file.read()
            print(f'SUCCESS: Archive recovered - "{content}"')
            print("STATUS: Crisis handled, security maintained")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")


def main() -> None:
    """
    Program entry point for crisis response testing.
    """
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    error_checker('lost_archive.txt')
    print("")
    error_checker('classified_vault.txt')
    print("")
    error_checker('standard_archive.txt')
    print("")
    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
