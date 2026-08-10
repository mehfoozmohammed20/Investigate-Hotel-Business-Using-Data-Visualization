"""
Investigate Hotel Business using Data Visualization
Streamlit dashboard - booking and cancellation behaviour, 2017-2019.
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

st.set_page_config(
    page_title="Hotel Booking Intelligence",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------
# Palette - dark theme, 2 accent colors only
# ----------------------------------------------------------------------
BG = "#10161D"          # page background
CARD = "#1A222C"         # card / surface background
CARD_BORDER = "#2B3541"
TEXT = "#EDEAE3"         # primary text (off-white)
TEXT_SOFT = "#9AA6B2"    # secondary text
BRASS = "#C79A56"        # accent 1
STEEL = "#7FA8BF"        # accent 2

HOTEL_COLORS = {"City Hotel": BRASS, "Resort Hotel": STEEL}

plt.rcParams["font.family"] = "DejaVu Serif"
plt.rcParams["axes.edgecolor"] = CARD_BORDER
plt.rcParams["axes.labelcolor"] = TEXT_SOFT
plt.rcParams["text.color"] = TEXT
plt.rcParams["xtick.color"] = TEXT_SOFT
plt.rcParams["ytick.color"] = TEXT_SOFT
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.color"] = "#26303B"
plt.rcParams["grid.linewidth"] = 0.6
plt.rcParams["figure.facecolor"] = BG
plt.rcParams["axes.facecolor"] = BG
plt.rcParams["savefig.facecolor"] = BG

# ----------------------------------------------------------------------
# Global CSS
# ----------------------------------------------------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
}}
.stApp {{
    background-color: {BG};
}}
#MainMenu, footer, header {{visibility: hidden;}}

section[data-testid="stSidebar"] {{
    background-color: {CARD};
    border-right: 1px solid {CARD_BORDER};
}}
section[data-testid="stSidebar"] .stRadio label {{
    color: {TEXT};
}}
.sidebar-title {{
    font-family: 'Fraunces', serif;
    font-size: 1.25rem;
    color: {TEXT};
    font-weight: 600;
    padding: 0.4rem 0 0.1rem 0;
}}
.sidebar-sub {{
    font-family: 'Inter', sans-serif;
    font-size: 0.78rem;
    color: {TEXT_SOFT};
    padding-bottom: 1rem;
    border-bottom: 1px solid {CARD_BORDER};
    margin-bottom: 1rem;
}}
.sidebar-label {{
    font-family: 'Inter', sans-serif;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: {BRASS};
    font-weight: 600;
    margin: 1rem 0 0.3rem 0;
}}

.masthead {{
    padding: 0.4rem 0 1.2rem 0;
    border-bottom: 2px solid {BRASS};
    margin-bottom: 1.6rem;
}}
.masthead-eyebrow {{
    font-size: 0.78rem;
    letter-spacing: 0.18em;
    color: {BRASS};
    font-weight: 600;
    text-transform: uppercase;
    margin-bottom: 0.3rem;
}}
.masthead-title {{
    font-family: 'Fraunces', serif;
    font-size: 2.1rem;
    color: {TEXT};
    font-weight: 600;
    line-height: 1.15;
}}
.masthead-sub {{
    color: {TEXT_SOFT};
    font-size: 0.95rem;
    margin-top: 0.4rem;
}}

.section-label {{
    font-size: 0.75rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: {BRASS};
    font-weight: 600;
    margin: 2.2rem 0 0.3rem 0;
    border-top: 1px solid {CARD_BORDER};
    padding-top: 1.4rem;
}}
.section-title {{
    font-family: 'Fraunces', serif;
    font-size: 1.4rem;
    color: {TEXT};
    font-weight: 600;
    margin-bottom: 0.8rem;
}}
.body-text {{
    color: {TEXT_SOFT};
    font-size: 0.96rem;
    line-height: 1.65;
}}

.kpi-card {{
    background-color: {CARD};
    border: 1px solid {CARD_BORDER};
    border-left: 4px solid {BRASS};
    border-radius: 4px;
    padding: 1rem 1.1rem;
    height: 100%;
}}
.kpi-label {{
    font-size: 0.7rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: {TEXT_SOFT};
    font-weight: 600;
    margin-bottom: 0.35rem;
}}
.kpi-value {{
    font-family: 'Fraunces', serif;
    font-size: 1.5rem;
    color: {TEXT};
    font-weight: 600;
}}
.kpi-note {{
    font-size: 0.76rem;
    color: {STEEL};
    margin-top: 0.2rem;
}}

.insight-box {{
    background-color: {CARD};
    border: 1px solid {CARD_BORDER};
    border-left: 4px solid {STEEL};
    border-radius: 4px;
    padding: 0.9rem 1.2rem;
    margin: 0.5rem 0 1.6rem 0;
    color: {TEXT};
    font-size: 0.93rem;
    line-height: 1.6;
}}
.insight-label {{
    font-size: 0.68rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: {STEEL};
    font-weight: 600;
    margin-bottom: 0.4rem;
}}

.chart-title {{
    font-family: 'Fraunces', serif;
    font-size: 1.05rem;
    color: {TEXT};
    font-weight: 600;
    margin-bottom: 0.1rem;
}}
.chart-caption {{
    font-size: 0.8rem;
    color: {TEXT_SOFT};
    margin-bottom: 0.5rem;
}}

.rec-card {{
    background-color: {CARD};
    border: 1px solid {CARD_BORDER};
    border-radius: 4px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1.1rem;
}}
.rec-card-title {{
    font-family: 'Fraunces', serif;
    font-size: 1.1rem;
    color: {TEXT};
    font-weight: 600;
    margin-bottom: 0.3rem;
    border-bottom: 2px solid {BRASS};
    display: inline-block;
    padding-bottom: 0.2rem;
}}

div[data-testid="stMetric"] {{ background-color: {CARD}; }}
</style>
""", unsafe_allow_html=True)


