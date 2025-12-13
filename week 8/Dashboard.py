# File: pages/1_Dashboard.py
# Purpose: First dashboard accessible only to logged-in users.

import streamlit as st
import pandas as pd
import os # For simulated data loading

#  Simple data loading placeholder (before SQL) 
def load_data(file_name):
    # Simulate loading data from the DATA folder
    if not os.path.exists(file_name):
        # Create a simple dummy DataFrame if the file doesn't exist
        return pd.DataFrame({
            'Incident_Type': ['Phishing', 'Malware', 'Phishing'],
            'Severity': ['High', 'Medium', 'High'],
            'Count': [10, 5, 12]
        })
    return pd.read_csv(file_name)

# Page Logic 

if st.session_state.logged_in:
    st.title("Cybersecurity Incident Dashboard")
    
    # Display user access level
    st.sidebar.markdown(f"**Access Level:** {st.session_state.role.upper()}")

    st.header("Initial Data Load")
    
    # Simulate data loading
    df = load_data('DATA/cyber_incidents.csv')
    st.dataframe(df.head())
    
    st.subheader("Visualizations")
    
    # A simple chart to demonstrate content display
    counts = df.groupby('Severity')['Count'].sum().reset_index()
    st.bar_chart(counts, x='Severity', y='Count')
    
else:
    st.warning("Please log in on the Home page to access the dashboards.")