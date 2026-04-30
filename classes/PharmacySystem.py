from classes.Patient import Patient

class PharmacySystem:
    """Pharmacy System class

    Contains patients enrolled in the pharmacy system and processes pharmacy events
    relating to patients and their prescriptions

    Attributes:
        patients (dict[str, Patient]): patients in the pharmacy system
    """
    def __init__(self):
        self.patients: dict[str, Patient] = {}

    def add_patient(self, patient_name: str) -> None:
        """Add a patient to the pharmacy system

        If a patient with that name already exists in the pharmacy system, no action is taken

        Args:
            patient_name (str): name of the patient

        Returns:
            None
        """
        if patient_name not in self.patients.keys():
            self.patients[patient_name] = Patient(patient_name)
        else:
            # print("Patient already exists, no action taken.")
            return

    def create_prescription(self, patient_name: str, prescription_name: str) -> None:
        """Create a prescription for a patient in the pharmacy system

        Args:
            patient_name (str): name of the patient
            prescription_name (str): name of the prescription

        Returns:
            None
        """
        self.patients[patient_name].create_prescription(prescription_name)

    def fill_prescription(self, patient_name: str, prescription_name: str) -> None:
        """Fill a prescription for a patient in the pharmacy system

        Args:
            patient_name (str): name of the patient
            prescription_name (str): name of the prescription

        Returns:
            None
        """
        self.patients[patient_name].fill_prescription(prescription_name)

    def return_prescription(self, patient_name: str, prescription_name: str) -> None:
        """Return a prescription for a patient in the pharmacy system

        Args:
            patient_name (str): name of the patient
            prescription_name (str): name of the prescription

        Returns:
            None
        """
        self.patients[patient_name].return_prescription(prescription_name)

    def process_event(self, patient_name: str, prescription_name: str, event_type: str) -> None:
        """Process a pharmacy system event

        If event type is not a valid event (created, filled, returned), no action is taken.
        For 'created' events, add the patient to the pharmacy system if not already present and
        create a prescription with the given prescription name for that patient.
        For 'filled' events, fill a prescription with the given prescription name for that patient. If the patient
        does not exist in the system, no action is taken.
        For 'returned' events, return a prescription with the given prescription name for that patient. If the
        patient does not exist in the system, no action is taken.

        Args:
            patient_name (str): name of the patient
            prescription_name (str): name of the prescription
            event_type (str): type of event (created, filled, returned)

        Returns:
            None
        """
        if event_type == "created":
            self.add_patient(patient_name)
            self.create_prescription(patient_name, prescription_name)
        elif event_type == "filled":
            if patient_name not in self.patients.keys():
                # print("Patient does not exist, therefore prescription does not exist. No action taken.")
                return
            else:
                self.fill_prescription(patient_name, prescription_name)
        elif event_type == "returned":
            if patient_name not in self.patients.keys():
                # print("Patient does not exist, therefore prescription does not exist. No action taken.")
                return
            else:
                self.return_prescription(patient_name, prescription_name)
        else:
            # print(f"Invalid event type: {event_type}. No action taken.")
            return

    def read_and_process_events_file(self, input_file_path: str) -> None:
        """Read in a pharmacy event file and process the events

        Assumes each line of the input file contains an event in the following format:
        PatientName PrescriptionName EventType
        If the line does not have this format of 3 strings separated by spaces, ignore and continue.
        If it does have the proper format, process the event.

        Args:
            input_file_path (str): path to the pharmacy event file

        Returns:
            None
        """
        with open(input_file_path, "r") as file:
            for line in file:
                line = line.strip()
                input = line.split(" ")

                if len(input) != 3:
                    # print("Malformed event string does not have exactly 3 values. Skipping...")
                    continue

                self.process_event(patient_name=input[0], prescription_name=input[1], event_type=input[2])

    def output_patient_statistics(self) -> None:
        """Output statistics of the pharmacy system

        Print to stdout the statistics of each patient in the pharmacy system in the following format:
        'PatientName': 'PatientNetFillCount' fills $'PatientNetIncome' income

        """
        for patient in self.patients.values():
            print(f"{patient.get_name()}: {patient.get_net_fill_count()} fills {'-$' if patient.get_total_income() < 0 else '$'}{abs(patient.get_total_income())} income")
            