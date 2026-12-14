import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

# Set Streamlit page configuration
st.set_page_config(
    page_title="Ad Campaign Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Application Header
st.title("📊 Social Media Ad Campaign Analyzer")
st.markdown("Help marketers evaluate cross-channel performance, return on investment (ROI), and campaign conversions.")

# Data Ingestion & Preprocessing
@st.cache_data
def load_and_preprocess_data(file_source):
    if isinstance(file_source, str):
        df = pd.read_csv(file_source)
    else:
        df = pd.read_csv(file_source)
    
    # Parse Date
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])
    
    # Clean Acquisition Cost
    if 'Acquisition_Cost' in df.columns:
        if df['Acquisition_Cost'].dtype == object:
            df['Acquisition_Cost_Clean'] = df['Acquisition_Cost'].astype(str).str.replace(r'[\$,]', '', regex=True).astype(float)
        else:
            df['Acquisition_Cost_Clean'] = df['Acquisition_Cost'].astype(float)
    else:
        df['Acquisition_Cost_Clean'] = 0.0

    # Calculate Conversions if not explicitly present
    if 'Clicks' in df.columns and 'Conversion_Rate' in df.columns:
        df['Conversions'] = (df['Clicks'] * df['Conversion_Rate']).round().astype(int)
    else:
        df['Conversions'] = 0

    # Calculate Cost Per Acquisition (CPA)
    df['CPA'] = np.where(df['Conversions'] > 0, df['Acquisition_Cost_Clean'] / df['Conversions'], 0.0)

    # Calculate CTR %
    if 'Clicks' in df.columns and 'Impressions' in df.columns:
        df['CTR'] = np.where(df['Impressions'] > 0, (df['Clicks'] / df['Impressions']) * 100, 0.0)
    else:
        df['CTR'] = 0.0
        
    return df

# Data Loading Logic
sample_file_path = "/workspace/knowledge/social_media_advertising_sample.csv"
uploaded_file = st.sidebar.file_uploader("Upload Custom Campaign CSV", type=["csv"])

if uploaded_file is not None:
    df_raw = load_and_preprocess_data(uploaded_file)
elif os.path.exists(sample_file_path):
    df_raw = load_and_preprocess_data(sample_file_path)
else:
    st.error("No dataset available. Please upload a campaign CSV in the sidebar.")
    st.stop()

# Sidebar - Global Filters
st.sidebar.header("🎯 Global Filters")

# Date Range Filter
min_date = df_raw['Date'].min().date() if 'Date' in df_raw.columns else pd.to_datetime('2024-01-01').date()
max_date = df_raw['Date'].max().date() if 'Date' in df_raw.columns else pd.to_datetime('2024-12-31').date()

selected_date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Channel Filter
all_channels = sorted(df_raw['Channel_Used'].dropna().unique().tolist()) if 'Channel_Used' in df_raw.columns else []
selected_channels = st.sidebar.multiselect(
    "Advertising Channel",
    options=all_channels,
    default=all_channels
)

# Audience Filter
all_audiences = sorted(df_raw['Target_Audience'].dropna().unique().tolist()) if 'Target_Audience' in df_raw.columns else []
selected_audiences = st.sidebar.multiselect(
    "Target Audience",
    options=all_audiences,
    default=all_audiences
)

# Campaign Goal Filter
all_goals = sorted(df_raw['Campaign_Goal'].dropna().unique().tolist()) if 'Campaign_Goal' in df_raw.columns else []
selected_goals = st.sidebar.multiselect(
    "Campaign Goal",
    options=all_goals,
    default=all_goals
)

# Apply Filters
filtered_df = df_raw.copy()

if 'Date' in filtered_df.columns and isinstance(selected_date_range, (tuple, list)) and len(selected_date_range) == 2:
    start_date, end_date = selected_date_range
    filtered_df = filtered_df[(filtered_df['Date'].dt.date >= start_date) & (filtered_df['Date'].dt.date <= end_date)]

if selected_channels:
    filtered_df = filtered_df[filtered_df['Channel_Used'].isin(selected_channels)]

if selected_audiences:
    filtered_df = filtered_df[filtered_df['Target_Audience'].isin(selected_audiences)]

if selected_goals:
    filtered_df = filtered_df[filtered_df['Campaign_Goal'].isin(selected_goals)]

# Handle Empty Filter Results
if filtered_df.empty:
    st.warning("⚠️ No campaign data matches your selected filter criteria. Please broaden your filter settings in the sidebar.")
    st.stop()

# Navigation Tabs
tab_overview, tab_platform, tab_details, tab_timeseries = st.tabs([
    "📊 Overview",
    "📱 Platform Comparison",
    "📋 Campaign Details",
    "📈 Time Series"
])

