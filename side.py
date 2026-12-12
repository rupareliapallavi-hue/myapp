
import streamlit as st

st.set_page_config(page_title="My Dashboard", layout="wide")

# Initialize page
if "page" not in st.session_state:
    st.session_state.page = "Home"

# Sidebar menu
st.sidebar.title("My Dashboard")

if st.sidebar.button("🏠 Home", use_container_width=True):
    st.session_state.page = "Home"

if st.sidebar.button("📊 Dashboard", use_container_width=True):
    st.session_state.page = "Dashboard"

if st.sidebar.button("👤 Profile", use_container_width=True):
    st.session_state.page = "Profile"

if st.sidebar.button("⚙️ Settings", use_container_width=True):
    st.session_state.page = "Settings"

# Display selected page
if st.session_state.page == "Home":
    st.title("🏠 Home Page")
    st.write("Welcome to Home Page!")
    st.image("123.png" ,width=300) 



elif st.session_state.page == "Dashboard":
    st.title("📊 Dashboard")
    st.write("Welcome to Dashboard!")

elif st.session_state.page == "Profile":
    st.title("👤 Profile")
    st.write("Welcome to Profile!")

elif st.session_state.page == "Settings":
    st.title("⚙️ Settings")
    st.write("Welcome to Settings!")
