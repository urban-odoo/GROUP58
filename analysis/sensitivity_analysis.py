from analysis.financial_analysis import financialAnalysis

class sensitivityAnalysis(financialAnalysis):

    def sensitivity_analysis(self):
        results = []
        self.inputhandler('sppu', 'vcpu', 'fc', 'us')
        
        if self.profit is None:
            self.profit = (self.sppu - self.vcpu) * self.us - self.fc
        # Vary selling price (+/- 10%, 20%)
        for change in [-0.2, -0.1, 0.1, 0.2]:
            new_price = self.sppu * (1 + change)
            profit = self.profit
            results.append((f"Price {int(change*100):+}%", new_price, profit))

        # Vary variable cost (+/- 10%, 20%)
        for change in [-0.2, -0.1, 0.1, 0.2]:
            new_vcost = self.vcpu * (1 + change)
            profit = self.profit
            results.append((f"Cost {int(change*100):+}%", new_vcost, profit))
        
        # Vary units sold (+/- 10%, 20%)
        for change in [-0.2, -0.1, 0.1, 0.2]:
            new_units = int(self.us * (1 + change))
            profit = self.profit
            results.append((f"Units {int(change*100):+}%", new_units, profit))
        print("\n\nSENSITIVITY ANALYSIS")
        print("-" * 40)   
        for label, val, profit in results:
                print(f"\n{label:<15} | {val:<7} | Profit: {profit:.2f}")
        self.sensitivityanalysis = results
    