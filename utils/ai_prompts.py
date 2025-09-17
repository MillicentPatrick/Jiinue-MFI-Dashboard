# utils/ai_prompts.py
import openai  # or your preferred LLM

def generate_credit_decision_explanation(client_data):
    prompt = f"""
    As a microfinance loan officer in Kenya, explain this credit decision in simple terms:
    - Business Type: {client_data['BusinessType']}
    - Monthly Revenue: Ksh {client_data['MonthlyRevenue_Ksh']:,}
    - Existing Debt: Ksh {client_data['ExistingDebt_Ksh']:,}
    - Credit Score: {client_data['CreditScore']}/850
    
    Provide 3 concise bullet points in {st.session_state.language} covering:
    1. Key positive factors
    2. Main risk factors
    3. Recommended loan terms
    """
    
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content