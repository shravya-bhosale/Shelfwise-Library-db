


import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# =========================================================
# 1. CONFIGURATION
# =========================================================

DB = Path(__file__).with_name("shelfwise.db")

st.set_page_config(
    page_title="ShelfWise | Library Analytics",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

BLACK = "#171717"
WHITE = "#FFFFFF"
PAGE = "#F5F5F5"
GREY = "#666666"
BORDER = "#E1E1E1"
BLUE = "#2563EB"
BLUE_DARK = "#1D4ED8"

BLUE_PALETTE = [
    "#1D4ED8",
    "#2563EB",
    "#60A5FA",
    "#93C5FD",
    "#BFDBFE",
    "#1E40AF"
]


# =========================================================
# 2. COMPLETE DASHBOARD STYLING
# =========================================================

st.markdown("""
<style>

/* MAIN PAGE */

.stApp {
    background-color: #F5F5F5 !important;
    color: #171717 !important;
}

[data-testid="stHeader"] {
    background-color: #F5F5F5 !important;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.4rem;
    padding-bottom: 1.2rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #171717 !important;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] hr {
    border-color: #444444 !important;
}

.brand {
    color: #FFFFFF !important;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 0;
}

.brand-sub {
    color: #D4D4D4 !important;
    font-size: 10px;
    letter-spacing: 3px;
    margin-top: -5px;
}

/* HEADINGS */

h1, h2, h3 {
    color: #171717 !important;
    letter-spacing: -0.4px;
}

h1 {
    font-size: 29px !important;
    font-weight: 750 !important;
}

h2 {
    font-size: 19px !important;
    font-weight: 700 !important;
}

h3 {
    font-size: 15px !important;
    font-weight: 650 !important;
}

.eyebrow {
    color: #525252 !important;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1.6px;
    text-transform: uppercase;
    margin-bottom: 5px;
}

/* CUSTOM STATISTIC CARDS */

.metric-card {
    background-color: #FFFFFF !important;
    border: 1px solid #E1E1E1 !important;
    border-radius: 10px;
    padding: 15px 16px;
    min-height: 105px;
    opacity: 1 !important;
}

.metric-label {
    color: #525252 !important;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: .8px;
}

.metric-value {
    color: #111111 !important;
    font-size: 29px;
    font-weight: 800;
    margin-top: 8px;
    line-height: 1.15;
}

.metric-note {
    color: #666666 !important;
    font-size: 11px;
    margin-top: 5px;
}

/* NATIVE METRIC CARDS */

[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E1E1E1 !important;
    border-radius: 10px;
    padding: 13px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #525252 !important;
    opacity: 1 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #111111 !important;
    opacity: 1 !important;
}

[data-testid="stMetricDelta"] {
    color: #404040 !important;
}

/* DROPDOWN LABELS */

[data-testid="stSelectbox"] label,
[data-testid="stTextInput"] label {
    color: #404040 !important;
    font-size: 12px !important;
    font-weight: 650 !important;
}

/* DROPDOWN SELECTED BOX */

[data-testid="stSelectbox"] [data-baseweb="select"] {
    background-color: #FFFFFF !important;
    border-radius: 8px !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #D1D1D1 !important;
    border-radius: 8px !important;
    box-shadow: none !important;
    min-height: 42px !important;
}

/* FORCE ALL DROPDOWN TEXT TO BLACK */

[data-testid="stSelectbox"] [data-baseweb="select"],
[data-testid="stSelectbox"] [data-baseweb="select"] *,
[data-testid="stSelectbox"] [data-baseweb="select"] input {
    color: #171717 !important;
    -webkit-text-fill-color: #171717 !important;
    opacity: 1 !important;
}

/* DROPDOWN ARROW */

[data-testid="stSelectbox"] [data-baseweb="select"] svg {
    fill: #171717 !important;
    color: #171717 !important;
    opacity: 1 !important;
}

/* DROPDOWN MENU */

[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

[data-baseweb="popover"] > div,
[data-baseweb="menu"],
[role="listbox"] {
    background-color: #FFFFFF !important;
    color: #171717 !important;
}

/* DROPDOWN OPTIONS */

[role="option"] {
    background-color: #FFFFFF !important;
    color: #171717 !important;
}

[role="option"] *,
[role="option"] span {
    color: #171717 !important;
    opacity: 1 !important;
}

[role="option"]:hover {
    background-color: #EAF1FF !important;
    color: #171717 !important;
}

/* SEARCH INPUT */

[data-testid="stTextInput"] input {
    background-color: #FFFFFF !important;
    color: #171717 !important;
    border: 1px solid #D1D1D1 !important;
    border-radius: 8px !important;
    -webkit-text-fill-color: #171717 !important;
}

[data-testid="stTextInput"] input::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
}

/* BUTTONS */

.stButton button,
.stDownloadButton button {
    background-color: #171717 !important;
    color: #FFFFFF !important;
    border: 1px solid #171717 !important;
    border-radius: 8px !important;
    min-height: 38px;
    font-weight: 600 !important;
    opacity: 1 !important;
}

.stButton button *,
.stDownloadButton button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #404040 !important;
    border-color: #404040 !important;
}

/* TABLES */

[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E1E1E1 !important;
    border-radius: 9px !important;
    overflow: hidden;
}

/* DIVIDERS AND FOOTER */

hr {
    border-color: #E1E1E1 !important;
}

#MainMenu, footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. DATABASE FUNCTIONS
# =========================================================

if not DB.exists():
    st.error("shelfwise.db was not found. Keep it beside app.py.")
    st.stop()


def read_sql(query, params=None):
    with sqlite3.connect(DB) as connection:
        return pd.read_sql_query(query, connection, params=params)


def get_count(query):
    result = read_sql(query)
    return int(result.iloc[0, 0]) if not result.empty else 0


def metric_card(label, value, note):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
    """, unsafe_allow_html=True)


def heading(title, description):
    st.markdown(
        f'<div class="eyebrow">{title}</div>',
        unsafe_allow_html=True
    )
    st.caption(description)


def chart_layout(fig, height=300):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=15, r=15, t=20, b=15),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            size=12,
            color="#171717"
        ),
        legend=dict(
            font=dict(color="#171717"),
            bgcolor="#FFFFFF"
        ),
        hoverlabel=dict(
            bgcolor="#171717",
            font_color="#FFFFFF"
        ),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            linecolor="#D1D1D1",
            tickfont=dict(color="#171717")
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#EAEAEA",
            zeroline=False,
            tickfont=dict(color="#171717")
        )
    )
    return fig


