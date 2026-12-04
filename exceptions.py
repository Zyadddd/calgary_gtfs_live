"""This file is for all custom exceptions."""


"""This first exception is to detect any invalid stop IDs when receiving new data."""
class InvalidStopError(ValueError):
    print("The stop ID you entered is unknown. Please input a valid stop ID.")
    pass
