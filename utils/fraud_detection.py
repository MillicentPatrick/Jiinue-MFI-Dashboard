class KenyanFraudDetector:
    def __init__(self):
        self.rules = {
            "crb_blacklist": {
                "threshold": 500,
                "message": {
                    "English": "CRB Blacklisted - Refer to Recovery Dept",
                    "Swahili": "Imekuwa kwenye CRB - Rejea Idara ya Malipo"
                }
            },
            "mpesa_structuring": {
                "window": "24h",
                "count": 5,
                "amount_range": "900-999"
            }
        }
    
    def check_mpesa_loopholes(self, transactions, crb_score):
        alerts = []
        if crb_score < self.rules["crb_blacklist"]["threshold"]:
            sub_1k = [tx for tx in transactions 
                     if 900 <= tx["Amount"] <= 999]
            if len(sub_1k) >= self.rules["mpesa_structuring"]["count"]:
                alerts.append({
                    "type": "structuring",
                    "risk": "high",
                    **self.rules["mpesa_structuring"]
                })
        return alerts