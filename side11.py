
import streamlit as st

st.set_page_config(page_title="My Dashboard", layout="wide")

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "Home"

# Sidebar
st.sidebar.title("My Dashboard")

if st.sidebar.button("🏠 Home", use_container_width=True):
    st.session_state.page = "Home"

if st.sidebar.button("📊 Dashboard", use_container_width=True):
    st.session_state.page = "Dashboard"

if st.sidebar.button("👤 Profile", use_container_width=True):
    st.session_state.page = "Profile"

if st.sidebar.button("⚙️ Settings", use_container_width=True):
    st.session_state.page = "Settings"


# Home page with tabs
if st.session_state.page == "Home":
    st.title("Home Page")

    tab1, tab2, tab3 = st.tabs(
        ["Overview", "Services", "Contact"]
    )

    with tab1:
        st.subheader("Home Overview")
        st.write("Welcome to Home!")

    with tab2:
        st.subheader("Our Services")
        st.write("Explore our services.")

    with tab3:
        st.subheader("Contact Us")
        st.write("Contact information here.")


# Dashboard page with tabs
elif st.session_state.page == "Dashboard":
    st.title("Dashboard")

    tab1, tab2, tab3 = st.tabs(
        ["Analytics", "Reports", "Statistics"]
    )

    with tab1:
        st.write("Analytics Page")

    with tab2:
        st.write("Reports Page")

    with tab3:
        st.write("Statistics Page")


# Profile page
elif st.session_state.page == "Profile":
    st.title("Profile")

    tab1, tab2 = st.tabs(["Personal Info", "Account"])

    with tab1:
        st.write("Personal Information")

    with tab2:
        st.write("Account Information")


# Settings page
elif st.session_state.page == "Settings":
    st.title("Settings")

    tab1, tab2 = st.tabs(["General", "Security"])

    with tab1:
        st.write("General Settings")

    with tab2:
        st.write("Security Settings")
