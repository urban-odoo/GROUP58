#  Financial Analysis System

A Python-based financial analysis system designed to compute key business metrics such as profit, profit margin, break-even units, return on investment (ROI), and payback period. Built with object-oriented principles and real-world applicability for business decision-making.

---

##  Features

- Profit computation based on unit economics
- Comprehensive profit metrics analysis
- Investment evaluation including ROI and payback period
- File-based report generation
- Input validation with error handling
- Unit-tested using Python's `unittest` framework

---

##  Project Structure

```
GROUP58/
│
├── analysis/
│   └── financial_analysis.py
|   └── sensitivity_analysis.py      # Core financial logic (class-based)
│
├── handler/
│   └── input_handler.py           # input handling
│
├── main.py                        # Entry point for running analysis
│
├── tests/
│   └── test_financial_analysis.py  # Unit tests for analysis logic
├── utils/
│   └── report_manager.py 
│
├── reports/                       #  Generated reports
│
└── README.md                      # Project overview and usage
```

---

## ️ Requirements

- Python 3.9+
- No external libraries required (uses Python standard library)

---





---

## ▶️ How to Run

### From `main.py`:

```bash
python main.py
```

You will be prompted to enter the required data. The program will output analysis results and generate a text-based report file.

---

##  Running Tests

To ensure the logic works as expected, run:

```bash
python -m unittest tests/test_financial_analysis.py
```

---

##  Sample Output

```
[] Revenue: 15000.0
[] Profit: 4000.0
[] ROI: 20.00%
[] Payback Period: 4.0 years
```

A report file (e.g., `redox_home2025_08_05_report.txt`) will be generated containing full analysis.

---

## ‍ Technologies Used

- `math` – For numeric operations
- `datetime` – For timestamping
- `json` – For potential data storage
- `unittest` – Testing framework
- `os` – File and path operations

---

##  Use Cases

- Business decision-making
- Financial forecasting
- Educational projects
- ROI estimation for startup investments

---

