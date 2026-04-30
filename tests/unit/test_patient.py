import unittest
from unittest.mock import MagicMock, patch

from classes.Patient import Patient


class TestPatient(unittest.TestCase):
    """Unit testing suite for Patient class methods"""

    def test_get_name(self):
        patient = Patient("John")
        self.assertEqual(patient.get_name(), "John")

    def test_starts_with_no_prescriptions(self):
        patient = Patient("Paul")
        self.assertEqual(patient.get_prescriptions(), {})

    def test_get_total_income(self):
        patient = Patient("Jimmy")

        p1 = MagicMock()
        p1.get_income.return_value = 100

        p2 = MagicMock()
        p2.get_income.return_value = 50

        patient.prescriptions = {
            "A": p1,
            "B": p2,
        }

        self.assertEqual(patient.get_total_income(), 150)

    def test_get_net_fill_count(self):
        patient = Patient("Dan")

        p1 = MagicMock()
        p1.get_filled_count.return_value = 5
        p1.get_returned_count.return_value = 2

        p2 = MagicMock()
        p2.get_filled_count.return_value = 3
        p2.get_returned_count.return_value = 1

        patient.prescriptions = {
            "X": p1,
            "Y": p2,
        }

        self.assertEqual(patient.get_net_fill_count(), 5)

    @patch("classes.Patient.Prescription")
    def test_create_prescription(self, mock_prescription_class):
        mock_prescription = MagicMock()
        mock_prescription_class.return_value = mock_prescription

        patient = Patient("Ryan")
        patient.create_prescription("A")

        self.assertIn("A", patient.get_prescriptions().keys())
        self.assertIs(patient.get_prescriptions()["A"], mock_prescription)
        mock_prescription_class.assert_called_once_with("A")

    @patch("classes.Patient.Prescription")
    def test_create_prescription_does_not_overwrite_existing(self, mock_prescription_class):
        first_prescription = MagicMock()
        second_prescription = MagicMock()

        mock_prescription_class.side_effect = [first_prescription, second_prescription]

        patient = Patient("Lee")
        patient.create_prescription("L")
        patient.create_prescription("L")

        self.assertIs(patient.get_prescriptions()["L"], first_prescription)
        mock_prescription_class.assert_called_once_with("L")

    def test_fill_existing_prescription(self):
        patient = Patient("Jane")

        prescription = MagicMock()
        patient.prescriptions["B"] = prescription
        patient.fill_prescription("B")

        prescription.fill_prescription.assert_called_once()

    def test_fill_missing_prescription_does_nothing(self):
        patient = Patient("Will")
        patient.fill_prescription("R")

        self.assertEqual(patient.get_prescriptions(), {})

    def test_return_existing_prescription(self):
        patient = Patient("Barry")

        prescription = MagicMock()
        patient.prescriptions["X"] = prescription

        patient.return_prescription("X")

        prescription.return_prescription.assert_called_once()

    def test_return_missing_prescription_does_nothing(self):
        patient = Patient("Travis")
        patient.return_prescription("T")

        self.assertEqual(patient.get_prescriptions(), {})


if __name__ == "__main__":
    unittest.main()