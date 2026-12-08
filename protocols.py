from typing import Protocol


class Displayable(Protocol):
    def display_info(self) -> str:
        ...