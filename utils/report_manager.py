import json
from analysis.sensitivity_analysis import sensitivityAnalysis

class reportManager(sensitivityAnalysis):
    def generate_recommendations(self):
        recs = []
        if self.calculate_profit_metrics()["Profit Margin (%)"] < 20:
            recs.append("Consider increasing price to improve margins.")
        if self.calculate_profit_metrics()["Break-Even Units"] > 1000:
            recs.append("High break-even: Consider reducing fixed or variable costs.")
        for label, val, profit in self.sensitivityanalysis:
            if "Price +10%" in label and profit > self.calculate_profit_metrics()["Profit"]:
                recs.append("Increasing price by 10% may increase profit.")
            if "Cost -10%" in label and profit > self.calculate_profit_metrics()["Profit"]:
                recs.append("Reducing unit cost by 10% may improve profitability.")
            if "Volume +10%" in label and profit > self.calculate_profit_metrics()["Profit"]:
                recs.append("Increasing sales volume can improve profit.")
        return recs or ["\nNo strong recommendations, try running with new values."]
    def print_report(self):
        with open(self.filename, "a") as f:
            f.write("\n\nPROFITABILITY REPORT")
            f.write("-" * 40)
            for k, v in self.calculate_profit_metrics().items():
                f.write(f"\n{k:<20}: {v:.2f}")
            f.write("\n\nSENSITIVITY ANALYSIS")
            f.write("-" * 40)   
            for label, val, profit in self.sensitivityanalysis:
                f.write(f"\n{label:<15} | {val:<7} | Profit: {profit:.2f}")
            f.write("\n\nRECOMMENDATIONS")
            f.write("-" * 40)
            for r in self.generate_recommendations():
                f.write("\n"+r)

    def generate_report_file(self):
        with open(self.filename, "w") as f:
            f.write(f"Break-Even Analyzer and Profitability Calculator\n")
            f.write(f"Generated on: {self.date}\n")
            f.write("-" * 40 + "\n")
            f.write(f"Report for {self.cn}\n")
            f.write(f"Analyst: {self.an}\n")
        self.calculate_break_even_analyser()
        with open(self.filename, "a") as f:
            f.write("\n\nBREAK EVEN ANALYSIS REPORT")
            f.write("-" * 40)
            for key, value in self.breakeven.items():
                f.write(f"\n{key:<30}: {value:.2f}")
        self.analyse_pricing()
        with open(self.filename, "a") as f:
            f.write("\n\nPRICE ANALYSIS REPORT")
            f.write("-" * 40)
            for key, value in self.price_analysis.items():
                f.write(f"\n{key:<30}: {value:.2f}")
        self.calculate_investment()
        with open(self.filename, "a") as f:
            f.write("\n\nINVESTMENT ANALYSIS REPORT")
            f.write("-" * 40)
            for key, value in self.invt_analysis.items():
                f.write(f"\n{key}: {value:.2f}")
        
        self.sensitivity_analysis()
        self.print_report()
        json_metrics = {
            "company": self.cn,
            "analyst": self.an,
            "date": self.date,
            "revenue": self.calculate_profit_metrics()["Revenue"],
            "profit": self.calculate_profit_metrics()["Profit"],
            "recommendations": self.generate_recommendations(),
        }
        json_filename = self.filename.replace(".txt", ".json")
        with open(json_filename, "w") as jf:
            json.dump(json_metrics, jf, indent=4)
        
        

        print(f"JSON report generated: {json_filename}")
        
        print(f"Report generated: {self.filename}")
        

