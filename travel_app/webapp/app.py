import streamlit as st

st.set_page_config(
    page_title="Travel Graph – Login",
    page_icon="✈️",
    layout="wide",
)

# ---------------- GLOBAL CSS ----------------
st.markdown(
    """
    <style>
    /* Hide Streamlit chrome */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    [data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stAppHeader"],
    [data-testid="stDecoration"] {
        display: none !important;
    }

    /* Page + sidebar background = flat light blue */
    html, body,
    [data-testid="stAppViewContainer"],
    [data-testid="stAppViewBlockContainer"],
    section.main {
        background-color: #F5F7FB !important;
    }

    .block-container {
        padding-top: 32px !important;   /* pull content up */
        padding-bottom: 48px !important;
        background: transparent !important;
    }

    [data-testid="stSidebar"], [data-testid="stSidebar"] * {
        background-color: #F5F7FB !important;
        color: #111827 !important;
        font-family: -apple-system, BlinkMacSystemFont, system-ui,
                     "SF Pro Text", sans-serif;
    }

    /* Our own width container – NO background, just layout */
    .page-inner {
        max-width: 1100px;
        margin: 0 auto;
        font-family: -apple-system, BlinkMacSystemFont, system-ui,
                     "SF Pro Text", sans-serif;
    }

    /* Top row: logo + login/register */
    .top-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 40px;
    }
    .brand {
        font-weight: 600;
        font-size: 22px;
        color: #111827;
    }
    .auth-switch {
        display: flex;
        gap: 10px;
        align-items: center;
        font-size: 14px;
    }
    .auth-pill {
        border-radius: 999px;
        padding: 6px 18px;
        border: none;
        background: transparent;
        cursor: pointer;
        font-weight: 500;
    }
    .auth-pill.login {
        color: #6B7280;
    }
    .auth-pill.register {
        background: #2563EB;
        color: #FFFFFF;
        box-shadow: 0 14px 26px rgba(37, 99, 235, 0.45);
    }

    /* Main row: hero + login */
    .content-row {
        display: grid;
        grid-template-columns: 1.45fr 1fr;
        gap: 72px;
        align-items: flex-start;
    }

    /* Left hero text */
    .hero-eyebrow {
        font-size: 13px;
        color: #6B7280;
        text-transform: uppercase;
        letter-spacing: 0.16em;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 34px;
        font-weight: 700;
        color: #111827;
        margin-bottom: 16px;
    }
    .hero-subtitle {
        font-size: 16px;
        color: #4B5563;
        max-width: 460px;
        line-height: 1.6;
        margin-bottom: 18px;
    }
    .hero-list {
        font-size: 14px;
        color: #4B5563;
        margin-bottom: 28px;
        padding-left: 18px;
    }
    .hero-list li {
        margin-bottom: 5px;
    }
    .pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
    }
    .feature-pill {
        border-radius: 999px;
        padding: 6px 16px;
        border: 1px solid #CBD5F5;
        background: #FFFFFF;
        color: #111827;
        font-size: 13px;
        font-weight: 500;
    }

    /* Right column = only white login card
       Target the SECOND Streamlit column inside our content row */
    .content-row [data-testid="column"]:nth-of-type(2) > div {
        background: #FFFFFF;
        border-radius: 18px;
        padding: 28px 28px 24px 28px;
        box-shadow: 0 22px 40px rgba(15, 23, 42, 0.20);
        max-width: 360px;
        margin-left: auto;  /* pushes card to the right */
        font-size: 14px;
    }

    /* Typography inside right column */
    .content-row [data-testid="column"]:nth-of-type(2) h3 {
        font-size: 20px;
        margin-bottom: 6px;
        color: #111827;
    }
    .content-row [data-testid="column"]:nth-of-type(2) p {
        font-size: 13px;
        color: #6B7280;
        margin-bottom: 18px;
    }

    .content-row [data-testid="column"]:nth-of-type(2) div[data-testid="stTextInput"] label p {
        font-size: 13px;
        color: #4B5563;
        margin-bottom: 4px;
    }
    .content-row [data-testid="column"]:nth-of-type(2) div[data-testid="stTextInput"] input {
        border-radius: 10px;
        border: 1px solid #D1D5DB;
        padding: 9px 11px;
        font-size: 14px;
        background: #F9FAFB;
        color: #111827;
    }

    .small-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 13px;
        color: #6B7280;
        margin: 6px 0 14px 0;
    }
    .small-row a {
        color: #2563EB;
        text-decoration: none;
        font-weight: 500;
    }

    /* Login button style */
    .content-row [data-testid="column"]:nth-of-type(2) .stButton > button {
        width: 100%;
        border-radius: 999px;
        border: none;
        padding: 10px 16px;
        font-size: 15px;
        font-weight: 600;
        background: #2563EB;
        color: #FFFFFF;
        box-shadow: 0 14px 28px rgba(37, 99, 235, 0.55);
        margin-top: 4px;
    }

    .small-text {
        margin-top: 10px;
        text-align: center;
        font-size: 13px;
        color: #6B7280;
    }
    .small-text a {
        color: #2563EB;
        text-decoration: none;
        font-weight: 500;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- LAYOUT ----------------

st.markdown('<div class="page-inner">', unsafe_allow_html=True)

# Top bar
st.markdown(
    """
    <div class="top-row">
        <div class="brand">Travel Graph</div>
        <div class="auth-switch">
            <button class="auth-pill login">Login</button>
            <button class="auth-pill register">Register</button>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Main content row (two columns)
st.markdown('<div class="content-row">', unsafe_allow_html=True)
left_col, right_col = st.columns([1.45, 1])

# LEFT: hero
with left_col:
    st.markdown(
        """
        <div>
            <div class="hero-eyebrow">AI-powered trip planning</div>
            <div class="hero-title">Travel Recommendation Assistant</div>
            <div class="hero-subtitle">
                Chat with an assistant that understands flights, hotels,
                attractions, and your preferences through a powerful
                knowledge graph.
            </div>
            <ul class="hero-list">
                <li>Personalize itineraries around your budget and travel style.</li>
                <li>Explore destinations visually through a connected graph.</li>
                <li>Inspect and refine the underlying Cypher queries.</li>
            </ul>
            <div class="pill-row">
                <div class="feature-pill">Smart itineraries</div>
                <div class="feature-pill">Graph-based reasoning</div>
                <div class="feature-pill">Transparent recommendations</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# RIGHT: we don't create any card div; we just put content.
with right_col:
    st.markdown("### Welcome back")
    st.markdown("Login to plan your next trip.")

    email = st.text_input("Email", placeholder="you@example.com")
    password = st.text_input("Password", type="password", placeholder="••••••••")

    st.markdown(
        """
        <div class="small-row">
            <span>Remember me</span>
            <a href="#">Forgot password?</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Login"):
        if email and password:
            st.success("Login clicked – we’ll hook this to Snowflake auth next.")
        else:
            st.error("Please enter both email and password.")

    st.markdown(
        """
        <div class="small-text">
            New here? <a href="#">Create an account</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("</div>", unsafe_allow_html=True)  # content-row
st.markdown("</div>", unsafe_allow_html=True)  # page-inner