# --- VIEW 1: OVERVIEW ---
with tab_overview:
    st.subheader("Executive Key Performance Indicators")
    
    total_spend = filtered_df['Acquisition_Cost_Clean'].sum()
    total_clicks = filtered_df['Clicks'].sum()
    total_conversions = filtered_df['Conversions'].sum()
    avg_roi = filtered_df['ROI'].mean()
    avg_conv_rate = (filtered_df['Conversion_Rate'].mean() * 100) if 'Conversion_Rate' in filtered_df.columns else 0.0
    
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Total Spend ($)", f"${total_spend:,.2f}")
    col2.metric("Total Clicks", f"{total_clicks:,} clicks")
    col3.metric("Total Conversions", f"{total_conversions:,} conv.")
    col4.metric("Average ROI (x)", f"{avg_roi:.2f}x")
    col5.metric("Avg Conversion Rate (%)", f"{avg_conv_rate:.1f}%")
    
    st.markdown("---")
    st.subheader("Spend vs. Conversions Efficiency Analysis")
    
    fig_scatter = px.scatter(
        filtered_df,
        x="Acquisition_Cost_Clean",
        y="Conversions",
        size="Clicks",
        color="Channel_Used",
        hover_name="Campaign_ID",
        hover_data=["Company", "Campaign_Goal", "ROI", "Target_Audience"],
        labels={
            "Acquisition_Cost_Clean": "Campaign Spend ($)",
            "Conversions": "Estimated Conversions",
            "Channel_Used": "Channel",
            "Clicks": "Click Volume"
        },
        title="Campaign Spend vs. Conversions (Bubble Size = Clicks)",
        template="plotly_white"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# --- VIEW 2: PLATFORM COMPARISON ---
with tab_platform:
    st.subheader("Cross-Channel Performance & Efficiency")
    
    channel_summary = filtered_df.groupby('Channel_Used').agg(
        Total_Spend=('Acquisition_Cost_Clean', 'sum'),
        Total_Clicks=('Clicks', 'sum'),
        Total_Conversions=('Conversions', 'sum'),
        Avg_ROI=('ROI', 'mean'),
        Avg_Conv_Rate=('Conversion_Rate', lambda x: x.mean() * 100),
        Avg_Engagement=('Engagement_Score', 'mean')
    ).reset_index()
    
    col_p1, col_p2 = st.columns(2)
    
    with col_p1:
        fig_spend_bar = px.bar(
            channel_summary,
            x="Channel_Used",
            y="Total_Spend",
            color="Channel_Used",
            text_auto="$.2s",
            labels={"Total_Spend": "Total Spend ($)", "Channel_Used": "Platform"},
            title="Total Spend by Advertising Channel ($)",
            template="plotly_white"
        )
        st.plotly_chart(fig_spend_bar, use_container_width=True)
        
    with col_p2:
        fig_roi_bar = px.bar(
            channel_summary,
            x="Channel_Used",
            y="Avg_ROI",
            color="Channel_Used",
            text_auto=".2f",
            labels={"Avg_ROI": "Average ROI (x)", "Channel_Used": "Platform"},
            title="Average ROI Multiplier by Channel (x)",
            template="plotly_white"
        )
        st.plotly_chart(fig_roi_bar, use_container_width=True)

    st.subheader("Channel Metrics Breakdown Table")
    st.dataframe(
        channel_summary.style.format({
            "Total_Spend": "${:,.2f}",
            "Total_Clicks": "{:,}",
            "Total_Conversions": "{:,}",
            "Avg_ROI": "{:.2f}x",
            "Avg_Conv_Rate": "{:.2f}%",
            "Avg_Engagement": "{:.1f}"
        }),
        use_container_width=True
    )

# --- VIEW 3: CAMPAIGN DETAILS ---
with tab_details:
    st.subheader("Searchable Campaign Directory")
    
    search_query = st.text_input("🔍 Search campaigns by Campaign ID, Company, Goal, Segment, or Location:", "")
    
    display_df = filtered_df.copy()
    if search_query:
        query_str = search_query.lower()
        search_mask = (
            display_df['Campaign_ID'].astype(str).str.lower().str.contains(query_str) |
            display_df['Company'].astype(str).str.lower().str.contains(query_str) |
            display_df['Campaign_Goal'].astype(str).str.lower().str.contains(query_str) |
            display_df['Customer_Segment'].astype(str).str.lower().str.contains(query_str) |
            display_df['Location'].astype(str).str.lower().str.contains(query_str)
        )
        display_df = display_df[search_mask]
        
    if display_df.empty:
        st.info("No campaigns found matching your search term.")
    else:
        st.write(f"Showing **{len(display_df)}** matching campaigns out of **{len(filtered_df)}** filtered records.")
        
        # Formatting for presentation
        cols_to_show = [
            'Campaign_ID', 'Date', 'Channel_Used', 'Company', 'Campaign_Goal',
            'Target_Audience', 'Customer_Segment', 'Acquisition_Cost_Clean',
            'Clicks', 'Conversions', 'Conversion_Rate', 'ROI', 'Engagement_Score', 'Location'
        ]
        
        st.dataframe(
            display_df[cols_to_show].rename(columns={'Acquisition_Cost_Clean': 'Spend ($)'}),
            use_container_width=True
        )
        
        csv_data = display_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Filtered Campaign Data CSV",
            data=csv_data,
            file_name="filtered_ad_campaign_metrics.csv",
            mime="text/csv"
        )

# --- VIEW 4: TIME SERIES ---
with tab_timeseries:
    st.subheader("Longitudinal Performance Trends Over Time")
    
    ts_df = filtered_df.sort_values('Date')
    
    fig_time_spend = px.line(
        ts_df,
        x="Date",
        y="Acquisition_Cost_Clean",
        color="Channel_Used",
        markers=True,
        labels={"Acquisition_Cost_Clean": "Spend ($)", "Date": "Date", "Channel_Used": "Channel"},
        title="Campaign Spend Over Time ($)",
        template="plotly_white"
    )
    st.plotly_chart(fig_time_spend, use_container_width=True)
    
    fig_time_roi = px.line(
        ts_df,
        x="Date",
        y="ROI",
        color="Channel_Used",
        markers=True,
        labels={"ROI": "ROI (x)", "Date": "Date", "Channel_Used": "Channel"},
        title="Campaign Return on Investment (ROI) Over Time",
        template="plotly_white"
    )
    st.plotly_chart(fig_time_roi, use_container_width=True)
