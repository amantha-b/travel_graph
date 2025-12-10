import streamlit as st

st.set_page_config(page_title="Create Account", layout="wide")

# ---------- PAGE STYLE ----------
st.markdown("""
<style>
    .main {
        background-color: #F5F6FA;
        font-family: system-ui, -apple-system, BlinkMacSystemFont, "SF Pro Text", Segoe UI, sans-serif;
    }

    .reg-root {
        max-width: 1150px;
        margin: 40px auto;
        padding: 0 20px;
        color: #111827;
    }

    .reg-title {
        font-size: 26px;
        font-weight: 700;
        margin-bottom: 4px;
    }

    .reg-subtitle {
        font-size: 14px;
        color: #6B7280;
        margin-bottom: 28px;
    }

    .reg-grid {
        display: grid;
        grid-template-columns: 1.8fr 1fr;
        column-gap: 60px;
        margin-top: 20px;
    }

    label {
        font-size: 14px !important;
        color: #374151 !important;
        font-weight: 500 !important;
        margin-bottom: 6px;
    }

    .block-container {
        padding-top: 20px;
    }

    .reg-section {
        margin-bottom: 24px;
    }

    .reg-hint {
        font-size: 12px;
        color: #9CA3AF;
        margin-top: 4px;
    }

    .reg-button {
        display: inline-block;
        padding: 10px 22px;
        background: #2563EB;
        color: white;
        border-radius: 10px;
        font-size: 15px;
        font-weight: 500;
        border: none;
        cursor: pointer;
        margin-top: 10px;
    }

    .reg-login {
        margin-top: 25px;
        font-size: 13px;
        color: #6B7280;
    }

    .reg-login a {
        color: #2563EB;
        text-decoration: none;
        font-weight: 500;
    }

    /* Right column */
    .reg-right-title {
        font-size: 16px;
        font-weight: 600;
        margin-bottom: 12px;
        color: #111827;
    }

    .reg-right-list {
        font-size: 14px;
        color: #4B5563;
        line-height: 1.6;
        margin-left: 16px;
    }
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown("""
<div class="reg-root">
    <div class="reg-title">Create your travel account</div>
    <div class="reg-subtitle">
        Tell us a bit about you and we’ll personalize your recommendations from the first trip.
    </div>
""", unsafe_allow_html=True)

# ---------- GRID LAYOUT ----------
left, right = st.columns([1.5, 1])

with left:
    st.markdown("<div class='reg-section'></div>", unsafe_allow_html=True)

    name = st.text_input("Name", placeholder="Alex Traveler")
    email = st.text_input("Email", placeholder="you@example.com")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm password", type="password")

    country = st.selectbox("Country", ["Select your country", "USA", "India", "UK", "Canada", "Germany", "Australia"])

    interests = st.multiselect(
        "Interests",
        ["Food & culture", "Nature", "Adventure", "History", "Nightlife", "Photography"]
    )

    st.markdown("<div class='reg-hint'>Pick a few interests so we can tailor your destination suggestions.</div>", unsafe_allow_html=True)

    # Submit button
    submitted = st.button("Create account", key="reg_button")

    st.markdown("<div class='reg-login'>Already have an account? <a href='#'>Login</a></div>", unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="reg-right-title">Why create an account?</div>
    <ul class="reg-right-list">
        <li>Save your preferences and recent chats across devices.</li>
        <li>Get smarter trip recommendations over time.</li>
        <li>Explore the knowledge graph behind your trips.</li>
    </ul>
    """, unsafe_allow_html=True)

# ---------- SUCCESS HANDLER ----------
if submitted:
    if not name or not email or not password or not confirm_password:
        st.error("Please fill every required field.")
    elif password != confirm_password:
        st.error("Passwords do not match.")
    else:
        st.success("🎉 Account created successfully!")
        st.info(f"Welcome aboard, **{name}**! Your travel profile is ready.")
