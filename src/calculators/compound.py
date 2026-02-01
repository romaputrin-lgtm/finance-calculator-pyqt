"""Compound interest calculator."""

import numpy as np
from dataclasses import dataclass


@dataclass
class CompoundResult:
    """Result of compound interest calculation."""

    final_amount: float
    total_interest: float
    yearly_data: list[dict]


class CompoundInterestCalculator:
    """Calculator for compound interest."""

    @staticmethod
    def calculate(
        principal: float,
        rate: float,
        years: int,
        compounds_per_year: int = 12,
        monthly_contribution: float = 0
    ) -> CompoundResult:
        """
        Calculate compound interest.

        Args:
            principal: Initial investment amount
            rate: Annual interest rate (as percentage, e.g., 10 for 10%)
            years: Number of years
            compounds_per_year: How often interest compounds per year
            monthly_contribution: Monthly additional contribution

        Returns:
            CompoundResult with final amount and yearly breakdown
        """
        r = rate / 100  # Convert percentage to decimal
        n = compounds_per_year
        yearly_data = []

        current_balance = principal
        total_contributions = principal

        for year in range(1, years + 1):
            # Calculate compound interest for the year
            start_balance = current_balance

            for month in range(12):
                # Add monthly contribution at start of each month
                current_balance += monthly_contribution
                total_contributions += monthly_contribution

                # Apply compound interest (monthly)
                if compounds_per_year == 12:
                    current_balance *= (1 + r / n)

            # If compounding is yearly
            if compounds_per_year == 1:
                current_balance = start_balance * (1 + r) + monthly_contribution * 12

            interest_earned = current_balance - total_contributions

            yearly_data.append({
                "year": year,
                "balance": round(current_balance, 2),
                "contributions": round(total_contributions, 2),
                "interest": round(interest_earned, 2)
            })

        return CompoundResult(
            final_amount=round(current_balance, 2),
            total_interest=round(current_balance - total_contributions + principal, 2),
            yearly_data=yearly_data
        )

    @staticmethod
    def calculate_simple(
        principal: float,
        rate: float,
        years: int,
        compounds_per_year: int = 12
    ) -> float:
        """
        Calculate simple compound interest without contributions.

        Formula: A = P(1 + r/n)^(nt)
        """
        r = rate / 100
        n = compounds_per_year
        t = years

        return principal * (1 + r / n) ** (n * t)

    @staticmethod
    def get_growth_data(
        principal: float,
        rate: float,
        years: int,
        compounds_per_year: int = 12
    ) -> tuple[np.ndarray, np.ndarray]:
        """
        Get data points for growth chart.

        Returns:
            Tuple of (time_points, balance_points)
        """
        months = np.arange(0, years * 12 + 1)
        r = rate / 100
        n = compounds_per_year

        # Calculate balance at each month
        balances = principal * (1 + r / n) ** (n * months / 12)

        return months / 12, balances
