
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import textwrap

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AEROSPHERE 2050 | Aviation Intelligence",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# =========================================================
# 2. FUTURISTIC DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(ellipse at 85% 5%, rgba(35,55,130,0.35), transparent 35%),
        radial-gradient(ellipse at 5% 80%, rgba(0,212,255,0.08), transparent 30%),
        #070B18;
    color: #F4F7FC;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0C142B, #080D1D);
    border-right: 1px solid rgba(0,212,255,0.5);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #00D4FF !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #D9E6F7 !important;
}

h1 {
    color: #00D4FF !important;
    text-shadow: 0 0 18px rgba(0,212,255,0.65);
}

h2, h3 {
    color: #B8F34A !important;
}

p, label {
    color: #D9E6F7;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    background: #0C142B;
    padding: 10px;
    border: 1px solid rgba(0,212,255,0.2);
    border-radius: 14px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #AAB8D0;
    border-radius: 9px;
    padding: 12px 18px;
}

.stTabs [aria-selected="true"] {
    background: rgba(0,212,255,0.14) !important;
    color: #00D4FF !important;
}

.kpi-card {
    position: relative;
    overflow: hidden;
    background: linear-gradient(
        145deg,
        rgba(24,39,78,0.95),
        rgba(10,18,39,0.95)
    );
    border: 1px solid var(--accent);
    border-radius: 16px;
    padding: 22px 18px;
    min-height: 145px;
    box-shadow:
        0 0 14px color-mix(in srgb, var(--accent) 20%, transparent),
        inset 0 0 18px rgba(255,255,255,0.025);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.kpi-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 0 24px var(--accent);
}

.kpi-label {
    color: #AAB8D0;
    font-size: 12px;
    letter-spacing: 1.5px;
    font-weight: 600;
}

.kpi-value {
    color: var(--accent);
    font-size: 29px;
    font-weight: 800;
    margin-top: 15px;
    text-shadow: 0 0 13px var(--accent);
}

.kpi-icon {
    position: absolute;
    right: 16px;
    top: 14px;
    font-size: 25px;
    opacity: 0.8;
}

.hero {
    background:
        linear-gradient(110deg, rgba(12,24,55,0.98), rgba(16,29,65,0.82));
    border: 1px solid rgba(0,212,255,0.42);
    border-radius: 22px;
    padding: 32px;
    margin-bottom: 25px;
    box-shadow: 0 0 25px rgba(0,212,255,0.12);
}

.hero-title {
    color: #00D4FF;
    font-size: clamp(30px, 4vw, 49px);
    font-weight: 900;
    letter-spacing: 2px;
    text-shadow: 0 0 20px rgba(0,212,255,0.7);
}

.hero-subtitle {
    color: #B8F34A;
    font-size: 17px;
    letter-spacing: 3px;
    font-weight: 700;
}

.hero-description {
    color: #AAB8D0;
    margin-top: 16px;
    font-size: 14px;
}

.radar {
    width: 190px;
    height: 190px;
    border: 1px solid rgba(0,212,255,0.65);
    border-radius: 50%;
    position: relative;
    overflow: hidden;
    margin: auto;
    background:
        repeating-radial-gradient(
            circle,
            transparent 0 27px,
            rgba(0,212,255,0.22) 28px 29px
        ),
        linear-gradient(rgba(0,212,255,0.08), rgba(0,212,255,0.02));
    box-shadow:
        0 0 20px rgba(0,212,255,0.3),
        inset 0 0 20px rgba(0,212,255,0.15);
}

.radar::before {
    content: "";
    position: absolute;
    width: 50%;
    height: 50%;
    left: 50%;
    top: 50%;
    transform-origin: top left;
    background: conic-gradient(
        from 0deg,
        rgba(0,212,255,0.55),
        transparent 75deg
    );
    animation: radarSweep 4s linear infinite;
}

