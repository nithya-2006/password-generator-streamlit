import streamlit as st
from password_generator import generate_password

st.set_page_config(page_title="Password Generator", page_icon="🔐")

# Session state for navigation
if "page" not in st.session_state:
    st.session_state.page = "intro"

if "password" not in st.session_state:
    st.session_state.password = ""

# ---------------- INTRO PAGE ----------------
if st.session_state.page == "intro":
    st.title("Password Generator")
    st.subheader("Create strong passwords in seconds")

    st.write("""
    This app helps you generate secure passwords based on your needs.
    
    🔹 Choose password length  
    🔹 Select character types  
    🔹 Download and use instantly  
    """)

    st.info("Click below to start generating your password")

    if st.button("Start"):
        st.session_state.page = "specs"
        st.rerun()

# ---------------- SPECIFICATION PAGE ----------------
elif st.session_state.page == "specs":
    st.title("Password Specifications")

    length = st.slider("Password Length", 6, 20, 12)
    use_upper = st.checkbox("Include Uppercase Letters", True)
    use_digits = st.checkbox("Include Numbers", True)
    use_special = st.checkbox("Include Special Characters", False)

    usage = st.selectbox(
        "Where will you use this password?",
        ["Email", "Social Media", "Banking", "Work Account", "Other"]
    )

    if st.button("Generate Password"):
        st.session_state.password = generate_password(
            length, use_upper, use_digits, use_special
        )
        st.session_state.usage = usage
        st.session_state.page = "result"
        st.rerun()

    if st.button("Back"):
        st.session_state.page = "intro"
        st.rerun()

# ---------------- RESULT PAGE ----------------
elif st.session_state.page == "result":
    st.title("Your Password is Ready")

    st.code(st.session_state.password)

    st.success(f"Suggested for: {st.session_state.usage}")

    # Simple strength indicator
    if len(st.session_state.password) < 8:
        st.warning("Password Strength: Weak")
    elif len(st.session_state.password) < 12:
        st.info("Password Strength: Medium")
    else:
        st.success("Password Strength: Strong")

    # Download button
    st.download_button(
        "⬇Download Password",
        st.session_state.password,
        file_name="my_password.txt"
    )

    if st.button("Generate Another"):
        st.session_state.page = "specs"
        st.rerun()

    if st.button("Home"):
        st.session_state.page = "intro"
        st.rerun()
