from classes.Prescription import Prescription

class Patient:
    """Patient class

    Args:
        name (str): patient name

    Attributes:
        name (str): patient name
        prescriptions (dict[str, Prescription]): prescriptions for this patient

    """
    def __init__(self, name: str):
        self.name: str = name
        self.prescriptions: dict[str, Prescription] = {}

    def get_name(self) -> str:
        """Gets patient name

        Returns:
            str: patient name
        """
        return self.name

    def get_prescriptions(self) -> dict[str, Prescription]:
        """Gets patient prescriptions

        Returns:
            dict[str, Prescription]: patient prescriptions
        """
        return self.prescriptions

    def get_total_income(self) -> int:
        """Gets total net income for this patient

        Get the total net income for the patient by aggregating the total net income of each prescription
        attached to this patient

        Returns:
            int: total net income of patient
        """
        return sum(prescription.get_income() for prescription in self.prescriptions.values())

    def get_net_fill_count(self) -> int:
        """Get the net number of prescriptions filled

        Get the total number of fills for each prescription subtracted by how many times each prescription was returned.

        Returns:
            int: total number of prescriptions filled
        """
        return sum((prescription.get_filled_count() - prescription.get_returned_count()) for prescription in self.prescriptions.values())

    def create_prescription(self, prescription_name: str) -> None:
        """Creates a prescription for this patient

        Creates a prescription for this patient for a given prescription name.
        If a prescription with this name already exists, no action is taken.

        Args:
            prescription_name (str): prescription name

        Returns:
            None
        """
        if prescription_name not in self.prescriptions.keys():
            self.prescriptions[prescription_name] = Prescription(prescription_name)
        else:
            # print("Prescription already exists, no action taken.")
            return

    def fill_prescription(self, prescription_name: str) -> None:
        """Fills a prescription for this patient

        Fills a prescription for this patient for a given prescription name.
        If a prescription with this name does not exist, no action is taken.

        Args:
            prescription_name (str): prescription name

        Returns:
            None
        """
        if prescription_name not in self.prescriptions.keys():
            # print("Prescription does not exist, no action taken.")
            return
        else:
            self.prescriptions[prescription_name].fill_prescription()

    def return_prescription(self, prescription_name: str) -> None:
        """Returns a prescription for this patient

        Returns a prescription for this patient for a given prescription name.
        If a prescription with this name does not exist, no action is taken.

        Args:
            prescription_name (str): prescription name

        Returns:
            None
        """
        if prescription_name not in self.prescriptions.keys():
            # print("Prescription does not exist, no action taken.")
            return
        else:
            self.prescriptions[prescription_name].return_prescription()
