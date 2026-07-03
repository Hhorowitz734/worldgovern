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

    population: int
    """
    Population of nation.
    """

    economic_state: EconomicState
    """
    Economic State of nation.
    """