.radar::after {
    content: "";
    position: absolute;
    width: 8px;
    height: 8px;
    background: #B8F34A;
    border-radius: 50%;
    top: 28%;
    left: 68%;
    box-shadow: 0 0 12px #B8F34A, 0 0 25px #B8F34A;
}

@keyframes radarSweep {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

.section-heading {
    border-left: 4px solid #00D4FF;
    padding-left: 13px;
    margin: 20px 0;
    color: #EAF8FF;
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 1px;
}

[data-testid="stDataFrame"] {
    border: 1px solid rgba(0,212,255,0.35);
    border-radius: 12px;
}

.stMultiSelect div[data-baseweb="select"] > div {
    background: #111D38;
    border-color: #2563EB;
}

hr {
    border-color: rgba(0,212,255,0.25);
}

.footer {
    text-align: center;
    padding: 25px;
    border-top: 1px solid rgba(0,212,255,0.3);
    color: #8192AE;
    letter-spacing: 2px;
    font-size: 11px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. HTML RENDERING HELPER
# =========================================================

def render_html(content):
    st.html(textwrap.dedent(content))


# =========================================================
# 4. LOAD DATA
# =========================================================

@st.cache_data
def load_data():

    filenames = {
        "airline_delay": "airline_delay.csv",
        "cancellations": "airline_cancellations.csv",
        "on_time": "on_time_performance.csv",
        "airports": "top_15_airports.csv",
        "destinations": "top_15_destinations.csv",
        "monthly": "monthly_flights.csv",
        "reasons": "delay_reasons.csv",
        "routes": "top_15_routes.csv",
        "locations": "airport_locations.csv"
    }

    result = {}

    for key, filename in filenames.items():

        path = DATA_DIR / filename

        if not path.exists():
            raise FileNotFoundError(
                f"Missing dataset: {filename}"
            )

        result[key] = pd.read_csv(path)

    return result


try:
    data = load_data()

except Exception as error:

    st.error(f"DATA LOADING ERROR: {error}")

    st.info(
        "Check that your processed CSV files exist "
        "and rerun the notebook export cell."
    )

    st.stop()


# =========================================================
# 5. PREPARE DATA
# =========================================================

airline_delay = data["airline_delay"]
cancellations = data["cancellations"]
on_time = data["on_time"]
airports = data["airports"]
destinations = data["destinations"]
monthly = data["monthly"]
reasons = data["reasons"]
routes = data["routes"]
locations = data["locations"]

airline_data = airline_delay.merge(
    cancellations[
        ["AIRLINE_CODE", "Cancellation_Rate"]
    ],
    on="AIRLINE_CODE",
    how="left"
)

airline_data = airline_data.merge(
    on_time[
        ["AIRLINE_CODE", "On_Time_Rate"]
    ],
    on="AIRLINE_CODE",
    how="left"
)

numeric_columns = [
    "Avg_Departure_Delay",
    "Avg_Arrival_Delay",
    "Cancellation_Rate",
    "On_Time_Rate"
]

for column in numeric_columns:

    airline_data[column] = pd.to_numeric(
        airline_data[column],
        errors="coerce"
    )

monthly["MONTH"] = pd.to_numeric(
    monthly["MONTH"],
    errors="coerce"
)

monthly = monthly.dropna(subset=["MONTH"])
monthly["MONTH"] = monthly["MONTH"].astype(int)

month_names = {
    1: "JAN", 2: "FEB", 3: "MAR",
    4: "APR", 5: "MAY", 6: "JUN",
    7: "JUL", 8: "AUG", 9: "SEP",
    10: "OCT", 11: "NOV", 12: "DEC"
}

monthly["MONTH_NAME"] = monthly["MONTH"].map(month_names)

# Delay reason CSV

if reasons.shape[1] >= 2:

    reason_data = reasons.iloc[:, :2].copy()

    reason_data.columns = [
        "Delay Cause",
        "Recorded Delay Minutes"
    ]

else:

    reason_data = pd.DataFrame({
        "Delay Cause": reasons.iloc[:, 0].index,
        "Recorded Delay Minutes": reasons.iloc[:, 0].values
    })

reason_data["Recorded Delay Minutes"] = pd.to_numeric(
    reason_data["Recorded Delay Minutes"],
    errors="coerce"
)


# =========================================================
# 6. SIDEBAR
# =========================================================

render_html("""
<div style="text-align:center; padding:15px 0;">
    <div style="font-size:36px;">✈️</div>
    <h2 style="color:#00D4FF; margin:0;">AEROSPHERE</h2>
    <p style="color:#B8F34A; letter-spacing:2px; font-size:10px;">
        FLIGHT CONTROL SYSTEM
    </p>
</div>
""")

st.sidebar.divider()

st.sidebar.markdown("### ◈ DATA CONTROLS")

airline_options = sorted(
    airline_data["AIRLINE_CODE"].dropna().unique()
)

selected_airlines = st.sidebar.multiselect(
    "AIRLINE NETWORK",
    airline_options,
    default=airline_options
)

month_options = sorted(monthly["MONTH"].unique())

selected_months = st.sidebar.multiselect(
    "OPERATIONAL MONTH",
    month_options,
    default=month_options,
    format_func=lambda x: month_names.get(x, str(x))
)

if not selected_airlines:
    selected_airlines = airline_options

if not selected_months:
    selected_months = month_options

filtered_airlines = airline_data[
    airline_data["AIRLINE_CODE"].isin(selected_airlines)
].copy()

filtered_monthly = monthly[
    monthly["MONTH"].isin(selected_months)
].copy()

st.sidebar.divider()

render_html("""
<div style="
    background:rgba(0,212,255,0.07);
    border:1px solid rgba(0,212,255,0.3);
    border-radius:12px;
    padding:14px;
">
    <div style="color:#00D4FF; font-weight:bold;">
        SYSTEM STATUS
    </div>
    <div style="color:#B8F34A; margin-top:8px;">
        ● DATA CONNECTED
    </div>
    <div style="color:#AAB8D0; font-size:11px;">
        Historical dataset: 2015
    </div>
</div>
""")


# =========================================================
# 7. CHART STYLE HELPER
# =========================================================

def style_chart(fig, height=390):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(9,16,36,0.65)",
        font=dict(
            color="#D9E6F7",
            family="Arial"
        ),
        title_font=dict(
            color="#00D4FF",
            size=17
        ),
        height=height,
        margin=dict(l=20, r=20, t=65, b=30),
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    fig.update_xaxes(
        gridcolor="rgba(100,150,200,0.12)"
    )

    fig.update_yaxes(
        gridcolor="rgba(100,150,200,0.12)"
    )

    return fig


def section(title):

    render_html(f"""
    <div class="section-heading">
        {title}
    </div>
    """)


# =========================================================
# 8. HERO SECTION
# =========================================================

hero_col1, hero_col2 = st.columns([3, 1])

with hero_col1:

    render_html("""
    <div class="hero">

        <div class="hero-title">
            ✈ AEROSPHERE 2050
        </div>

        <div class="hero-subtitle">
            AVIATION INTELLIGENCE SYSTEM
        </div>

        <div class="hero-description">
            DECODING FLIGHT OPERATIONS • MAPPING AIR TRAFFIC
            • ANALYSING AIRLINE PERFORMANCE
        </div>

        <div style="
            margin-top:25px;
            color:#00D4FF;
            font-size:12px;
            letter-spacing:2px;
        ">
            ━━━━━━━━━━━━━━━━ DATA INTELLIGENCE NETWORK ONLINE
        </div>

        <div style="
            color:#8192AE;
            font-size:11px;
            margin-top:10px;
        ">
            HISTORICAL US DOMESTIC AVIATION DATA | 2015
        </div>

    </div>
    """)

with hero_col2:

    render_html("""
    <div style="padding:20px 0; text-align:center;">

        <div class="radar"></div>

        <div style="
            color:#00D4FF;
            font-size:11px;
            letter-spacing:2px;
            margin-top:15px;
        ">
            RADAR SIMULATION
        </div>

        <div style="color:#8192AE; font-size:10px;">
            VISUAL EFFECT ONLY
        </div>

    </div>
    """)


# =========================================================
# 9. KPI CALCULATIONS
# =========================================================

total_flights = int(monthly["Total_Flights"].sum())

total_cancelled = int(
    monthly["Cancelled_Flights"].sum()
)

cancellation_rate = (
    total_cancelled / total_flights * 100
    if total_flights else 0
)

avg_arrival_delay = airline_delay[
    "Avg_Arrival_Delay"
].mean()

kpis = [
    ("TOTAL FLIGHTS", f"{total_flights:,}", "✈", "#00D4FF"),
    ("CANCELLED FLIGHTS", f"{total_cancelled:,}", "◈", "#FF7A30"),
    ("CANCELLATION RATE", f"{cancellation_rate:.2f}%", "◉", "#B8F34A"),
    ("AVG ARRIVAL DELAY", f"{avg_arrival_delay:.2f} min", "◷", "#B78CFF")
]

section("01 / NETWORK OVERVIEW")

kpi_cols = st.columns(4)

for col, item in zip(kpi_cols, kpis):

    label, value, icon, accent = item

    with col:

        render_html(f"""
        <div class="kpi-card" style="--accent:{accent};">

            <div class="kpi-icon">{icon}</div>

            <div class="kpi-label">
                {label}
            </div>

            <div class="kpi-value">
                {value}
            </div>

        </div>
        """)


# =========================================================
# 10. NAVIGATION
# =========================================================

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "◈ COMMAND CENTRE",
    "◎ AIR TRAFFIC MAP",
    "✈ AIRLINE INTELLIGENCE",
    "⌖ AIRPORT NETWORK",
    "⌁ DELAY INVESTIGATION"
])


