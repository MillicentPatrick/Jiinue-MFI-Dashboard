import streamlit as st
import pandas as pd
import plotly.express as px

def show(data, lang):
    st.header("Transaction Monitoring")
    
    try:
        transactions_df = data['transactions']
        
        if transactions_df.empty:
            st.warning("No transaction data available")
            return
        
        # Display metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Transactions", f"{len(transactions_df):,}")
        
        if 'Amount' in transactions_df.columns:
            total_amount = transactions_df['Amount'].sum()
            col2.metric("Total Amount", f"Ksh {total_amount:,.2f}")
            
            avg_amount = transactions_df['Amount'].mean()
            col3.metric("Average Transaction", f"Ksh {avg_amount:,.2f}")
        else:
            st.error("Amount column not found")
            st.write("Available columns:", list(transactions_df.columns))
            return
        
        # Date filtering
        if 'Date' in transactions_df.columns:
            if not pd.api.types.is_datetime64_any_dtype(transactions_df['Date']):
                transactions_df['Date'] = pd.to_datetime(transactions_df['Date'])
            
            min_date = transactions_df['Date'].min()
            max_date = transactions_df['Date'].max()
            
            date_range = st.date_input(
                "Select Date Range",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date
            )
            
            if len(date_range) == 2:
                start_date, end_date = date_range
                filtered_tx = transactions_df[
                    (transactions_df['Date'] >= pd.to_datetime(start_date)) & 
                    (transactions_df['Date'] <= pd.to_datetime(end_date))
                ]
                
                st.subheader(f"Filtered Results ({len(filtered_tx)} transactions)")
                
                filt_col1, filt_col2, filt_col3 = st.columns(3)
                filt_col1.metric("Filtered Transactions", len(filtered_tx))
                filt_col2.metric("Filtered Amount", f"Ksh {filtered_tx['Amount'].sum():,.2f}")
                filt_col3.metric("Filtered Average", f"Ksh {filtered_tx['Amount'].mean():,.2f}")
                
                display_df = filtered_tx
            else:
                display_df = transactions_df
        else:
            display_df = transactions_df
            st.info("Date column not available for filtering")
        
        # Visualizations
        st.subheader("Transaction Analysis")
        
        tab1, tab2, tab3, tab4 = st.tabs(["By Type", "By Location", "Time Trends", "Raw Data"])
        
        with tab1:
            if 'TransactionType' in display_df.columns:
                type_counts = display_df['TransactionType'].value_counts()
                fig = px.pie(
                    values=type_counts.values,
                    names=type_counts.index,
                    title="Transactions by Type"
                )
                st.plotly_chart(fig, use_container_width=True)
                
                st.write("**Transaction Type Summary:**")
                type_stats = display_df.groupby('TransactionType').agg({
                    'Amount': ['count', 'sum', 'mean']
                }).round(2)
                type_stats.columns = ['Count', 'Total Amount', 'Average Amount']
                st.dataframe(type_stats)
        
        with tab2:
            if 'Location' in display_df.columns:
                location_stats = display_df.groupby('Location').agg({
                    'Amount': ['count', 'sum', 'mean']
                }).round(2)
                location_stats.columns = ['Count', 'Total Amount', 'Average Amount']
                location_stats = location_stats.sort_values('Total Amount', ascending=False)
                
                fig = px.bar(
                    location_stats.reset_index(),
                    x='Location',
                    y='Total Amount',
                    title="Total Amount by Location",
                    labels={'Total Amount': 'Amount (Ksh)', 'Location': 'Location'}
                )
                st.plotly_chart(fig, use_container_width=True)
                
                st.write("**Location Summary:**")
                st.dataframe(location_stats)
        
        with tab3:
            if 'Date' in display_df.columns:
                # Daily trends - FIXED: Use string dates instead of Period objects
                display_df['Date_Str'] = display_df['Date'].dt.date.astype(str)
                daily_tx = display_df.groupby('Date_Str').agg({
                    'Amount': ['sum', 'count']
                }).round(2)
                daily_tx.columns = ['Daily Amount', 'Transaction Count']
                
                fig1 = px.line(
                    daily_tx.reset_index(),
                    x='Date_Str',
                    y='Daily Amount',
                    title="Daily Transaction Amount Trend"
                )
                fig1.update_xaxes(tickangle=45)
                st.plotly_chart(fig1, use_container_width=True)
                
                fig2 = px.line(
                    daily_tx.reset_index(),
                    x='Date_Str',
                    y='Transaction Count',
                    title="Daily Transaction Count Trend"
                )
                fig2.update_xaxes(tickangle=45)
                st.plotly_chart(fig2, use_container_width=True)
                
                # Monthly trends - FIXED: Use string representation instead of Period objects
                display_df['Month_Str'] = display_df['Date'].dt.to_period('M').astype(str)
                monthly_tx = display_df.groupby('Month_Str').agg({
                    'Amount': ['sum', 'count']
                }).round(2)
                monthly_tx.columns = ['Monthly Amount', 'Transaction Count']
                
                fig3 = px.bar(
                    monthly_tx.reset_index(),
                    x='Month_Str',
                    y='Monthly Amount',
                    title="Monthly Transaction Amount"
                )
                fig3.update_xaxes(tickangle=45)
                st.plotly_chart(fig3, use_container_width=True)
                
                # Show monthly summary table
                st.write("**Monthly Summary:**")
                st.dataframe(monthly_tx)
        
        with tab4:
            st.dataframe(display_df.head(100))
            
            st.subheader("Detailed Statistics")
            
            stats_col1, stats_col2, stats_col3 = st.columns(3)
            stats_col1.metric("Maximum Transaction", f"Ksh {display_df['Amount'].max():,.2f}")
            stats_col2.metric("Minimum Transaction", f"Ksh {display_df['Amount'].min():,.2f}")
            stats_col3.metric("Median Transaction", f"Ksh {display_df['Amount'].median():,.2f}")
            
            stats_col4, stats_col5, stats_col6 = st.columns(3)
            stats_col4.metric("Standard Deviation", f"Ksh {display_df['Amount'].std():,.2f}")
            stats_col5.metric("25th Percentile", f"Ksh {display_df['Amount'].quantile(0.25):,.2f}")
            stats_col6.metric("75th Percentile", f"Ksh {display_df['Amount'].quantile(0.75):,.2f}")
        
        # Top transactions section
        st.subheader("Top Transactions")
        
        top_col1, top_col2 = st.columns(2)
        
        with top_col1:
            st.write("**Largest Transactions:**")
            largest_tx = display_df.nlargest(10, 'Amount')[['Date', 'Amount', 'TransactionType', 'Location']]
            st.dataframe(largest_tx)
        
        with top_col2:
            st.write("**Most Frequent Clients:**")
            client_activity = display_df.groupby('ClientID').agg({
                'Amount': ['count', 'sum']
            }).round(2)
            client_activity.columns = ['Transaction Count', 'Total Amount']
            client_activity = client_activity.nlargest(10, 'Transaction Count')
            st.dataframe(client_activity)
    
    except Exception as e:
        st.error(f"Error loading transactions: {e}")
        import traceback
        st.write("Error details:", traceback.format_exc())