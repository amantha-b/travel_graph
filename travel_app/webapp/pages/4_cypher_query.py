import streamlit as st
from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

# -----------------------------------------------------------
#  NEO4J AURA CREDENTIALS  (FILL THESE IN)
# -----------------------------------------------------------
NEO4J_URI = os.environ.get("NEO4J_URI")
NEO4J_USER = os.environ.get("NEO4J_USER")         # often "neo4j"
NEO4J_PASSWORD = os.environ.get("NEO4J_PASSWORD")     # Aura DB password

st.set_page_config(page_title="Cypher Query Builder", layout="wide")

# -----------------------------------------------------------
#  NEO4J DRIVER (CACHED)
# -----------------------------------------------------------
@st.cache_resource
def get_driver(uri, user, password):
    driver = GraphDatabase.driver(uri, auth=(user, password))
    # validate connection
    with driver.session() as session:
        session.run("RETURN 1")
    return driver


driver = None
error_msg = None
try:
    driver = get_driver(NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)
except Exception as e:
    error_msg = str(e)


# -----------------------------------------------------------
#  GLOBAL CSS TO MIMIC FIGMA
# -----------------------------------------------------------
st.markdown(
    """
<style>
/* App background */
.stApp {
    background: #f4f7ff;
}

/* Remove top padding so card sits higher */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main card */
.kb-main-card {
    max-width: 1180px;
    margin: 0 auto;
    background: #ffffff;
    border-radius: 24px;
    padding: 28px 32px 32px 32px;
    box-shadow: 0 18px 40px rgba(15, 23, 42, 0.08);
}

/* Header row */
.kb-header-title {
    font-size: 22px;
    font-weight: 700;
    color: #111827;
}
.kb-header-sub {
    font-size: 13px;
    color: #6b7280;
}
.kb-header-links {
    text-align: right;
    font-size: 13px;
}
.kb-header-links span {
    margin-left: 26px;
    color: #4b5563;
    cursor: pointer;
}
.kb-header-links span:last-child {
    font-weight: 600;
}

/* Left / right columns */
.kb-left {
    padding-right: 18px;
}
.kb-right {
    padding-left: 18px;
}

/* Query block wrapper */
.kb-query-block {
    background: #f5f7ff;
    border-radius: 16px;
    padding: 16px 0 10px 0;
    border: 1px solid #e5e7f5;
}

/* Breadcrumb bar */
.kb-breadcrumb-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 20px 6px 20px;
    font-size: 11px;
}
.kb-breadcrumb {
    color: #6b7280;
}
.kb-breadcrumb span:not(:last-child)::after {
    content: " / ";
}
.kb-connected-pill {
    font-size: 11px;
    color: #10b981;
}

/* Text area styling */
.kb-query-wrapper .stTextArea textarea {
    font-family: Menlo, SFMono-Regular, ui-monospace, monospace;
    font-size: 13px;
    line-height: 1.4;
    background: #ffffff;
    border-radius: 12px;
    border: 1px solid #e5e7f5;
    padding: 10px 14px;
}
.kb-query-wrapper .stTextArea label {
    display: none; /* hide default label */
}

/* Action buttons row */
.kb-action-row {
    margin-top: 16px;
    margin-bottom: 8px;
}

/* Primary button (Run query) */
.kb-run .stButton>button {
    background: #0f67ff;
    color: #ffffff;
    border-radius: 999px;
    border: none;
    padding: 8px 30px;
    font-size: 13px;
    font-weight: 600;
    box-shadow: 0 14px 30px rgba(37, 99, 235, 0.35);
}

/* Secondary buttons */
.kb-secondary .stButton>button {
    background: #eef2ff;
    color: #111827;
    border-radius: 999px;
    border: none;
    padding: 8px 24px;
    font-size: 13px;
    font-weight: 500;
}

/* Sample templates title */
.kb-templates-title {
    font-size: 13px;
    color: #6b7280;
    margin-bottom: 4px;
}
.kb-templates-sub {
    font-size: 11px;
    color: #9ca3af;
    margin-bottom: 10px;
}

/* Template chips */
.kb-chip-row .stButton>button {
    background: #ffffff;
    border-radius: 999px;
    border: 1px solid #e5e7f5;
    padding: 6px 18px;
    font-size: 12px;
    font-weight: 500;
    color: #374151;
}

/* Right side: Auto-suggest panel */
.kb-right-panel {
    background: #f5f7ff;
    border-radius: 16px;
    padding: 18px 18px 16px 18px;
    border: 1px solid #e5e7f5;
}
.kb-right-title {
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 4px;
}
.kb-right-caption {
    font-size: 11px;
    color: #6b7280;
    margin-bottom: 12px;
}

/* Auto-suggest tabs */
.kb-tabs .stRadio>div {
    display: flex;
    justify-content: flex-start;
    gap: 0.4rem;
}
.kb-tabs .stRadio label {
    border-radius: 999px;
    padding: 4px 18px;
    font-size: 12px;
    border: 1px solid transparent;
}
.kb-tabs .stRadio label[data-baseweb="radio"] > div:first-child {
    display: none; /* hide radio circle */
}
.kb-tabs .stRadio label span {
    font-size: 12px;
}
.kb-tabs .stRadio [aria-checked="true"] label {
    background: #0f67ff;
    color: #ffffff;
}
.kb-tabs .stRadio [aria-checked="false"] label {
    background: #eef2ff;
    color: #111827;
}

/* Search bar style */
.kb-search .stTextInput>div>div>input {
    font-size: 12px;
    border-radius: 999px;
    border: 1px solid #d1d5f0;
    background: #ffffff;
    padding: 6px 12px;
}

/* Right panel cards */
.kb-card-title {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #9ca3af;
    margin-top: 10px;
    margin-bottom: 4px;
}
.kb-node-card {
    background: #ffffff;
    border-radius: 10px;
    padding: 6px 10px;
    font-size: 12px;
    margin-bottom: 6px;
    border: 1px solid #e5e7f5;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.kb-node-card span:first-child {
    font-weight: 500;
    color: #111827;
}
.kb-node-card span:last-child {
    font-size: 11px;
    color: #6b7280;
}
.kb-node-pill {
    font-size: 11px;
    padding: 2px 8px;
    border-radius: 999px;
    background: #eef2ff;
}

/* Quick filters buttons (just visual) */
.kb-quick-btn {
    background: #ffffff;
    border-radius: 999px;
    border: 1px solid #e5e7f5;
    padding: 5px 10px;
    font-size: 11px;
    margin-bottom: 4px;
    display: inline-block;
}
</style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------
#  MAIN CARD LAYOUT
# -----------------------------------------------------------
st.markdown('<div class="kb-main-card">', unsafe_allow_html=True)

# Header
hcol1, hcol2 = st.columns([3, 1])
with hcol1:
    st.markdown('<div class="kb-header-title">Cypher Query Builder</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="kb-header-sub">Write, refine, and run Cypher against your travel knowledge graph.</div>',
        unsafe_allow_html=True,
    )
with hcol2:
    st.markdown(
        '<div class="kb-header-links"><span>Docs</span><span>Query history</span></div>',
        unsafe_allow_html=True,
    )

st.write("")  # small spacer

left_col, right_col = st.columns([2.1, 1.1])

# -----------------------------------------------------------
#  LEFT SIDE
# -----------------------------------------------------------
with left_col:
    st.markdown('<div class="kb-left">', unsafe_allow_html=True)

    # Query block
    st.markdown('<div class="kb-query-block">', unsafe_allow_html=True)

    # Breadcrumb + connection status
    st.markdown(
        """
        <div class="kb-breadcrumb-row">
            <div class="kb-breadcrumb">
                <span>travel-graph</span><span>read-write</span><span>neo4j 5 · Cypher</span>
            </div>
            <div class="kb-connected-pill">
                {status}
            </div>
        </div>
        """.format(
            status="Connected" if not error_msg else "Disconnected"
        ),
        unsafe_allow_html=True,
    )

    # Query text area
    default_query = """// Cities in France matching your preferences
MATCH (u:User { id: $userId })-[:PREFERS]->(p:Preference),
      (c:City)-[:IN_COUNTRY]->(co:Country { code: 'FR' })
WHERE toLower(c.vibe) CONTAINS toLower(p.value)
RETURN c, co
LIMIT 25"""

    st.markdown('<div class="kb-query-wrapper">', unsafe_allow_html=True)
    query = st.text_area("", default_query, height=210, label_visibility="collapsed")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)  # close kb-query-block

    # Action buttons row
    st.markdown('<div class="kb-action-row">', unsafe_allow_html=True)
    bcol1, bcol2, bcol3 = st.columns([1, 1, 1])
    with bcol1:
        st.markdown('<div class="kb-run">', unsafe_allow_html=True)
        run_clicked = st.button("Run query")
        st.markdown("</div>", unsafe_allow_html=True)
    with bcol2:
        st.markdown('<div class="kb-secondary">', unsafe_allow_html=True)
        viz_clicked = st.button("Visualize in graph view")
        st.markdown("</div>", unsafe_allow_html=True)
    with bcol3:
        st.markdown('<div class="kb-secondary">', unsafe_allow_html=True)
        explain_clicked = st.button("Explain plan")
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.write("")  # spacer

    # Sample query templates
    st.markdown('<div class="kb-templates-title">Sample query templates</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="kb-templates-sub">Start from a template and tweak to your needs.</div>',
        unsafe_allow_html=True,
    )

    tcol1, tcol2, tcol3, tcol4 = st.columns([1.2, 1.7, 1.3, 1.8])
    with tcol1:
        st.markdown('<div class="kb-chip-row">', unsafe_allow_html=True)
        t1 = st.button("Cities matching my travel vibe")
        st.markdown("</div>", unsafe_allow_html=True)
    with tcol2:
        st.markdown('<div class="kb-chip-row">', unsafe_allow_html=True)
        t2 = st.button("Scenic attractions near a base city")
        st.markdown("</div>", unsafe_allow_html=True)
    with tcol3:
        st.markdown('<div class="kb-chip-row">', unsafe_allow_html=True)
        t3 = st.button("Rail-connected city hops")
        st.markdown("</div>", unsafe_allow_html=True)
    with tcol4:
        st.markdown('<div class="kb-chip-row">', unsafe_allow_html=True)
        t4 = st.button("3-day itinerary around one hub")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)  # close kb-left

# -----------------------------------------------------------
#  RIGHT SIDE (AUTO-SUGGEST COLUMN)
# -----------------------------------------------------------
with right_col:
    st.markdown('<div class="kb-right">', unsafe_allow_html=True)
    st.markdown('<div class="kb-right-panel">', unsafe_allow_html=True)

    st.markdown('<div class="kb-right-title">Auto-suggest</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="kb-right-caption">Insert nodes, relationships, and filters into your query.</div>',
        unsafe_allow_html=True,
    )

    # Tabs mimic: Nodes / Relationships / Filters
    st.markdown('<div class="kb-tabs">', unsafe_allow_html=True)
    tab_choice = st.radio(
        "",
        ["Nodes", "Relationships", "Filters"],
        horizontal=True,
        label_visibility="collapsed",
    )
    st.markdown("</div>", unsafe_allow_html=True)

    # Search box
    st.markdown('<div class="kb-search">', unsafe_allow_html=True)
    _search = st.text_input("", placeholder="Search labels, properties, or snippets...")
    st.markdown("</div>", unsafe_allow_html=True)

    # Core travel nodes
    st.markdown('<div class="kb-card-title">Core travel nodes</div>', unsafe_allow_html=True)
    for label, subtitle in [
        ("City", "c:City { name, countryCode, vibe }"),
        ("Attraction", "a:Attraction { type, rating, tags }"),
        ("Country", "co:Country { code, name, region }"),
    ]:
        st.markdown(
            f"""
            <div class="kb-node-card">
                <span>{label} <span style="font-weight:400;color:#6b7280;">{subtitle}</span></span>
                <span class="kb-node-pill">node</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # User context
    st.markdown('<div class="kb-card-title">User context</div>', unsafe_allow_html=True)
    for label, subtitle in [
        ("User", "u:User { id, homeBase, budgetLevel }"),
        ("Preference", "p:Preference { category, value }"),
    ]:
        st.markdown(
            f"""
            <div class="kb-node-card">
                <span>{label} <span style="font-weight:400;color:#6b7280;">{subtitle}</span></span>
                <span class="kb-node-pill">node</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Relationship patterns
    st.markdown('<div class="kb-card-title">Relationship patterns</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="kb-node-card">
            <span>ATTRACTION_IN_CITY <span style="font-weight:400;color:#6b7280;">(a:Attraction)-[:IN_CITY]-&gt;(c:City)</span></span>
            <span class="kb-node-pill">rel</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Quick filters
    st.markdown('<div class="kb-card-title">Quick filters</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div>
            <span class="kb-quick-btn">WHERE a.rating &gt;= 4.5</span>
            <span class="kb-quick-btn">AND a.priceTier = "medium"</span><br/>
            <span class="kb-quick-btn">AND co.countryCode IN ["FR","IT","ES"]</span><br/>
            <span class="kb-quick-btn">ORDER BY a.rating DESC</span>
            <span class="kb-quick-btn">LIMIT 20</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("</div>", unsafe_allow_html=True)  # kb-right-panel
    st.markdown("</div>", unsafe_allow_html=True)  # kb-right

st.markdown("</div>", unsafe_allow_html=True)  # kb-main-card


# -----------------------------------------------------------
#  BACKEND: RUN QUERY WHEN CLICKED
# -----------------------------------------------------------
def run_cypher(query_text: str, params: dict | None = None):
    if driver is None:
        st.error("Neo4j driver is not initialized.")
        return []
    try:
        with driver.session() as session:
            result = session.run(query_text, params or {})
            return [record.data() for record in result]
    except Exception as e:
        st.error(f"Error running query:\n\n{e}")
        return []


if run_clicked:
    # Hard-coded userId for now; you can wire this to your login session later
    params = {"userId": "demo-user"}
    rows = run_cypher(query, params)
    if rows:
        st.success(f"Returned {len(rows)} row(s) from Neo4j.")
        st.dataframe(rows, use_container_width=True)
    else:
        st.info("No results (or there was an error).")

if viz_clicked:
    st.info("Graph visualization to be added later (pyvis / agraph etc.).")

if explain_clicked:
    st.info("Explain plan to be added later using PROFILE / db.explain().")
