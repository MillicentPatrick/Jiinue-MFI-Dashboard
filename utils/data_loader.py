import pandas as pd
import numpy as np
from datetime import datetime
import os
import re

# Import taxonomy and validation modules
try:
    from data.taxonomy import DataValidator, DataClassifier, get_kenyan_county
    from utils.data_validator import DataFrameValidator, enhance_with_taxonomy
except ImportError:
    # Fallback if taxonomy modules aren't available
    print("Taxonomy modules not found - using basic validation")

def load_kenyan_data(file_path):
    """Load and preprocess Kenyan microfinance data with enhanced validation"""
    try:
        print(f"Loading: {file_path}")
        
        # Check if file exists
        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            return pd.DataFrame()
            
        # Read CSV with error handling
        try:
            df = pd.read_csv(file_path, encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(file_path, encoding='latin-1')
        
        print(f"Successfully loaded {file_path} with {len(df)} rows")
        print(f"Columns found: {list(df.columns)}")
        
        # Apply basic data cleaning
        df = clean_dataframe(df)
        
        # Kenyan-specific preprocessing
        df = process_kenyan_data(df)
        
        # Apply taxonomy-based validation if available
        try:
            df = apply_taxonomy_validation(df)
        except Exception as e:
            print(f"Taxonomy validation skipped: {e}")
        
        print(f"Final dataframe shape: {df.shape}")
        return df
        
    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        import traceback
        print(f"Traceback: {traceback.format_exc()}")
        return pd.DataFrame()

def clean_dataframe(df):
    """Basic dataframe cleaning and standardization"""
    if df.empty:
        return df
    
    # Remove duplicate rows
    initial_count = len(df)
    df = df.drop_duplicates()
    if len(df) < initial_count:
        print(f"Removed {initial_count - len(df)} duplicate rows")
    
    # Clean column names (remove spaces, special chars)
    df.columns = [col.strip().replace(' ', '_').replace('-', '_') for col in df.columns]
    
    return df

def process_kenyan_data(df):
    """Process Kenyan-specific data elements"""
    if df.empty:
        return df
    
    # Date processing
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce', dayfirst=True)
        print("Date column processed (Kenyan format)")
    
    # Amount processing - handle multiple column names
    amount_columns = ['Amount_Ksh', 'Amount', 'TransactionAmount', 'Amt', 'LoanAmount']
    for amount_col in amount_columns:
        if amount_col in df.columns:
            df[amount_col] = pd.to_numeric(df[amount_col], errors='coerce')
            df[amount_col] = df[amount_col].fillna(0).apply(lambda x: max(0, float(x)))
            print(f"Amount column '{amount_col}' processed")
            break
    
    # Location and county mapping
    if 'Location' in df.columns:
        df['County'] = df['Location'].apply(get_kenyan_county)
        print("Location column processed with county mapping")
    
    # ClientID standardization
    if 'ClientID' in df.columns:
        df['ClientID'] = df['ClientID'].astype(str).str.strip().str.upper()
        # Ensure JMC format
        df['ClientID'] = df['ClientID'].apply(format_client_id)
        print("ClientID column standardized")
    
    return df

def apply_taxonomy_validation(df):
    """Apply taxonomy-based validation if modules are available"""
    try:
        validator = DataValidator()
        classifier = DataClassifier()
        
        # Validate ClientID format
        if 'ClientID' in df.columns:
            df['ClientID_Valid'] = df['ClientID'].apply(validator.validate_client_id)
            invalid_ids = len(df[~df['ClientID_Valid']])
            if invalid_ids > 0:
                print(f"⚠️  {invalid_ids} invalid ClientIDs found")
        
        # Validate amounts
        amount_cols = [col for col in df.columns if 'amount' in col.lower()]
        for col in amount_cols:
            df[f'{col}_Valid'] = df[col].apply(validator.validate_amount)
        
        # Validate CRB scores if present
        if 'CreditScore' in df.columns:
            df['CreditScore_Valid'] = df['CreditScore'].apply(validator.validate_crb_score)
            df['RiskBand'] = df['CreditScore'].apply(classifier.classify_crb_score)
            print("CRB score validation and classification applied")
        
        # Apply county mapping if location exists
        if 'Location' in df.columns:
            df['County'] = df['Location'].apply(classifier.map_town_to_county)
        
        print("Taxonomy validation successfully applied")
        
    except NameError:
        print("Taxonomy modules not available - using basic validation")
    except Exception as e:
        print(f"Taxonomy validation error: {e}")
    
    return df

def format_client_id(client_id):
    """Format ClientID to standard JMC-XXXXX format"""
    if pd.isna(client_id):
        return client_id
    
    client_id = str(client_id).strip().upper()
    
    # Remove any non-alphanumeric characters except dash
    client_id = re.sub(r'[^A-Z0-9\-]', '', client_id)
    
    # Ensure JMC prefix
    if not client_id.startswith('JMC-'):
        if client_id.startswith('JMC'):
            client_id = client_id.replace('JMC', 'JMC-')
        else:
            # Extract numbers and format
            numbers = re.findall(r'\d+', client_id)
            if numbers:
                client_id = f"JMC-{numbers[0]:0>5}"[:9]  # Ensure 5 digits
    
    return client_id

def get_kenyan_county(location):
    """Map Kenyan towns to counties (fallback if taxonomy not available)"""
    if pd.isna(location):
        return 'Unknown'
    
    county_map = {
        'Nairobi': 'Nairobi',
        'Mombasa': 'Mombasa',
        'Kisumu': 'Kisumu',
        'Nakuru': 'Nakuru',
        'Eldoret': 'Uasin Gishu',
        'Thika': 'Kiambu',
        'Malindi': 'Kilifi',
        'Kitale': 'Trans Nzoia',
        'Garissa': 'Garissa',
        'Kakamega': 'Kakamega',
        'Nyeri': 'Nyeri',
        'Meru': 'Meru',
        'Embu': 'Embu',
        'Machakos': 'Machakos',
        'Kitui': 'Kitui',
    }
    return county_map.get(str(location).strip(), 'Other')

def load_all_data():
    """Load all datasets with enhanced validation and taxonomy integration"""
    data = {}
    
    # Create sample data if files are missing
    create_sample_data_if_missing()
    
    try:
        print("=" * 60)
        print("LOADING JIINUE MFI DATASETS")
        print("=" * 60)
        
        # Load datasets
        data["transactions"] = load_kenyan_data("data/transaction_df.csv")
        data["portfolio"] = load_kenyan_data("data/portfolio_df.csv") 
        data["credit"] = load_kenyan_data("data/credit_df.csv")
        
        # Standardize column names
        data["transactions"] = standardize_transaction_columns(data["transactions"])
        data["portfolio"] = standardize_portfolio_columns(data["portfolio"])
        data["credit"] = standardize_credit_columns(data["credit"])
        
        # Enhance with taxonomy if available
        try:
            enhanced_data = enhance_with_taxonomy(data)
            data = enhanced_data
            print("Data enhanced with taxonomy classifications")
        except Exception as e:
            print(f"Taxonomy enhancement skipped: {e}")
        
        # Validate data quality
        validation_results = validate_data_quality(data)
        print_validation_summary(validation_results)
        
        # Log successful loading
        print("\n" + "=" * 40)
        print("DATA LOADING COMPLETE")
        print("=" * 40)
        for key, df in data.items():
            if not df.empty:
                print(f"✅ {key.upper()}: {len(df)} rows, {len(df.columns)} columns")
            else:
                print(f"❌ {key.upper()}: EMPTY DATAFRAME")
                
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        import traceback
        print(f"Traceback: {traceback.format_exc()}")
        # Return empty dataframes to prevent crashes
        data = {key: pd.DataFrame() for key in ["transactions", "portfolio", "credit"]}
    
    return data

def validate_data_quality(data):
    """Comprehensive data quality validation"""
    results = {}
    
    for key, df in data.items():
        if df.empty:
            results[key] = {'status': 'empty', 'quality_score': 0}
            continue
        
        # Basic quality metrics
        completeness = 1 - (df.isnull().sum().sum() / df.size)
        uniqueness = 1 - (df.duplicated().sum() / len(df))
        
        # Column-specific validation
        column_validation = validate_columns(df, key)
        
        quality_score = (completeness + uniqueness + column_validation) / 3
        
        results[key] = {
            'status': 'loaded',
            'quality_score': quality_score,
            'completeness': completeness,
            'uniqueness': uniqueness,
            'rows': len(df),
            'columns': len(df.columns),
            'missing_values': df.isnull().sum().sum()
        }
    
    return results

def validate_columns(df, dataset_type):
    """Validate dataset-specific columns"""
    score = 0
    total_checks = 0
    
    essential_columns = {
        'transactions': ['ClientID', 'Amount', 'Date', 'TransactionType'],
        'portfolio': ['ClientID', 'LoanAmount', 'Status', 'Product'],
        'credit': ['ClientID', 'CreditScore', 'Name']
    }
    
    if dataset_type in essential_columns:
        required_cols = essential_columns[dataset_type]
        available_cols = [col for col in required_cols if col in df.columns]
        score = len(available_cols) / len(required_cols)
        total_checks += 1
        
        if score < 1:
            missing = set(required_cols) - set(available_cols)
            print(f"⚠️  Missing columns in {dataset_type}: {missing}")
    
    return score

def print_validation_summary(results):
    """Print comprehensive validation summary"""
    print("\n" + "=" * 60)
    print("DATA QUALITY VALIDATION SUMMARY")
    print("=" * 60)
    
    for dataset, metrics in results.items():
        if metrics['status'] == 'empty':
            print(f"❌ {dataset.upper():<15} : EMPTY DATASET")
            continue
        
        quality_color = "🟢" if metrics['quality_score'] > 0.8 else "🟡" if metrics['quality_score'] > 0.6 else "🔴"
        
        print(f"{quality_color} {dataset.upper():<15} : "
              f"Quality: {metrics['quality_score']:.1%} | "
              f"Rows: {metrics['rows']:,} | "
              f"Complete: {metrics['completeness']:.1%} | "
              f"Unique: {metrics['uniqueness']:.1%}")

# Keep the existing functions (standardize_*_columns, create_sample_data_if_missing) 
# exactly as they are in your current file - they don't need changes

def standardize_transaction_columns(df):
    """Standardize transaction column names"""
    if df.empty:
        return df
        
    column_mapping = {
        'Amount_Ksh': 'Amount',
        'TransactionAmount': 'Amount',
        'Amt': 'Amount',
        'TxnDate': 'Date',
        'TransactionDate': 'Date',
        'Client_ID': 'ClientID',
        'CustID': 'ClientID'
    }
    
    df = df.rename(columns={k: v for k, v in column_mapping.items() if k in df.columns})
    return df

def standardize_portfolio_columns(df):
    """Standardize portfolio column names"""
    if df.empty:
        return df
        
    column_mapping = {
        'LoanAmount_Ksh': 'LoanAmount',
        'Amount': 'LoanAmount',
        'Principal': 'LoanAmount',
        'Loan_Status': 'Status',
        'State': 'Status',
        'ProductType': 'Product',
        'LoanType': 'Product'
    }
    
    df = df.rename(columns={k: v for k, v in column_mapping.items() if k in df.columns})
    return df

def standardize_credit_columns(df):
    """Standardize credit column names"""
    if df.empty:
        return df
        
    column_mapping = {
        'CRB_Score': 'CreditScore',
        'Score': 'CreditScore',
        'Client_ID': 'ClientID',
        'CustID': 'ClientID',
        'CustomerName': 'Name',
        'BizType': 'BusinessType'
    }
    
    df = df.rename(columns={k: v for k, v in column_mapping.items() if k in df.columns})
    return df

def create_sample_data_if_missing():
    """Create sample data if the actual CSV files are missing"""
    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    sample_data = {
        "transaction_df.csv": pd.DataFrame({
            'TransactionID': range(1, 101),
            'ClientID': [f'JMC-{i:05d}' for i in range(1, 101)],
            'Amount_Ksh': [1000 + i*50 for i in range(100)],
            'Date': pd.date_range('2023-01-01', periods=100),
            'Location': ['Nairobi', 'Mombasa', 'Kisumu', 'Nakuru'] * 25,
            'TransactionType': ['Deposit' if i % 3 == 0 else 'Withdrawal' for i in range(100)]
        }),
        "credit_df.csv": pd.DataFrame({
            'ClientID': [f'JMC-{i:05d}' for i in range(1, 21)],
            'Name': [f'Client {i}' for i in range(1, 21)],
            'CreditScore': [550 + i*15 for i in range(20)],
            'Location': ['Nairobi', 'Mombasa', 'Kisumu', 'Nakuru'] * 5,
            'BusinessType': ['Retail', 'Agriculture', 'Services', 'Manufacturing'] * 5
        }),
        "portfolio_df.csv": pd.DataFrame({
            'LoanID': range(1, 16),
            'ClientID': [f'JMC-{(i % 10 + 1):05d}' for i in range(15)],
            'LoanAmount': [5000 + i*1000 for i in range(15)],
            'Status': ['Active', 'Closed', 'Pending'] * 5,
            'Product': ['Business Loan', 'Agri-Loan', 'Emergency Loan'] * 5
        })
    }
    
    for filename, df in sample_data.items():
        filepath = f"data/{filename}"
        if not os.path.exists(filepath):
            df.to_csv(filepath, index=False)
            print(f"Created sample data: {filepath}")

# Test function
if __name__ == "__main__":
    print("Testing data loader...")
    data = load_all_data()
    print("Data loading test completed!")