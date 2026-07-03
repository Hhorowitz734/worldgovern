"""
Economic simulation settings.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class EconomicSettings:
    """
    Tunable constants for economic simulation.
    """

    base_gdp_growth: float = 0.02
    """
    Default GDP growth/tick.
    """

    income_tax_gdp_penalty_multiplier: float = 0.03
    """
    GDP growth penalty from income tax rate.
    """

    base_income_growth: float = 0.01
    """
    Default average income growth/tick.
    """

    income_tax_income_penalty_multiplier: float = 0.01
    """
    Average income growth penalty from income tax rate.
    """


# public object
economic_settings = EconomicSettings()
