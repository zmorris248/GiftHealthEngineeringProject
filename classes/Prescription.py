class Prescription:
    """Prescription class

    Args:
        name (str): prescription name

    Attributes:
        name (str): prescription name
        filled_count (int): Number of times this prescription has been filled
        returned_count (int): Number of times this prescription has been returned
        income (int): Total net income for this prescription in dollars
    """
    def __init__(self, name: str) -> None:
        self.name: str = name
        self.filled_count: int = 0
        self.returned_count: int = 0
        self.income: int = 0

    def get_name(self) -> str:
        """Gets prescription name

        Returns:
            str: prescription name
        """
        return self.name

    def get_filled_count(self) -> int:
        """Gets number of times this prescription has been filled

        Returns:
            int: filled count
        """
        return self.filled_count

    def get_returned_count(self) -> int:
        """Gets number of times this prescription has been returned

        Returns:
            int: returned count
        """
        return self.returned_count

    def get_income(self) -> int:
        """Gets total net income for this prescription

        Returns:
            int: income
        """
        return self.income

    def fill_prescription(self) -> None:
        """Fills prescription.

        Increments filled count by 1. Increase total net income by $5

        Returns:
            None
        """
        self.filled_count += 1
        self.income += 5

    def return_prescription(self) -> None:
        """Return previously filled prescription.

        If the number of times this prescription has been filled is less than or equal to the number of times
        it has been returned, then there is no prior prescription to return and no action is taken.
        Otherwise, increment the number of returns by 1 and reduce the total net income by $6.
        -$1 for a return and -$5 for cancelling out a previous fill.

        Returns:
            None
        """
        if self.filled_count <= self.returned_count:
            # print("No prior fill for prescription return. No action taken.")
            return

        self.returned_count += 1
        self.income -= 6
