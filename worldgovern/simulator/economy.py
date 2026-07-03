"""
Economic simulation logic.
"""

from worldgovern.settings import economic_settings
from worldgovern.state import EconomicState


class EconomySimulator:
    """
    Simulates economic change over time.
    """

    @staticmethod
    def income_tax_revenue(
        economic_state: EconomicState,
    ) -> float:
        """
        Compute income tax revenue.

        Parameters
        ----------
        economic_state : EconomicState
            Economic state dataclass.

        Returns
        -------
        float
            Current income tax revenue.
        """
        return economic_state.income_tax_revenue

    @staticmethod
    def update_treasury(
        economic_state: EconomicState,
    ) -> None:
        """
        Update treasury balance.

        Parameters
        ----------
        economic_state : EconomicState
            Economic state dataclass.
        """
        economic_state.treasury_balance += EconomySimulator.income_tax_revenue(
            economic_state
        )

    @staticmethod
    def update_gdp(
        economic_state: EconomicState,
    ) -> None:
        """
        Update GDP based on very simple growth model.

        Parameters
        ----------
        economic_state : EconomicState
            Economic state dataclass.
        """
        base_growth = economic_settings.base_income_growth
        tax_penalty = (
            economic_state.income_tax_rate
            * economic_settings.income_tax_gdp_penalty_multiplier
        )

        growth_rate = base_growth - tax_penalty
        economic_state.gdp *= 1 + growth_rate

    @staticmethod
    def update_average_income(
        economic_state: EconomicState,
    ) -> None:
        """
        Update average income based on GDP growth.

        Parameters
        ----------
        economic_state : EconomicState
            Economic state dataclass.
        """
        income_growth = economic_settings.base_income_growth
        tax_penalty = (
            economic_state.income_tax_rate
            * economic_settings.income_tax_income_penalty_multiplier
        )

        economic_state.average_income *= 1 + income_growth - tax_penalty

    @staticmethod
    def tick(
        economic_state: EconomicState,
    ) -> None:
        """
        Advance the economy by one turn.

        Parameters
        ----------
        economic_state : EconomicState
            Economic state dataclass.
        """
        EconomySimulator.update_treasury(economic_state)
        EconomySimulator.update_gdp(economic_state)
        EconomySimulator.update_average_income(economic_state)

    @staticmethod
    def tick_n_times(
        economic_state: EconomicState,
        n: int,
    ) -> None:
        """
        Average the economy by n ticks.

        Parameters
        ----------
        economic_state : EconomicState
            Economic state dataclass.
        n : int
            Number of times to tick.
        """
        for _i in range(n):
            EconomySimulator.tick(economic_state)
