from typing import Final

TAX_RATE: Final[float] = 0.18
TAX_RATE = 0.20  # Static type checkers should flag reassignment of a Final name.
