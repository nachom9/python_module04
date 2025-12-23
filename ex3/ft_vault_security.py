#!/usr/bin/env python3

def file_reader() -> None:
    """
    Securely reads classified archive files using the with statement.
    """
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols")
    with open('classified_data.txt', 'r') as file:
        print("\nSECURE EXTRACTION:")
        content = file.read()
        print(content)

    with open('security_protocols.txt', 'r') as file:
        print("\nSECURE PRESERVATION:")
        content = file.read()
        print(content)
        print("Vault automatically sealed upon completion")

    print("\nAll vault operations completed with maximum security.")


def main() -> None:
    """
    Program entry point.
    """
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    file_reader()


if __name__ == "__main__":
    main()
