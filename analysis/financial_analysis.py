
import math
from handlers.input_handler import inputHandler
"""


Company Financial Analysis Tool
--------------------------------

This program performs comprehensive financial analysis for a given company.
It includes calculations for:

- Break-even analysis (units and revenue)
- Profitability metrics (profit margin, revenue, total cost)
- Pricing strategy insights (contribution margin, markup, gross/net margins)
- Investment evaluation (ROI, payback period)
- Sensitivity analysis (impact of changes in price, cost, and volume)
- Actionable profitability recommendations

It accepts user inputs such as fixed costs, variable costs, selling price,
units sold, total expenses, investment cost, and annual cash inflow,
and generates a detailed report saved as a `.txt` file with human-readable insights.

Standard libraries used: `json`, `os`, `datetime`, `math`, and `re`

"""


class financialAnalysis(inputHandler):
    
    def calculate_break_even_analyser(self):
        self.inputhandler( 'vcpu','sppu', 'fc')
        
        # Break Even Unit = Fixed Cost / Simple Price Per Unit - Input Variable Cost Per Unit
        BEU = self.fc/(self.sppu-self.vcpu)
        # Contribution Margin Ratio = Simple Price Per Unit - Input Variable Cost Per Unit / Selling Price
        CMR = (self.sppu-self.vcpu)/self.sppu
        BER = self.fc/CMR

        self.breakeven =  {
            "Break Even Unit (for products)": BEU,
            "Break-Even Revenue (for services or bundles)": BER
        }
        print("\n\nBREAK EVEN ANALYSIS REPORT")
        print("-" * 40)
        for key, value in self.breakeven.items():
            print(f"{key:<30}: {value:.2f}")
        


    def calculate_profit(self):
        self.inputhandler('sppu', 'vcpu', 'fc', 'us')
        
        self.profit = (self.sppu - self.vcpu) * self.us - self.fc
        print(f"\n\nThe Profit at {self.us} unit sold is {self.profit}")

    def analyse_pricing(self):
        """CM per Unit = Selling Price per Unit - Variable Cost per Unit
        CM Ratio = CM per Unit / Selling Price per Unit
        Break-Even Units = Fixed Costs / CM per Unit
        Break-Even Revenue = Fixed Costs / CM Ratio
        Units for Target Profit = (Fixed Costs + Target Profit) / CM per Unit
        Markup % = (Selling Price - Cost) / Cost × 100
        Gross Profit = Revenue - Cost of Goods Sold
        GPM = Gross Profit / Revenue × 100
        NPM = Net Profit / Revenue × 100
        PED = % Change in Quantity Demanded / % Change in Price
        Profit per Unit = Selling Price - Variable Cost - Fixed Cost per Unit
        Fixed Costs, Variable Cost per Unit, Selling Price per Unit, Contribution Margin, Break-Even Point, Profit at Given Sales Volume, Profit Margins
        """
        self.inputhandler('sppu', 'vcpu', 'fc', 'us', 'te', 'ic', 'aci')
        
        revenue = self.sppu * self.us
        cm = self.sppu-self.vcpu
        BEU = self.fc/(self.sppu-self.vcpu)
        pagsv = (self.us * cm) - self.fc
        gpm = ((revenue - (self.vcpu * self.us)) / revenue) * 100
        npm = ((pagsv - self.te) / revenue) * 100
        self.price_analysis = {
        "Revenue": round(revenue, 2),
        "Contribution Margin per Unit": round(cm, 2),
        "Break-Even Units": round(BEU, 2),
        "Profit at Given Sales": round(pagsv, 2),
        "Gross Profit Margin (%)": round(gpm, 2),
        "Net Profit Margin (%)": round(npm, 2)
    }
        print("\n\nPRICE ANALYSIS REPORT")
        print("-" * 40)
        for key, value in self.price_analysis.items():
            print(f"\n{key:<30}: {value:.2f}")
        

    def calculate_investment(self):
        """Investment Analysis: Return on Investment (ROI) = (Net Profit / Investment Cost) * 100
        Average Cost of Investment = Total Expenses / Investment Cost
        """
        self.inputhandler('sppu', 'vcpu', 'fc', 'us', 'te', 'ic', 'aci')
        if self.ic is None:
            self.ic = int(input("Investment Cost: "))

        
        if self.profit is None:
            self.profit = (self.sppu - self.vcpu) * self.us - self.fc
        
        net_profit = self.profit - self.te
        roi = (net_profit / self.ic) * 100
        payback_period = math.ceil(self.ic / self.aci)
        self.invt_analysis = {
            "Return on Investment (%)": round(roi, 2),
            "Payback Period": round(payback_period, 2)
        }
        print("\n\nINVESTMENT ANALYSIS REPORT")
        print("-" * 40)
        for key, value in self.invt_analysis.items():
            print(f"\n{key}: {value:.2f}")

   
    def calculate_profit_metrics(self):
        self.inputhandler('sppu', 'vcpu', 'fc', 'us')
        
        revenue = self.sppu * self.us
        variable_cost = self.vcpu * self.us
        total_cost = self.fc + variable_cost
        profit = revenue - total_cost
        margin = (profit / revenue) * 100 if revenue != 0 else 0
        break_even_units = self.fc / (self.sppu - self.vcpu) if self.sppu != self.vcpu else float('inf')
        return {
            "Revenue": revenue,
            "Variable Cost": variable_cost,
            "Total Cost": total_cost,
            "Profit": profit,
            "Profit Margin (%)": margin,
            "Break-Even Units": break_even_units
        }
    def value_validator(self):
        if self.sppu <= 0:
            raise ValueError("Selling Price Per Unit must be greater than 0.")

        if self.vcpu < 0:
            raise ValueError("Variable Cost Per Unit cannot be negative.")

        if self.vcpu >= self.sppu:
            raise ValueError("Variable Cost must be less than Selling Price.")

        if self.fc < 0:
            raise ValueError("Fixed Cost cannot be negative.")

        if self.us < 0:
            raise ValueError("Units Sold must be zero or more.")

        if self.te < 0:
            raise ValueError("Total Expenses (TE) cannot be negative.")

        if self.ic <= 0:
            raise ValueError("Initial Investment (IC) must be greater than 0.")

        if self.aci < 0:
            raise ValueError("Annual Cash Inflow (ACI) cannot be negative.")

       
        

