"""Chart widget for displaying financial graphs."""

from PyQt6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np


class ChartWidget(QWidget):
    """Widget for displaying matplotlib charts."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Set up the chart widget."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Create matplotlib figure
        self.figure = Figure(figsize=(8, 5), dpi=100)
        self.figure.patch.set_facecolor('#2b2b2b')
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        self.ax = self.figure.add_subplot(111)
        self._style_axis()

    def _style_axis(self):
        """Apply dark theme styling to axis."""
        self.ax.set_facecolor('#2b2b2b')
        self.ax.tick_params(colors='white')
        self.ax.xaxis.label.set_color('white')
        self.ax.yaxis.label.set_color('white')
        self.ax.title.set_color('white')
        for spine in self.ax.spines.values():
            spine.set_color('#555555')

    def plot_growth(self, years: np.ndarray, values: np.ndarray, title: str = "Capital Growth"):
        """Plot capital growth over time."""
        self.ax.clear()
        self._style_axis()

        self.ax.fill_between(years, values, alpha=0.3, color='#4CAF50')
        self.ax.plot(years, values, color='#4CAF50', linewidth=2)

        self.ax.set_xlabel('Years')
        self.ax.set_ylabel('Value')
        self.ax.set_title(title)
        self.ax.grid(True, alpha=0.3, color='#555555')

        # Format y-axis with currency
        self.ax.yaxis.set_major_formatter(
            lambda x, p: f'${x:,.0f}'
        )

        self.figure.tight_layout()
        self.canvas.draw()

    def plot_comparison(self, data: list[dict], title: str = "Strategy Comparison"):
        """Plot comparison of multiple strategies."""
        self.ax.clear()
        self._style_axis()

        colors = ['#4CAF50', '#2196F3', '#FF9800', '#E91E63', '#9C27B0']

        for i, strategy in enumerate(data):
            years = [d['year'] for d in strategy['yearly_data']]
            values = [d['value'] for d in strategy['yearly_data']]
            color = colors[i % len(colors)]

            self.ax.plot(
                years, values,
                color=color,
                linewidth=2,
                label=f"{strategy['name']} ({strategy['return_rate']}%)"
            )

        self.ax.set_xlabel('Years')
        self.ax.set_ylabel('Value')
        self.ax.set_title(title)
        self.ax.legend(loc='upper left', facecolor='#2b2b2b', labelcolor='white')
        self.ax.grid(True, alpha=0.3, color='#555555')

        self.ax.yaxis.set_major_formatter(
            lambda x, p: f'${x:,.0f}'
        )

        self.figure.tight_layout()
        self.canvas.draw()

    def plot_breakdown(self, yearly_data: list[dict], title: str = "Investment Breakdown"):
        """Plot stacked bar chart of contributions vs interest."""
        self.ax.clear()
        self._style_axis()

        years = [d['year'] for d in yearly_data]
        contributions = [d['contributions'] for d in yearly_data]
        interests = [d['interest'] for d in yearly_data]

        width = 0.8
        self.ax.bar(years, contributions, width, label='Contributions', color='#2196F3')
        self.ax.bar(years, interests, width, bottom=contributions, label='Interest', color='#4CAF50')

        self.ax.set_xlabel('Year')
        self.ax.set_ylabel('Value')
        self.ax.set_title(title)
        self.ax.legend(loc='upper left', facecolor='#2b2b2b', labelcolor='white')
        self.ax.grid(True, alpha=0.3, color='#555555', axis='y')

        self.ax.yaxis.set_major_formatter(
            lambda x, p: f'${x:,.0f}'
        )

        self.figure.tight_layout()
        self.canvas.draw()
