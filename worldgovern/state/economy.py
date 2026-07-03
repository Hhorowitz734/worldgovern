"""
Economic indicators state.
"""

from dataclasses import dataclass


@dataclass
class EconomicState:
    """
    Economic state of nation.
    """

    gdp: int
    """
    Gross domestic product.
    """
