import streamlit as st
import plotly.express as px
from utils.translation import gettext

def show(data, lang):
    st.title(gettext("Portfolio Overview"))
    
    try:
        credit_df = data['credit']
        portfolio_df = data['portfolio']
        
        # Debug: Show available columns
        if st.checkbox(gettext("Show Data Columns")):
            st.write(gettext("Credit columns:"), list(credit_df.columns))
            st.write(gettext("Portfolio columns:"), list(portfolio_df.columns))
        
        # Key Metrics
        col1, col2, col3 = st.columns(3)
        col1.metric(gettext("Total Clients"), f"{len(credit_df):,}")
        
        # Find loan amount column dynamically
        loan_amount_col = None
        for col in portfolio_df.columns:
            if 'amount' in col.lower() or 'loan' in col.lower():
                loan_amount_col = col
                break
        
        if loan_amount_col:
            total_loans = portfolio_df[loan_amount_col].sum()
            col2.metric(gettext("Active Loans"), f"Ksh {total_loans:,.2f}")
        else:
            col2.metric(gettext("Active Loans"), "N/A")
        
        # Find status column for default rate
        status_col = None
        for col in portfolio_df.columns:
            if 'status' in col.lower():
                status_col = col
                break
        
        if status_col:
            default_rate = portfolio_df[status_col].str.lower().str.contains('default').mean() * 100
            col3.metric(gettext("Default Rate"), f"{default_rate:.1f}%")
        else:
            col3.metric(gettext("Default Rate"), "N/A")
        
        # Portfolio Composition - Product types
        st.subheader(gettext("Portfolio Composition"))
        
        # Find product/loan type column
        product_col = None
        for col in portfolio_df.columns:
            if 'product' in col.lower() or 'type' in col.lower() or 'loan' in col.lower():
                product_col = col
                break
        
        if product_col and not portfolio_df.empty:
            fig = px.pie(portfolio_df, 
                         names=product_col, 
                         title=gettext("Loan Products Distribution"),
                         color_discrete_sequence=px.colors.sequential.RdBu)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info(gettext("Loan product data not available for composition analysis"))
        
        # CRB Score Distribution
        st.subheader(gettext("Client CRB Scores"))
        
        # Find credit score column dynamically
        credit_score_col = None
        for col in credit_df.columns:
            if 'score' in col.lower() or 'credit' in col.lower():
                credit_score_col = col
                break
        
        if credit_score_col and not credit_df.empty:
            fig = px.histogram(credit_df, 
                              x=credit_score_col,
                              nbins=20,
                              title=gettext("Credit Score Distribution"),
                              labels={credit_score_col: gettext('CRB Score')})
            fig.update_layout(bargap=0.1)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info(gettext("Credit score data not available"))
        
        # High Risk Alerts
        st.subheader(gettext("Risk Alerts"))
        
        if credit_score_col:
            high_risk = credit_df[credit_df[credit_score_col] < 500]
            
            if not high_risk.empty:
                # Find available columns to display
                display_columns = ['ClientID']
                for col in ['Name', 'BusinessType', 'Business', 'Type']:
                    if col in high_risk.columns:
                        display_columns.append(col)
                display_columns.append(credit_score_col)
                
                st.warning(gettext(f"🚨 High Risk Clients Detected: {len(high_risk)}"))
                
                # Create a copy for display
                display_df = high_risk[display_columns].copy()
                
                st.dataframe(
                    display_df,
                    column_config={
                        credit_score_col: st.column_config.ProgressColumn(
                            gettext("CRB Score"),
                            min_value=300,
                            max_value=900,
                            format="%d"
                        )
                    }
                )
            else:
                st.success(gettext("✅ No high-risk clients detected"))
        else:
            st.info(gettext("Credit score data not available for risk analysis"))
        
        # Additional Portfolio Metrics
        st.subheader(gettext("Additional Metrics"))
        
        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
        
        # Average loan size
        if loan_amount_col:
            avg_loan = portfolio_df[loan_amount_col].mean()
            metrics_col1.metric(gettext("Average Loan Size"), f"Ksh {avg_loan:,.2f}")
        
        # Active vs closed loans
        if status_col:
            active_loans = portfolio_df[status_col].str.lower().str.contains('active').sum()
            metrics_col2.metric(gettext("Active Loans"), active_loans)
        
        # Client business types if available
        business_col = None
        for col in credit_df.columns:
            if 'business' in col.lower() or 'sector' in col.lower():
                business_col = col
                break
        
        if business_col:
            top_business = credit_df[business_col].value_counts().index[0]
            metrics_col3.metric(gettext("Top Business Type"), top_business)
    
    except KeyError as e:
        st.error(gettext(f"Data not found: {e}. Please check your data files."))
    except Exception as e:
        st.error(gettext(f"Error loading dashboard: {e}"))