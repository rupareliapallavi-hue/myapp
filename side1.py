import streamlit as st

st.sidebar.title("Admin Panel")

with st.sidebar.expander("🏠 Home"):
    st.write("Home Page")
    st.write("Overview")

with st.sidebar.expander("📊 Dashboard"):
    st.write("Analytics")
    st.write("Reports")

with st.sidebar.expander("👥 Users"):
    st.write("Add User")
    st.write("View Users")

with st.sidebar.expander("⚙️ Settings"):
    st.write("General Settings")
    st.write("Account Settings")