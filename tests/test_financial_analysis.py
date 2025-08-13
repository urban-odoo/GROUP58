import unittest
from datetime import datetime
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analysis.financial_analysis import financialAnalysis

class TestFinancialAnalysis(unittest.TestCase):
    def setUp(self):
        self.analyzers = [
            financialAnalysis(
                cn="TestCorp",
                an="Analyst Joe",
                date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                fc=5000,
                vcpu=20,
                sppu=50,
                us=300,
                te=2000,
                ic=10000,
                aci=2500,
                filename="test_report1"
            ),
            financialAnalysis(
                cn="Ogba Net",
                an="Enoch Ademola",
                date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                fc=10000,
                vcpu=40,
                sppu=50,
                us=500,
                te=5000,
                ic=10000,
                aci=20500,
                filename="test_report2"
            ),
            financialAnalysis(
                cn="TestCorp 2",
                an="Analyst Joy",
                date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                fc=15000,
                vcpu=20,
                sppu=80,
                us=800,
                te=7000,
                ic=20000,
                aci=4500,
                filename="test_report3"
            )
        ]

    def test_calculate_profit(self):
        expected_profits = [
            (50 - 20) * 300 - 5000,   # 4000
            (50 - 40) * 500 - 10000,  # -5000
            (80 - 20) * 800 - 15000   # 33000
        ]
        for analyzer, expected in zip(self.analyzers, expected_profits):
            analyzer.calculate_profit()
            self.assertEqual(analyzer.profit, expected)

    def test_calculate_profit_metrics(self):
        for analyzer in self.analyzers:
            metrics = analyzer.calculate_profit_metrics()
            revenue = analyzer.sppu * analyzer.us
            variable_cost = analyzer.vcpu * analyzer.us
            total_cost = variable_cost + analyzer.fc
            profit = revenue - total_cost
            profit_margin = (profit / revenue) * 100 if revenue != 0 else 0
            breakeven_units = analyzer.fc / (analyzer.sppu - analyzer.vcpu) if (analyzer.sppu - analyzer.vcpu) != 0 else 0

            self.assertAlmostEqual(metrics["Revenue"], revenue)
            self.assertAlmostEqual(metrics["Variable Cost"], variable_cost)
            self.assertAlmostEqual(metrics["Total Cost"], total_cost)
            self.assertAlmostEqual(metrics["Profit"], profit)
            self.assertAlmostEqual(metrics["Profit Margin (%)"], profit_margin)
            self.assertAlmostEqual(metrics["Break-Even Units"], breakeven_units)

    def test_calculate_investment(self):
        for analyzer in self.analyzers:
            analyzer.calculate_profit()
            profit = analyzer.profit
            net_profit = profit - analyzer.te
            roi = (net_profit / analyzer.ic) * 100 if analyzer.ic != 0 else 0
            payback_period = analyzer.ic / analyzer.aci if analyzer.aci != 0 else 0

            analyzer.calculate_investment()

    def tearDown(self):
        for analyzer in self.analyzers:
            path = f"{analyzer.filename}"
            if os.path.exists(path):
                os.remove(path)

if __name__ == '__main__':
    unittest.main()
