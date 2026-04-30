import io
import unittest
from unittest.mock import patch
from pathlib import Path

from classes.PharmacySystem import PharmacySystem


example_input_expected_output = (
    "Mark: 2 fills $9 income\n"
    "John: 0 fills -$1 income\n"
    "Nick: 0 fills $0 income\n"
)

sadpath_input_expected_output = (
    "Zach: 0 fills -$1 income\n"
)

REF_DIR = Path(__file__).parent.parent / "testing_references"


class TestPharmacySystemIntegration(unittest.TestCase):
    """
    Integration testing for PharmacySystem. Test the code base with multiple example input .txt files
    to ensure that the correct behavior occurs in all situations. See example input .txt files in
    /GiftHealthEngineeringProject/tests/testing_references
    """

    def test_example_input_expected_output(self):
        pharmacy_system = PharmacySystem()
        example_input_file = REF_DIR / "example_input.txt"

        with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            pharmacy_system.read_and_process_events_file(example_input_file.as_posix())
            pharmacy_system.output_patient_statistics()

        base_output = mock_stdout.getvalue()

        # Compare the output and the expected output strings as sets to account for
        # some lines being in a different order
        set_output = set(base_output.strip().splitlines())
        set_expected_output = set(example_input_expected_output.strip().splitlines())

        self.assertEqual(set_output, set_expected_output)

    def test_sadpath_input_expected_output(self):
        pharmacy_system = PharmacySystem()
        sadpath_input_file = REF_DIR / "sadpath_input.txt"

        with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            pharmacy_system.read_and_process_events_file(sadpath_input_file.as_posix())
            pharmacy_system.output_patient_statistics()

        base_output = mock_stdout.getvalue()

        # Compare the output and the expected output strings as sets to account for
        # some lines being in a different order
        set_output = set(base_output.strip().splitlines())
        set_expected_output = set(sadpath_input_expected_output.strip().splitlines())

        self.assertEqual(set_output, set_expected_output)


if __name__ == "__main__":
    unittest.main()