def show_table(data, height=330):
    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True,
        height=height
    )


# =========================================================
# 4. CHECK DATABASE AND REQUIRED VIEWS
# =========================================================

try:
    stats = read_sql("""
        SELECT
            (SELECT COUNT(*) FROM books) AS books,
            (SELECT COUNT(*) FROM members) AS members,
            (SELECT COUNT(*) FROM loans) AS loans,
            (SELECT COUNT(*) FROM overdue_loans) AS overdue
    """).iloc[0]

    member_activity = read_sql("""
        SELECT
            member_name,
            email,
            total_loans,
            currently_borrowed,
            returned_books,
            overdue_count
        FROM member_activity
        ORDER BY total_loans DESC
    """)

except Exception as error:
    st.error("Database tables or required views could not be loaded.")
    st.code(str(error))
    st.info("Execute views.sql in DB Browser and refresh.")
    st.stop()


# =========================================================
# 5. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        '<p class="brand">SHELFWISE</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="brand-sub">LIBRARY ANALYTICS</p>',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Overview",
            "Analytics",
            "Members",
            "Catalogue",
            "Transactions",
            "Reports"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("**DATABASE STATUS**")
    st.caption("Connected to shelfwise.db")
    st.caption("SQLite · Python · Streamlit")

    st.divider()
    st.caption("SHELFWISE LIBRARY SYSTEM")


# =========================================================
# 6. HEADER AND REPORTING PERIOD
# =========================================================

header_col, filter_col = st.columns([3, 1.2])

with header_col:

    st.markdown(
        '<div class="eyebrow">LIBRARY MANAGEMENT / ANALYTICS</div>',
        unsafe_allow_html=True
    )

    st.title("Library Dashboard")
    st.caption("Monitor collection performance and borrowing activity.")

with filter_col:

    period = st.selectbox(
        "Reporting period",
        ["All time", "Last 30 days", "Last 90 days", "This year"]
    )

    if st.button("↻ Refresh dashboard", use_container_width=True):
        st.rerun()