# ----------------------------------------------------------------------
# Data
# ----------------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("hotel_bookings_clean.csv")
    month_order = ["January", "February", "March", "April", "May", "June",
                    "July", "August", "September", "October", "November", "December"]
    df["arrival_date_month"] = pd.Categorical(df["arrival_date_month"], categories=month_order, ordered=True)
    stay_order = ["1 night", "2-3 nights", "4-7 nights", "8-14 nights", "15+ nights"]
    df["stay_duration_bucket"] = pd.Categorical(df["stay_duration_bucket"], categories=stay_order, ordered=True)
    lead_order = ["0-7 days", "8-30 days", "31-90 days", "91-180 days", "180+ days"]
    df["lead_time_bucket"] = pd.Categorical(df["lead_time_bucket"], categories=lead_order, ordered=True)
    return df


df_all = load_data()

# ----------------------------------------------------------------------
# Sidebar - navigation + filters
# ----------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="sidebar-title">Hotel Booking Intelligence</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">Booking &amp; cancellation behaviour, 2017-2019</div>', unsafe_allow_html=True)

    page = st.radio("Navigate", ["Overview", "Recommendations"], label_visibility="collapsed")

    st.markdown('<div class="sidebar-label">Filters</div>', unsafe_allow_html=True)
    years = sorted(df_all["arrival_date_year"].unique().tolist())
    sel_years = st.multiselect("Arrival year", years, default=years)
    hotel_types = df_all["hotel"].unique().tolist()
    sel_hotels = st.multiselect("Hotel type", hotel_types, default=hotel_types)

df = df_all[df_all["arrival_date_year"].isin(sel_years) & df_all["hotel"].isin(sel_hotels)]
if df.empty:
    st.warning("No bookings match the selected filters. Adjust the filters in the sidebar.")
    st.stop()

# ----------------------------------------------------------------------
# Masthead
# ----------------------------------------------------------------------
st.markdown(f"""
<div class="masthead">
    <div class="masthead-eyebrow">Booking Intelligence Report</div>
    <div class="masthead-title">Investigate Hotel Business Using Data Visualization</div>
    <div class="masthead-sub">Understanding booking and cancellation behaviour across City and Resort properties.</div>
</div>
""", unsafe_allow_html=True)


def chart_frame(title, caption, fig):
    st.markdown(f'<div class="chart-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="chart-caption">{caption}</div>', unsafe_allow_html=True)
    left, mid, right = st.columns([1, 5, 1])
    with mid:
        st.pyplot(fig, use_container_width=True)


