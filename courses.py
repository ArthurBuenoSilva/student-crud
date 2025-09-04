from enum import Enum


class Course(Enum):
    SOFTWARE_ENGINEERING = ("Software Engineering", "GES")
    COMPUTER_ENGINEERING = ("Computer Engineering", "GEC")
    AUTOMATION_ENGINEERING = ("Automation Engineering", "GEA")
    BIOMEDICAL_ENGINEERING = ("Biomedical Engineering", "GEB")
    PRODUCTION_ENGINEERING = ("Production Engineering", "GEP")

    def __init__(self, full_name, abbreviation):
        self.full_name = full_name
        self.abbreviation = abbreviation