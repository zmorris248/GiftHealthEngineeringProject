import unittest

from classes.Prescription import Prescription


class TestPrescription(unittest.TestCase):
    """Unit testing suite for Prescription class methods"""

    def test_initializes_with_default_values(self):
        prescription = Prescription("Q")

        self.assertEqual(prescription.get_name(), "Q")
        self.assertEqual(prescription.get_filled_count(), 0)
        self.assertEqual(prescription.get_returned_count(), 0)
        self.assertEqual(prescription.get_income(), 0)

    def test_fill_prescription(self):
        prescription = Prescription("8")

        prescription.fill_prescription()

        self.assertEqual(prescription.get_filled_count(), 1)
        self.assertEqual(prescription.get_returned_count(), 0)
        self.assertEqual(prescription.get_income(), 5)

        prescription.fill_prescription()

        self.assertEqual(prescription.get_filled_count(), 2)
        self.assertEqual(prescription.get_returned_count(), 0)
        self.assertEqual(prescription.get_income(), 10)

    def test_return_prescription(self):
        prescription = Prescription("E")
        prescription.fill_prescription()

        prescription.return_prescription()

        self.assertEqual(prescription.get_filled_count(), 1)
        self.assertEqual(prescription.get_returned_count(), 1)
        self.assertEqual(prescription.get_income(), -1)

    def test_return_without_prior_fill(self):
        prescription = Prescription("HH")

        prescription.fill_prescription()
        prescription.return_prescription()

        self.assertEqual(prescription.get_filled_count(), 1)
        self.assertEqual(prescription.get_returned_count(), 1)
        self.assertEqual(prescription.get_income(), -1)

        prescription.return_prescription()

        self.assertEqual(prescription.get_filled_count(), 1)
        self.assertEqual(prescription.get_returned_count(), 1)
        self.assertEqual(prescription.get_income(), -1)

if __name__ == "__main__":
    unittest.main()