# 📊 Jiinue MFI Data Taxonomy & Governance Framework

## 📋 Overview

This document outlines the comprehensive data taxonomy and governance framework for Jiinue Micro Credit Ltd. The taxonomy ensures consistency, reliability, and regulatory compliance across all microfinance operations and data assets.

---

## 🎯 Purpose & Objectives

### Primary Goals:
1. **Standardized Data Definitions** across all systems and reports
2. **Regulatory Compliance** with CBK and Kenyan data protection requirements
3. **Data Quality Assurance** through consistent validation rules
4. **Interoperability** between different systems and modules
5. **Scalable Data Architecture** for future growth

### Governance Principles:
- **Single Source of Truth** for all critical data elements
- **Data Ownership** clearly defined for each data domain
- **Quality Metrics** continuously monitored and reported
- **Security Classification** applied to all sensitive data

---

## 🏷️ Core Data Classification

### Sensitivity Levels
| Level            | Icon | Access          | Examples                    | Encryption Required |
| ---------------- | ---- | --------------- | --------------------------- | ------------------- |
| **Public**       | 🌐    | All users       | Product info, general stats | No                  |
| **Internal**     | 🏢    | Staff only      | Operational metrics         | Basic               |
| **Confidential** | 🔐    | Management      | Financial performance       | AES-256             |
| **Restricted**   | 🔒🔐   | Regulators only | Client PII, credit data     | AES-256 + TLS       |

### Data Domains
| Domain               | Owner | Sensitivity  | Update Frequency |
| -------------------- | ----- | ------------ | ---------------- |
| **Client Data**      | COO   | Restricted   | Real-time        |
| **Transaction Data** | CFO   | Confidential | Real-time        |
| **Portfolio Data**   | CRO   | Confidential | Daily            |
| **Credit Data**      | CRO   | Restricted   | Real-time (CRB)  |
| **Operational Data** | COO   | Internal     | Daily            |

---

## 📊 Detailed Data Taxonomy

### 1. Client Data Schema
| Field          | Type    | Format                                         | Validation                | Sensitivity    |
| -------------- | ------- | ---------------------------------------------- | ------------------------- | -------------- |
| `ClientID`     | String  | `JMC-XXXXX`                                    | Regex: `^JMC-\d{5}$`      | Internal 🏢     |
| `FullName`     | String  | Legal Name                                     | Length: 2-100 chars       | Restricted 🔒🔐  |
| `NationalID`   | String  | Kenyan ID                                      | Regex: `^\d{8,9}$`        | Restricted 🔒🔐  |
| `PhoneNumber`  | String  | E.164                                          | Regex: `^\+254\d{9}$`     | Confidential 🔐 |
| `Email`        | String  | Email format                                   | Valid email pattern       | Confidential 🔐 |
| `DateOfBirth`  | Date    | YYYY-MM-DD                                     | Age ≥ 18 years            | Restricted 🔒🔐  |
| `Location`     | String  | Kenyan Town                                    | Predefined list           | Internal 🏢     |
| `County`       | String  | Kenyan County                                  | Auto-mapped from Location | Internal 🏢     |
| `BusinessType` | Enum    | [Retail, Agriculture, Services, Manufacturing] | Predefined values         | Internal 🏢     |
| `BusinessAge`  | Integer | Years                                          | Range: 0-50               | Internal 🏢     |

### 2. Transaction Data Schema
| Field             | Type     | Format                                         | Validation                 | Sensitivity    |
| ----------------- | -------- | ---------------------------------------------- | -------------------------- | -------------- |
| `TransactionID`   | Integer  | Sequential                                     | Auto-increment             | Internal 🏢     |
| `ClientID`        | String   | `JMC-XXXXX`                                    | Must exist in Client table | Confidential 🔐 |
| `Amount`          | Decimal  | Ksh                                            | ≥ 0, ≤ 1,000,000           | Confidential 🔐 |
| `Date`            | DateTime | ISO 8601                                       | Timezone: EAT (UTC+3)      | Internal 🏢     |
| `TransactionType` | Enum     | [Deposit, Withdrawal, LoanRepayment, Transfer] | Predefined values          | Internal 🏢     |
| `Location`        | String   | Kenyan Town                                    | Predefined list            | Internal 🏢     |
| `County`          | String   | Kenyan County                                  | Auto-mapped                | Internal 🏢     |
| `Channel`         | Enum     | [Branch, Mobile, Agent, Online]                | Predefined values          | Internal 🏢     |
| `Status`          | Enum     | [Completed, Pending, Failed, Reversed]         | Predefined values          | Internal 🏢     |