date_condition = ""

if period == "Last 30 days":
    date_condition = "WHERE loan_date >= date('now', '-30 days')"

elif period == "Last 90 days":
    date_condition = "WHERE loan_date >= date('now', '-90 days')"

elif period == "This year":
    date_condition = """
        WHERE strftime('%Y', loan_date) = strftime('%Y', 'now')
    """


# =========================================================
# 7. CALCULATE STATISTICS
# =========================================================

books = int(stats["books"])
members = int(stats["members"])
loans = int(stats["loans"])
overdue = int(stats["overdue"])

returned = get_count("""
    SELECT COUNT(*) FROM loans
    WHERE return_date IS NOT NULL
""")

currently_borrowed = get_count("""
    SELECT COUNT(*) FROM loans
    WHERE return_date IS NULL
""")

active_members = get_count("""
    SELECT COUNT(DISTINCT member_id)
    FROM loans
    WHERE return_date IS NULL
""")

return_rate = round(returned / loans * 100, 1) if loans else 0
overdue_rate = round(overdue / loans * 100, 1) if loans else 0


# =========================================================
# 8. LOAD CHART AND TABLE DATA
# =========================================================

monthly = read_sql(f"""
    SELECT
        strftime('%Y-%m', loan_date) AS month,
        COUNT(*) AS total_loans
    FROM loans
    {date_condition}
    GROUP BY month
    ORDER BY month
""")

genre_data = read_sql("""
    SELECT
        COALESCE(b.genre, 'Unspecified') AS genre,
        COUNT(l.loan_id) AS borrowings
    FROM books b
    LEFT JOIN loans l ON l.book_id = b.book_id
    GROUP BY b.genre
    ORDER BY borrowings DESC
""")

recent = read_sql("""
    SELECT
        l.loan_date AS date,
        m.name AS member,
        b.title AS book,
        l.due_date,
        CASE
            WHEN l.return_date IS NOT NULL THEN 'Returned'
            WHEN l.due_date < date('now') THEN 'Overdue'
            ELSE 'Borrowed'
        END AS status
    FROM loans l
    JOIN members m ON m.member_id = l.member_id
    JOIN books b ON b.book_id = l.book_id
    ORDER BY l.loan_date DESC, l.loan_id DESC
    LIMIT 8
""")


# =========================================================
# 9. OVERVIEW PAGE
# =========================================================

