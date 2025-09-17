"""
Credit Reference Bureau (CRB) Data Taxonomy
Metropol CRB integration and score interpretation
"""

CRB_TAXONOMY = {
    'score_bands': {
        'Excellent': {'range': (800, 900), 'color': '#2E8B57', 'risk': 'Low'},
        'Good': {'range': (700, 799), 'color': '#3CB371', 'risk': 'Low-Medium'},
        'Fair': {'range': (600, 699), 'color': '#FFD700', 'risk': 'Medium'},
        'Poor': {'range': (500, 599), 'color': '#FF8C00', 'risk': 'High'},
        'High Risk': {'range': (300, 499), 'color': '#FF4500', 'risk': 'Very High'}
    },
    
    'blacklist_categories': {
        'Credit Default': {'duration': 5, 'severity': 'High'},
        'Check Dishonor': {'duration': 2, 'severity': 'Medium'},
        'Fraud': {'duration': 7, 'severity': 'Very High'},
        'Bankruptcy': {'duration': 5, 'severity': 'High'}
    },
    
    'reporting_parameters': {
        'minimum_reporting_amount': 1000,  # Ksh
        'reporting_period_days': 30,
        'dispute_resolution_days': 21,
        'blacklist_duration_years': 5
    },
    
    'inquiry_types': {
        'New Loan Application': {'impact': 'Medium', 'retention_days': 365},
        'Credit Limit Review': {'impact': 'Low', 'retention_days': 180},
        'Employment Verification': {'impact': 'None', 'retention_days': 90},
        'Insurance Underwriting': {'impact': 'Low', 'retention_days': 120}
    }
}

def interpret_crb_score(score):
    """Interpret CRB score and provide recommendations"""
    if score >= 800:
        return {
            'rating': 'Excellent',
            'recommendation': 'Approve with preferential terms',
            'loan_to_value': 0.8,
            'interest_rate': 'Base - 2%'
        }
    elif score >= 700:
        return {
            'rating': 'Good', 
            'recommendation': 'Approve with standard terms',
            'loan_to_value': 0.7,
            'interest_rate': 'Base rate'
        }
    elif score >= 600:
        return {
            'rating': 'Fair',
            'recommendation': 'Approve with enhanced collateral',
            'loan_to_value': 0.6,
            'interest_rate': 'Base + 2%'
        }
    elif score >= 500:
        return {
            'rating': 'Poor',
            'recommendation': 'Require guarantor and reduced amount',
            'loan_to_value': 0.5,
            'interest_rate': 'Base + 5%'
        }
    else:
        return {
            'rating': 'High Risk',
            'recommendation': 'Reject or require senior approval',
            'loan_to_value': 0.3,
            'interest_rate': 'Base + 8%'
        }

def calculate_risk_premium(score, base_rate=0.12):
    """Calculate risk-based interest rate premium"""
    if score >= 800:
        return base_rate - 0.02
    elif score >= 700:
        return base_rate
    elif score >= 600:
        return base_rate + 0.02
    elif score >= 500:
        return base_rate + 0.05
    else:
        return base_rate + 0.08
