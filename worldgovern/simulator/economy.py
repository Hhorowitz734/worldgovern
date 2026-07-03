"""
Economic simulation logic.
"""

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
