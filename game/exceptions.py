class CostException(Exception):
    def __init__(self) -> None:
        super().__init__("Invalid cost of card")

class CardSuitException(Exception):
    def __init__(self) -> None:
        super().__init__("Invalid suit of card")

class DoubleValueException(Exception):
    def __init__(self) -> None:
        super().__init__("Double value is incorrect")


class TrickCountException(Exception):
    def __init__(self) -> None:
        super().__init__("Trick count is incorrect")