def insight(label, text):
    st.markdown(f"""
    <div class="insight-box">
        <div class="insight-label">{label}</div>
        {text}
    </div>
    """, unsafe_allow_html=True)


# ========================================================================
# OVERVIEW PAGE
# ========================================================================
if page == "Overview":

    st.markdown('<div class="section-label">Business Problem</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Why booking behaviour matters</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="body-text">
    A hotel's revenue depends on turning bookings into completed stays. Every cancellation
    leaves a room unsold on short notice, and every guest lost to the wrong property type or
    a mistimed offer is a missed opportunity. This report answers three questions that shape
    day to day decisions at the property: which hotel type guests prefer, whether the length
    of a stay affects the chance it gets cancelled, and whether the gap between booking and
    arrival changes cancellation risk. The findings below are built to support decisions on
    pricing, deposit policy, staffing, and marketing timing.
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">Dataset Overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">What the data covers</div>', unsafe_allow_html=True)
    c1, c2 = st.columns([1, 1])
    with c1:
        st.markdown(f"""
        <div class="body-text">
        The dataset holds <b>{len(df_all):,} bookings</b> across City Hotel and Resort Hotel
        properties, spanning arrivals from <b>2017 to 2019</b>. Company and agent identifiers
        were removed during cleaning on mentor guidance, since company was 94 percent empty
        and agent was not needed to answer the three business questions. Duplicate records,
        rows with no guests, and a negative rate value were also removed. The cleaned dataset
        has {len(df_all):,} rows and {df_all.shape[1]} columns. Use the sidebar filters to focus
        on a specific year or hotel type; figures below update to match.
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="body-text">
        <b>Fields used most in this analysis</b><br>
        hotel: property type booked<br>
        is_canceled: whether the booking was cancelled<br>
        lead_time: days between booking and arrival<br>
        total_nights: length of stay, derived from weekday and weekend nights<br>
        arrival_date_month: month of arrival, used for seasonality
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">Key Metrics</div>', unsafe_allow_html=True)
    total_bookings = len(df)
    cancel_rate = df["is_canceled"].mean() * 100
    city_share = (df["hotel"] == "City Hotel").mean() * 100 if "City Hotel" in df["hotel"].values else 0
    avg_lead = df["lead_time"].mean()
    avg_nights = df["total_nights"].mean()

    k1, k2, k3, k4, k5 = st.columns(5)
    kpis = [
        (k1, "Bookings Shown", f"{total_bookings:,}", "matches filters"),
        (k2, "Cancellation Rate", f"{cancel_rate:.1f}%", "of bookings shown"),
        (k3, "City Hotel Share", f"{city_share:.0f}%", "of bookings shown"),
        (k4, "Avg. Lead Time", f"{avg_lead:.0f} days", "booking to arrival"),
        (k5, "Avg. Stay Length", f"{avg_nights:.1f} nights", "per booking"),
    ]
    for col, label, value, note in kpis:
        with col:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-note">{note}</div>
            </div>
            """, unsafe_allow_html=True)

    # -- Q1a. Hotel type share --
    st.markdown('<div class="section-label">Business Question 1</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Which hotel type do customers book most often</div>', unsafe_allow_html=True)

    counts = df["hotel"].value_counts()
    fig, ax = plt.subplots(figsize=(5.5, 2.6))
    bars = ax.bar(counts.index, counts.values, color=[HOTEL_COLORS[h] for h in counts.index], width=0.45)
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + counts.max() * 0.015, f"{int(b.get_height()):,}",
                ha="center", fontsize=9, color=TEXT, fontweight="bold")
    ax.set_ylabel("Bookings", fontsize=9)
    ax.tick_params(labelsize=8.5)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0, counts.max() * 1.2)
    fig.tight_layout()
    chart_frame("Bookings by hotel type", "Total bookings recorded for each property type.", fig)
    if len(counts) > 0:
        city_pct = counts.get("City Hotel", 0) / counts.sum() * 100
        resort_pct = 100 - city_pct
        insight("What this shows", f"""
        City Hotel accounts for {city_pct:.0f} percent of bookings shown against {resort_pct:.0f}
        percent for Resort Hotel. City Hotel is the stronger volume driver and the property most
        exposed to swings in citywide demand, while Resort Hotel carries a smaller but still
        substantial base worth growing.
        """)

    # -- Q1b. Monthly seasonality --
    monthly = df.groupby(["arrival_date_month", "hotel"], observed=True).size().unstack(fill_value=0)
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    for hotel in ["City Hotel", "Resort Hotel"]:
        if hotel in monthly.columns:
            ax.plot(monthly.index.astype(str), monthly[hotel], marker="o", markersize=3,
                    linewidth=1.8, color=HOTEL_COLORS[hotel], label=hotel)
    ax.set_ylabel("Bookings", fontsize=9)
    ax.tick_params(labelsize=8)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.3), ncol=2, fontsize=8.5, labelcolor=TEXT)
    ax.spines[["top", "right"]].set_visible(False)
    plt.setp(ax.get_xticklabels(), rotation=40, ha="right")
    fig.tight_layout()
    chart_frame("Monthly bookings by hotel type", "Bookings arriving in each month, split by property type.", fig)
    if monthly.sum(axis=1).notna().any():
        peak_month = monthly.sum(axis=1).idxmax()
        low_month = monthly.sum(axis=1).idxmin()
        insight("What this shows", f"""
        Demand peaks around {peak_month} and is weakest around {low_month}, consistent with
        summer holiday travel driving both property types and a quieter winter period. Where
        both hotel types are shown, City Hotel's line sits above Resort Hotel in almost every
        month, showing its volume lead holds across the calendar rather than one season.
        """)

    # -- Q2. Stay duration vs cancellation --
    st.markdown('<div class="section-label">Business Question 2</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Does length of stay affect cancellation rate</div>', unsafe_allow_html=True)

    cancel_by_hotel = df.groupby("hotel")["is_canceled"].mean() * 100
    fig, ax = plt.subplots(figsize=(5, 2.6))
    bars = ax.bar(cancel_by_hotel.index, cancel_by_hotel.values,
                   color=[HOTEL_COLORS[h] for h in cancel_by_hotel.index], width=0.45)
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}%",
                ha="center", fontsize=9, color=TEXT, fontweight="bold")
    ax.set_ylabel("Cancellation rate", fontsize=9)
    ax.tick_params(labelsize=8.5)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter())
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0, max(cancel_by_hotel.max() * 1.3, 5))
    fig.tight_layout()
    chart_frame("Cancellation rate by hotel type", "Share of bookings cancelled, for each property type.", fig)
    if len(cancel_by_hotel) > 0:
        higher_hotel = cancel_by_hotel.idxmax()
        insight("What this shows", f"""
        {higher_hotel} has the higher cancellation rate at {cancel_by_hotel.max():.1f} percent
        in the current selection. This sets the baseline before looking at how stay length
        changes the picture below.
        """)

    stay_cancel = df.groupby(["stay_duration_bucket", "hotel"], observed=True)["is_canceled"].mean().unstack() * 100
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    for hotel in ["City Hotel", "Resort Hotel"]:
        if hotel in stay_cancel.columns:
            ax.plot(stay_cancel.index.astype(str), stay_cancel[hotel], marker="o", markersize=4,
                    linewidth=1.8, color=HOTEL_COLORS[hotel], label=hotel)
    ax.set_ylabel("Cancellation rate", fontsize=9)
    ax.tick_params(labelsize=8)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter())
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.3), ncol=2, fontsize=8.5, labelcolor=TEXT)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    chart_frame("Cancellation rate by length of stay", "Bookings grouped into stay-length bands.", fig)
    if not stay_cancel.empty:
        avg_row = stay_cancel.mean(axis=1)
        trend_desc = "rises" if avg_row.iloc[-1] > avg_row.iloc[0] else "falls"
        insight("What this shows", f"""
        Cancellation rate generally {trend_desc} as the booked stay gets longer. Short one to
        three night bookings are the safest to plan around; longer stays carry materially
        higher cancellation risk and deserve tighter terms.
        """)

    # -- Q3. Lead time vs cancellation --
    st.markdown('<div class="section-label">Business Question 3</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Does lead time affect cancellation rate</div>', unsafe_allow_html=True)

    lead_cancel = df.groupby(["lead_time_bucket", "hotel"], observed=True)["is_canceled"].mean().unstack() * 100
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    for hotel in ["City Hotel", "Resort Hotel"]:
        if hotel in lead_cancel.columns:
            ax.plot(lead_cancel.index.astype(str), lead_cancel[hotel], marker="o", markersize=4,
                    linewidth=1.8, color=HOTEL_COLORS[hotel], label=hotel)
    ax.set_ylabel("Cancellation rate", fontsize=9)
    ax.tick_params(labelsize=8)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter())
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.3), ncol=2, fontsize=8.5, labelcolor=TEXT)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    chart_frame("Cancellation rate by lead time", "Bookings grouped by days between booking and arrival.", fig)
    if not lead_cancel.empty:
        avg_row = lead_cancel.mean(axis=1)
        lowest_band = avg_row.idxmin()
        highest_band = avg_row.idxmax()
        row_at_high = lead_cancel.loc[highest_band].dropna()
        gap = row_at_high.max() - row_at_high.min() if len(row_at_high) > 1 else 0
        wider_hotel = row_at_high.idxmax() if len(row_at_high) > 1 else (row_at_high.index[0] if len(row_at_high) else "")
        insight("What this shows", f"""
        Cancellation risk is lowest for bookings made {lowest_band} before arrival and climbs
        steadily to its highest point at {highest_band}. {"At that far end " + wider_hotel + " pulls ahead by roughly " + f"{gap:.0f}" + " percentage points, showing far-out bookings are considerably less reliable for one property than the other." if gap > 0 else ""}
        """)

