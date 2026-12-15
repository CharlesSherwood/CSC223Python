"""A Date class that wraps datetime.date."""

from datetime import date, timedelta
import calendar


class Date:
    """Represent a validated calendar date using datetime.date.

    Invalid dates raise ValueError. The month, day, and year are
    available through read-only properties.

    The class also supports subtraction of two Dates (signed day
    difference), increment() and decrement() to move one day at a time,
    str() for customized output, and from_input() to build a Date from
    keyboard input.
    """

    def __init__(self, month: int = 1, day: int = 1, year: int = 1900) -> None:
        """Create a Date.

        Args:
            month: Month number, 1-12.
            day: Day of the month.
            year: Four-digit year.

        Raises:
            ValueError: If the month, day, and year do not form a valid date.
        """
        # datetime.date expects year, month, day (not month, day, year).
        self.__date = date(year, month, day)

    @property
    def month(self) -> int:
        """int: The month number (1-12). Read-only."""
        return self.__date.month

    @property
    def day(self) -> int:
        """int: The day of the month. Read-only."""
        return self.__date.day

    @property
    def year(self) -> int:
        """int: The year. Read-only."""
        return self.__date.year

    def set_date(self, month: int, day: int, year: int) -> None:
        """Replace the entire stored date.

        Args:
            month: Month number, 1-12.
            day: Day of the month.
            year: Four-digit year.

        Raises:
            ValueError: If the values do not form a valid date. The
                previously stored date is left unchanged.
        """
        # Build the new date first so a failure cannot corrupt the old one.
        new_date = date(year, month, day)
        self.__date = new_date

    def is_leap_year(self) -> bool:
        """Return True if the stored year is a leap year."""
        return calendar.isleap(self.__date.year)

    @staticmethod
    def is_year_leap(year: int) -> bool:
        """Return True if the supplied year is a leap year.

        Args:
            year: The year to check.
        """
        return calendar.isleap(year)

    def last_day(self) -> int:
        """Return the last day of the stored month."""
        return calendar.monthrange(self.__date.year, self.__date.month)[1]

    @staticmethod
    def last_day_of_month(month: int, year: int) -> int:
        """Return the last day of the supplied month and year.

        Args:
            month: Month number, 1-12.
            year: The year (needed for February).

        Raises:
            calendar.IllegalMonthError: If month is not in 1-12. This is
                a subclass of ValueError.
        """
        return calendar.monthrange(year, month)[1]

    def to_numeric_string(self) -> str:
        """Return the date as MM/DD/YYYY, e.g. 12/25/2021."""
        return self.__date.strftime("%m/%d/%Y")

    def to_month_first_string(self) -> str:
        """Return the date as 'Month DD, YYYY', e.g. December 25, 2021."""
        return self.__date.strftime("%B %d, %Y")

    def to_day_first_string(self) -> str:
        """Return the date as 'DD Month YYYY', e.g. 25 December 2021."""
        return self.__date.strftime("%d %B %Y")

    def __sub__(self, other: object) -> int:
        """Return the signed number of days from other to this date.

        Args:
            other: The Date to subtract.

        Returns:
            Days between the dates; positive if this date is later,
            negative if earlier, 0 if equal.
            NotImplemented is returned if other is not a Date, so Python
            raises TypeError for unsupported operands.
        """
        if not isinstance(other, Date):
            return NotImplemented
        return (self.__date - other.__date).days

    def increment(self) -> "Date":
        """Move this date forward one day and return self.

        Modifies the current object, similar to C++ pre-increment.
        datetime handles month, leap-year, and year boundaries.
        """
        self.__date += timedelta(days=1)
        return self

    def decrement(self) -> "Date":
        """Move this date back one day and return self.

        Modifies the current object, similar to C++ pre-decrement.
        """
        self.__date -= timedelta(days=1)
        return self


    def __str__(self) -> str:
        """Return the date as 'Month DD, YYYY', e.g. April 18, 2018."""
        return self.to_month_first_string()


    @classmethod
    def from_input(cls) -> "Date":
        """Prompt for month, day, and year and return a new Date.

        Returns:
            A new instance of cls built from the entered values.

        Raises:
            ValueError: If an entry is not an integer or the values do
                not form a valid date.
        """
        month = int(input("Enter month: "))
        day = int(input("Enter day: "))
        year = int(input("Enter year: "))
        return cls(month, day, year)

