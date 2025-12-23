#!/usr/bin/env python3

import sys


def stream_test() -> None:
    """
    Collects archivist input and demonstrates stdin, stdout and stderr usage.
    """
    arch_id = input("Input Stream active. Enter archivist ID: ")
    status = input("Input Stream active. Enter status report: ")

    print(f"\n[STANDARD] Archive status from {arch_id}: {status}",
          file=sys.stdout)

    print("[ALERT] System diagnostic: Communication channels verified",
          file=sys.stderr)
    print("[STANDARD] Data transmission complete", file=sys.stdout)
    print("\nThree-channel communication test successful.")


def main() -> None:
    """
    Program entry point.
    """
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    stream_test()


if __name__ == "__main__":
    main()
