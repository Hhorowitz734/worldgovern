"""
Economic indicators state.
"""

from dataclasses import dataclass


@dataclass
class EconomicState:
    """
    Economic state of nation.
    """

    gdp: float
    """
    Gross domestic product.
    """

    population: int
    """
    Total population.
    """

    treasury_balance: float
    """
    Treasury balance.
    """

    average_income: float
    """
    Average income.
    """

    income_tax_rate: float
    """
    Income tax rate.
    """

    @property
    def income_tax_revenue(
        self,
    ) -> float:
        """
        Compute the income tax revenue.

        Returns
        -------
        float
            Income tax revenue.
        """
        return self.population * self.average_income * self.income_tax_rate
