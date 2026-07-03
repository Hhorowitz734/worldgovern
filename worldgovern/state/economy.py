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

    def __str__(self) -> str:
        """
        Return a formatted economic report.

        Returns
        -------
        str
            Pretty printed economic state.
        """
        return (
            "Economic State\n"
            "==============\n"
            f"GDP:                ${self.gdp:,.2f}\n"
            f"Population:         {self.population:,}\n"
            f"Treasury:           ${self.treasury_balance:,.2f}\n"
            f"Average Income:     ${self.average_income:,.2f}\n"
            f"Income Tax Rate:    {self.income_tax_rate:.1%}\n"
            f"Income Tax Revenue: ${self.income_tax_revenue:,.2f}"
        )
