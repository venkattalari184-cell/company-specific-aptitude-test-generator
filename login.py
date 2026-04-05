import streamlit as st

# Initialize a simple "database" in session state
if 'user_db' not in st.session_state:
    st.session_state.user_db = {"admin": "password123"} # Default user

def login():
    st.title("Aptitude Test Generator")
    
    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        with st.form("login"):
            u = st.text_input("Username")
            p = st.text_input("Password", type="password")
            if st.form_submit_button("Submit"):
                if u in st.session_state.user_db and st.session_state.user_db[u] == p:
                    st.session_state.logged_in = True
                    st.success("Welcome!")
                    st.rerun()
                else:
                    st.error("Invalid credentials. Please try again.")

    with tab2:
        with st.form("register"):
            new_u = st.text_input("New Username")
            new_p = st.text_input("New Password", type="password")
            if st.form_submit_button("Register"):
                if new_u in st.session_state.user_db:
                    st.warning("User already exists!")
                elif new_u and new_p:
                    st.session_state.user_db[new_u] = new_p
                    st.success("Account created! You can now login.")
                else:
                    st.error("Please fill all fields.")

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    login()
else:
    st.write("### Main Project Dashboard")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
