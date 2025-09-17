"""
M-Pesa Transaction Code Taxonomy
Standardized classification of M-Pesa transaction types
"""

MPESA_TRANSACTION_CODES = {
    'Customer Transactions': {
        'Buy Goods and Services': {
            'code': 'BG',
            'description': 'Payment to merchants',
            'limit': 150000,
            'cost': 'Variable'
        },
        'Pay Bill': {
            'code': 'PB', 
            'description': 'Utility and bill payments',
            'limit': 150000,
            'cost': 'Variable'
        },
        'Send Money': {
            'code': 'SM',
            'description': 'Peer-to-peer transfers',
            'limit': 150000,
            'cost': 'Up to Ksh 100'
        },
        'Withdraw Cash': {
            'code': 'WC',
            'description': 'ATM/agent cash withdrawals',
            'limit': 70000,
            'cost': 'Up to Ksh 100'
        }
    },
    
    'Business Transactions': {
        'Business Payment': {
            'code': 'BP',
            'description': 'B2B payments',
            'limit': 500000,
            'cost': 'Negotiated'
        },
        'Salary Payment': {
            'code': 'SP',
            'description': 'Bulk salary disbursements',
            'limit': 1000000,
            'cost': 'Bulk pricing'
        },
        'Promotional Payment': {
            'code': 'PP',
            'description': 'Marketing and promotions',
            'limit': 100000,
            'cost': 'Bulk pricing'
        }
    },
    
    'International Transactions': {
        'Send Money International': {
            'code': 'SMI',
            'description': 'Cross-border transfers',
            'limit': 500000,
            'cost': '3-5% of amount'
        },
        'Receive Money International': {
            'code': 'RMI',
            'description': 'International receipts',
            'limit': 1000000,
            'cost': 'Free to receive'
        }
    }
}

MPESA_CHARGE_STRUCTURE = {
    'Send Money': [
        (100, 0),
        (500, 11),
        (1000, 15),
        (1500, 25),
        (2500, 30),
        (3500, 47),
        (5000, 60),
        (7500, 75),
        (10000, 85),
        (15000, 95),
        (20000, 100),
        (35000, 110),
        (50000, 120),
        (150000, 120)
    ],
    
    'Withdraw Cash': [
        (100, 0),
        (500, 11),
        (1000, 15),
        (1500, 25),
        (2500, 30),
        (3500, 47),
        (5000, 60),
        (7500, 75),
        (10000, 85),
        (15000, 95),
        (20000, 100),
        (35000, 110),
        (50000, 120),
        (70000, 120)
    ]
}

def categorize_mpesa_transaction(transaction_code, amount):
    """Categorize M-Pesa transaction based on code and amount"""
    for category, transactions in MPESA_TRANSACTION_CODES.items():
        for txn_name, details in transactions.items():
            if details['code'] == transaction_code:
                return {
                    'category': category,
                    'transaction_type': txn_name,
                    'details': details,
                    'within_limit': amount <= details['limit']
                }
    return {'category': 'Unknown', 'transaction_type': 'Unknown'}

def calculate_mpesa_charges(transaction_type, amount):
    """Calculate M-Pesa transaction charges"""
    if transaction_type not in MPESA_CHARGE_STRUCTURE:
        return 0
    
    for max_amount, charge in MPESA_CHARGE_STRUCTURE[transaction_type]:
        if amount <= max_amount:
            return charge
    
    return MPESA_CHARGE_STRUCTURE[transaction_type][-1][1]