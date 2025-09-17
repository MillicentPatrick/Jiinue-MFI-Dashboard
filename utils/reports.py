from fpdf import FPDF
import base64
from datetime import datetime
from utils.translation import get_current_language

class KenyanPDFReport(FPDF):
    def __init__(self):
        super().__init__()
        self.language = get_current_language()
        self.set_margins(15, 15, 15)
        
    def header(self):
        # Kenyan MFI header
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'Jiinue Microfinance Report', 0, 1, 'C')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 10, f'Nairobi, Kenya | {datetime.now().strftime("%d-%b-%Y")}', 0, 1, 'C')
        self.ln(10)
        
    def footer(self):
        # Kenyan regulatory footer
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'CBK License No: XYZ123 | Compliant with Kenyan Microfinance Act 2021', 0, 0, 'C')

def generate_credit_report(client_data, crb_data):
    """Generate Kenyan-style credit report"""
    pdf = KenyanPDFReport()
    pdf.add_page()
    
    # Client Information (Bilingual)
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Client Information' if pdf.language == 'English' else 'Taarifa za Mteja', 0, 1)
    pdf.set_font('Arial', '', 12)
    
    client_details = [
        ('Name', client_data.get('Name', '')),
        ('ID Number', client_data.get('ID_Number', '')),
        ('Business Type', client_data.get('BusinessType', '')),
        ('Location', client_data.get('Location', '') + ', Kenya')
    ]
    
    for label, value in client_details:
        pdf.cell(40, 10, label + ':')
        pdf.cell(0, 10, value, 0, 1)
    
    # CRB Section
    pdf.ln(10)
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'CRB Assessment' if pdf.language == 'English' else 'Tathmini ya CRB', 0, 1)
    
    crb_info = [
        ('Score', f"{crb_data.get('score', 0)}/900"),
        ('Status', 'Blacklisted' if crb_data.get('blacklisted') else 'Clear'),
        ('Last Updated', crb_data.get('last_updated', ''))
    ]
    
    pdf.set_font('Arial', '', 12)
    for label, value in crb_info:
        pdf.cell(40, 10, label + ':')
        pdf.cell(0, 10, value, 0, 1)
    
    # Save PDF
    filename = f"reports/credit_report_{client_data['ClientID']}.pdf"
    pdf.output(filename)
    return filename

def create_download_link(filename):
    """Create PDF download link for Streamlit"""
    with open(filename, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
    return f'<a href="data:application/pdf;base64,{base64_pdf}" download="{filename}">Download PDF Report</a>'