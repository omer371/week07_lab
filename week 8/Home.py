# File: Home.py
# Purpose: Main application entry point and handles session state for login/logout.

import streamlit as st
import user_auth_service

st.set_page_config(
    page_title="Multi-Domain Intelligence Platform",
    layout="wide",
)

# Initialize session state for user authentication
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.role = None

def show_login_form():
    """Displays the login form."""
    st.title("Platform Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log In")

        if submitted:
            # Simulate authentication check
            user_data = user_auth_service.verify_simple_login(username, password) 
            
            if user_data:
                st.session_state.logged_in = True
                st.session_state.username = user_data['username']
                st.session_state.role = user_data['role']
                st.success(f"Welcome, {st.session_state.username}!")
                st.rerun()
            else:
                st.error("Invalid username or password.")

def show_platform_content():
    """Displays the content visible after successful login."""
    st.sidebar.title(f"Welcome, {st.session_state.username}")
    
    # Navigation is handled by the other files in the 'pages/' folder
    st.title("Intelligence Platform Overview")
    st.markdown("Use the sidebar to navigate to the various domain dashboards.")
    
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.session_state.role = None
        st.rerun()

# --- Main App Logic ---

if st.session_state.logged_in:
    show_platform_content()
else:
    show_login_form()