Jiinue MFI Project - Microfinance Analytics Dashboard
https://assets/logo.png

# Jiinue MFI Dashboard 🇰🇪

A comprehensive, Streamlit-powered analytics dashboard designed specifically for Kenyan Microfinance Institutions (MFIs). This application provides real-time insights into portfolio performance, transaction monitoring, credit risk assessment (CRB), and regulatory compliance with the Central Bank of Kenya (CBK).

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app/) *<!-- Once deployed, add your live link here -->*

![Jiinue MFI Dashboard Screenshot](assets/dashboard_preview.png) *<!-- Add a screenshot of your app -->*

## 🚀 Features

- **📈 Portfolio Dashboard**: Monitor total clients, active loans, portfolio health, and product distribution.
- **💳 Transaction Monitoring**: Analyze real-time transaction volumes, amounts, and patterns by location (Nairobi, Mombasa, Kisumu, Nakuru).
- **📋 CRB Integration**: Perform client credit checks, risk tier classification (Fair, Good, Excellent), and blacklist monitoring.
- **🛡️ Regulatory Compliance**: Adheres to CBK guidelines and Kenyan data protection regulations.
- **⚙️ Enterprise-Ready**: Multi-language support (English & Swahili), data import/export, and a modular, extensible architecture.

## 🛠️ Tech Stack

- **Frontend**: `Streamlit`
- **Visualization**: `Plotly`, `Streamlit` components
- **Data Processing**: `Pandas`, `NumPy`
- **Language**: `Python 3.8+`
- **Deployment**: `Streamlit Community Cloud`

## 📁 Project Structure
jiinue-mfi-dashboard/
├── jiinuemfi.py # Main application
├── requirements.txt # Dependencies
├── README.md # This file
├── .gitignore # Ignore sensitive files
├── Assets/
│ ├── cbk_guidelines.pdf # Regulatory docs (sample)
│ └── logo.png # App logo
├── data/
│ ├── sample_transaction_df.csv # Sample data
│ ├── sample_portfolio_df.csv
│ ├── sample_credit_df.csv
│ └── *.py # Data taxonomy files
├── pages/ # Streamlit multi-page modules
│ ├── Dashboard.py
│ ├── Transactions.py
│ ├── CRB_Check.py
│ └── Settings.py
└── utils/ # Core backend utilities
├── data_loader.py
├── credit_scoring.py # Risk algorithms
├── fraud_detection.py
├── translation.py # Swahili/English support
└── generate_cbk_pdf.py # Report generation


## ⚡ Quick Start

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repo**
   ```bash
   git clone https://github.com/your-username/jiinue-mfi-dashboard.git
   cd jiinue-mfi-dashboard

2.Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: `venv\Scripts\activate`

3.Install dependencies
pip install -r requirements.txt

4.Run the application
streamlit run jiinuemfi.py
The application will open in your browser at http://localhost:8501.

📊 Data Schema
The app is designed to work with CSVs containing the following columns:
Transactions: TransactionID, ClientID, Amount, Date, Location, TransactionType

Portfolio: LoanID, ClientID, LoanAmount, Status, Product

Credit: ClientID, Name, CreditScore, Location, BusinessType

Sample files are provided in the data/ directory.

🎯 Impact & Use Case
Jiinue MFI solves critical challenges for MFIs:

Eliminates manual reporting, saving dozens of hours per week.

Reduces portfolio risk through proactive CRB checks and anomaly detection.

Ensures regulatory compliance with automated CBK-style reporting.

Provides a 360° customer view for better loan product targeting and customer service.

⚙️ Settings
Language Support: English and Swahili interface

Data Management: CSV data import/export capabilities,data taxonomy

System Configuration: Application settings and preferences

🛠️ Installation
Prerequisites
Python 3.8+

🛡️ Security Features
Data encryption for sensitive information

Secure authentication mechanisms

Compliance with Kenyan data protection regulations

Regular security updates and patches

📋 Regulatory Compliance
CBK Guidelines: Adherence to Central Bank of Kenya regulations

Data Protection: Compliance with Data Protection Act

Reporting Standards: Metropol CRB integration ready

Audit Trail: Comprehensive logging and reporting

🐛 Troubleshooting
Common Issues
Data Loading Errors

Ensure CSV files are in data/ directory

Check file permissions and encoding

Visualization Issues

Verify all required columns are present

Check for date format consistency

Performance Problems

Use appropriate data sampling for large datasets

Enable caching for frequently accessed data

Debug Mode
Enable debug mode by setting DEBUG_MODE=True in environment variables or using the debug checkbox in the application.

📞 Support
For technical support or feature requests, please contact:

Email: support@jiinuemfi.com

Phone:  XXX XXX XXX

Documentation: [Full Documentation Link]

- **Email**: support@yourdomain.com (use a generic support email)
- **Phone**: [Company Phone Number] or "Contact through support portal"
- **Issues**: Use GitHub Issues for technical support

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

🤝 Contributing
We welcome contributions! Please see our contributing guidelines for more information.

🗺️Future Roadmap
Mobile application development

Advanced AI-powered risk assessment

Real-time SMS notifications

Integration with Kenyan banking systems

Expanded regulatory reporting capabilities
--------------------------------------------------------------------------------------------------------------------------

Jiinue MFI - Empowering Kenyan microfinance through data-driven insights 🇰🇪
