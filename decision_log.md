
# Decision Log
## ECE-035 – Electronics Retail No-Cost EMI and Cashback Offer Engine

**Team ID:** E005-ECE-035

## Decision 1: Programming Language
- Decision: Python
- Reason: Python supports modular development, CSV processing and financial calculations.
- Status: Implemented

## Decision 2: Data Storage
- Decision: CSV files
- Reason: The project uses CSV input data and generates structured CSV output reports.
- Status: Implemented

## Decision 3: Project Structure
- Decision: Separate Python modules for EMI, cashback, returns, offers, customers, transactions and bundle calculations.
- Reason: Modular code improves readability, organization and maintainability.
- Status: Supporting modules created; main.py contains the central processing workflow.

## Decision 4: EMI Eligibility
- Decision: Apply the configured minimum bill amount, supported card eligibility and available EMI tenure.
- Reason: Purchases must satisfy the configured eligibility conditions before receiving EMI benefits.
- Status: Implemented in the current application.

## Decision 5: Cashback Limit
- Decision: Apply the monthly cashback cap for each customer and card combination.
- Reason: Cashback must remain within the configured monthly limit.
- Status: Implemented in the current application.

## Decision 6: Return Processing
- Decision: Check the return date against the configured seven-day return window.
- Reason: Cashback reversal must follow the configured return eligibility rules.
- Status: Implemented in the current application.

## Decision 7: Offer Recommendation
- Decision: Compare available EMI interest savings and cashback benefits.
- Reason: Recommend the payment option providing the higher calculated benefit.
- Additional Rule: When both benefits are equal, CASHBACK is selected.
- Status: Implemented in the current application.

## Decision 8: Testing
- Decision: Use Python unittest for automated application testing.
- Reason: Automated testing helps verify report generation, output structure and recommendation values.
- Status: Five automated tests implemented and passed successfully.

## Testing Results

Command:
python3 -m unittest discover -s tests -v

Test cases:
1. Offer summary generation.
2. EMI schedule generation.
3. Returns log generation.
4. Cashback report structure.
5. Payment recommendation values.

Result: All five tests passed.

## Team Notes
- Decisions should reflect the actual implementation.
- Changes to business rules should be documented.
- Additional business-rule-specific tests can be added to improve test coverage.
