"""
Main game state.
"""

from dataclasses import dataclass

from worldgovern.state.economy import EconomicState


@dataclass
class State:
    """
    Comprehensive state of nation.
    """

    name: str
    """
    Name of nation.
    """

    economic_state: EconomicState
    """
    Economic State of nation.
    """

    def __str__(self) -> str:
        """
        Return a formatted report of the nation's current state.

        Returns
        -------
        str
            Pretty printed state report.
        """
        return (
            "══════════════════════════════════════\n"
            f"         {self.name.upper()}\n"
            "══════════════════════════════════════\n"
            f"{self.economic_state}\n"
            "══════════════════════════════════════"
        )
