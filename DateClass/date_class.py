"""A Python wrapper class around datetime.date.
 
This module defines Date, a class that stores and validates a single
calendar date. Date wraps a datetime.date object internally rather than
storing separate month, day, and year integers, which keeps the three
components from ever becoming inconsistent with each other.
"""
 
from datetime import date
import calendar
 
 
class Date:
    """Represent a validated calendar date using datetime.date.
 
    Invalid dates raise ValueError. The month, day, and year are
    available through read-only properties. Leap-year checks and
    last-day-of-month lookups are available both for the date stored
    in this object and, via static methods, for any supplied year or
    month/year pair.
    """
 
    def __init__(self, month: int = 1, day: int = 1, year: int = 1900) -> None:
        """Initialize a Date from a month, day, and year.
 
        Args:
            month: The calendar month (1-12). Defaults to 1.
            day: The day of the month. Defaults to 1.
            year: The calendar year. Defaults to 1900.
 
        Raises:
            ValueError: If month, day, and year do not form a valid
                calendar date. No default date is substituted; the
                exception from datetime.date is allowed to propagate.
        """
        # date() itself performs full calendar validation, so there is
        # no need to duplicate range checks here.
        self.__date = date(year, month, day)
 
    @property
    def month(self) -> int:
        """int: The month (1-12) of the stored date. Read-only."""
        return self.__date.month
 
    @property
    def day(self) -> int:
        """int: The day of the month of the stored date. Read-only."""
        return self.__date.day
 
    @property
    def year(self) -> int:
        """int: The year of the stored date. Read-only."""
        return self.__date.year
 
    def set_date(self, month: int, day: int, year: int) -> None:
        """Replace the entire stored date.
 
        Args:
            month: The new calendar month (1-12).
            day: The new day of the month.
            year: The new calendar year.
 
        Raises:
            ValueError: If the new month, day, and year do not form a
                valid calendar date. The previously stored date is
                left unchanged if construction fails.
        """
        # Build the replacement date first. If this raises, the
        # assignment below never happens, so the old date survives.
        new_date = date(year, month, day)
        self.__date = new_date
 
    def is_leap_year(self) -> bool:
        """Determine whether the stored year is a leap year.
 
        Returns:
            True if the year of the stored date is a leap year,
            False otherwise.
        """
        return calendar.isleap(self.__date.year)
 
    @staticmethod
    def is_year_leap(year: int) -> bool:
        """Determine whether a supplied year is a leap year.
 
        Args:
            year: The year to check.
 
        Returns:
            True if the given year is a leap year, False otherwise.
        """
        return calendar.isleap(year)
 
    def last_day(self) -> int:
        """Return the final valid day of the stored month.
 
        Returns:
            The number of days in the stored date's month and year
            (e.g. 28, 29, 30, or 31).
        """
        return calendar.monthrange(self.__date.year, self.__date.month)[1]
 
    @staticmethod
    def last_day_of_month(month: int, year: int) -> int:
        """Return the final valid day of a supplied month and year.
 
        Args:
            month: The calendar month (1-12).
            year: The calendar year.
 
        Returns:
            The number of days in the given month and year.
        """
        return calendar.monthrange(year, month)[1]
 
    def to_numeric_string(self) -> str:
        """Return the stored date as MM/DD/YYYY.
 
        Returns:
            A string such as "12/25/2021".
        """
        return self.__date.strftime("%m/%d/%Y")
 
    def to_month_first_string(self) -> str:
        """Return the stored date as "Month DD, YYYY".
 
        Returns:
            A string such as "December 25, 2021".
        """
        return self.__date.strftime("%B %d, %Y")
 
    def to_day_first_string(self) -> str:
        """Return the stored date as "DD Month YYYY".
 
        Returns:
            A string such as "25 December 2021".
        """
        return self.__date.strftime("%d %B %Y")