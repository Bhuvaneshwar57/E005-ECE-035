
# ECE-035 – Electronics Retail No-Cost EMI and Cashback Offer Engine

## 1. Project Overview

The Electronics Retail No-Cost EMI and Cashback Offer Engine is a Python-based application developed to evaluate different payment offers available to customers purchasing electronic products.

The system processes customer bills, product details, bank card offers, EMI configurations, cashback eligibility and product returns. It evaluates the available benefits and recommends a suitable payment option.

The application uses CSV files for input and output data storage.

## 2. Project Objectives

- Process electronics retail customer bills.
- Calculate applicable product bundle discounts.
- Check No-Cost EMI eligibility.
- Calculate EMI instalments and processing fees.
- Evaluate bank cashback offers.
- Apply monthly cashback limits.
- Process product returns and cashback reversals.
- Compare available benefits and recommend a payment option.
- Generate structured CSV reports.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3 |
| Data Storage | CSV files |
| Data Processing | Python CSV module |
| Financial Calculations | Decimal module |
| Date Processing | Python datetime module |
| Automated Testing | Python unittest |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |

## 4. System Architecture

The application follows a modular Python architecture.

### Main Processing Module

**main.py**

This is the central execution file. It reads input CSV files, processes bill and return commands, applies offer calculations and generates output reports.

### Supporting Modules

- **bundles.py:** Handles product bundle discount calculations.
- **emi.py:** Contains EMI-related calculation functions.
- **cashback.py:** Contains cashback calculation functionality.
- **offers.py:** Handles offer and discount calculations.
- **returns.py:** Contains return-related processing functions.
- **customer.py:** Contains customer-related functionality.
- **transaction.py:** Contains transaction-related functionality.
- **comparison.py:** Supports comparison of payment options.
- **startup.py:** Provides startup-related functionality.

## 5. Input Data Design

The application uses the following CSV input files:

| File | Purpose |
|---|---|
| cards.csv | Stores bank card information and offer availability. |
| offer_config.csv | Stores EMI, cashback, discount and return configurations. |
| bills.csv | Contains customer bill information. |
| bill_items.csv | Contains individual products in each bill. |
| returns.csv | Contains product return information. |
| commands.txt | Contains commands for processing bills and returns. |

## 6. Business Logic and Processing

### 6.1 Product Bundle Discounts

The system checks product combinations and applies configured bundle discounts.

Examples include:

- TV and soundbar combination receives a fixed discount.
- Phone and case combination receives a percentage discount on eligible case items.

### 6.2 EMI Eligibility

The system checks:

- Whether the selected bank card supports EMI.
- Whether the bill amount meets the minimum EMI amount.
- Whether the selected tenure is available in the configuration.

If these conditions are satisfied, EMI is considered available.

### 6.3 EMI Calculation

The system calculates the instalment amount using the eligible bill amount and selected tenure.

The configured annual interest rate is used to calculate the interest saved under the No-Cost EMI offer.

The processing fee is applied according to the configured bill threshold.

The final instalment is adjusted to ensure that the total instalment amount matches the required base amount.

### 6.4 Cashback Calculation

The cashback calculation considers:

- Card issuer.
- Cashback eligibility.
- Configured cashback percentage.
- Monthly cashback cap for each customer and card combination.
- Cashback already granted and reversed.

The cashback amount is restricted by the remaining monthly cap.

### 6.5 Return Processing

The system processes return commands using the configured return window.

It calculates the number of days between the bill date and return date and checks whether the return falls within the allowed period.

Eligible cashback reversals are recorded in the return log and cashback report.

### 6.6 Payment Option Recommendation

The system compares the available EMI and cashback benefits.

It selects the recommended option based on the calculated benefits.

The recommendation can be:

- EMI
- CASHBACK
- NONE

When both benefits are eligible and equal, the cashback option is selected.

## 7. Output Reports

The application generates four CSV output files.

### 7.1 offer_summary.csv

Contains bill-level information, discounts, EMI eligibility, instalment details, cashback eligibility and the recommended payment option.

### 7.2 emi_schedule.csv

Contains the EMI instalment schedule for processed bills.

### 7.3 returns_log.csv

Contains return information, return-window eligibility and cashback reversal details.

### 7.4 cashback_report.csv

Contains monthly cashback information, including granted cashback, reversed cashback, net liability and remaining cashback cap.

## 8. Execution Workflow

1. Start the application using main.py.
2. Load card and offer configuration data.
3. Read customer bills and product details.
4. Process bill commands.
5. Calculate bundle discounts.
6. Evaluate EMI eligibility and instalments.
7. Calculate cashback eligibility and available cashback.
8. Compare payment benefits and select a recommendation.
9. Process product return commands.
10. Generate the four output CSV reports.

## 9. Testing and Validation

An automated test suite has been created using Python's unittest framework.

Test file:

tests/test_engine.py

The following five tests are implemented:

1. Verify that offer_summary.csv is generated with 200 bill records and the expected columns.
2. Verify that emi_schedule.csv is generated with 339 instalment records.
3. Verify that returns_log.csv is generated with 15 return records.
4. Verify that cashback_report.csv contains the expected columns.
5. Verify that payment recommendations contain only EMI, CASHBACK or NONE.

Command used to execute the tests:

python3 -m unittest discover -s tests -v

All five automated tests passed successfully.

## 10. Project Execution

Prerequisites:

- Python 3 installed.
- Project files downloaded or cloned.
- Terminal or command-line access.

Run the application:

python3 main.py

Run the automated tests:

python3 -m unittest discover -s tests -v

## 11. Conclusion

The Electronics Retail No-Cost EMI and Cashback Offer Engine automates the evaluation of electronic retail payment offers.

It combines bundle discounts, EMI calculations, cashback limits, return processing and payment recommendations in one Python application.

The system generates structured CSV reports and includes an automated test suite to validate important output files and application results.

## 12. Project Repository and Demonstration

GitHub Repository:

https://github.com/Bhuvaneshwar57/E005-ECE-035.git

Project Demonstration Video:

https://drive.google.com/file/d/19j-N7JR4WIK74f3GS9dptYX-CUrVvkvO/view?usp=drivesdk
