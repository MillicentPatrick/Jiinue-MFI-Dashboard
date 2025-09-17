Jiinue MFI Project - Microfinance Analytics Dashboard
https://assets/logo.png

📊 Overview
Jiinue MFI is a comprehensive microfinance analytics dashboard designed for Kenyan financial institutions. This Streamlit-based application provides real-time insights into portfolio performance, transaction monitoring, credit risk assessment, and regulatory compliance.

🚀 Features
📈 Dashboard
Portfolio Overview: Total clients, active loans, default rates

Loan Product Distribution: Visual breakdown of business, agricultural, and emergency loans

CRB Score Analysis: Credit risk assessment and distribution

Risk Alerts: Identification of high-risk clients

💳 Transaction Monitoring
Real-time Analytics: Track transaction volumes and amounts

Date Filtering: Analyze transactions by custom date ranges

Geographic Analysis: Transaction patterns by location (Nairobi, Mombasa, Kisumu, Nakuru)

Type Categorization: Deposit, withdrawal, and loan repayment analysis

📋 CRB Check
Client Credit Scoring: Individual client CRB score assessment

Risk Tier Classification: Fair, Good, Excellent risk categorization

Regulatory Compliance: CBK guidelines and Kenyan microfinance regulations

Blacklist Monitoring: Client blacklist status checking

⚙️ Settings
Language Support: English and Swahili interface

Data Management: CSV data import/export capabilities,data taxonomy

System Configuration: Application settings and preferences

🛠️ Installation
Prerequisites
Python 3.8+

pip package manager

Setup Instructions
1.Clone the repository
git clone <your-repository-url>
cd "Jiinue MFI Project"
2.Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
3.Install dependencies
pip install -r requirements.txt
4.Prepare data files
 . Place your CSV files in the data/ directory:

-transaction_df.csv - Transaction data

-portfolio_df.csv - Loan portfolio data

-credit_df.csv - Client credit data

5.Run the application
streamlit run jiinuemfi.py

📁 Project Structure
Jiinue MFI Project/
│── jiinuemfi.py              # Main application entry point
│── README.md                 # Project documentation
│── requirements.txt          # Python dependencies
│
├── Assets/
│   ├── cbk_guidelines.pdf    # CBK regulatory document
│   └── logo.png             # Application logo
│
├── data/
│   ├── crb_taxonomy.py      # Credit Reference Bureau taxonomy
│   ├── mpesa_taxonomy.py    # M-Pesa transaction codes
│   ├── portfolio_df.csv     # Portfolio data
│   ├── transaction_df.csv   # Transaction data
│   ├── credit_df.csv        # Credit data
│   └── loan_taxonomy.py     # Loan product taxonomy
│
├── Pages/
│   ├── CRB_Check.py         # Credit bureau checks
│   ├── Dashboard.py         # Main dashboard
│   ├── Settings.py          # Application settings
│   └── Transactions.py      # Transaction analysis
│
└── utils/
    ├── ai_prompts.py        # AI/ML prompt templates
    ├── auth.py              # Authentication utilities
    ├── credit_scoring.py    # Credit scoring algorithms
    ├── data_loader.py       # Data loading utilities
    ├── fraud_detection.py   # Fraud detection logic
    ├── generate_cbk_pdf.py  # PDF report generation
    ├── mpesa_analyzer.py    # M-Pesa transaction analysis
    ├── reports.py           # Reporting utilities
    └── translation.py       # Translation services

📊 Data Requirements
Transaction Data (transaction_df.csv)
TransactionID: Unique transaction identifier

ClientID: Client identification number (format: JMC-XXXXX)

Amount: Transaction amount in Kenyan Shillings

Date: Transaction date and time

Location: Transaction location (Nairobi, Mombasa, Kisumu, Nakuru)

TransactionType: Type of transaction (Deposit, Withdrawal, LoanRepayment)

Portfolio Data (portfolio_df.csv)
LoanID: Unique loan identifier

ClientID: Client identification number

LoanAmount: Loan amount in KSH

Status: Loan status (Active, Closed, Pending, Default)

Product: Loan product type (Business Loan, Agri-Loan, Emergency Loan)

Credit Data (credit_df.csv)
ClientID: Client identification number

Name: Client name

CreditScore: CRB credit score (300-900)

Location: Client location

BusinessType: Type of business (Retail, Agriculture, Services, Manufacturing)

🎯 Key Functionalities
Data Processing
Automated Data Loading: Dynamic CSV loading with column detection

Kenyan-specific Processing: Date formatting, location mapping to counties

Data Validation: Comprehensive error handling and fallback mechanisms

Analytics & Visualization
Interactive Charts: Plotly-based visualizations for trends and distributions

Real-time Metrics: Live updating KPIs and performance indicators

Filtering Capabilities: Date range and category-based filtering

Risk Management
Credit Scoring: CRB score analysis and risk categorization

Default Prediction: Portfolio risk assessment

Compliance Monitoring: Regulatory requirement tracking

🌐 Language Support
English: Default interface language

Swahili: Localized Kenyan language support

Dynamic Translation: Real-time language switching

🔧 Configuration
Environment Variables
Create a .env file for configuration:
DATABASE_URL=your_database_url
SECRET_KEY=your_secret_key
DEBUG_MODE=False

Customization
Modify utils/translation.py for additional languages

Update Assets/ folder for branding changes

Adjust risk thresholds in utils/credit_scoring.py

🚦 Usage Guide
Launch Application: Run streamlit run jiinuemfi.py

Navigate Sections: Use sidebar to switch between dashboard, transactions, CRB check, and settings

Filter Data: Use date pickers and dropdowns to refine analysis

Export Reports: Generate PDF reports for regulatory compliance

Monitor Alerts: Review risk alerts and take appropriate actions

📈 Sample Data
The application includes sample data generation for demonstration purposes. Sample data includes:

100+ transactions across multiple locations

20+ client profiles with credit scores

15+ loan records across different products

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

🗺️ Roadmap
Mobile application development

Advanced AI-powered risk assessment

Real-time SMS notifications

Integration with Kenyan banking systems

Expanded regulatory reporting capabilities
--------------------------------------------------------------------------------------------------------------------------
Jiinue MFI - Empowering Kenyan microfinance through data-driven insights 🇰🇪