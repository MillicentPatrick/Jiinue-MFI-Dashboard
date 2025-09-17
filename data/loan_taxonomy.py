"""
Loan Product Taxonomy and Classification
Standardized loan product definitions and risk categories
"""

LOAN_PRODUCT_TAXONOMY = {
    'Business Loans 💼': {
        'Micro-Enterprise': {
            'amount_range': (1000, 100000),
            'term_range': (1, 12),
            'interest_rate': (12, 18),
            'collateral': 'None or minimal',
            'target_segment': 'Small traders, startups',
            'risk_weight': 1.5
        },
        'SME': {
            'amount_range': (100001, 1000000),
            'term_range': (6, 36),
            'interest_rate': (10, 15),
            'collateral': 'Business assets, guarantor',
            'target_segment': 'Established small businesses',
            'risk_weight': 1.2
        },
        'Commercial': {
            'amount_range': (1000001, 5000000),
            'term_range': (12, 60),
            'interest_rate': (8, 12),
            'collateral': 'Real estate, substantial assets',
            'target_segment': 'Medium to large businesses',
            'risk_weight': 1.0
        }
    },
    
    'Agricultural Loans 🌱': {
        'Seasonal Farming': {
            'amount_range': (5000, 200000),
            'term_range': (3, 12),
            'interest_rate': (8, 14),
            'collateral': 'Crop lien, farm assets',
            'seasonality': 'Planting to harvest cycle',
            'risk_weight': 1.4
        },
        'Livestock': {
            'amount_range': (10000, 300000),
            'term_range': (6, 24),
            'interest_rate': (10, 16),
            'collateral': 'Livestock, equipment',
            'insurance_required': True,
            'risk_weight': 1.6
        },
        'Agri-Equipment': {
            'amount_range': (50000, 500000),
            'term_range': (12, 48),
            'interest_rate': (9, 13),
            'collateral': 'Equipment title',
            'depreciation_schedule': '3-7 years',
            'risk_weight': 1.3
        }
    },
    
    'Emergency Loans 🚨': {
        'Medical Emergency': {
            'amount_range': (5000, 100000),
            'term_range': (1, 12),
            'interest_rate': (5, 10),
            'collateral': 'None',
            'disbursement_time': '24 hours',
            'risk_weight': 1.8
        },
        'Education Fee': {
            'amount_range': (10000, 200000),
            'term_range': (3, 24),
            'interest_rate': (7, 12),
            'collateral': 'Guarantor required',
            'school_verification': True,
            'risk_weight': 1.2
        },
        'Family Emergency': {
            'amount_range': (5000, 50000),
            'term_range': (1, 6),
            'interest_rate': (8, 15),
            'collateral': 'None',
            'quick_disbursement': True,
            'risk_weight': 2.0
        }
    }
}

LOAN_STATUS_FLOW = {
    'Application': {'next_steps': ['Underwriting', 'Rejection'], 'days': 1},
    'Underwriting': {'next_steps': ['Approval', 'Additional Info', 'Rejection'], 'days': 2},
    'Additional Info': {'next_steps': ['Underwriting', 'Rejection'], 'days': 3},
    'Approval': {'next_steps': ['Disbursement', 'Cancellation'], 'days': 1},
    'Disbursement': {'next_steps': ['Active', 'Problem'], 'days': 1},
    'Active': {'next_steps': ['Delinquent', 'Prepayment', 'Closed'], 'days': None},
    'Delinquent': {'next_steps': ['Restructured', 'Default', 'Recovered'], 'days': 90},
    'Default': {'next_steps': ['Collections', 'Write-off'], 'days': 180},
    'Closed': {'next_steps': [], 'days': None}
}

def classify_loan_product(amount, purpose):
    """Classify loan based on amount and purpose"""
    for product_category, products in LOAN_PRODUCT_TAXONOMY.items():
        for product_name, product_details in products.items():
            min_amt, max_amt = product_details['amount_range']
            if min_amt <= amount <= max_amt:
                if purpose.lower() in product_name.lower():
                    return product_category, product_name
    return 'Standard Loan', 'General Purpose'

def calculate_risk_weighted_amount(amount, product_type, crb_score):
    """Calculate risk-weighted loan amount"""
    base_risk = LOAN_PRODUCT_TAXONOMY.get(product_type, {}).get('risk_weight', 1.5)
    
    # Adjust based on CRB score
    if crb_score >= 700:
        risk_factor = 0.8
    elif crb_score >= 600:
        risk_factor = 1.0
    elif crb_score >= 500:
        risk_factor = 1.2
    else:
        risk_factor = 1.5
    
    return amount * base_risk * risk_factor

def get_loan_terms(amount, product_type):
    """Get recommended loan terms based on amount and product type"""
    for category, products in LOAN_PRODUCT_TAXONOMY.items():
        if product_type in products:
            product = products[product_type]
            min_amt, max_amt = product['amount_range']
            
            if min_amt <= amount <= max_amt:
                return {
                    'recommended_term': product['term_range'][1],
                    'interest_rate': product['interest_rate'][1],
                    'collateral_required': product['collateral']
                }
    
    return {'recommended_term': 12, 'interest_rate': 15.0, 'collateral_required': 'Guarantor'}