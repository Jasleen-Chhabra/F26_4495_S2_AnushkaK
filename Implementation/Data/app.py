import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import math


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SupplySight",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DARK BUSINESS DASHBOARD STYLING
# ============================================================

st.markdown(
    """
    <style>

    .stApp {
        background-color: #0d1218;
        color: #f5f7fa;
    }

    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 3rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 1600px;
    }

    html,
    body,
    [class*="css"] {
        font-family:
            Inter,
            -apple-system,
            BlinkMacSystemFont,
            "Segoe UI",
            Arial,
            sans-serif;
    }

    p {
        color: #d6dbe2;
        font-size: 1rem;
        line-height: 1.6;
    }

    label {
        color: #eef2f6 !important;
        font-size: 0.98rem !important;
        font-weight: 500 !important;
    }

    h1 {
        color: #ffffff !important;
        font-size: 2.4rem !important;
        font-weight: 720 !important;
        letter-spacing: -0.025em;
        margin-bottom: 0.15rem !important;
    }

    h2 {
        color: #ffffff !important;
        font-size: 1.55rem !important;
        font-weight: 650 !important;
        margin-top: 2rem !important;
        margin-bottom: 0.7rem !important;
    }

    h3 {
        color: #f4f6f8 !important;
        font-size: 1.2rem !important;
        font-weight: 650 !important;
    }

    .page-subtitle {
        color: #aeb7c4;
        font-size: 1.06rem;
        margin-top: 0.1rem;
        margin-bottom: 1.7rem;
    }

    .section-note {
        color: #8f9bab;
        font-size: 0.94rem;
        margin-top: -0.25rem;
        margin-bottom: 1rem;
    }

    section[data-testid="stSidebar"] {
        background-color: #151c25;
        border-right: 1px solid #2b3542;
    }

    section[data-testid="stSidebar"] * {
        color: #e9edf2;
    }

    section[data-testid="stSidebar"] .stRadio label {
        color: #dce2e9 !important;
        font-size: 1rem !important;
        padding-top: 0.25rem;
        padding-bottom: 0.25rem;
    }

    section[data-testid="stSidebar"] hr {
        border-color: #303947;
    }

    .sidebar-title {
        color: #ffffff !important;
        font-size: 1.8rem;
        font-weight: 750;
        margin-bottom: 0.1rem;
    }

    .sidebar-subtitle {
        color: #9da8b6 !important;
        font-size: 0.84rem;
        line-height: 1.4;
        margin-bottom: 1.4rem;
    }

    div[data-testid="metric-container"] {
        background-color: #171f29;
        border: 1px solid #2d3947;
        padding: 19px 21px;
        border-radius: 8px;
        min-height: 120px;
        box-shadow: 0 3px 14px rgba(0,0,0,0.20);
    }

    div[data-testid="metric-container"]:hover {
        border-color: #46566b;
    }

    div[data-testid="metric-container"] label {
        color: #aab4c2 !important;
        font-size: 0.91rem !important;
        font-weight: 550 !important;
    }

    div[data-testid="metric-container"]
    [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 1.95rem !important;
        font-weight: 700 !important;
    }

    div[data-testid="stAlert"] {
        border-radius: 7px;
        font-size: 0.98rem;
    }

    div[data-testid="stDataFrame"] {
        background-color: #171f29;
        border: 1px solid #2d3947;
        border-radius: 7px;
    }

    div[data-testid="stDataFrame"] * {
        font-size: 0.92rem;
    }

    div[data-baseweb="select"] > div {
        background-color: #171f29 !important;
        border-color: #394758 !important;
        color: #ffffff !important;
        min-height: 46px;
    }

    div[data-baseweb="select"] span {
        color: #ffffff !important;
    }

    .stDownloadButton > button {
        background-color: #2b6596;
        color: #ffffff;
        border: 1px solid #3775ab;
        border-radius: 6px;
        min-height: 42px;
        font-weight: 600;
    }

    .small-label {
        display: inline-block;
        border: 1px solid #3a4656;
        background-color: #1b242f;
        padding: 4px 9px;
        border-radius: 4px;
        font-size: 0.78rem;
        font-weight: 600;
        color: #cbd3dc !important;
        margin-right: 5px;
        margin-bottom: 6px;
    }

    div[data-testid="stCaptionContainer"] p {
        color: #8f9aa8 !important;
        font-size: 0.89rem !important;
    }

    hr {
        border-color: #293342 !important;
    }

    header[data-testid="stHeader"] {
        background-color: #0d1218;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# HELPERS
# ============================================================

def page_header(title, subtitle):

    st.title(title)

    st.markdown(
        f"""
        <div class="page-subtitle">
            {subtitle}
        </div>
        """,
        unsafe_allow_html=True
    )


def section_note(text):

    st.markdown(
        f"""
        <div class="section-note">
            {text}
        </div>
        """,
        unsafe_allow_html=True
    )


def currency(value):

    return f"${value:,.0f}"


def status_icon(value):

    if value == "Immediate Action":
        return "🔴 Immediate Action"

    if value == "Review Soon":
        return "🟠 Review Soon"

    if value == "Monitor":
        return "🟢 Monitor"

    if value == "High Risk":
        return "🔴 High Risk"

    if value == "Medium Risk":
        return "🟠 Medium Risk"

    if value == "Low Risk":
        return "🟢 Low Risk"

    return value


def style_chart(chart, height=400):

    chart.update_layout(
        height=height,
        margin=dict(
            l=15,
            r=15,
            t=25,
            b=15
        ),
        paper_bgcolor="#171f29",
        plot_bgcolor="#171f29",
        font=dict(
            color="#e8edf3",
            size=14
        ),
        legend=dict(
            font=dict(
                color="#e8edf3",
                size=13
            )
        ),
        hoverlabel=dict(
            bgcolor="#202a36",
            font_size=14,
            font_color="#ffffff"
        )
    )

    chart.update_xaxes(
        gridcolor="#2a3543",
        linecolor="#465264",
        tickfont=dict(
            color="#c7cfda",
            size=13
        ),
        title_font=dict(
            color="#dbe1e8",
            size=14
        )
    )

    chart.update_yaxes(
        gridcolor="#2a3543",
        linecolor="#465264",
        tickfont=dict(
            color="#c7cfda",
            size=13
        ),
        title_font=dict(
            color="#dbe1e8",
            size=14
        )
    )

    return chart


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    products_df = pd.read_csv(
        "Data/products.csv"
    )

    inventory_df = pd.read_csv(
        "Data/inventory.csv"
    )

    purchase_orders_df = pd.read_csv(
        "Data/purchase_orders.csv"
    )

    sales_df = pd.read_csv(
        "Data/sales_monthly.csv"
    )

    return (
        products_df,
        inventory_df,
        purchase_orders_df,
        sales_df
    )


products, inventory, purchase_orders, sales = load_data()


# ============================================================
# DATE CONVERSIONS
# ============================================================

sales["month"] = pd.to_datetime(
    sales["month"],
    errors="coerce"
)

inventory["as_of_date"] = pd.to_datetime(
    inventory["as_of_date"],
    errors="coerce"
)

purchase_orders["order_date"] = pd.to_datetime(
    purchase_orders["order_date"],
    errors="coerce"
)

purchase_orders["expected_arrival_date"] = pd.to_datetime(
    purchase_orders["expected_arrival_date"],
    errors="coerce"
)

purchase_orders["actual_arrival_date"] = pd.to_datetime(
    purchase_orders["actual_arrival_date"],
    errors="coerce"
)


# ============================================================
# REPORTING DATES
# ============================================================

latest_sales_month = sales[
    "month"
].max()

latest_inventory_date = inventory[
    "as_of_date"
].max()

current_year = latest_sales_month.year
current_month_number = latest_sales_month.month
previous_year = current_year - 1


# ============================================================
# FORECAST ACCURACY HELPERS
# ============================================================

def safe_mape(
    actual,
    forecast
):

    actual = pd.Series(
        actual
    ).astype(float)

    forecast = pd.Series(
        forecast
    ).astype(float)

    mask = (
        actual.notna()
        &
        forecast.notna()
        &
        (
            actual != 0
        )
    )

    if mask.sum() == 0:
        return np.nan

    return (
        (
            (
                actual[mask]
                -
                forecast[mask]
            ).abs()
            /
            actual[mask].abs()
        ).mean()
        *
        100
    )


def safe_mae(
    actual,
    forecast
):

    actual = pd.Series(
        actual
    ).astype(float)

    forecast = pd.Series(
        forecast
    ).astype(float)

    mask = (
        actual.notna()
        &
        forecast.notna()
    )

    if mask.sum() == 0:
        return np.nan

    return (
        actual[mask]
        -
        forecast[mask]
    ).abs().mean()


# ============================================================
# EXPONENTIAL SMOOTHING
# ============================================================

def ses_predictions(
    values,
    alpha
):

    values = list(
        pd.Series(
            values
        ).astype(float)
    )

    predictions = [
        np.nan
    ] * len(values)

    if not values:
        return predictions

    level = values[0]

    for i in range(
        1,
        len(values)
    ):

        predictions[i] = level

        level = (
            alpha
            *
            values[i]
            +
            (
                1
                -
                alpha
            )
            *
            level
        )

    return predictions


def ses_next_forecast(
    values,
    alpha
):

    values = list(
        pd.Series(
            values
        ).astype(float)
    )

    if not values:
        return 0

    level = values[0]

    for value in values[1:]:

        level = (
            alpha
            *
            value
            +
            (
                1
                -
                alpha
            )
            *
            level
        )

    return level


# ============================================================
# AUTOMATIC FORECAST MODEL SELECTION
# ============================================================

def evaluate_forecast_methods(
    monthly_sales
):

    data = (
        monthly_sales
        .sort_values(
            "month"
        )
        .copy()
    )

    data[
        "Actual"
    ] = data[
        "units_sold"
    ].astype(
        float
    )


    # Last period
    data[
        "Last Period"
    ] = (
        data[
            "Actual"
        ]
        .shift(1)
    )


    # 3 month average
    data[
        "3-Month Average"
    ] = (
        data[
            "Actual"
        ]
        .shift(1)
        .rolling(3)
        .mean()
    )


    # 6 month average
    data[
        "6-Month Average"
    ] = (
        data[
            "Actual"
        ]
        .shift(1)
        .rolling(6)
        .mean()
    )


    # Weighted moving average
    shifted = (
        data[
            "Actual"
        ]
        .shift(1)
    )

    data[
        "Weighted 3-Month"
    ] = (
        shifted
        .rolling(3)
        .apply(
            lambda x:
            (
                x.iloc[0] * 0.20
                +
                x.iloc[1] * 0.30
                +
                x.iloc[2] * 0.50
            ),
            raw=False
        )
    )


    # Exponential smoothing
    alphas = [
        0.2,
        0.4,
        0.6,
        0.8
    ]

    for alpha in alphas:

        column_name = (
            f"Exponential {alpha}"
        )

        data[
            column_name
        ] = ses_predictions(
            data[
                "Actual"
            ],
            alpha
        )


    method_names = [

        "Last Period",

        "3-Month Average",

        "6-Month Average",

        "Weighted 3-Month",

        "Exponential 0.2",

        "Exponential 0.4",

        "Exponential 0.6",

        "Exponential 0.8"
    ]


    # Use common 12-period comparison window
    comparable = (
        data[
            [
                "month",
                "Actual"
            ]
            +
            method_names
        ]
        .dropna()
        .tail(12)
        .copy()
    )


    results = []


    for method in method_names:

        mape = safe_mape(
            comparable[
                "Actual"
            ],
            comparable[
                method
            ]
        )

        mae = safe_mae(
            comparable[
                "Actual"
            ],
            comparable[
                method
            ]
        )

        results.append(
            {
                "Method":
                    method,

                "MAPE":
                    mape,

                "MAE":
                    mae
            }
        )


    results_df = (
        pd.DataFrame(
            results
        )
        .dropna()
        .sort_values(
            [
                "MAPE",
                "MAE"
            ]
        )
        .reset_index(
            drop=True
        )
    )


    if results_df.empty:

        selected_method = (
            "3-Month Average"
        )

    else:

        selected_method = (
            results_df
            .iloc[0][
                "Method"
            ]
        )


    values = (
        data[
            "Actual"
        ]
        .dropna()
        .tolist()
    )


    if selected_method == "Last Period":

        next_forecast = (
            values[-1]
        )


    elif selected_method == "3-Month Average":

        next_forecast = (
            np.mean(
                values[-3:]
            )
        )


    elif selected_method == "6-Month Average":

        next_forecast = (
            np.mean(
                values[-6:]
            )
        )


    elif selected_method == "Weighted 3-Month":

        recent = values[-3:]

        next_forecast = (
            recent[0] * 0.20
            +
            recent[1] * 0.30
            +
            recent[2] * 0.50
        )


    elif selected_method.startswith(
        "Exponential"
    ):

        alpha = float(
            selected_method
            .split(
                " "
            )[-1]
        )

        next_forecast = (
            ses_next_forecast(
                values,
                alpha
            )
        )


    else:

        next_forecast = (
            np.mean(
                values[-3:]
            )
        )


    best_mape = (
        results_df
        .iloc[0][
            "MAPE"
        ]
        if not results_df.empty
        else np.nan
    )


    best_mae = (
        results_df
        .iloc[0][
            "MAE"
        ]
        if not results_df.empty
        else np.nan
    )


    return {

        "selected_method":
            selected_method,

        "forecast":
            float(
                next_forecast
            ),

        "mape":
            best_mape,

        "mae":
            best_mae,

        "comparison":
            results_df,

        "evaluation_data":
            comparable
    }


# ============================================================
# SUPPLIER RISK FUNCTION
# ============================================================

def get_supplier_risk(
    on_time_rate,
    delayed_count
):

    if (
        on_time_rate < 70
        or
        delayed_count >= 5
    ):

        return "High Risk"


    elif (
        on_time_rate < 85
        or
        delayed_count >= 2
    ):

        return "Medium Risk"


    else:

        return "Low Risk"


# ============================================================
# SKU PROJECTION
# ============================================================

def calculate_sku_projection(
    selected_sku,
    demand_increase_pct=0,
    shipment_delay_days=0
):

    selected_sales = sales[
        sales[
            "sku"
        ]
        ==
        selected_sku
    ].copy()


    selected_inventory = inventory[
        inventory[
            "sku"
        ]
        ==
        selected_sku
    ].copy()


    selected_pos = purchase_orders[
        (
            purchase_orders[
                "sku"
            ]
            ==
            selected_sku
        )
        &
        (
            purchase_orders[
                "status"
            ].isin(
                [
                    "ordered",
                    "in_transit",
                    "delayed"
                ]
            )
        )
    ].copy()


    if (
        selected_sales.empty
        or
        selected_inventory.empty
    ):

        return None


    monthly_sales = (
        selected_sales
        .groupby(
            "month",
            as_index=False
        )[
            "units_sold"
        ]
        .sum()
        .sort_values(
            "month"
        )
    )


    if len(
        monthly_sales
    ) < 7:

        return None


    forecast_result = (
        evaluate_forecast_methods(
            monthly_sales
        )
    )


    base_forecast = (
        forecast_result[
            "forecast"
        ]
    )


    adjusted_forecast = (
        base_forecast
        *
        (
            1
            +
            demand_increase_pct
            /
            100
        )
    )


    forecast_demand = max(
        int(
            round(
                adjusted_forecast
            )
        ),
        0
    )


    total_inventory = int(
        selected_inventory[
            "on_hand_qty"
        ].sum()
    )


    inventory_date = pd.Timestamp(
        selected_inventory[
            "as_of_date"
        ].max()
    )


    if not selected_pos.empty:

        selected_pos[
            "scenario_arrival_date"
        ] = (
            selected_pos[
                "expected_arrival_date"
            ]
            +
            pd.to_timedelta(
                shipment_delay_days,
                unit="D"
            )
        )

    else:

        selected_pos[
            "scenario_arrival_date"
        ] = pd.NaT


    # Next full month
    projection_start = (
        inventory_date
        +
        pd.offsets.MonthBegin(1)
    )


    projection_start = (
        pd.Timestamp(
            projection_start
        )
        .normalize()
    )


    # PO arriving after snapshot but before first forecast month
    if selected_pos.empty:

        pre_projection_incoming = 0

    else:

        pre_projection_incoming = int(
            selected_pos.loc[
                (
                    selected_pos[
                        "scenario_arrival_date"
                    ]
                    >
                    inventory_date
                )
                &
                (
                    selected_pos[
                        "scenario_arrival_date"
                    ]
                    <
                    projection_start
                ),
                "quantity"
            ].sum()
        )


    opening_inventory = (
        total_inventory
        +
        pre_projection_incoming
    )


    future_months = pd.date_range(
        start=projection_start,
        periods=12,
        freq="MS"
    )


    projection_rows = []


    for month in future_months:

        month_end = (
            month
            +
            pd.offsets.MonthEnd(1)
        )


        if selected_pos.empty:

            incoming = 0

        else:

            incoming = selected_pos.loc[
                (
                    selected_pos[
                        "scenario_arrival_date"
                    ]
                    >=
                    month
                )
                &
                (
                    selected_pos[
                        "scenario_arrival_date"
                    ]
                    <=
                    month_end
                ),
                "quantity"
            ].sum()


        closing_inventory = (
            opening_inventory
            +
            int(
                incoming
            )
            -
            forecast_demand
        )


        projection_rows.append(
            {
                "Month Date":
                    month,

                "Month":
                    month.strftime(
                        "%b %Y"
                    ),

                "Opening Inventory":
                    opening_inventory,

                "Incoming":
                    int(
                        incoming
                    ),

                "Forecast Demand":
                    forecast_demand,

                "Closing Inventory":
                    closing_inventory
            }
        )


        opening_inventory = (
            closing_inventory
        )


    projection_df = pd.DataFrame(
        projection_rows
    )


    shortage_rows = (
        projection_df[
            projection_df[
                "Closing Inventory"
            ]
            <
            0
        ]
    )


    if shortage_rows.empty:

        shortage_month = None

    else:

        shortage_month = (
            shortage_rows
            .iloc[0][
                "Month Date"
            ]
        )


    return {

        "base_forecast":
            base_forecast,

        "adjusted_forecast":
            adjusted_forecast,

        "projection":
            projection_df,

        "shortage_month":
            shortage_month,

        "current_inventory":
            total_inventory,

        "incoming_quantity":
            (
                int(
                    selected_pos[
                        "quantity"
                    ].sum()
                )
                if not selected_pos.empty
                else 0
            ),

        "pre_projection_incoming":
            pre_projection_incoming,

        "inventory_date":
            inventory_date,

        "forecast_method":
            forecast_result[
                "selected_method"
            ],

        "forecast_mape":
            forecast_result[
                "mape"
            ],

        "forecast_mae":
            forecast_result[
                "mae"
            ],

        "forecast_comparison":
            forecast_result[
                "comparison"
            ],

        "forecast_evaluation_data":
            forecast_result[
                "evaluation_data"
            ]
    }


# ============================================================
# REORDER
# ============================================================

def calculate_reorder(
    product,
    forecast_value,
    shortage_month
):

    if shortage_month is None:

        return None


    lead_time_days = int(
        product[
            "lead_time_days"
        ]
    )


    order_date = (
        shortage_month
        -
        pd.Timedelta(
            days=lead_time_days
        )
    )


    pack_size = max(
        int(
            product[
                "pack_size"
            ]
        ),
        1
    )


    raw_quantity = (
        forecast_value
        *
        3
    )


    order_quantity = (
        math.ceil(
            raw_quantity
            /
            pack_size
        )
        *
        pack_size
    )


    return {

        "order_date":
            order_date,

        "order_quantity":
            order_quantity
    }


# ============================================================
# SALES CALCULATIONS
# ============================================================

current_ytd_sales = sales[
    (
        sales[
            "month"
        ].dt.year
        ==
        current_year
    )
    &
    (
        sales[
            "month"
        ].dt.month
        <=
        current_month_number
    )
].copy()


previous_ytd_sales = sales[
    (
        sales[
            "month"
        ].dt.year
        ==
        previous_year
    )
    &
    (
        sales[
            "month"
        ].dt.month
        <=
        current_month_number
    )
].copy()


current_ytd_revenue = (
    current_ytd_sales[
        "revenue"
    ].sum()
)


previous_ytd_revenue = (
    previous_ytd_sales[
        "revenue"
    ].sum()
)


if previous_ytd_revenue > 0:

    yoy_revenue_change = (
        (
            current_ytd_revenue
            -
            previous_ytd_revenue
        )
        /
        previous_ytd_revenue
    ) * 100

else:

    yoy_revenue_change = 0


# ============================================================
# FINANCIALS
# ============================================================

financial_sales = (
    current_ytd_sales
    .merge(
        products[
            [
                "sku",
                "unit_cost"
            ]
        ],
        on="sku",
        how="left"
    )
)


financial_sales[
    "estimated_cogs"
] = (
    financial_sales[
        "units_sold"
    ]
    *
    financial_sales[
        "unit_cost"
    ]
)


estimated_gross_profit = (
    current_ytd_revenue
    -
    financial_sales[
        "estimated_cogs"
    ].sum()
)


if current_ytd_revenue > 0:

    gross_margin = (
        estimated_gross_profit
        /
        current_ytd_revenue
    ) * 100

else:

    gross_margin = 0


# ============================================================
# INVENTORY VALUE
# ============================================================

inventory_with_cost = (
    inventory
    .merge(
        products[
            [
                "sku",
                "unit_cost"
            ]
        ],
        on="sku",
        how="left"
    )
)


inventory_with_cost[
    "inventory_value"
] = (
    inventory_with_cost[
        "on_hand_qty"
    ]
    *
    inventory_with_cost[
        "unit_cost"
    ]
)


total_inventory_value = (
    inventory_with_cost[
        "inventory_value"
    ].sum()
)


# ============================================================
# OPEN PURCHASE ORDERS
# ============================================================

open_purchase_orders = (
    purchase_orders[
        purchase_orders[
            "status"
        ].isin(
            [
                "ordered",
                "in_transit",
                "delayed"
            ]
        )
    ]
    .copy()
)


total_open_po_value = (
    open_purchase_orders[
        "total_cost"
    ].sum()
)


delayed_po_count = len(
    open_purchase_orders[
        open_purchase_orders[
            "status"
        ]
        ==
        "delayed"
    ]
)


# ============================================================
# TOP PRODUCTS
# ============================================================

sku_sales_ytd = (
    current_ytd_sales
    .groupby(
        "sku",
        as_index=False
    )
    .agg(
        units_sold=(
            "units_sold",
            "sum"
        ),
        revenue=(
            "revenue",
            "sum"
        )
    )
)


top_by_revenue = (
    sku_sales_ytd
    .sort_values(
        "revenue",
        ascending=False
    )
)


# ============================================================
# INVENTORY RISK
# ============================================================

risk_rows = []


for sku in products[
    "sku"
]:

    result = (
        calculate_sku_projection(
            sku
        )
    )


    if (
        result is None
        or
        result[
            "shortage_month"
        ] is None
    ):

        continue


    product_row = (
        products[
            products[
                "sku"
            ]
            ==
            sku
        ]
        .iloc[0]
    )


    reorder = (
        calculate_reorder(
            product_row,
            result[
                "base_forecast"
            ],
            result[
                "shortage_month"
            ]
        )
    )


    days_to_shortage = (
        result[
            "shortage_month"
        ]
        -
        pd.Timestamp(
            latest_inventory_date
        )
    ).days


    lead_time = int(
        product_row[
            "lead_time_days"
        ]
    )


    if (
        days_to_shortage
        <=
        lead_time
    ):

        urgency = (
            "Immediate Action"
        )

    elif (
        days_to_shortage
        <=
        lead_time + 30
    ):

        urgency = (
            "Review Soon"
        )

    else:

        urgency = (
            "Monitor"
        )


    risk_rows.append(
        {
            "SKU":
                sku,

            "Urgency":
                urgency,

            "Current Stock":
                result[
                    "current_inventory"
                ],

            "Forecast / Month":
                round(
                    result[
                        "base_forecast"
                    ]
                ),

            "Forecast Model":
                result[
                    "forecast_method"
                ],

            "Incoming":
                result[
                    "incoming_quantity"
                ],

            "Days to Shortage":
                days_to_shortage,

            "Projected Shortage":
                result[
                    "shortage_month"
                ].strftime(
                    "%b %Y"
                ),

            "Lead Time (Days)":
                lead_time,

            "Suggested Order Date":
                (
                    reorder[
                        "order_date"
                    ].strftime(
                        "%d %b %Y"
                    )
                    if reorder
                    else "N/A"
                )
        }
    )


risk_df = pd.DataFrame(
    risk_rows
)


if not risk_df.empty:

    risk_df = (
        risk_df
        .sort_values(
            [
                "Days to Shortage",
                "Lead Time (Days)"
            ]
        )
        .reset_index(
            drop=True
        )
    )


# ============================================================
# SUPPLIER PERFORMANCE
# ============================================================

supplier_rows = []


for supplier in sorted(
    purchase_orders[
        "supplier_id"
    ]
    .dropna()
    .unique()
):

    supplier_orders = (
        purchase_orders[
            purchase_orders[
                "supplier_id"
            ]
            ==
            supplier
        ]
        .copy()
    )


    received_orders = (
        supplier_orders[
            supplier_orders[
                "status"
            ]
            ==
            "received"
        ]
        .copy()
    )


    open_orders = (
        supplier_orders[
            supplier_orders[
                "status"
            ].isin(
                [
                    "ordered",
                    "in_transit",
                    "delayed"
                ]
            )
        ]
        .copy()
    )


    delayed_count = len(
        open_orders[
            open_orders[
                "status"
            ]
            ==
            "delayed"
        ]
    )


    valid_received = (
        received_orders[
            received_orders[
                "actual_arrival_date"
            ].notna()
            &
            received_orders[
                "expected_arrival_date"
            ].notna()
        ]
        .copy()
    )


    if not valid_received.empty:

        on_time_count = (
            valid_received[
                "actual_arrival_date"
            ]
            <=
            valid_received[
                "expected_arrival_date"
            ]
        ).sum()


        on_time_rate = (
            on_time_count
            /
            len(
                valid_received
            )
        ) * 100


        avg_lead_time = (
            valid_received[
                "actual_arrival_date"
            ]
            -
            valid_received[
                "order_date"
            ]
        ).dt.days.mean()

    else:

        on_time_rate = 0
        avg_lead_time = 0


    supplier_risk = (
        get_supplier_risk(
            on_time_rate,
            delayed_count
        )
    )


    supplier_rows.append(
        {
            "Supplier":
                supplier,

            "Total Orders":
                len(
                    supplier_orders
                ),

            "Open Orders":
                len(
                    open_orders
                ),

            "Delayed Open Orders":
                delayed_count,

            "On-Time %":
                round(
                    on_time_rate,
                    1
                ),

            "Avg Actual Lead Time":
                (
                    round(
                        avg_lead_time,
                        1
                    )
                    if pd.notna(
                        avg_lead_time
                    )
                    else 0
                ),

            "Open PO Value":
                round(
                    open_orders[
                        "total_cost"
                    ].sum(),
                    2
                ),

            "Supplier Risk":
                supplier_risk
        }
    )


supplier_performance = pd.DataFrame(
    supplier_rows
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown(
    """
    <div class="sidebar-title">
        SupplySight
    </div>

    <div class="sidebar-subtitle">
        Inventory & Procurement Intelligence
    </div>
    """,
    unsafe_allow_html=True
)


page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Sales & Financials",
        "Inventory & Procurement",
        "Supplier Management",
        "SKU Analysis",
        "Scenario Planner",
        "Demand Forecast"
    ],
    label_visibility="collapsed"
)


st.sidebar.markdown(
    "---"
)


st.sidebar.markdown(
    f"""
    <span class="small-label">
        {products['sku'].nunique()} SKUs
    </span>

    <span class="small-label">
        {purchase_orders['supplier_id'].nunique()} suppliers
    </span>
    """,
    unsafe_allow_html=True
)


st.sidebar.caption(
    "Sales through "
    +
    latest_sales_month.strftime(
        "%b %Y"
    )
)


st.sidebar.caption(
    "Inventory snapshot "
    +
    latest_inventory_date.strftime(
        "%d %b %Y"
    )
)


# ============================================================
# PAGE 1 - OVERVIEW
# ============================================================

if page == "Overview":

    page_header(
        "Business Overview",
        "Current performance, inventory exposure and purchasing priorities."
    )


    c1, c2, c3, c4 = st.columns(
        4
    )


    with c1:

        st.metric(
            "Revenue YTD",
            currency(
                current_ytd_revenue
            ),
            f"{yoy_revenue_change:+.1f}% vs last year"
        )


    with c2:

        st.metric(
            "Inventory Value",
            currency(
                total_inventory_value
            )
        )


    with c3:

        st.metric(
            "Open PO Value",
            currency(
                total_open_po_value
            )
        )


    with c4:

        st.metric(
            "Products at Risk",
            len(
                risk_df
            )
        )


    st.subheader(
        "Immediate Purchasing Actions"
    )


    if risk_df.empty:

        immediate_count = 0
        review_count = 0

    else:

        immediate_count = int(
            (
                risk_df[
                    "Urgency"
                ]
                ==
                "Immediate Action"
            ).sum()
        )

        review_count = int(
            (
                risk_df[
                    "Urgency"
                ]
                ==
                "Review Soon"
            ).sum()
        )


    if supplier_performance.empty:

        high_risk_suppliers = 0

    else:

        high_risk_suppliers = int(
            (
                supplier_performance[
                    "Supplier Risk"
                ]
                ==
                "High Risk"
            ).sum()
        )


    c1, c2, c3, c4 = st.columns(
        4
    )


    with c1:

        st.metric(
            "Immediate Action",
            immediate_count
        )


    with c2:

        st.metric(
            "Review Soon",
            review_count
        )


    with c3:

        st.metric(
            "Delayed POs",
            delayed_po_count
        )


    with c4:

        st.metric(
            "High-Risk Suppliers",
            high_risk_suppliers
        )


    if immediate_count > 0:

        st.warning(
            f"{immediate_count} product(s) may require immediate purchasing attention."
        )

    else:

        st.success(
            "No products currently require immediate purchasing action."
        )


    st.subheader(
        "Priority Purchasing"
    )


    if risk_df.empty:

        st.success(
            "No projected shortages within the planning horizon."
        )

    else:

        priority = (
            risk_df[
                [
                    "SKU",
                    "Urgency",
                    "Current Stock",
                    "Forecast / Month",
                    "Forecast Model",
                    "Incoming",
                    "Projected Shortage",
                    "Suggested Order Date"
                ]
            ]
            .head(8)
            .copy()
        )


        priority[
            "Urgency"
        ] = priority[
            "Urgency"
        ].apply(
            status_icon
        )


        st.dataframe(
            priority,
            use_container_width=True,
            hide_index=True
        )


    st.subheader(
        "Revenue Trend"
    )


    trend = sales[
        sales[
            "month"
        ].dt.year.isin(
            [
                previous_year,
                current_year
            ]
        )
    ].copy()


    trend[
        "Year"
    ] = (
        trend[
            "month"
        ].dt.year.astype(
            str
        )
    )


    trend[
        "Month Number"
    ] = (
        trend[
            "month"
        ].dt.month
    )


    trend[
        "Month"
    ] = (
        trend[
            "month"
        ].dt.strftime(
            "%b"
        )
    )


    trend = (
        trend
        .groupby(
            [
                "Year",
                "Month Number",
                "Month"
            ],
            as_index=False
        )[
            "revenue"
        ]
        .sum()
        .sort_values(
            [
                "Year",
                "Month Number"
            ]
        )
    )


    chart = px.line(
        trend,
        x="Month",
        y="revenue",
        color="Year",
        markers=True,
        labels={
            "revenue":
                "Revenue"
        }
    )


    chart = style_chart(
        chart,
        390
    )


    st.plotly_chart(
        chart,
        use_container_width=True
    )


# ============================================================
# SALES & FINANCIALS
# ============================================================

elif page == "Sales & Financials":

    page_header(
        "Sales & Financials",
        "Revenue performance and product-level commercial indicators."
    )


    c1, c2, c3 = st.columns(
        3
    )


    with c1:

        st.metric(
            "Revenue YTD",
            currency(
                current_ytd_revenue
            )
        )


    with c2:

        st.metric(
            "Estimated Gross Profit",
            currency(
                estimated_gross_profit
            )
        )


    with c3:

        st.metric(
            "Estimated Gross Margin",
            f"{gross_margin:.1f}%"
        )


    st.caption(
        "Estimated gross profit uses product unit cost and excludes operating expenses."
    )


    st.subheader(
        "Top Products by Revenue"
    )


    top10 = (
        top_by_revenue
        .head(10)
        .copy()
    )


    chart = px.bar(
        top10,
        x="sku",
        y="revenue",
        labels={
            "sku":
                "SKU",
            "revenue":
                "Revenue"
        }
    )


    chart = style_chart(
        chart,
        390
    )


    st.plotly_chart(
        chart,
        use_container_width=True
    )


    st.subheader(
        "Product Performance"
    )


    st.dataframe(
        top_by_revenue.head(
            30
        ),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# INVENTORY & PROCUREMENT
# ============================================================

elif page == "Inventory & Procurement":

    page_header(
        "Inventory & Procurement",
        "Inventory position, open purchase orders and projected shortage exposure."
    )


    c1, c2, c3 = st.columns(
        3
    )


    with c1:

        st.metric(
            "Inventory Value",
            currency(
                total_inventory_value
            )
        )


    with c2:

        st.metric(
            "Open PO Value",
            currency(
                total_open_po_value
            )
        )


    with c3:

        st.metric(
            "Delayed Purchase Orders",
            delayed_po_count
        )


    st.subheader(
        "Open Purchase Orders"
    )


    display_po = (
        open_purchase_orders
        .sort_values(
            "expected_arrival_date"
        )
        .copy()
    )


    st.dataframe(
        display_po,
        use_container_width=True,
        hide_index=True
    )


    st.subheader(
        "Products Requiring Attention"
    )


    if risk_df.empty:

        st.success(
            "No projected shortages."
        )

    else:

        display_risk = (
            risk_df.copy()
        )


        display_risk[
            "Urgency"
        ] = display_risk[
            "Urgency"
        ].apply(
            status_icon
        )


        st.dataframe(
            display_risk,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# SUPPLIER MANAGEMENT
# ============================================================

elif page == "Supplier Management":

    page_header(
        "Supplier Management",
        "Supplier reliability, products, open purchase orders and delivery history."
    )


    supplier_list = sorted(
        purchase_orders[
            "supplier_id"
        ]
        .dropna()
        .unique()
    )


    selected_supplier = st.selectbox(
        "Select Supplier",
        supplier_list
    )


    supplier_info = (
        supplier_performance[
            supplier_performance[
                "Supplier"
            ]
            ==
            selected_supplier
        ]
    )


    if supplier_info.empty:

        st.warning(
            "Supplier information could not be calculated."
        )

    else:

        supplier_info = (
            supplier_info
            .iloc[0]
        )


        st.subheader(
            "Supplier Overview"
        )


        c1, c2, c3, c4 = st.columns(
            4
        )


        with c1:

            st.metric(
                "Supplier Risk",
                supplier_info[
                    "Supplier Risk"
                ]
            )


        with c2:

            st.metric(
                "On-Time Delivery",
                f"{supplier_info['On-Time %']:.1f}%"
            )


        with c3:

            st.metric(
                "Open Orders",
                int(
                    supplier_info[
                        "Open Orders"
                    ]
                )
            )


        with c4:

            st.metric(
                "Delayed Orders",
                int(
                    supplier_info[
                        "Delayed Open Orders"
                    ]
                )
            )


        c1, c2, c3 = st.columns(
            3
        )


        with c1:

            st.metric(
                "Total Orders",
                int(
                    supplier_info[
                        "Total Orders"
                    ]
                )
            )


        with c2:

            st.metric(
                "Average Lead Time",
                f"{supplier_info['Avg Actual Lead Time']:.0f} days"
            )


        with c3:

            st.metric(
                "Open PO Value",
                currency(
                    supplier_info[
                        "Open PO Value"
                    ]
                )
            )


        supplier_risk = (
            supplier_info[
                "Supplier Risk"
            ]
        )


        if supplier_risk == "High Risk":

            st.warning(
                "This supplier currently shows elevated delivery risk. "
                "Consider closer follow-up or backup supply options."
            )

        elif supplier_risk == "Medium Risk":

            st.info(
                "This supplier should be monitored for time-sensitive purchase orders."
            )

        else:

            st.success(
                "This supplier currently shows stronger delivery reliability."
            )


        # ----------------------------------------------------
        # PRODUCTS SUPPLIED
        # ----------------------------------------------------

        st.subheader(
            "Products Supplied"
        )


        supplier_products = (
            products[
                products[
                    "supplier_id"
                ]
                ==
                selected_supplier
            ]
            .copy()
        )


        supplied_skus = (
            supplier_products[
                "sku"
            ]
            .tolist()
        )


        supplier_inventory = (
            inventory[
                inventory[
                    "sku"
                ].isin(
                    supplied_skus
                )
            ]
            .groupby(
                "sku",
                as_index=False
            )[
                "on_hand_qty"
            ]
            .sum()
        )


        product_detail = (
            supplier_products
            .merge(
                supplier_inventory,
                on="sku",
                how="left"
            )
        )


        supplier_sales_ytd = (
            current_ytd_sales[
                current_ytd_sales[
                    "sku"
                ].isin(
                    supplied_skus
                )
            ]
        )


        supplier_revenue = (
            supplier_sales_ytd[
                "revenue"
            ].sum()
        )


        supplier_units = (
            supplier_sales_ytd[
                "units_sold"
            ].sum()
        )


        c1, c2, c3 = st.columns(
            3
        )


        with c1:

            st.metric(
                "Products Supplied",
                len(
                    supplied_skus
                )
            )


        with c2:

            st.metric(
                "YTD Units Sold",
                f"{supplier_units:,.0f}"
            )


        with c3:

            st.metric(
                "YTD Revenue",
                currency(
                    supplier_revenue
                )
            )


        product_columns = [

            column

            for column in [

                "sku",
                "category",
                "lead_time_days",
                "pack_size",
                "unit_cost",
                "selling_price",
                "on_hand_qty"

            ]

            if column
            in
            product_detail.columns
        ]


        st.dataframe(
            product_detail[
                product_columns
            ],
            use_container_width=True,
            hide_index=True
        )


        # ----------------------------------------------------
        # OPEN POs
        # ----------------------------------------------------

        st.subheader(
            "Open Purchase Orders"
        )


        supplier_open_po = (
            purchase_orders[
                (
                    purchase_orders[
                        "supplier_id"
                    ]
                    ==
                    selected_supplier
                )
                &
                (
                    purchase_orders[
                        "status"
                    ].isin(
                        [
                            "ordered",
                            "in_transit",
                            "delayed"
                        ]
                    )
                )
            ]
            .copy()
            .sort_values(
                "expected_arrival_date"
            )
        )


        if supplier_open_po.empty:

            st.success(
                "There are currently no open purchase orders for this supplier."
            )

        else:

            st.dataframe(
                supplier_open_po,
                use_container_width=True,
                hide_index=True
            )


        # ----------------------------------------------------
        # DELIVERY HISTORY
        # ----------------------------------------------------

        st.subheader(
            "Recent Delivery History"
        )


        supplier_received = (
            purchase_orders[
                (
                    purchase_orders[
                        "supplier_id"
                    ]
                    ==
                    selected_supplier
                )
                &
                (
                    purchase_orders[
                        "status"
                    ]
                    ==
                    "received"
                )
            ]
            .copy()
        )


        if supplier_received.empty:

            st.info(
                "No completed delivery history is available."
            )

        else:

            supplier_received[
                "Delivery Status"
            ] = np.where(
                supplier_received[
                    "actual_arrival_date"
                ]
                <=
                supplier_received[
                    "expected_arrival_date"
                ],
                "On Time",
                "Late"
            )


            supplier_received[
                "Actual Lead Time"
            ] = (
                supplier_received[
                    "actual_arrival_date"
                ]
                -
                supplier_received[
                    "order_date"
                ]
            ).dt.days


            supplier_received = (
                supplier_received
                .sort_values(
                    "actual_arrival_date",
                    ascending=False
                )
            )


            history_columns = [

                column

                for column in [

                    "po_id",
                    "sku",
                    "quantity",
                    "order_date",
                    "expected_arrival_date",
                    "actual_arrival_date",
                    "Actual Lead Time",
                    "Delivery Status"

                ]

                if column
                in
                supplier_received.columns
            ]


            st.dataframe(
                supplier_received[
                    history_columns
                ].head(20),
                use_container_width=True,
                hide_index=True
            )


# ============================================================
# SKU ANALYSIS
# ============================================================

elif page == "SKU Analysis":

    page_header(
        "SKU Analysis",
        "Forecast, inventory projection and purchasing recommendation for an individual product."
    )


    selected_sku = st.selectbox(
        "Select Product SKU",
        sorted(
            products[
                "sku"
            ].unique()
        )
    )


    product = (
        products[
            products[
                "sku"
            ]
            ==
            selected_sku
        ]
        .iloc[0]
    )


    result = (
        calculate_sku_projection(
            selected_sku
        )
    )


    if result is None:

        st.warning(
            "Insufficient information to calculate this SKU."
        )

    else:

        c1, c2, c3, c4 = st.columns(
            4
        )


        with c1:

            st.metric(
                "Category",
                product[
                    "category"
                ]
            )


        with c2:

            st.metric(
                "Supplier",
                product[
                    "supplier_id"
                ]
            )


        with c3:

            st.metric(
                "Lead Time",
                f"{int(product['lead_time_days'])} days"
            )


        with c4:

            st.metric(
                "Pack Size",
                int(
                    product[
                        "pack_size"
                    ]
                )
            )


        st.subheader(
            "Demand Forecast"
        )


        c1, c2, c3 = st.columns(
            3
        )


        with c1:

            st.metric(
                "Selected Forecast Model",
                result[
                    "forecast_method"
                ]
            )


        with c2:

            st.metric(
                "Forecast Demand",
                f"{result['base_forecast']:.0f} units / month"
            )


        with c3:

            if pd.notna(
                result[
                    "forecast_mape"
                ]
            ):

                st.metric(
                    "Historical Forecast Error",
                    f"{result['forecast_mape']:.1f}%"
                )

            else:

                st.metric(
                    "Historical Forecast Error",
                    "N/A"
                )


        st.caption(
            "SupplySight automatically selects the forecasting method "
            "with the lowest historical error for this SKU."
        )


        st.subheader(
            "Inventory Position"
        )


        c1, c2, c3 = st.columns(
            3
        )


        with c1:

            st.metric(
                "Current Inventory",
                f"{result['current_inventory']:,}"
            )


        with c2:

            st.metric(
                "Open PO Quantity",
                f"{result['incoming_quantity']:,}"
            )


        with c3:

            st.metric(
                "Inventory Snapshot",
                result[
                    "inventory_date"
                ].strftime(
                    "%d %b %Y"
                )
            )


        st.subheader(
            "12-Month Inventory Projection"
        )


        chart = px.line(
            result[
                "projection"
            ],
            x="Month",
            y="Closing Inventory",
            markers=True,
            labels={
                "Closing Inventory":
                    "Projected Closing Inventory"
            }
        )


        chart.add_hline(
            y=0,
            line_dash="dash",
            line_color="#ef5350"
        )


        chart = style_chart(
            chart,
            430
        )


        st.plotly_chart(
            chart,
            use_container_width=True
        )


        st.dataframe(
            result[
                "projection"
            ][
                [
                    "Month",
                    "Opening Inventory",
                    "Incoming",
                    "Forecast Demand",
                    "Closing Inventory"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )


        reorder = (
            calculate_reorder(
                product,
                result[
                    "base_forecast"
                ],
                result[
                    "shortage_month"
                ]
            )
        )


        st.subheader(
            "Purchasing Recommendation"
        )


        if reorder:

            shortage_text = (
                result[
                    "shortage_month"
                ].strftime(
                    "%b %Y"
                )
            )


            order_date_text = (
                reorder[
                    "order_date"
                ].strftime(
                    "%d %b %Y"
                )
            )


            st.warning(
                f"Projected shortage: {shortage_text}"
            )


            c1, c2 = st.columns(
                2
            )


            with c1:

                st.metric(
                    "Suggested Order Date",
                    order_date_text
                )


            with c2:

                st.metric(
                    "Suggested Quantity",
                    f"{reorder['order_quantity']:,} units"
                )


            st.info(
                f"The order timing considers the supplier's "
                f"{int(product['lead_time_days'])}-day lead time."
            )


            st.caption(
                "Suggested quantity represents approximately three months "
                "of forecast demand and is rounded to the pack size."
            )

        else:

            st.success(
                "No shortage is projected within the next 12 months."
            )


# ============================================================
# SCENARIO PLANNER
# ============================================================

elif page == "Scenario Planner":

    page_header(
        "Scenario Planner",
        "Test the impact of changing demand and shipment timing before making a purchasing decision."
    )


    selected_sku = st.selectbox(
        "Select Product SKU",
        sorted(
            products[
                "sku"
            ].unique()
        ),
        key="scenario_sku"
    )


    product = (
        products[
            products[
                "sku"
            ]
            ==
            selected_sku
        ]
        .iloc[0]
    )


    c1, c2 = st.columns(
        2
    )


    with c1:

        demand_increase = st.selectbox(
            "Demand Increase",
            [
                0,
                10,
                20,
                30
            ],
            format_func=lambda x:
            (
                "No change"
                if x == 0
                else f"+{x}%"
            )
        )


    with c2:

        shipment_delay = st.selectbox(
            "Shipment Delay",
            [
                0,
                15,
                30,
                45
            ],
            format_func=lambda x:
            (
                "No delay"
                if x == 0
                else f"{x} days"
            )
        )


    base = calculate_sku_projection(
        selected_sku
    )


    scenario = calculate_sku_projection(
        selected_sku,
        demand_increase,
        shipment_delay
    )


    if (
        base is None
        or
        scenario is None
    ):

        st.warning(
            "Scenario could not be calculated."
        )

    else:

        base_reorder = (
            calculate_reorder(
                product,
                base[
                    "base_forecast"
                ],
                base[
                    "shortage_month"
                ]
            )
        )


        scenario_reorder = (
            calculate_reorder(
                product,
                scenario[
                    "adjusted_forecast"
                ],
                scenario[
                    "shortage_month"
                ]
            )
        )


        comparison = pd.DataFrame(
            {
                "Month":
                    base[
                        "projection"
                    ][
                        "Month"
                    ],

                "Normal Plan":
                    base[
                        "projection"
                    ][
                        "Closing Inventory"
                    ],

                "Scenario":
                    scenario[
                        "projection"
                    ][
                        "Closing Inventory"
                    ]
            }
        )


        comparison_long = (
            comparison
            .melt(
                id_vars="Month",
                var_name="Plan",
                value_name="Closing Inventory"
            )
        )


        chart = px.line(
            comparison_long,
            x="Month",
            y="Closing Inventory",
            color="Plan",
            markers=True
        )


        chart.add_hline(
            y=0,
            line_dash="dash",
            line_color="#ef5350"
        )


        chart = style_chart(
            chart,
            430
        )


        st.plotly_chart(
            chart,
            use_container_width=True
        )


        base_shortage = (
            base[
                "shortage_month"
            ]
        )


        scenario_shortage = (
            scenario[
                "shortage_month"
            ]
        )


        st.subheader(
            "Scenario Impact"
        )


        if (
            base_shortage is None
            and
            scenario_shortage is None
        ):

            st.success(
                "The selected scenario does not create a projected shortage."
            )


        elif (
            base_shortage is None
            and
            scenario_shortage is not None
        ):

            st.error(
                "The normal plan does not show a shortage, but this "
                f"scenario creates one in {scenario_shortage.strftime('%b %Y')}."
            )


        elif (
            base_shortage is not None
            and
            scenario_shortage is not None
            and
            scenario_shortage
            <
            base_shortage
        ):

            months_earlier = (
                (
                    base_shortage.year
                    -
                    scenario_shortage.year
                )
                *
                12
                +
                (
                    base_shortage.month
                    -
                    scenario_shortage.month
                )
            )


            st.error(
                f"The projected shortage moves from "
                f"{base_shortage.strftime('%b %Y')} to "
                f"{scenario_shortage.strftime('%b %Y')}, "
                f"approximately {months_earlier} month(s) earlier."
            )


        elif (
            base_shortage
            ==
            scenario_shortage
        ):

            st.info(
                "The shortage month remains unchanged, although inventory levels may be lower."
            )


        else:

            st.success(
                "The selected scenario does not make the projected shortage occur earlier."
            )


        summary = pd.DataFrame(
            {
                "Measure":
                [
                    "Forecast Model",
                    "Monthly Demand",
                    "Projected Shortage",
                    "Suggested Order Date",
                    "Suggested Order Quantity"
                ],

                "Normal Plan":
                [
                    base[
                        "forecast_method"
                    ],

                    f"{base['base_forecast']:.0f} units",

                    (
                        base_shortage.strftime(
                            "%b %Y"
                        )
                        if base_shortage is not None
                        else
                        "No shortage"
                    ),

                    (
                        base_reorder[
                            "order_date"
                        ].strftime(
                            "%d %b %Y"
                        )
                        if base_reorder
                        else
                        "Not required"
                    ),

                    (
                        f"{base_reorder['order_quantity']:,} units"
                        if base_reorder
                        else
                        "0 units"
                    )
                ],

                "Scenario":
                [
                    scenario[
                        "forecast_method"
                    ],

                    f"{scenario['adjusted_forecast']:.0f} units",

                    (
                        scenario_shortage.strftime(
                            "%b %Y"
                        )
                        if scenario_shortage is not None
                        else
                        "No shortage"
                    ),

                    (
                        scenario_reorder[
                            "order_date"
                        ].strftime(
                            "%d %b %Y"
                        )
                        if scenario_reorder
                        else
                        "Not required"
                    ),

                    (
                        f"{scenario_reorder['order_quantity']:,} units"
                        if scenario_reorder
                        else
                        "0 units"
                    )
                ]
            }
        )


        st.subheader(
            "Normal Plan vs Scenario"
        )


        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# DEMAND FORECAST
# ============================================================

elif page == "Demand Forecast":

    page_header(
        "Demand Forecast",
        "Review the forecasting method selected for each product and its historical performance."
    )


    selected_sku = st.selectbox(
        "Select Product SKU",
        sorted(
            products[
                "sku"
            ].unique()
        ),
        key="forecast_sku"
    )


    result = calculate_sku_projection(
        selected_sku
    )


    if result is None:

        st.warning(
            "Forecast information is not available for this product."
        )

    else:

        c1, c2, c3 = st.columns(
            3
        )


        with c1:

            st.metric(
                "Selected Model",
                result[
                    "forecast_method"
                ]
            )


        with c2:

            st.metric(
                "Forecast Demand",
                f"{result['base_forecast']:.0f} units / month"
            )


        with c3:

            st.metric(
                "Historical MAPE",
                (
                    f"{result['forecast_mape']:.1f}%"
                    if pd.notna(
                        result[
                            "forecast_mape"
                        ]
                    )
                    else
                    "N/A"
                )
            )


        st.info(
            "SupplySight compares several forecasting methods using historical "
            "performance and selects the method with the lowest forecast error "
            "for this SKU."
        )


        st.subheader(
            "Model Comparison"
        )


        model_comparison = (
            result[
                "forecast_comparison"
            ]
            .copy()
        )


        model_comparison[
            "MAPE"
        ] = model_comparison[
            "MAPE"
        ].round(
            1
        )


        model_comparison[
            "MAE"
        ] = model_comparison[
            "MAE"
        ].round(
            1
        )


        st.dataframe(
            model_comparison,
            use_container_width=True,
            hide_index=True
        )


        if not model_comparison.empty:

            chart = px.bar(
                model_comparison,
                x="Method",
                y="MAPE",
                labels={
                    "MAPE":
                        "Historical MAPE (%)"
                }
            )


            chart = style_chart(
                chart,
                390
            )


            st.plotly_chart(
                chart,
                use_container_width=True
            )


        st.caption(
            "Lower MAPE indicates lower historical percentage forecast error. "
            "Historical performance does not guarantee future accuracy."
        )