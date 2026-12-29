
# ECE-035 – Electronics Retail No-Cost EMI and Cashback Offer Engine

## Project Overview

The Electronics Retail No-Cost EMI and Cashback Offer Engine is a Python-based application that evaluates payment offers for electronics retail transactions.

The system processes customer bills, product details, bank card configurations, EMI offers, cashback eligibility and product returns. It compares available benefits and recommends a suitable payment option.

## Project Objectives

- Process electronics retail bills.
- Calculate product bundle discounts.
- Check No-Cost EMI eligibility.
- Calculate EMI instalments and processing fees.
- Evaluate cashback offers and monthly cashback limits.
- Process returns and cashback reversals.
- Recommend the most beneficial payment option.
- Generate structured CSV reports.

## Technologies Used

- Python 3
- CSV file handling
- Decimal module
- Datetime module
- Python unittest
- Git and GitHub

## Project Structure

```text
E005-ECE-035/
│
├── main.py
├── bundles.py
├── cashback.py
├── comparison.py
├── customer.py
├── emi.py
├── offers.py
├── returns.py
├── startup.py
├── transaction.py
│
├── cards.csv
├── offer_config.csv
├── bills.csv
├── bill_items.csv
├── returns.csv
├── commands.txt
│
├── offer_summary.csv
├── emi_schedule.csv
├── returns_log.csv
├── cashback_report.csv
│
├── tests/
│   └── test_engine.py
│
├── docs/
│   ├── Design_Document.md
│   └── Design_Document.pdf
│
├── decision_log.md
└── README.md
```

## Input Files

| File | Description |
|---|---|
| cards.csv | Bank card information and offer availability |
| offer_config.csv | EMI, cashback, discount and return configurations |
| bills.csv | Customer bill information |
| bill_items.csv | Individual products in bills |
| returns.csv | Product return information |
| commands.txt | Bill and return processing commands |

## Main Features

### 1. Bundle Discount Calculation

Calculates configured discounts for eligible product combinations, including TV and soundbar combinations and phone and case combinations.

### 2. No-Cost EMI

Checks EMI eligibility based on card availability, minimum bill amount and supported tenure.

Calculates instalments, processing fees and interest savings.

### 3. Cashback Calculation

Evaluates cashback eligibility based on card configuration, cashback percentage and monthly cashback cap.

### 4. Return Processing

Checks the configured return window and records eligible cashback reversals.

### 5. Payment Recommendation

Compares the available EMI and cashback benefits and recommends one of the following:

- EMI
- CASHBACK
- NONE

## Output Files

The application generates four CSV reports.

| Output File | Description |
|---|---|
| offer_summary.csv | Bill-level discounts, EMI, cashback and recommendations |
| emi_schedule.csv | EMI instalment details |
| returns_log.csv | Return eligibility and cashback reversal details |
| cashback_report.csv | Monthly cashback liability and remaining cap |

## Installation and Execution

### Prerequisites

- Python 3 installed.
- Git installed.
- Terminal or command-line access.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Bhuvaneshwar57/E005-ECE-035.git
```

### Step 2: Open the Project Folder

```bash
cd E005-ECE-035
```

### Step 3: Run the Application

```bash
python3 main.py
```

The application processes the input data and generates the four output CSV files.

## Testing

The project includes an automated test suite using Python's unittest framework.

Run the tests:

```bash
python3 -m unittest discover -s tests -v
```

### Test Coverage

The test suite checks:

1. Offer summary CSV generation and record count.
2. EMI schedule generation and record count.
3. Returns log generation and record count.
4. Cashback report column structure.
5. Valid payment recommendation values.

**Latest test result:** 5 tests passed successfully.

## Project Documentation

The detailed design document is available at:

`docs/Design_Document.pdf`

The project decision log is available at:

`decision_log.md`

## GitHub Repository

https://github.com/Bhuvaneshwar57/E005-ECE-035

## Project Demonstration Video

https://drive.google.com/file/d/19j-N7JR4WIK74f3GS9dptYX-CUrVvkvO/view?usp=drivesdk