# =========================================================
# 11. COMMAND CENTRE
# =========================================================

with tab1:

    section("02 / FLIGHT ACTIVITY")

    col1, col2 = st.columns([1.5, 1])

    with col1:

        fig = px.area(
            filtered_monthly.sort_values("MONTH"),
            x="MONTH_NAME",
            y="Total_Flights",
            markers=True,
            color_discrete_sequence=["#00D4FF"],
            title="Monthly Flight Activity"
        )

        fig.update_traces(
            fill="tozeroy",
            fillcolor="rgba(0,212,255,0.12)",
            line=dict(width=3)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            filtered_monthly,
            x="MONTH_NAME",
            y="Cancelled_Flights",
            color="Cancelled_Flights",
            color_continuous_scale=["#47213B", "#FF7A30"],
            title="Monthly Flight Cancellations"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    section("03 / OPERATIONAL SNAPSHOT")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            filtered_airlines.sort_values(
                "Avg_Departure_Delay",
                ascending=False
            ),
            x="AIRLINE_CODE",
            y="Avg_Departure_Delay",
            color="Avg_Departure_Delay",
            color_continuous_scale=[
                "#00D4FF", "#B78CFF", "#FF7A30"
            ],
            title="Average Departure Delay"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            filtered_airlines.sort_values(
                "On_Time_Rate",
                ascending=False
            ),
            x="AIRLINE_CODE",
            y="On_Time_Rate",
            color="On_Time_Rate",
            color_continuous_scale=[
                "#2563EB", "#00D4FF", "#B8F34A"
            ],
            title="On-Time Arrival Performance"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


# =========================================================
# 12. AIR TRAFFIC MAP
# =========================================================

with tab2:

    section("04 / UNITED STATES AIR TRAFFIC NETWORK")

    st.write(
        "Explore airport traffic intensity and historical "
        "connections between airports."
    )

    airport_map = airports.merge(
        locations,
        left_on="ORIGIN_AIRPORT",
        right_on="IATA_CODE",
        how="inner"
    )

    airport_map = airport_map.dropna(
        subset=["LATITUDE", "LONGITUDE"]
    )

    airport_map = airport_map.drop_duplicates(
        subset=["ORIGIN_AIRPORT"]
    )

    if not airport_map.empty:

        fig = px.scatter_geo(
            airport_map,
            lat="LATITUDE",
            lon="LONGITUDE",
            size="Total_Departures",
            color="Total_Departures",
            hover_name="ORIGIN_AIRPORT_NAME",
            hover_data={
                "ORIGIN_AIRPORT": True,
                "Total_Departures": True,
                "LATITUDE": False,
                "LONGITUDE": False
            },
            scope="usa",
            projection="albers usa",
            size_max=38,
            color_continuous_scale=[
                "#2563EB", "#00D4FF", "#B8F34A"
            ],
            title="Airport Traffic Intensity"
        )

        fig.update_geos(
            showland=True,
            landcolor="#101A36",
            showocean=True,
            oceancolor="#080D20",
            bgcolor="rgba(0,0,0,0)",
            showcountries=True,
            countrycolor="#31466B"
        )

        st.plotly_chart(
            style_chart(fig, 540),
            use_container_width=True
        )

    else:

        st.warning(
            "No matched airport coordinates available."
        )

    section("05 / HISTORICAL FLIGHT CONNECTIONS")

    route_map = routes.merge(
        locations[
            ["IATA_CODE", "LATITUDE", "LONGITUDE"]
        ].rename(columns={
            "IATA_CODE": "ORIGIN_AIRPORT",
            "LATITUDE": "ORIGIN_LAT",
            "LONGITUDE": "ORIGIN_LON"
        }),
        on="ORIGIN_AIRPORT",
        how="inner"
    )

    route_map = route_map.merge(
        locations[
            ["IATA_CODE", "LATITUDE", "LONGITUDE"]
        ].rename(columns={
            "IATA_CODE": "DESTINATION_AIRPORT",
            "LATITUDE": "DEST_LAT",
            "LONGITUDE": "DEST_LON"
        }),
        on="DESTINATION_AIRPORT",
        how="inner"
    )

    route_map = route_map.dropna(
        subset=[
            "ORIGIN_LAT",
            "ORIGIN_LON",
            "DEST_LAT",
            "DEST_LON"
        ]
    )

    if not route_map.empty:

        fig = go.Figure()

        for _, route in route_map.iterrows():

            fig.add_trace(
                go.Scattergeo(
                    lon=[
                        route["ORIGIN_LON"],
                        route["DEST_LON"]
                    ],
                    lat=[
                        route["ORIGIN_LAT"],
                        route["DEST_LAT"]
                    ],
                    mode="lines",
                    line=dict(
                        width=2,
                        color="#00D4FF"
                    ),
                    opacity=0.7,
                    text=(
                        str(route["ORIGIN_AIRPORT"])
                        + " → "
                        + str(route["DESTINATION_AIRPORT"])
                        + " | Flights: "
                        + str(route["Total_Flights"])
                    ),
                    hoverinfo="text",
                    showlegend=False
                )
            )

        fig.update_layout(
            title="Top Historical Flight Routes",
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            height=480,
            geo=dict(
                scope="usa",
                projection_type="albers usa",
                bgcolor="rgba(0,0,0,0)",
                showland=True,
                landcolor="#101A36",
                showocean=True,
                oceancolor="#080D20"
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.warning(
            "No routes with both airport coordinates found."
        )

    st.caption(
        "Map coverage depends on airport coordinates available "
        "in the supplied airport lookup dataset."
    )


# =========================================================
# 13. AIRLINE INTELLIGENCE
# =========================================================

with tab3:

    section("06 / AIRLINE PERFORMANCE MATRIX")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            filtered_airlines.sort_values(
                "Avg_Arrival_Delay",
                ascending=False
            ),
            x="AIRLINE_CODE",
            y="Avg_Arrival_Delay",
            color="Avg_Arrival_Delay",
            color_continuous_scale=[
                "#00D4FF", "#B78CFF", "#FF7A30"
            ],
            title="Average Arrival Delay"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            filtered_airlines.sort_values(
                "Cancellation_Rate",
                ascending=False
            ),
            x="AIRLINE_CODE",
            y="Cancellation_Rate",
            color="Cancellation_Rate",
            color_continuous_scale=[
                "#2563EB", "#FF7A30"
            ],
            title="Cancellation Rate"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    section("07 / PERFORMANCE COMPARISON")

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=filtered_airlines["AIRLINE_CODE"],
            y=filtered_airlines["On_Time_Rate"],
            name="On-Time Arrival",
            marker_color="#00D4FF"
        )
    )

    fig.add_trace(
        go.Bar(
            x=filtered_airlines["AIRLINE_CODE"],
            y=filtered_airlines["Cancellation_Rate"],
            name="Cancellation Rate",
            marker_color="#FF7A30"
        )
    )

    fig.update_layout(
        title="On-Time vs Cancellation Rate",
        barmode="group",
        yaxis_title="Percentage (%)"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    section("08 / AIRLINE DATA TABLE")

    st.dataframe(
        filtered_airlines,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# 14. AIRPORT NETWORK
# =========================================================

with tab4:

    section("09 / AIRPORT TRAFFIC ANALYTICS")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            airports.sort_values("Total_Departures"),
            x="Total_Departures",
            y="ORIGIN_AIRPORT_NAME",
            orientation="h",
            color="Total_Departures",
            color_continuous_scale=[
                "#2563EB", "#00D4FF"
            ],
            title="Top 15 Departure Airports"
        )

        st.plotly_chart(
            style_chart(fig, 470),
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            destinations.sort_values("Total_Arrivals"),
            x="Total_Arrivals",
            y="DESTINATION_AIRPORT_NAME",
            orientation="h",
            color="Total_Arrivals",
            color_continuous_scale=[
                "#2563EB", "#B8F34A"
            ],
            title="Top 15 Destination Airports"
        )

        st.plotly_chart(
            style_chart(fig, 470),
            use_container_width=True
        )

    section("10 / AIRPORT TRAFFIC RECORDS")

    airport_choice = st.selectbox(
        "Explore departure airport",
        airports["ORIGIN_AIRPORT"].dropna().unique()
    )

    selected_airport_data = airports[
        airports["ORIGIN_AIRPORT"] == airport_choice
    ]

    st.dataframe(
        selected_airport_data,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# 15. DELAY INVESTIGATION
# =========================================================

with tab5:

    section("11 / DELAY CAUSE ANALYSIS")

    fig = px.bar(
        reason_data.sort_values(
            "Recorded Delay Minutes",
            ascending=False
        ),
        x="Delay Cause",
        y="Recorded Delay Minutes",
        color="Recorded Delay Minutes",
        color_continuous_scale=[
            "#2563EB", "#00D4FF", "#FF7A30"
        ],
        title="Recorded Delay Minutes by Cause"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    section("12 / ROUTE PERFORMANCE")

    st.dataframe(
        routes,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Delay cause totals include recorded values only. "
        "Many flights have no individual delay-cause information."
    )


# =========================================================
# 16. FOOTER
# =========================================================

render_html("""
<div class="footer">

    ✈ AEROSPHERE 2050

    <br><br>

    AVIATION INTELLIGENCE • DATA ANALYTICS • FLIGHT OPERATIONS

    <br><br>

    HISTORICAL US DOMESTIC FLIGHT DATA | 2015

    <br>

    DESIGNED FOR ANALYTICAL EXPLORATION

</div>
""")
