"""Main application window."""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QTabWidget,
    QMenuBar, QMenu, QStatusBar, QMessageBox, QFileDialog
)
from PyQt6.QtGui import QAction
from PyQt6.QtCore import Qt

from src.ui.widgets.compound_interest import CompoundInterestWidget
from src.ui.widgets.investment_calc import InvestmentCalcWidget


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Finance Calculator")
        self.setMinimumSize(1000, 700)
        self.setup_ui()
        self.setup_menu()
        self.apply_dark_theme()

    def setup_ui(self):
        """Set up the main UI."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(10, 10, 10, 10)

        # Tab widget
        self.tabs = QTabWidget()
        self.tabs.addTab(CompoundInterestWidget(), "Compound Interest")
        self.tabs.addTab(InvestmentCalcWidget(), "Investment Calculator")

        layout.addWidget(self.tabs)

        # Status bar
        self.statusBar().showMessage("Ready")

    def setup_menu(self):
        """Set up the menu bar."""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("File")

        export_action = QAction("Export to PDF", self)
        export_action.triggered.connect(self.export_pdf)
        file_menu.addAction(export_action)

        file_menu.addSeparator()

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Help menu
        help_menu = menubar.addMenu("Help")

        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def export_pdf(self):
        """Export current view to PDF."""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export to PDF", "", "PDF Files (*.pdf)"
        )

        if file_path:
            try:
                # Get current tab's chart
                current_widget = self.tabs.currentWidget()
                if hasattr(current_widget, 'chart'):
                    current_widget.chart.figure.savefig(
                        file_path,
                        format='pdf',
                        bbox_inches='tight',
                        facecolor='#2b2b2b'
                    )
                    self.statusBar().showMessage(f"Exported to {file_path}")
                    QMessageBox.information(self, "Success", "PDF exported successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to export: {e}")

    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self,
            "About Finance Calculator",
            "Finance Calculator v1.0.0\n\n"
            "A desktop application for financial calculations:\n"
            "- Compound interest calculator\n"
            "- Investment returns calculator\n"
            "- Strategy comparison\n"
            "- Chart visualization\n\n"
            "Built with PyQt6 and matplotlib"
        )

    def apply_dark_theme(self):
        """Apply dark theme stylesheet."""
        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
            }

            QGroupBox {
                border: 1px solid #3c3c3c;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
            }

            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }

            QLineEdit, QSpinBox, QComboBox {
                background-color: #2b2b2b;
                border: 1px solid #3c3c3c;
                border-radius: 3px;
                padding: 5px;
                color: #ffffff;
            }

            QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
                border: 1px solid #4CAF50;
            }

            QTableWidget {
                background-color: #2b2b2b;
                border: 1px solid #3c3c3c;
                gridline-color: #3c3c3c;
            }

            QTableWidget::item {
                padding: 5px;
            }

            QHeaderView::section {
                background-color: #3c3c3c;
                padding: 5px;
                border: none;
            }

            QTabWidget::pane {
                border: 1px solid #3c3c3c;
                border-radius: 5px;
            }

            QTabBar::tab {
                background-color: #2b2b2b;
                padding: 10px 20px;
                margin-right: 2px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
            }

            QTabBar::tab:selected {
                background-color: #3c3c3c;
            }

            QMenuBar {
                background-color: #2b2b2b;
            }

            QMenuBar::item:selected {
                background-color: #3c3c3c;
            }

            QMenu {
                background-color: #2b2b2b;
                border: 1px solid #3c3c3c;
            }

            QMenu::item:selected {
                background-color: #4CAF50;
            }

            QStatusBar {
                background-color: #2b2b2b;
            }

            QScrollBar:vertical {
                background-color: #2b2b2b;
                width: 12px;
            }

            QScrollBar::handle:vertical {
                background-color: #3c3c3c;
                border-radius: 6px;
            }

            QCheckBox {
                spacing: 5px;
            }

            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }

            QCheckBox::indicator:unchecked {
                border: 2px solid #3c3c3c;
                background-color: #2b2b2b;
                border-radius: 3px;
            }

            QCheckBox::indicator:checked {
                background-color: #4CAF50;
                border: 2px solid #4CAF50;
                border-radius: 3px;
            }
        """)
