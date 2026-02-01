"""Compound interest calculator widget."""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QSpinBox, QComboBox, QPushButton,
    QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView,
    QSplitter
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QDoubleValidator

from src.calculators.compound import CompoundInterestCalculator
from src.ui.widgets.chart_widget import ChartWidget


class CompoundInterestWidget(QWidget):
    """Widget for compound interest calculations."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Set up the widget UI."""
        layout = QHBoxLayout(self)

        # Create splitter for resizable panels
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel - inputs
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)

        # Input group
        input_group = QGroupBox("Parameters")
        form_layout = QFormLayout()

        # Principal
        self.principal_input = QLineEdit("10000")
        self.principal_input.setValidator(QDoubleValidator(0, 1e12, 2))
        form_layout.addRow("Initial Amount ($):", self.principal_input)

        # Interest rate
        self.rate_input = QLineEdit("10")
        self.rate_input.setValidator(QDoubleValidator(0, 100, 2))
        form_layout.addRow("Annual Rate (%):", self.rate_input)

        # Years
        self.years_input = QSpinBox()
        self.years_input.setRange(1, 50)
        self.years_input.setValue(10)
        form_layout.addRow("Years:", self.years_input)

        # Compounding frequency
        self.compound_freq = QComboBox()
        self.compound_freq.addItems(["Monthly (12x)", "Quarterly (4x)", "Yearly (1x)"])
        form_layout.addRow("Compounding:", self.compound_freq)

        # Monthly contribution
        self.contribution_input = QLineEdit("500")
        self.contribution_input.setValidator(QDoubleValidator(0, 1e9, 2))
        form_layout.addRow("Monthly Contribution ($):", self.contribution_input)

        input_group.setLayout(form_layout)
        left_layout.addWidget(input_group)

        # Calculate button
        calc_button = QPushButton("Calculate")
        calc_button.clicked.connect(self.calculate)
        calc_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        left_layout.addWidget(calc_button)

        # Results group
        results_group = QGroupBox("Results")
        results_layout = QFormLayout()

        self.final_amount_label = QLabel("$0.00")
        self.final_amount_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #4CAF50;")
        results_layout.addRow("Final Amount:", self.final_amount_label)

        self.total_interest_label = QLabel("$0.00")
        self.total_interest_label.setStyleSheet("font-size: 14px; color: #2196F3;")
        results_layout.addRow("Total Interest:", self.total_interest_label)

        self.total_contrib_label = QLabel("$0.00")
        results_layout.addRow("Total Contributions:", self.total_contrib_label)

        results_group.setLayout(results_layout)
        left_layout.addWidget(results_group)

        left_layout.addStretch()
        splitter.addWidget(left_panel)

        # Right panel - chart and table
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)

        # Chart
        self.chart = ChartWidget()
        right_layout.addWidget(self.chart, stretch=2)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Year", "Balance", "Contributions", "Interest"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        right_layout.addWidget(self.table, stretch=1)

        splitter.addWidget(right_panel)
        splitter.setSizes([300, 700])

        layout.addWidget(splitter)

        # Initial calculation
        self.calculate()

    def get_compound_frequency(self) -> int:
        """Get compounding frequency from combo box."""
        index = self.compound_freq.currentIndex()
        return [12, 4, 1][index]

    def calculate(self):
        """Perform calculation and update display."""
        try:
            principal = float(self.principal_input.text() or 0)
            rate = float(self.rate_input.text() or 0)
            years = self.years_input.value()
            compounds = self.get_compound_frequency()
            contribution = float(self.contribution_input.text() or 0)

            result = CompoundInterestCalculator.calculate(
                principal=principal,
                rate=rate,
                years=years,
                compounds_per_year=compounds,
                monthly_contribution=contribution
            )

            # Update labels
            self.final_amount_label.setText(f"${result.final_amount:,.2f}")
            self.total_interest_label.setText(f"${result.total_interest:,.2f}")

            total_contrib = principal + (contribution * 12 * years)
            self.total_contrib_label.setText(f"${total_contrib:,.2f}")

            # Update table
            self.table.setRowCount(len(result.yearly_data))
            for i, data in enumerate(result.yearly_data):
                self.table.setItem(i, 0, QTableWidgetItem(str(data["year"])))
                self.table.setItem(i, 1, QTableWidgetItem(f"${data['balance']:,.2f}"))
                self.table.setItem(i, 2, QTableWidgetItem(f"${data['contributions']:,.2f}"))
                self.table.setItem(i, 3, QTableWidgetItem(f"${data['interest']:,.2f}"))

            # Update chart
            self.chart.plot_breakdown(result.yearly_data, "Investment Growth")

        except ValueError:
            pass
