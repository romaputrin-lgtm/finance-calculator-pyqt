"""Investment calculator."""

import numpy as np
from dataclasses import dataclass


@dataclass
class InvestmentResult:
    """Result of investment calculation."""

    total_invested: float
    final_value: float
    total_return: float
    return_percentage: float
    yearly_data: list[dict]


class InvestmentCalculator:
    """Calculator for investment returns."""

    @staticmethod
    def calculate_returns(
        initial_investment: float,
        monthly_investment: float,
        expected_return: float,
        years: int,
        inflation_rate: float = 0
    ) -> InvestmentResult:
        """
        Calculate investment returns over time.

        Args:
            initial_investment: Starting amount
            monthly_investment: Monthly contribution
            expected_return: Expected annual return (percentage)
            years: Investment period in years
            inflation_rate: Annual inflation rate (percentage)

        Returns:
            InvestmentResult with breakdown
        """
        annual_return = expected_return / 100
        annual_inflation = inflation_rate / 100
        real_return = (1 + annual_return) / (1 + annual_inflation) - 1

        yearly_data = []
        balance = initial_investment
        total_invested = initial_investment

        for year in range(1, years + 1):
            # Monthly contributions with returns
            for _ in range(12):
                balance += monthly_investment
                total_invested += monthly_investment
                balance *= (1 + real_return / 12)

            yearly_data.append({
                "year": year,
                "invested": round(total_invested, 2),
                "value": round(balance, 2),
                "gain": round(balance - total_invested, 2)
            })

        total_return = balance - total_invested
        return_pct = (total_return / total_invested) * 100 if total_invested > 0 else 0

        return InvestmentResult(
            total_invested=round(total_invested, 2),
            final_value=round(balance, 2),
            total_return=round(total_return, 2),
            return_percentage=round(return_pct, 2),
            yearly_data=yearly_data
        )

    @staticmethod
    def compare_strategies(
        initial: float,
        monthly: float,
        years: int,
        strategies: list[dict]
    ) -> list[dict]:
        """
        Compare multiple investment strategies.

        Args:
            initial: Initial investment
            monthly: Monthly contribution
            years: Investment period
            strategies: List of dicts with 'name' and 'return' keys

        Returns:
            List of results for each strategy
        """
        results = []

        for strategy in strategies:
            calc = InvestmentCalculator.calculate_returns(
                initial_investment=initial,
                monthly_investment=monthly,
                expected_return=strategy["return"],
                years=years
            )

            results.append({
                "name": strategy["name"],
                "return_rate": strategy["return"],
                "final_value": calc.final_value,
                "total_return": calc.total_return,
                "yearly_data": calc.yearly_data
            })

        return results

    @staticmethod
    def calculate_required_monthly(
        target_amount: float,
        years: int,
        expected_return: float,
        initial_investment: float = 0
    ) -> float:
        """
        Calculate required monthly investment to reach a target.

        Args:
            target_amount: Target amount to reach
            years: Years to reach the target
            expected_return: Expected annual return (percentage)
            initial_investment: Starting amount

        Returns:
            Required monthly investment
        """
        r = expected_return / 100 / 12  # Monthly rate
        n = years * 12  # Total months

        # Future value of initial investment
        fv_initial = initial_investment * (1 + r) ** n

        # Amount needed from monthly contributions
        amount_needed = target_amount - fv_initial

        if amount_needed <= 0:
            return 0

        # PMT formula for future value of annuity
        if r == 0:
            return amount_needed / n

        monthly = amount_needed * r / ((1 + r) ** n - 1)
        return round(monthly, 2)
