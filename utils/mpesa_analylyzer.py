# utils/mpesa_analyzer.py
import re
from datetime import datetime

# ✅ Import taxonomy from your data folder
from data.mpesa_taxonomy import MPESA_TAXONOMY


class MpesaClassifier:
    def __init__(self):
        self.taxonomy = MPESA_TAXONOMY
        self.swahili_terms = {
            "deposit": "Wekeza",
            "withdrawal": "Kutoa",
            "suspicious": "Tishio"
        }

    def classify_transaction(self, transaction):
        """Main classification function"""
        classification = {
            "type": "unknown",
            "risk": "medium",
            "flags": []
        }

        # Code-based classification
        for t_type, details in self.taxonomy["transaction_types"].items():
            if transaction["code"] in details["codes"]:
                classification["type"] = t_type
                classification["risk"] = details["risk_level"]
                break

        # Amount-based flags
        if transaction["amount"] % 10000 == 0:
            classification["flags"].append("round_amount")
        
        # Time-based flags
        tx_time = datetime.strptime(transaction["time"], "%H:%M").time()
        if tx_time.hour < 6 or tx_time.hour > 22:
            classification["flags"].append("odd_hours")

        return classification

    def generate_ai_explanation(self, transaction, language="English"):
        classification = self.classify_transaction(transaction)

        return {
            "English": (
                f"Classification: {classification['type']}\n"
                f"Risk: {classification['risk']}\n"
                f"This round amount {classification['type']} at {transaction['time']} requires verification."
            ),
            "Swahili": (
                f"Aina: {self.swahili_terms.get(classification['type'], classification['type'])}\n"
                f"Hatari: {classification['risk']}\n"
                f"Kiasi hiki kilichozungukwa kinahitaji uthibitisho."
            )
        }[language]
