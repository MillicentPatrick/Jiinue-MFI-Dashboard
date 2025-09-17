def get_crb_tier(score):
    """Convert CRB score to Kenyan tier classification"""
    if score >= 800:
        return "Excellent"
    elif score >= 700:
        return "Good"
    elif score >= 600:
        return "Fair"
    elif score >= 500:
        return "Poor"
    else:
        return "Very Poor"

def calculate_base_score(client_data):
    """Calculate base credit score (300-850)"""
    # Simplified scoring logic
    base = 300
    revenue_score = min(client_data.get('MonthlyRevenue_Ksh', 0) / 200, 300)
    debt_penalty = min(client_data.get('ExistingDebt_Ksh', 0) / 100, 200)
    
    history_bonus = {
        "Good": 50,
        "Late": 0,
        "Default": -100
    }.get(client_data.get('LoanHistory', 'Late'), 0)
    
    return int(base + revenue_score - debt_penalty + history_bonus)

def calculate_kenyan_score(client_data, crb_data, mpesa_history=None):
    """Integrated Kenyan scoring model"""
    base_score = calculate_base_score(client_data)
    
    # CRB adjustments
    crb_penalty = 0
    if crb_data.get("blacklisted", False):
        crb_penalty = 150
    elif crb_data.get("days_in_arrears", 0) > 90:
        crb_penalty = 100
    elif crb_data.get("days_in_arrears", 0) > 30:
        crb_penalty = 50
    
    # M-PESA bonus (if available)
    mpesa_bonus = mpesa_history.get("activity_score", 0) if mpesa_history else 0
    
    final_score = base_score - crb_penalty + min(mpesa_bonus, 50)
    return max(300, min(900, final_score))