#!/usr/bin/env python3

def data_inscriptor(filename: str, text: str) -> None:
    """
    Creates a new archive file and writes preservation data into it.
    """
    print(f"Initializing new storage unit: {filename}")
    fd = open(filename, "w")
    print("Storage unit created successfully...")
    print("\nInscribing preservation data...")
    print(text)
    fd.write(text)
    fd.close()
    print("\nData inscription complete. Storage unit sealed.")
    print(f"Archive '{filename}' ready for long-term preservation.")


def main() -> None:
    """
    Program entry point.
    """
    filename = 'new_discovery.txt'
    text = ("[ENTRY 001] New quantum algorithm discovered\n"
            "[ENTRY 002] Efficiency increased by 347%\n"
            "[ENTRY 003] Archived by Data Archivist trainee")

    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    data_inscriptor(filename, text)


if __name__ == "__main__":
    main()