### 3. Portfolio Data Schema
| Field              | Type    | Format                              | Validation                 | Sensitivity    |
| ------------------ | ------- | ----------------------------------- | -------------------------- | -------------- |
| `LoanID`           | Integer | Sequential                          | Auto-increment             | Internal 🏢     |
| `ClientID`         | String  | `JMC-XXXXX`                         | Must exist in Client table | Confidential 🔐 |
| `LoanAmount`       | Decimal | Ksh                                 | ≥ 1,000, ≤ 500,000         | Confidential 🔐 |
| `DisbursementDate` | Date    | YYYY-MM-DD                          | ≤ Current date             | Internal 🏢     |
| `TermMonths`       | Integer | Months                              | 1-36 months                | Internal 🏢     |
| `InterestRate`     | Decimal | Percentage                          | 5.0-25.0%                  | Confidential 🔐 |
| `ProductType`      | Enum    | [Business, Agricultural, Emergency] | Predefined values          | Internal 🏢     |
| `Status`           | Enum    | [Active, Closed, Default, Pending]  | Predefined values          | Internal 🏢     |
| `CollateralValue`  | Decimal | Ksh                                 | ≥ 0                        | Confidential 🔐 |

### 4. Credit Data Schema
| Field               | Type    | Format                                   | Validation                 | Sensitivity    |
| ------------------- | ------- | ---------------------------------------- | -------------------------- | -------------- |
| `ClientID`          | String  | `JMC-XXXXX`                              | Must exist in Client table | Restricted 🔒🔐  |
| `CRB_Score`         | Integer | 300-900                                  | Range: 300-900             | Restricted 🔒🔐  |
| `ScoreDate`         | Date    | YYYY-MM-DD                               | ≤ Current date             | Internal 🏢     |
| `RiskBand`          | String  | [Excellent, Good, Fair, Poor, High Risk] | Auto-calculated            | Confidential 🔐 |
| `BlacklistStatus`   | Boolean | True/False                               | Default: False             | Restricted 🔒🔐  |
| `DefaultHistory`    | Integer | Count                                    | ≥ 0                        | Restricted 🔒🔐  |
| `CreditUtilization` | Decimal | Percentage                               | 0-100%                     | Confidential 🔐 |

---

## 🌐 Kenyan Context Taxonomy