# ========================================================================
# RECOMMENDATIONS PAGE
# ========================================================================
else:

    st.markdown('<div class="section-label">Prescriptive Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">What the hotel should do next</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="body-text">
    The findings on the Overview page point to specific, actionable changes across pricing,
    policy, and marketing. Each recommendation below is tied directly to a pattern visible in
    those charts.
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">Cancellation Drivers</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="rec-card">
        <div class="rec-card-title">Why bookings get cancelled</div>
        <div class="body-text" style="margin-top:0.7rem;">
        Two patterns explain most cancellation risk in this data. First, longer stays are more
        exposed to a guest's plans changing between booking and arrival, so length of stay
        should be treated as a risk signal, not just a revenue figure. Second, long lead time
        bookings give guests more time to find a better rate elsewhere, change travel plans,
        or simply forget the reservation, so the further out a booking sits, the less
        reliable it becomes.<br><br>
        <b>Recommended actions</b><br>
        Apply a partial non-refundable deposit on stays of four nights or longer, where
        cancellation risk is highest.<br>
        Introduce a graduated deposit tied to lead time, so bookings made more than three
        months out require a stronger commitment than last-minute ones.<br>
        Send a confirmation and rate-lock reminder at the 90 day and 30 day marks for far-out
        bookings to reduce silent drop-off.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">Customer Behaviour</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="rec-card">
        <div class="rec-card-title">Customer behaviour analysis</div>
        <div class="body-text" style="margin-top:0.7rem;">
        City Hotel draws the larger share of bookings and holds that lead across almost every
        month, pointing to steady, less seasonal demand suited to corporate and short-stay
        travellers. Resort Hotel's smaller share and its own seasonal peak suggest a guest base
        that plans around holidays and longer breaks, which lines up with its higher exposure
        to long-stay cancellations.<br><br>
        <b>Recommended actions</b><br>
        Grow Resort Hotel bookings with early-bird packages timed just ahead of its peak
        season, converting browsing demand before it lands on a competitor.<br>
        Use City Hotel's steadier demand to test modest rate increases in its busiest months,
        where cancellation risk is comparatively low.<br>
        Prioritise the deposit and reminder policy on Resort Hotel's long lead time segment
        first, since that is where the data shows the largest gap in reliability.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">Highest Impact</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="rec-card">
        <div class="rec-card-title">Single highest-impact recommendation</div>
        <div class="body-text" style="margin-top:0.7rem;">
        Introducing a lead-time-based deposit policy carries the biggest expected impact. The
        lead time chart on the Overview page shows cancellation rate climbing to its highest
        point at the longest lead times, and that same segment represents a large share of
        total bookings. Reducing drop-off in that single segment protects more room-nights than
        any change aimed at length of stay or seasonality alone.
        </div>
    </div>
    """, unsafe_allow_html=True)