if page == "Overview":

    heading(
        "OVERVIEW",
        "A quick look at your library's performance."
    )

    c1, c2, c3, c4 = st.columns(4, gap="small")

    with c1:
        metric_card("TOTAL BOOKS", f"{books:,}", "Collection size")

    with c2:
        metric_card("MEMBERS", f"{members:,}", "Registered readers")

    with c3:
        metric_card("LOAN TRANSACTIONS", f"{loans:,}", "Recorded activity")

    with c4:
        metric_card("OVERDUE LOANS", f"{overdue:,}", "Require follow-up")

    st.write("")

    left, right = st.columns([1.2, 1], gap="medium")

    with left:

        st.subheader("Monthly borrowing trend")

        if not monthly.empty:

            fig = px.line(
                monthly,
                x="month",
                y="total_loans",
                markers=True,
                labels={
                    "month": "Month",
                    "total_loans": "Total loans"
                }
            )

            fig.update_traces(
                line=dict(color=BLUE, width=3),
                marker=dict(color=BLUE_DARK, size=7)
            )

            st.plotly_chart(
                chart_layout(fig, 300),
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:
            st.info("No borrowing activity available.")

    with right:

        st.subheader("Recent transactions")
        show_table(recent, height=300)

    st.write("")

    st.subheader("Circulation statistics")

    a, b, c, d = st.columns(4, gap="small")

    with a:
        metric_card(
            "CURRENTLY BORROWED",
            f"{currently_borrowed:,}",
            "Not yet returned"
        )

    with b:
        metric_card(
            "RETURNED BOOKS",
            f"{returned:,}",
            "Completed transactions"
        )

    with c:
        metric_card(
            "RETURN RATE",
            f"{return_rate}%",
            "Completed loan share"
        )

    with d:
        metric_card(
            "ACTIVE BORROWERS",
            f"{active_members:,}",
            "Currently borrowing"
        )

    st.write("")

    left, right = st.columns(2, gap="medium")

    with left:

        st.subheader("Borrowing by genre")

        if not genre_data.empty:

            fig = px.bar(
                genre_data,
                x="genre",
                y="borrowings",
                labels={
                    "genre": "Genre",
                    "borrowings": "Borrowings"
                }
            )

            fig.update_traces(
                marker_color=BLUE,
                marker_line_width=0
            )

            st.plotly_chart(
                chart_layout(fig, 290),
                use_container_width=True,
                config={"displayModeBar": False}
            )

    with right:

        st.subheader("Loan status distribution")

        status_data = pd.DataFrame({
            "Status": ["Returned", "Currently borrowed"],
            "Count": [returned, currently_borrowed]
        })

        fig = px.pie(
            status_data,
            names="Status",
            values="Count",
            hole=0.62,
            color="Status",
            color_discrete_map={
                "Returned": BLUE,
                "Currently borrowed": "#93C5FD"
            }
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent",
            marker=dict(line=dict(color=WHITE, width=3))
        )

        fig.update_layout(
            annotations=[{
                "text": str(loans),
                "x": 0.5,
                "y": 0.5,
                "font": {
                    "size": 25,
                    "color": BLACK
                },
                "showarrow": False
            }]
        )

        st.plotly_chart(
            chart_layout(fig, 290),
            use_container_width=True,
            config={"displayModeBar": False}
        )


# =========================================================
# 10. ANALYTICS PAGE
# =========================================================

elif page == "Analytics":

    heading(
        "ANALYTICS",
        "Detailed circulation and collection performance."
    )

    a, b, c = st.columns(3)

    a.metric("Total transactions", loans)
    b.metric("Return rate", f"{return_rate}%")
    c.metric("Overdue rate", f"{overdue_rate}%")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Monthly borrowing trend")

        if not monthly.empty:

            fig = px.line(
                monthly,
                x="month",
                y="total_loans",
                markers=True
            )

            fig.update_traces(
                line_color=BLUE,
                line_width=3,
                marker_color=BLUE_DARK,
                marker_size=7
            )

            st.plotly_chart(
                chart_layout(fig, 320),
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:
            st.info("No records for this reporting period.")

    with right:

        st.subheader("Genre-wise borrowing")

        fig = px.bar(
            genre_data,
            x="genre",
            y="borrowings"
        )

        fig.update_traces(marker_color=BLUE)

        st.plotly_chart(
            chart_layout(fig, 320),
            use_container_width=True,
            config={"displayModeBar": False}
        )

    st.subheader("Genre performance table")
    show_table(genre_data)


# =========================================================
# 11. MEMBERS PAGE
# =========================================================

elif page == "Members":

    heading(
        "MEMBER MANAGEMENT",
        "Member engagement and borrowing behaviour."
    )

    a, b = st.columns(2)

    a.metric("Registered members", members)
    b.metric("Active borrowers", active_members)

    st.divider()

    left, right = st.columns([1, 1.2])

    with left:

        st.subheader("Most active members")

        if not member_activity.empty:

            fig = px.bar(
                member_activity.head(8),
                x="total_loans",
                y="member_name",
                orientation="h",
                labels={
                    "total_loans": "Loans",
                    "member_name": "Member"
                }
            )

            fig.update_traces(marker_color=BLUE)

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"}
            )

            st.plotly_chart(
                chart_layout(fig, 340),
                use_container_width=True,
                config={"displayModeBar": False}
            )

    with right:

        st.subheader("Member activity details")
        show_table(member_activity, height=340)


# =========================================================
# 12. CATALOGUE PAGE
# =========================================================

elif page == "Catalogue":

    heading(
        "BOOK CATALOGUE",
        "Collection popularity and usage."
    )

    catalogue = read_sql("""
        SELECT
            b.title,
            a.author_name,
            COALESCE(b.genre, 'Unspecified') AS genre,
            COUNT(l.loan_id) AS borrowings
        FROM books b
        LEFT JOIN authors a ON a.author_id = b.author_id
        LEFT JOIN loans l ON l.book_id = b.book_id
        GROUP BY b.book_id, b.title, a.author_name, b.genre
        ORDER BY borrowings DESC
    """)

    never_borrowed = catalogue[
        catalogue["borrowings"] == 0
    ]

    a, b = st.columns(2)

    a.metric("Total books", books)
    b.metric("Never borrowed", len(never_borrowed))

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Most popular books")

        if not catalogue.empty:

            fig = px.bar(
                catalogue.head(10),
                x="borrowings",
                y="title",
                orientation="h"
            )

            fig.update_traces(marker_color=BLUE)

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"}
            )

            st.plotly_chart(
                chart_layout(fig, 340),
                use_container_width=True,
                config={"displayModeBar": False}
            )

    with right:

        st.subheader("Collection by genre")

        genre_books = (
            catalogue.groupby("genre", as_index=False)
            .size()
            .rename(columns={"size": "books"})
        )

        fig = px.pie(
            genre_books,
            names="genre",
            values="books",
            hole=0.58,
            color_discrete_sequence=BLUE_PALETTE
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent",
            marker=dict(line=dict(color=WHITE, width=2))
        )

        st.plotly_chart(
            chart_layout(fig, 340),
            use_container_width=True,
            config={"displayModeBar": False}
        )

    st.subheader("Complete book catalogue")
    show_table(catalogue, height=350)

    st.subheader("Books never borrowed")

    if not never_borrowed.empty:
        show_table(never_borrowed)
    else:
        st.success("Every book has at least one recorded loan.")


