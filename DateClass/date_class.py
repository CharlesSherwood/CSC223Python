"""A Date class that wraps datetime.date."""

from datetime import date
import calendar



class Date:
    """Represent a validated calendar date using datetime.date.

    Invalid dates raise ValueError. The month, day, and year are
    available through read-only properties.
    """

    def __init__(self, month: int = 1, day: int = 1, year: int = 1900) -> None:
         self.__date = date(year, month, day)