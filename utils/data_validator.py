"""
Data validation utilities using the taxonomy system
"""

import pandas as pd
from data.taxonomy import DataValidator, DataClassifier

class DataFrameValidator:
    """Validate entire DataFrame against taxonomy rules"""
    
    def __init__(self):
        self.validator = DataValidator()
        self.classifier = DataClassifier()
        self.validation_results = {}
    
    def validate_transactions(self, df):
        """Validate transactions DataFrame"""
        results = {
            'client_id_valid': df['ClientID'].apply(self.validator.validate_client_id).mean(),
            'amount_valid': df['Amount'].apply(self.validator.validate_amount).mean(),
            'type_valid': df['TransactionType'].apply(self.validator.validate_transaction_type).mean(),
            'total_records': len(df)
        }
        results['overall_quality'] = sum(results.values()) / 3
        return results
    
    def validate_portfolio(self, df):
        """Validate portfolio DataFrame"""
        results = {
            'client_id_valid': df['ClientID'].apply(self.validator.validate_client_id).mean(),
            'amount_valid': df['LoanAmount'].apply(self.validator.validate_amount).mean(),
            'status_valid': df['Status'].apply(self.validator.validate_loan_status).mean(),
            'total_records': len(df)
        }
        results['overall_quality'] = sum(results.values()) / 3
        return results
    
    def validate_credit(self, df):
        """Validate credit DataFrame"""
        results = {
            'client_id_valid': df['ClientID'].apply(self.validator.validate_client_id).mean(),
            'score_valid': df['CreditScore'].apply(self.validator.validate_crb_score).mean(),
            'total_records': len(df)
        }
        results['overall_quality'] = sum(results.values()) / 2
        return results

def enhance_with_taxonomy(data):
    """Enhance data with taxonomy classifications"""
    enhanced_data = data.copy()
    
    if 'transactions' in enhanced_data:
        df = enhanced_data['transactions']
        df['County'] = df['Location'].apply(DataClassifier.map_town_to_county)
        df['Sensitivity'] = 'Confidential 🔐'
    
    if 'credit' in enhanced_data:
        df = enhanced_data['credit']
        df['RiskBand'] = df['CreditScore'].apply(DataClassifier.classify_crb_score)
        df['Sensitivity'] = 'Restricted 🔒🔐'
    
    if 'portfolio' in enhanced_data:
        df = enhanced_data['portfolio']
        df['LoanSizeCategory'] = df['LoanAmount'].apply(DataClassifier.classify_loan_size)
        df['Sensitivity'] = 'Confidential 🔐'
    
    return enhanced_data