"""Investment calculator widget."""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QSpinBox, QPushButton,
    QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView,
    QSplitter, QCheckBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QDoubleValidator

from src.calculators.investment import InvestmentCalculator
from src.ui.widgets.chart_widget import ChartWidget


class InvestmentCalcWidget(QWidget):
    """Widget for investment calculations and comparisons."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Set up the widget UI."""
        layout = QHBoxLayout(self)

        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)

        # Input group
        input_group = QGroupBox("Investment Parameters")
        form_layout = QFormLayout()

        self.initial_input = QLineEdit("10000")
        self.initial_input.setValidator(QDoubleValidator(0, 1e12, 2))
        form_layout.addRow("Initial Investment ($):", self.initial_input)

        self.monthly_input = QLineEdit("500")
        self.monthly_input.setValidator(QDoubleValidator(0, 1e9, 2))
        form_layout.addRow("Monthly Investment ($):", self.monthly_input)

        self.return_input = QLineEdit("10")
        self.return_input.setValidator(QDoubleValidator(-50, 100, 2))
        form_layout.addRow("Expected Return (%):", self.return_input)

        self.years_input = QSpinBox()
        self.years_input.setRange(1, 50)
        self.years_input.setValue(20)
        form_layout.addRow("Years:", self.years_input)

        self.inflation_input = QLineEdit("3")
        self.inflation_input.setValidator(QDoubleValidator(0, 50, 2))
        form_layout.addRow("Inflation Rate (%):", self.inflation_input)

        input_group.setLayout(form_layout)
        left_layout.addWidget(input_group)

        # Comparison group
        compare_group = QGroupBox("Compare Strategies")
        compare_layout = QVBoxLayout()

        self.compare_checkbox = QCheckBox("Show comparison")
        self.compare_checkbox.stateChanged.connect(self.calculate)
        compare_layout.addWidget(self.compare_checkbox)

        strategies_label = QLabel("Conservative: 5% | Moderate: 8% | Aggressive: 12%")
        strategies_label.setStyleSheet("color: #888;")
        compare_layout.addWidget(strategies_label)

        compare_group.setLayout(compare_layout)
        left_layout.addWidget(compare_group)

        # Calculate button
        calc_button = QPushButton("Calculate")
        calc_button.clicked.connect(self.calculate)
        calc_button.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
        """)
        left_layout.addWidget(calc_button)

        # Results group
        results_group = QGroupBox("Results")
        results_layout = QFormLayout()

        self.final_value_label = QLabel("$0.00")
        self.final_value_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #2196F3;")
        results_layout.addRow("Final Value:", self.final_value_label)

        self.total_invested_label = QLabel("$0.00")
        results_layout.addRow("Total Invested:", self.total_invested_label)

        self.total_return_label = QLabel("$0.00")
        self.total_return_label.setStyleSheet("color: #4CAF50;")
        results_layout.addRow("Total Return:", self.total_return_label)

        self.return_pct_label = QLabel("0%")
        results_layout.addRow("Return %:", self.return_pct_label)

        results_group.setLayout(results_layout)
        left_layout.addWidget(results_group)

        left_layout.addStretch()
        splitter.addWidget(left_panel)

        # Right panel
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)

        self.chart = ChartWidget()
        right_layout.addWidget(self.chart, stretch=2)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Year", "Invested", "Value", "Gain"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        right_layout.addWidget(self.table, stretch=1)

        splitter.addWidget(right_panel)
        splitter.setSizes([300, 700])

        layout.addWidget(splitter)

        self.calculate()

    def calculate(self):
        """Perform calculation and update display."""
        try:
            initial = float(self.initial_input.text() or 0)
            monthly = float(self.monthly_input.text() or 0)
            expected_return = float(self.return_input.text() or 0)
            years = self.years_input.value()
            inflation = float(self.inflation_input.text() or 0)

            result = InvestmentCalculator.calculate_returns(
                initial_investment=initial,
                monthly_investment=monthly,
                expected_return=expected_return,
                years=years,
                inflation_rate=inflation
            )

            # Update labels
            self.final_value_label.setText(f"${result.final_value:,.2f}")
            self.total_invested_label.setText(f"${result.total_invested:,.2f}")
            self.total_return_label.setText(f"${result.total_return:,.2f}")
            self.return_pct_label.setText(f"{result.return_percentage:.1f}%")

            # Update table
            self.table.setRowCount(len(result.yearly_data))
            for i, data in enumerate(result.yearly_data):
                self.table.setItem(i, 0, QTableWidgetItem(str(data["year"])))
                self.table.setItem(i, 1, QTableWidgetItem(f"${data['invested']:,.2f}"))
                self.table.setItem(i, 2, QTableWidgetItem(f"${data['value']:,.2f}"))
                self.table.setItem(i, 3, QTableWidgetItem(f"${data['gain']:,.2f}"))

            # Update chart
            if self.compare_checkbox.isChecked():
                strategies = [
                    {"name": "Conservative", "return": 5},
                    {"name": "Moderate", "return": 8},
                    {"name": "Aggressive", "return": 12},
                ]
                comparison = InvestmentCalculator.compare_strategies(
                    initial, monthly, years, strategies
                )
                self.chart.plot_comparison(comparison)
            else:
                import numpy as np
                years_arr = np.array([d["year"] for d in result.yearly_data])
                values_arr = np.array([d["value"] for d in result.yearly_data])
                self.chart.plot_growth(years_arr, values_arr, "Investment Growth")

        except ValueError:
            pass
