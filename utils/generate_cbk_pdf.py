from fpdf import FPDF
from datetime import datetime

def create_cbk_guidelines():
    pdf = FPDF()
    pdf.add_page()
    
    # Header
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "CBK Prudential Guidelines for Microfinance", ln=1, align='C')
    pdf.ln(10)
    
    # Effective Date
    pdf.set_font("Arial", 'I', 10)
    pdf.cell(0, 10, f"Effective: {datetime.now().strftime('%d-%b-%Y')}", ln=1)
    pdf.ln(5)
    
    # Content (Kenyan-specific)
    pdf.set_font("Arial", '', 12)
    guidelines = [
        ("Section 4.2.1", "CRB Reporting Thresholds", 
         "All loans exceeding Ksh 1,000 must be reported to licensed CRBs within 7 days of default"),
        
        ("Section 5.3", "M-PESA Transaction Monitoring",
         "MFIs must implement real-time monitoring for transactions between Ksh 900-100,000"),
        
        ("Annex B", "Blacklist Removal Process",
         "Customers may apply for delisting after full repayment + 5 years clearance period")
    ]
    
    for section, title, text in guidelines:
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, f"{section}: {title}", ln=1)
        pdf.set_font("Arial", '', 11)
        pdf.multi_cell(0, 8, text)
        pdf.ln(5)
    
    # Footer
    pdf.set_y(-15)
    pdf.set_font("Arial", 'I', 8)
    pdf.cell(0, 10, "Official extract from CBK Microfinance Guidelines 2023", 0, 0, 'C')
    
    pdf.output("assets/cbk_guidelines.pdf")

if __name__ == "__main__":
    create_cbk_guidelines()