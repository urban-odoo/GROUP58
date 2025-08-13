import os
import datetime
import re
# handlers/input_handler.py
# This file handles user input for the financial report generation process.

class inputHandler:
    def __init__(self, cn, an, date, fc, vcpu, sppu, us, te, ic, aci, filename):
        self.cn = cn
        self.an = an
        self.date = date
        self.fc = fc
        self.vcpu = vcpu
        self.sppu = sppu
        self.us = us
        self.te = te
        self.ic = ic
        self.aci = aci
        self.breakeven = None 
        self.profit = None
        self.price_analysis = None
        self.invt_analysis = None
        self.sensitivityanalysis = None
        self.filename = filename + '_report.txt'
        self.input_check = True
    def inputhandler(self, *args):
        self.input_check = True
        #while self.input_check == True:
        try:
            for x in args:
                if x == 'cn':
                    if self.cn == None:
                        self.cn = input("Input Company Name: ")
                elif x == 'an':
                    if self.an == None:
                        self.an = input("Input Analyst Name: ")
                elif x == 'fc':
                    if self.fc == None:
                        self.fc = int(input("Input Total Fixed Cost: "))
                elif x == 'sppu':
                    if self.sppu == None:
                        self.sppu = int(input("Selling Price per Unit: "))
                elif x == 'vcpu':
                    if self.vcpu == None:
                        self.vcpu = int(input("Input Variable Cost Per Unit: "))
                elif x == 'us':
                    if self.us == None:
                        self.us = int(input("Units Sold: "))
                elif x == 'te':
                    if self.te == None:
                        self.te = int(input("Total Expenses: "))
                elif x == 'ic':
                    if self.ic == None:
                        self.ic = int(input("Investment Cost: "))
                elif x == 'aci':
                    if self.aci == None:
                        self.aci = int(input("Annual Cash Inflow: "))
                
                elif x == 'date':
                    if self.date == None:
                        self.date = datetime.datetime.now().strftime("%Y-%m-%d")
                elif x == 'filename':
                    if self.filename == 'default_report.txt':
                        safe_name = re.sub(r'\W+', '_', self.cn.lower()+self.date.lower())
                        os.makedirs("reports", exist_ok=True)
                        safe_path = os.path.join("reports", safe_name)
                        self.filename = safe_path + "_report.txt"
                self.validate_input()
                
        
        except (ValueError, AttributeError, ArithmeticError, TypeError, NameError, KeyError, IndexError) as e:
            print(f"Invalid input: {e}")
            self.inputhandler(*args)
            
    def validate_input(self):
        if self.sppu is not None:
            if self.sppu <= 0:
                self.sppu = None
                raise ValueError("Selling Price Per Unit must be greater than 0.")
        if self.vcpu is not None:
            if self.vcpu < 0:
                self.vcpu = None
                raise ValueError("Variable Cost Per Unit cannot be negative.")
        
        if self.vcpu is not None and self.sppu is not None:
            if self.vcpu >= self.sppu:
                self.vcpu = None
                self.sppu = None
                raise ValueError("Variable Cost must be less than Selling Price.")
        if self.fc is not None:
            if self.fc < 0:
                self.fc = None
                raise ValueError("Fixed Cost cannot be negative.")
        if self.us is not None:
            if self.us < 0:
                self.us = None
                raise ValueError("Units Sold must be zero or more.")
        if self.te is not None:
            if self.te < 0:
                self.te = None
                raise ValueError("Total Expenses (TE) cannot be negative.")
        if self.ic is not None:
            if self.ic <= 0:
                self.ic = None
                raise ValueError("Initial Investment (IC) must be greater than 0.")
        if self.aci is not None:
            if self.aci < 0:
                self.aci = None
                raise ValueError("Annual Cash Inflow (ACI) cannot be negative.")
        
        
        
        





