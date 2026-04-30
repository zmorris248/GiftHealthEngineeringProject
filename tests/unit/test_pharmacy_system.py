import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from classes.PharmacySystem import PharmacySystem


class TestPharmacySystem(unittest.TestCase):
    """Unit testing suite for PharmacySystem class methods"""

    def test_initializes_with_no_patients(self):
        system = PharmacySystem()

        self.assertEqual(system.patients, {})

    @patch("classes.PharmacySystem.Patient")
    def test_add_patient(self, mock_patient_class):
        mock_patient = MagicMock()
        mock_patient_class.return_value = mock_patient

        system = PharmacySystem()
        system.add_patient("Johnny")

        self.assertIn("Johnny", system.patients.keys())
        self.assertIs(system.patients["Johnny"], mock_patient)
        mock_patient_class.assert_called_once_with("Johnny")

    @patch("classes.PharmacySystem.Patient")
    def test_add_patient_does_not_overwrite_existing_patient(self, mock_patient_class):
        first_patient = MagicMock()
        second_patient = MagicMock()
        mock_patient_class.side_effect = [first_patient, second_patient]

        system = PharmacySystem()
        system.add_patient("James")
        system.add_patient("James")

        self.assertIs(system.patients["James"], first_patient)
        mock_patient_class.assert_called_once_with("James")

    def test_create_prescription(self):
        system = PharmacySystem()
        patient = MagicMock()
        system.patients["Roy"] = patient

        system.create_prescription("Roy", "R")

        patient.create_prescription.assert_called_once_with("R")

    def test_fill_prescription(self):
        system = PharmacySystem()
        patient = MagicMock()
        system.patients["Mark"] = patient

        system.fill_prescription("Mark", "M")

        patient.fill_prescription.assert_called_once_with("M")

    def test_return_prescription(self):
        system = PharmacySystem()
        patient = MagicMock()
        system.patients["Larry"] = patient

        system.return_prescription("Larry", "E")

        patient.return_prescription.assert_called_once_with("E")

    def test_process_event_created(self):
        system = PharmacySystem()

        system.process_event("Carl", "CC", "created")

        self.assertIn("Carl", system.patients)
        self.assertIn("CC", system.patients["Carl"].prescriptions.keys())

    def test_process_event_filled(self):
        system = PharmacySystem()
        patient = MagicMock()
        system.patients["Marty"] = patient

        system.process_event("Marty", "M", "filled")

        patient.fill_prescription.assert_called_once_with("M")

    def test_process_event_filled_no_patient_exists(self):
        system = PharmacySystem()

        with patch.object(system, "fill_prescription") as mock_fill_prescription:
            system.process_event("Ray", "A", "filled")

        mock_fill_prescription.assert_not_called()

    def test_process_event_returned(self):
        system = PharmacySystem()
        patient = MagicMock()
        system.patients["Lane"] = patient

        system.process_event("Lane", "TT", "returned")

        patient.return_prescription.assert_called_once_with("TT")

    def test_process_event_returned_no_patient_exists(self):
        system = PharmacySystem()

        with patch.object(system, "return_prescription") as mock_return_prescription:
            system.process_event("Ray", "A", "returned")

        mock_return_prescription.assert_not_called()

    def test_process_event_invalid_eventtype(self):
        system = PharmacySystem()

        with patch.object(system, "add_patient") as mock_add_patient, \
                patch.object(system, "create_prescription") as mock_create_prescription, \
                patch.object(system, "fill_prescription") as mock_fill_prescription, \
                patch.object(system, "return_prescription") as mock_return_prescription:
            system.process_event("Ron", "R", "FiLLed")

        mock_add_patient.assert_not_called()
        mock_create_prescription.assert_not_called()
        mock_fill_prescription.assert_not_called()
        mock_return_prescription.assert_not_called()

    def test_read_and_process_events_file(self):
        system = PharmacySystem()

        with tempfile.TemporaryDirectory() as d:
            input_file = Path(d) / "events.txt"
            input_file.write_text(
                "Barry B created\n"
                "Barry B filled\n"
                "Barry B returned\n"
            )

            system.read_and_process_events_file(str(input_file))

        patient = system.patients["Barry"]
        prescription = patient.prescriptions["B"]

        self.assertEqual(prescription.get_filled_count(), 1)
        self.assertEqual(prescription.get_returned_count(), 1)
        self.assertEqual(prescription.get_income(), -1)

    def test_read_and_process_events_file_skips_malformed_lines(self):
        system = PharmacySystem()

        with tempfile.TemporaryDirectory() as d:
            input_file = Path(d) / "events.txt"
            input_file.write_text(
                "John J created\n"
                "whooaaa W\n"
                "John J filled\n"
            )
            system.read_and_process_events_file(str(input_file))

        self.assertEqual(system.patients["John"].prescriptions["J"].get_filled_count(), 1)
        self.assertNotIn("whooaaa", system.patients)


    def test_output_patient_statistics(self):
        system = PharmacySystem()
        system.process_event("Zach", "ZZZ", "created")
        system.process_event("Zach", "ZZZ", "filled")
        system.process_event("Zach", "ZZZ", "returned")

        with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            system.output_patient_statistics()

        self.assertIn("Zach: 0 fills -$1 income\n", mock_stdout.getvalue())


if __name__ == "__main__":
    unittest.main()