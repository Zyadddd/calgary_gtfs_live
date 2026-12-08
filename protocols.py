from typing import Protocol

#protocol class displayable any class with the method display_info is displayable
class Displayable(Protocol):
    def display_info(self) -> str:
        ...