import argparse
import sys
from pathlib import Path
from classes.PharmacySystem import PharmacySystem


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Process pharmacy events from a .txt file and print statistics."
    )
    parser.add_argument(
        "input",
        nargs="?",
        default=None,
        help="Path to input file (if not present, assuming stdin is used)",
    )

    args = parser.parse_args()

    system = PharmacySystem()

    if not args.input:
        for line in sys.stdin:
            line = line.strip()
            input = line.split(" ")

            if len(input) != 3:
                # print("Malformed event string does not have exactly 3 values. Skipping...")
                continue

            system.process_event(input[0], input[1], input[2])

    else:
        input_path = Path(args.input)

        if not input_path.exists():
            print(f"Error: file does not exist: {input_path}", file=sys.stderr)
            return 1

        if not input_path.is_file():
            print(f"Error: not a file: {input_path}", file=sys.stderr)
            return 1

        system.read_and_process_events_file(input_path.as_posix())

    system.output_patient_statistics()
    return 0

if __name__ == "__main__":
    sys.exit(main())