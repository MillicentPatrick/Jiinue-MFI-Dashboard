"""
Jiinue MFI Data Taxonomy System
Comprehensive data classification and governance framework
"""

import re
from enum import Enum
from datetime import datetime
import pandas as pd

class SensitivityLevel(Enum):
    PUBLIC = "Public 🌐"
    INTERNAL = "Internal 🏢" 
    CONFIDENTIAL = "Confidential 🔐"
    RESTRICTED = "Restricted 🔒🔐"

class TransactionType(Enum):
    DEPOSIT = "Deposit 📥"
    WITHDRAWAL = "Withdrawal 📤"
    LOAN_REPAYMENT = "LoanRepayment"
    TRANSFER = "Transfer 🔄"
    
    @classmethod
    def get_categories(cls):
        return {
            'Deposit 📥': ['Business Deposit', 'Personal Savings', 'Loan Disbursement'],
            'Withdrawal 📤': ['Cash Withdrawal', 'Business Expense', 'Loan Repayment'],
            'Transfer 🔄': ['Internal Transfer', 'External Transfer']
        }

class LoanProductType(Enum):
    BUSINESS = "Business Loans 💼"
    AGRICULTURAL = "Agricultural Loans 🌱"
    EMERGENCY = "Emergency Loans 🚨"
    
    @classmethod
    def get_subcategories(cls):
        return {
            'Business Loans 💼': {
                'Micro-Enterprise': (0, 100000),
                'SME': (100001, 1000000),
                'Commercial': (1000001, float('inf'))
            },
            'Agricultural Loans 🌱': ['Seasonal Farming', 'Livestock', 'Agri-Equipment'],
            'Emergency Loans 🚨': ['Medical Emergency', 'Education Fee', 'Family Emergency']
        }

class BusinessSector(Enum):
    RETAIL = "Retail"
    AGRICULTURE = "Agriculture"
    SERVICES = "Services"
    MANUFACTURING = "Manufacturing"
    
    @classmethod
    def get_subcategories(cls):
        return {
            'Retail': ['Kiosk', 'Supermarket', 'Clothing', 'Electronics'],
            'Agriculture': ['Farming', 'Livestock', 'Dairy', 'Fisheries'],
            'Services': ['Salon', 'Transport', 'Repair', 'Consultancy'],
            'Manufacturing': ['Food Processing', 'Crafts', 'Textiles']
        }

# Kenyan Geographic Taxonomy
KENYAN_COUNTIES = {
    'Nairobi': ['Nairobi'],
    'Coastal': ['Mombasa', 'Malindi', 'Lamu', 'Kilifi', 'Kwale'],
    'Western': ['Kisumu', 'Kakamega', 'Bungoma', 'Busia', 'Siaya'],
    'Rift Valley': ['Nakuru', 'Eldoret', 'Kitale', 'Narok', 'Naivasha'],
    'Central': ['Nyeri', 'Thika', 'Muranga', 'Kiambu', 'Nyandarua'],
    'Eastern': ['Embu', 'Meru', 'Machakos', 'Kitui', 'Garissa'],
    'Nyanza': ['Kisii', 'Homabay', 'Migori', 'Kisumu'],
    'North Eastern': ['Wajir', 'Mandera', 'Marsabit']
}

# CRB Score Classification
CRB_SCORE_BANDS = {
    'Excellent': (800, 900),
    'Good': (700, 799),
    'Fair': (600, 699),
    'Poor': (500, 599),
    'High Risk': (300, 499)
}

class DataValidator:
    """Data validation and quality assurance"""
    
    @staticmethod
    def validate_client_id(client_id):
        """Validate ClientID format: JMC-XXXXX"""
        return bool(re.match(r'^JMC-\d{5}$', str(client_id)))
    
    @staticmethod
    def validate_crb_score(score):
        """Validate CRB score range: 300-900"""
        return 300 <= score <= 900 if pd.notna(score) else False
    
    @staticmethod
    def validate_amount(amount):
        """Validate transaction amount: non-negative, reasonable maximum"""
        return 0 <= amount <= 10000000  # Ksh 0-10M
    
    @staticmethod
    def validate_transaction_type(txn_type):
        """Validate transaction type"""
        valid_types = [t.value for t in TransactionType]
        return txn_type in valid_types
    
    @staticmethod
    def validate_loan_status(status):
        """Validate loan status"""
        valid_statuses = ['Active', 'Closed', 'Default', 'Pending', 'Approved', 'Rejected']
        return status in valid_statuses

class DataClassifier:
    """Classify data elements based on taxonomy"""
    
    @staticmethod
    def classify_sensitivity(field_name, value):
        """Classify data sensitivity level"""
        sensitivity_map = {
            'ClientID': SensitivityLevel.INTERNAL,
            'Name': SensitivityLevel.RESTRICTED,
            'NationalID': SensitivityLevel.RESTRICTED,
            'Amount': SensitivityLevel.CONFIDENTIAL,
            'CRB_Score': SensitivityLevel.CONFIDENTIAL,
            'Location': SensitivityLevel.INTERNAL,
            'BusinessType': SensitivityLevel.INTERNAL
        }
        return sensitivity_map.get(field_name, SensitivityLevel.INTERNAL)
    
    @staticmethod
    def classify_crb_score(score):
        """Classify CRB score into risk bands"""
        if pd.isna(score):
            return 'Unknown'
        
        for band, (min_score, max_score) in CRB_SCORE_BANDS.items():
            if min_score <= score <= max_score:
                return band
        return 'Invalid'
    
    @staticmethod
    def classify_loan_size(amount):
        """Classify loan amount into categories"""
        if amount <= 100000:
            return 'Micro-Enterprise'
        elif amount <= 1000000:
            return 'SME'
        else:
            return 'Commercial'
    
    @staticmethod
    def map_town_to_county(town):
        """Map Kenyan town to county"""
        if pd.isna(town):
            return 'Unknown'
        
        town = str(town).strip()
        for county, towns in KENYAN_COUNTIES.items():
            if town in towns:
                return county
        return 'Other'

# Data Quality Metrics
class DataQualityMetrics:
    """Track and calculate data quality metrics"""
    
    def __init__(self):
        self.metrics = {
            'completeness': 0.0,
            'accuracy': 0.0,
            'consistency': 0.0,
            'timeliness': 0.0
        }
    
    def calculate_completeness(self, df):
        """Calculate data completeness percentage"""
        total_cells = df.size
        missing_cells = df.isnull().sum().sum()
        return 1 - (missing_cells / total_cells) if total_cells > 0 else 0
    
    def calculate_accuracy(self, df, validation_rules):
        """Calculate data accuracy based on validation rules"""
        valid_records = 0
        total_records = len(df)
        
        for _, row in df.iterrows():
            if all(rule(row) for rule in validation_rules):
                valid_records += 1
        
        return valid_records / total_records if total_records > 0 else 0

# Example usage and testing
if __name__ == "__main__":
    print("Jiinue MFI Data Taxonomy System")
    print("=" * 40)
    
    # Test validation
    validator = DataValidator()
    print(f"Valid ClientID: {validator.validate_client_id('JMC-00123')}")
    print(f"Valid CRB Score: {validator.validate_crb_score(750)}")
    print(f"Valid Amount: {validator.validate_amount(50000)}")
    
    # Test classification
    classifier = DataClassifier()
    print(f"CRB Classification: {classifier.classify_crb_score(650)}")
    print(f"Loan Size Classification: {classifier.classify_loan_size(250000)}")
    print(f"County Mapping: {classifier.map_town_to_county('Nakuru')}")