# =========================================================
# 13. TRANSACTIONS PAGE
# =========================================================

elif page == "Transactions":

    heading(
        "LOAN RECORDS",
        "Search and filter individual transactions."
    )

    transactions = read_sql("""
        SELECT
            l.loan_id,
            m.name AS member,
            b.title AS book,
            l.loan_date,
            l.due_date,
            l.return_date,
            CASE
                WHEN l.return_date IS NOT NULL THEN 'Returned'
                WHEN l.due_date < date('now') THEN 'Overdue'
                ELSE 'Borrowed'
            END AS status
        FROM loans l
        JOIN members m ON m.member_id = l.member_id
        JOIN books b ON b.book_id = l.book_id
        ORDER BY l.loan_date DESC, l.loan_id DESC
    """)

    search_col, status_col = st.columns([2, 1])

    with search_col:

        search = st.text_input(
            "Search member or book",
            placeholder="Enter member name or book title"
        )

    with status_col:

        status = st.selectbox(
            "Loan status",
            ["All", "Returned", "Borrowed", "Overdue"]
        )

    if search:

        mask = (
            transactions["member"].str.contains(
                search, case=False, na=False
            )
            |
            transactions["book"].str.contains(
                search, case=False, na=False
            )
        )

        transactions = transactions[mask]

    if status != "All":

        transactions = transactions[
            transactions["status"] == status
        ]

    st.caption(
        f"{len(transactions)} matching transaction records"
    )

    show_table(transactions, height=430)

    st.download_button(
        "Download filtered transactions",
        data=transactions.to_csv(index=False).encode("utf-8"),
        file_name="shelfwise_transactions.csv",
        mime="text/csv"
    )


# =========================================================
# 14. REPORTS PAGE
# =========================================================

elif page == "Reports":

    heading(
        "REPORTING CENTRE",
        "Library operational reports and overdue follow-up."
    )

    overdue_data = read_sql("""
        SELECT
            member_name,
            book_title,
            due_date,
            overdue_days
        FROM overdue_loans
        ORDER BY overdue_days DESC
    """)

    a, b, c = st.columns(3)

    a.metric("Overdue records", len(overdue_data))
    b.metric("Overdue rate", f"{overdue_rate}%")
    c.metric("Returned books", returned)

    st.divider()

    st.subheader("Overdue loan follow-up")

    if not overdue_data.empty:
        show_table(overdue_data, height=350)
    else:
        st.success("No overdue loans found.")

    st.download_button(
        "Download overdue report",
        data=overdue_data.to_csv(index=False).encode("utf-8"),
        file_name="shelfwise_overdue_report.csv",
        mime="text/csv"
    )


# =========================================================
# 15. FOOTER
# =========================================================

st.divider()

st.caption(
    "SHELFWISE | Library Analytics & Management | "
    "Python · SQLite · Pandas · Plotly · Streamlit"
)
