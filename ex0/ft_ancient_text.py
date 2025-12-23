#!/usr/bin/env python3

def file_reader(filename: str) -> None:
    """
    Reads and prints the contents of a storage vault file.
    """
    try:
        print(f"Accessing Storage Vault: {filename}")
        file = open(filename)
        print("Connection established...\n")
        text = file.read()
        print("RECOVERED DATA:")
        print(text)
        file.close()
    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first")

    print("\nData recovery complete. Storage unit disconnected.")


def main() -> None:
    """
    Program entry point.
    """
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    file_reader('ancient_fragment.txt')


if __name__ == "__main__":
    main()