### Geographic Classification
```python
# Kenyan County Mapping
COUNTY_TAXONOMY = {
    'Nairobi': ['Nairobi'],
    'Coastal': ['Mombasa', 'Malindi', 'Lamu', 'Kilifi', 'Kwale'],
    'Western': ['Kisumu', 'Kakamega', 'Bungoma', 'Busia', 'Siaya'],
    'Rift Valley': ['Nakuru', 'Eldoret', 'Kitale', 'Narok', 'Naivasha'],
    'Central': ['Nyeri', 'Thika', 'Muranga', 'Kiambu', 'Nyandarua'],
    'Eastern': ['Embu', 'Meru', 'Machakos', 'Kitui', 'Garissa'],
    'Nyanza': ['Kisii', 'Homabay', 'Migori', 'Kisumu'],
    'North Eastern': ['Wajir', 'Mandera', 'Marsabit']
}

Business Sector Taxonomy
# Kenyan Micro-Enterprise Classification
BUSINESS_TAXONOMY = {
    'Retail': ['Kiosk', 'Supermarket', 'Clothing', 'Electronics', 'Hardware'],
    'Agriculture': ['Farming', 'Livestock', 'Dairy', 'Fisheries', 'Poultry'],
    'Services': ['Salon', 'Transport', 'Repair', 'Consultancy', 'Healthcare'],
    'Manufacturing': ['Food Processing', 'Crafts', 'Textiles', 'Metalwork', 'Woodwork']
}

Data Quality Framework
Validation Rules
# Data Quality Checks
VALIDATION_RULES = {
    'Amount': lambda x: x >= 0 and x <= 1000000,  # Ksh 0-1M
    'CRB_Score': lambda x: 300 <= x <= 900,
    'ClientID': lambda x: re.match(r'^JMC-\d{5}$', x),
    'PhoneNumber': lambda x: re.match(r'^\+254\d{9}$', x),
    'Email': lambda x: re.match(r'^[^@]+@[^@]+\.[^@]+$', x)
}

### Data Quality Metrics Targets

| Metric           | Target  | Measurement Frequency | Owner                   |
| ---------------- | ------- | --------------------- | ----------------------- |
| **Completeness** | ≥ 99.5% | Daily                 | Data Quality Team       |
| **Accuracy**     | ≥ 99.0% | Weekly                | Data Stewards           |
| **Consistency**  | 100%    | Real-time             | System Architecture     |
| **Timeliness**   | ≥ 99.9% | Daily                 | Operations Team         |
| **Uniqueness**   | 100%    | Weekly                | Database Administrators |

### Implementation Details:
- **Automated validation** during data ingestion
- **Daily quality reports** generated automatically
- **Alert system** for quality threshold breaches
- **Monthly audit** of data quality metrics

Data Quality Monitoring
Automated validation during data ingestion

Daily quality reports generated automatically

Alert system for quality threshold breaches

Monthly audit of data quality metrics

 Data Flow & Integration

 ETL Process Taxonomy
1.Extraction 📥

CSV file ingestion from core banking system

API integration with Metropol CRB

Mobile money transaction feeds

Manual data entry validation

2.Transformation 🔄

Currency standardization (Kenyan Shillings)

Date normalization (EAT timezone)

Geographic mapping (Town → County)

Data validation and cleansing

Sensitivity classification

3.Loading 📤

In-memory processing for real-time analytics

Dashboard visualization updates

Report generation

Archive and backup procedures

Integration Points
=======================
|System	       | Integration Method	 |  Frequency	 |    Data Element               |
|------------------------------------------------------------------------------------|
|Core Banking  | CSV Export	         |  Daily	     |    Transactions, Portfolio    |
|Metropol CRB  | API Integration     | Real-time   	 |    Credit Scores              |
|Mobile Money  | API Integration 	 |  Real-time	 |    Transaction Data           |
|Credit Bureau | Secure FTP	         |  Daily	     |    Portfolio Performance      |
|----------------------------------------------------------------------------------- |

Security & Compliance
Data Protection Measures
Encryption at rest: AES-256 for all sensitive data

Encryption in transit: TLS 1.3 for all data transfers

Access controls: Role-based access control (RBAC)

Audit logging: Comprehensive activity monitoring

Data masking: PII protection in non-production environments

Regulatory Compliance
Data Protection Act 2019: Full compliance with Kenyan data protection laws

CBK Guidelines: Adherence to Central Bank of Kenya regulations

GDPR Considerations: For any international data processing

Record Retention: 7-year retention policy for financial records

Access Control Matrix
==========================
|Role	        | Client Data	|   Transaction Data  |	Portfolio Data	|  Credit Data    |
|-----------------------------------------------------------------------------------------|
|Loan Officer	| Read/Write	|      Read	          | Read/Write      |	Read          |
|Branch Manager	| Read/Write	|      Read           |	Read/Write	    |   Read          |
|Risk Officer	| Read	        |      Read           |	Read/Write      |	Read/Write    |
|Executive	    | Read          |  	   Read	          | Read	        |   Read          |
|Regulator	    | Limited Read  |      Read	          | Read	        |   Limited Read  |
|-----------------------------------------------------------------------------------------|
Data Governance Framework
1.Organizational Structure
Data Governance Council: Executive-level oversight

Data Stewards: Departmental data owners

Data Custodians: IT and technical management

Data Users: Operational staff with defined roles

2.Processes & Procedures
Data Quality Management: Continuous monitoring and improvement

Issue Resolution: Structured process for data problems

Change Management: Controlled process for taxonomy changes

Training & Awareness: Regular staff training on data handling

3.Monitoring & Reporting
Weekly data quality reports to management

Monthly compliance reports to governance council

Quarterly audit reviews by internal audit

Annual external audit for regulatory compliance

Future Enhancements
Short-term (0-6 Months)
1.API-based real-time integrations with all systems

2.Advanced data quality dashboard with predictive analytics

3.Automated data lineage tracking for compliance

4.Enhanced data masking for development environments

Medium-term (6-18 Months)
1.Machine learning for data quality prediction

2.Blockchain integration for immutable audit trails

3.Multi-language support for Swahili data elements

4.Advanced analytics integration with BI tools

Long-term (18+ Months)
1.AI-powered data classification auto-categorization

2.Real-time tax compliance with KRA integration

3.Cross-border data standardization for regional expansion

4.Predictive data governance using AI/ML

📞 Contact & Support
Data Governance Team
Chief Data Officer: [CDO Name] - cdo@jiinuemfi.com

Data Quality Manager: [Manager Name] - data.quality@jiinuemfi.com

IT Support: support@jiinuemfi.com - +254 XXX XXX XXX

Documentation
Live Data Dictionary: [Internal Wiki Link]

API Documentation: [API Docs Link]

Process Manuals: [SharePoint Link]

Emergency Support
Data Breach Response: security@jiinuemfi.com

System Outage: ops@jiinuemfi.com

Regulatory Inquiry: compliance@jiinuemfi.com

Revision History
====================
| Version	 |       Date	  |     Author         	      |  Changes                 |
|------------------------------------------------------------------------------------|
| 1.0	     |  2024-01-15	  |     Data Governance Team  |	Initial version          |
| 1.1        |	2024-02-01	  |     Data Quality Manager  |	Added validation rules   |
| 1.2	     |   2024-03-15	  |     CDO Office	Updated   | compliance section       |
|------------------------------------------------------------------------------------|

Confidentiality: This document contains proprietary information of Jiinue Micro Credit Ltd and should not be distributed without authorization.

Last Updated: 14/8/2025