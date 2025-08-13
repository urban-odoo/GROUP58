from utils.report_manager import reportManager
class Menu(reportManager):
    def __init__(self):
        super().__init__(None, None, None, None, None, None, None, None, None, None, 'default')
        self.running = True

    def run(self):
        
        while self.running:
            print("MENU FOR BREAK-EVEN ANALYZER AND PROFITABILITY CALCULATOR")
            print("1. Calculate Break-Even Points")
            print("2. Implement Profitability Analysis")
            print("3. Analyze pricing strategies and margin optimization")
            print("4. Calculate return on investment and payback periods")
            print("5. Perform sensitivity analysis for different scenarios")
            print("6. Generate profitability reports")
            print("7. exit")
            # Process inputs
            choice = input("select choice: ").strip()
            try:
                if choice == "1":
                    self.calculate_break_even_analyser()
                elif choice == "2":
                    self.calculate_profit()
                elif choice == "3":
                    self.analyse_pricing()
                elif choice == "4":
                    self.calculate_investment()
                elif choice == "5":
                    self.sensitivity_analysis()
                
                elif choice == "6":
                    self.inputhandler('cn', 'an', 'date', 'fc', 'vcpu', 'sppu', 'us', 'te', 'ic', 'aci', 'filename', 'date')
                    
                    
                    self.generate_report_file()
                elif choice == "7":
                    print("Exiting the program.")
                    self.running = False
                else:
                    print("Invalid choice. Please try again.")
                    



            except (ValueError, AttributeError, ArithmeticError, TypeError, NameError, KeyError, IndexError) as e:
                print(f"Error: {e}")
def main():
    
    menu = Menu()
    menu.run()


if __name__ == "__main__":
    main()
