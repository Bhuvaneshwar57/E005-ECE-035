
import csv
import subprocess
import sys
import unittest
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent


class OfferEngineTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=PROJECT_DIR,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"Offer engine failed:\n{result.stderr}"
            )

    def read_csv(self, filename):
        path = PROJECT_DIR / filename
        self.assertTrue(path.exists(), f"{filename} was not created")

        with open(path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            return reader.fieldnames, rows

    def test_offer_summary_created(self):
        headers, rows = self.read_csv("offer_summary.csv")
        self.assertEqual(len(rows), 200)

        expected = [
            "bill_id", "customer_id", "bill_date",
            "card_issuer", "gross_amount", "bundle_discount",
            "bill_amount", "emi_available", "tenure_months",
            "instalment", "last_instalment", "processing_fee",
            "interest_saved", "cashback_eligible",
            "cashback_amount", "recommended_option",
            "benefit_amount"
        ]

        self.assertEqual(headers, expected)

    def test_emi_schedule_created(self):
        _, rows = self.read_csv("emi_schedule.csv")
        self.assertEqual(len(rows), 339)

    def test_returns_log_created(self):
        _, rows = self.read_csv("returns_log.csv")
        self.assertEqual(len(rows), 15)

    def test_cashback_report_created(self):
        headers, rows = self.read_csv("cashback_report.csv")

        expected = [
            "month", "customer_id", "card_issuer",
            "cashback_granted", "cashback_reversed",
            "net_liability", "cap_remaining"
        ]

        self.assertEqual(headers, expected)

    def test_recommendation_values(self):
        _, rows = self.read_csv("offer_summary.csv")

        allowed = {"EMI", "CASHBACK", "NONE"}

        for row in rows:
            self.assertIn(row["recommended_option"], allowed)


if __name__ == "__main__":
    unittest.main(verbosity=2)
