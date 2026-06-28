# segment_app.py – Professional Dashboard
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import datetime
import warnings
warnings.filterwarnings('ignore')

# ============================================
# PAGE CONFIG & STYLING
# ============================================

st.set_page_config(
    page_title="European Bank – Customer Segmentation & Churn Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional look
st.markdown("""
    <style>
    /* Global styles */
    .main {
        background-color: #f5f7fa;
    }
    .block-container {
        padding-top: 1rem;
        padding-bottom: 0rem;
    }
    
    /* Header styling */
    .app-header {
        background: linear-gradient(90deg, #0a2e5c 0%, #1a4b7a 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        color: white;
    }
    .app-header h1 {
        font-size: 2.2rem;
        font-weight: 700;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .app-header p {
        font-size: 1rem;
        opacity: 0.85;
        margin: 0.3rem 0 0 0;
        font-weight: 300;
    }
    
    /* Card styling */
    .metric-card {
        background-color: white;
        border-radius: 12px;
        padding: 1.2rem 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        border-left: 4px solid #1a4b7a;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    .metric-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 16px rgba(0,0,0,0.1);
    }
    .metric-card .label {
        font-size: 0.85rem;
        color: #6c757d;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .metric-card .value {
        font-size: 2.2rem;
        font-weight: 700;
        color: #0a2e5c;
        margin: 0.2rem 0 0.1rem 0;
        line-height: 1.2;
    }
    .metric-card .sub {
        font-size: 0.85rem;
        color: #6c757d;
    }
    .metric-card .trend-up { color: #28a745; }
    .metric-card .trend-down { color: #dc3545; }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: white;
        border-right: 1px solid #e9ecef;
    }
    .sidebar-header {
        font-size: 1.3rem;
        font-weight: 600;
        color: #0a2e5c;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e9ecef;
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background-color: #f8f9fa;
        border-radius: 8px;
        padding: 0.3rem;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 6px;
        padding: 0.5rem 1.2rem;
        font-weight: 500;
        color: #495057;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1a4b7a !important;
        color: white !important;
    }
    
    /* Footer */
    .footer {
        margin-top: 3rem;
        padding: 1.5rem 0;
        border-top: 1px solid #e9ecef;
        text-align: center;
        color: #6c757d;
        font-size: 0.85rem;
    }
    .footer a {
        color: #1a4b7a;
        text-decoration: none;
    }
    
    /* Download button */
    .download-btn {
        background-color: #1a4b7a;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 0.4rem 1.2rem;
        font-weight: 500;
        cursor: pointer;
        transition: 0.2s;
    }
    .download-btn:hover {
        background-color: #0a2e5c;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================
# HEADER
# ============================================

st.markdown("""
<div class="app-header">
    <h1>🏦 European Bank – Customer Segmentation &amp; Churn Analytics</h1>
    <p>Data-driven insights for proactive retention strategies &bull; Powered by Streamlit</p>
</div>
""", unsafe_allow_html=True)

# ============================================
# LOAD DATA
# ============================================

@st.cache_data(ttl=3600)
def load_data():
    df = pd.read_csv('segmented_customers.csv')
    summary = pd.read_csv('summary_stats.csv')
    return df, summary

try:
    df, summary = load_data()
    DATA_LOADED = True
    st.sidebar.success("✅ Data loaded successfully")
except Exception as e:
    DATA_LOADED = False
    st.error(f"⚠️ Data files not found. Please run `churn_analytics.py` first.")
    st.stop()

# ============================================
# SIDEBAR – FILTERS & INFO
# ============================================

st.sidebar.markdown('<div class="sidebar-header">🔍 Filters</div>', unsafe_allow_html=True)

# Geography filter
geo_options = ['All'] + sorted(df['Geography'].unique())
selected_geo = st.sidebar.selectbox("🌍 Geography", geo_options, index=0)

# Age filter
age_options = ['All'] + sorted(df['Age_Group'].unique())
selected_age = st.sidebar.selectbox("👤 Age Group", age_options, index=0)

# Apply filters
filtered_df = df.copy()
if selected_geo != 'All':
    filtered_df = filtered_df[filtered_df['Geography'] == selected_geo]
if selected_age != 'All':
    filtered_df = filtered_df[filtered_df['Age_Group'] == selected_age]

# Show filter status
st.sidebar.markdown("---")
st.sidebar.markdown(f"**📊 Active View:** {len(filtered_df):,} customers")
active_filters = []
if selected_geo != 'All': active_filters.append(f"🌍 {selected_geo}")
if selected_age != 'All': active_filters.append(f"👤 {selected_age}")
if active_filters:
    st.sidebar.markdown(f"**Filters:** {' | '.join(active_filters)}")
else:
    st.sidebar.markdown("**Filters:** All customers")

# Last updated
#st.sidebar.markdown("---")
#st.sidebar.markdown(f"🕒 Last updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")

# ============================================
# MAIN CONTENT – NAVIGATION
# ============================================

page = st.sidebar.radio(
    "📋 Dashboard Sections",
    [
        "📈 Executive Summary",
        "🌍 Geography Insights",
        "👤 Demographic Profile",
        "💰 High-Value Customers",
        "🔍 Segment Explorer"
    ],
    index=0
)

# ============================================
# HELPER FUNCTIONS
# ============================================

def get_segment_churn(data, segment_col):
    churn = data.groupby(segment_col)['Exited'].agg(['count', 'mean'])
    churn['churn_rate'] = churn['mean'] * 100
    churn = churn.sort_values('churn_rate', ascending=False)
    return churn

def format_pct(val):
    return f"{val:.1f}%"

def create_kpi_card(label, value, subtext="", trend=None):
    trend_icon = ""
    if trend == "up":
        trend_icon = " ↑"
    elif trend == "down":
        trend_icon = " ↓"
    return f"""
    <div class="metric-card">
        <div class="label">{label}</div>
        <div class="value">{value}</div>
        <div class="sub">{subtext}{trend_icon}</div>
    </div>
    """

# ============================================
# PAGE: EXECUTIVE SUMMARY
# ============================================

if page == "📈 Executive Summary":
    st.markdown("## 📌 Key Performance Indicators")
    
    # Calculate metrics for filtered data
    total = len(filtered_df)
    churned = filtered_df['Exited'].sum()
    retained = total - churned
    churn_rate = (churned / total) * 100 if total > 0 else 0
    
    # High-value threshold from summary
    hv_threshold = summary['high_value_threshold'].values[0]
    filtered_df['Is_High_Value'] = filtered_df['Balance'] >= hv_threshold
    hv_churn = filtered_df[filtered_df['Is_High_Value']]['Exited'].mean() * 100 if filtered_df['Is_High_Value'].sum() > 0 else 0
    
    # Active members
    active_pct = filtered_df['IsActiveMember'].mean() * 100
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(create_kpi_card("Total Customers", f"{total:,}", "active base"), unsafe_allow_html=True)
    with col2:
        st.markdown(create_kpi_card("Churn Rate", f"{churn_rate:.1f}%", f"{churned:,} customers"), unsafe_allow_html=True)
    with col3:
        st.markdown(create_kpi_card("Retained", f"{retained:,}", f"{retained/total*100:.1f}%"), unsafe_allow_html=True)
    with col4:
        st.markdown(create_kpi_card("High-Value Churn", f"{hv_churn:.1f}%", "premium segment"), unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Two charts side by side
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔴 Churn vs Retained")
        fig = go.Figure(data=[go.Pie(
            labels=['Retained', 'Churned'],
            values=[retained, churned],
            marker_colors=['#28a745', '#dc3545'],
            hole=0.45,
            textinfo='percent+label',
            pull=[0, 0.05]
        )])
        fig.update_layout(
            height=350,
            margin=dict(l=20, r=20, t=30, b=20),
            template='plotly_white',
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📊 Churn Rate by Geography")
        geo_churn = get_segment_churn(filtered_df, 'Geography')
        fig = px.bar(
            geo_churn.reset_index(),
            x='Geography',
            y='churn_rate',
            color='churn_rate',
            color_continuous_scale='Reds',
            text=geo_churn['churn_rate'].apply(lambda x: f'{x:.1f}%'),
            title=None
        )
        fig.update_layout(
            height=350,
            xaxis_title="",
            yaxis_title="Churn Rate (%)",
            coloraxis_showscale=False,
            template='plotly_white',
            margin=dict(l=20, r=20, t=30, b=20)
        )
        fig.update_traces(textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    
    # Segment overview (tabs)
    st.subheader("📋 Segment-Wise Churn Rates")
    tab1, tab2, tab3 = st.tabs(["👤 Age", "💳 Credit Score", "⏳ Tenure"])
    
    with tab1:
        age_churn = get_segment_churn(filtered_df, 'Age_Group')
        st.dataframe(
            age_churn[['count', 'churn_rate']].style.format({'churn_rate': '{:.1f}%'}),
            use_container_width=True,
            height=250
        )
    
    with tab2:
        credit_churn = get_segment_churn(filtered_df, 'Credit_Band')
        st.dataframe(
            credit_churn[['count', 'churn_rate']].style.format({'churn_rate': '{:.1f}%'}),
            use_container_width=True,
            height=250
        )
    
    with tab3:
        tenure_churn = get_segment_churn(filtered_df, 'Tenure_Group')
        st.dataframe(
            tenure_churn[['count', 'churn_rate']].style.format({'churn_rate': '{:.1f}%'}),
            use_container_width=True,
            height=250
        )

# ============================================
# PAGE: GEOGRAPHY INSIGHTS
# ============================================

elif page == "🌍 Geography Insights":
    st.markdown("## 🌍 Geography-Wise Churn Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Churn Rate by Country")
        geo_churn = get_segment_churn(filtered_df, 'Geography')
        fig = px.bar(
            geo_churn.reset_index(),
            x='Geography',
            y='churn_rate',
            color='churn_rate',
            color_continuous_scale='Reds',
            text=geo_churn['churn_rate'].apply(lambda x: f'{x:.1f}%')
        )
        fig.update_layout(
            height=350,
            xaxis_title="",
            yaxis_title="Churn Rate (%)",
            coloraxis_showscale=False,
            template='plotly_white'
        )
        fig.update_traces(textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Customer Distribution")
        geo_dist = filtered_df['Geography'].value_counts()
        fig = px.pie(
            values=geo_dist.values,
            names=geo_dist.index,
            hole=0.35,
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("🌍 Geography × Age – Churn Heatmap")
    geo_age = filtered_df.groupby(['Geography', 'Age_Group'])['Exited'].mean() * 100
    geo_age = geo_age.unstack()
    if not geo_age.empty:
        fig = px.imshow(
            geo_age,
            text_auto='.1f',
            color_continuous_scale='Reds',
            title="",
            labels=dict(x="Age Group", y="Geography", color="Churn Rate %")
        )
        fig.update_layout(height=400, template='plotly_white')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No data for the selected filters.")

# ============================================
# PAGE: DEMOGRAPHIC PROFILE
# ============================================

elif page == "👤 Demographic Profile":
    st.markdown("## 👤 Demographic Churn Profile")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Gender")
        gender_churn = filtered_df.groupby('Gender')['Exited'].agg(['count', 'mean'])
        gender_churn['churn_rate'] = gender_churn['mean'] * 100
        fig = px.bar(
            gender_churn.reset_index(),
            x='Gender',
            y='churn_rate',
            color='churn_rate',
            color_continuous_scale='Reds',
            text=gender_churn['churn_rate'].apply(lambda x: f'{x:.1f}%')
        )
        fig.update_layout(height=320, xaxis_title="", yaxis_title="Churn Rate (%)", coloraxis_showscale=False, template='plotly_white')
        fig.update_traces(textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Age Group")
        age_churn = get_segment_churn(filtered_df, 'Age_Group')
        fig = px.bar(
            age_churn.reset_index(),
            x='Age_Group',
            y='churn_rate',
            color='churn_rate',
            color_continuous_scale='Reds',
            text=age_churn['churn_rate'].apply(lambda x: f'{x:.1f}%')
        )
        fig.update_layout(height=320, xaxis_title="", yaxis_title="Churn Rate (%)", coloraxis_showscale=False, template='plotly_white')
        fig.update_traces(textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("⏳ Tenure vs Churn")
    tenure_churn = get_segment_churn(filtered_df, 'Tenure_Group')
    fig = px.bar(
        tenure_churn.reset_index(),
        x='Tenure_Group',
        y='churn_rate',
        color='churn_rate',
        color_continuous_scale='Reds',
        text=tenure_churn['churn_rate'].apply(lambda x: f'{x:.1f}%')
    )
    fig.update_layout(height=320, xaxis_title="", yaxis_title="Churn Rate (%)", coloraxis_showscale=False, template='plotly_white')
    fig.update_traces(textposition='outside')
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("📊 Churned vs Retained – Key Averages")
    
    churned = filtered_df[filtered_df['Exited'] == True]
    retained = filtered_df[filtered_df['Exited'] == False]
    
    cols = st.columns(4)
    metrics = [
        ("Age", churned['Age'].mean(), retained['Age'].mean()),
        ("Tenure", churned['Tenure'].mean(), retained['Tenure'].mean()),
        ("Products", churned['NumOfProducts'].mean(), retained['NumOfProducts'].mean()),
        ("Active %", churned['IsActiveMember'].mean()*100, retained['IsActiveMember'].mean()*100)
    ]
    for i, (label, c_val, r_val) in enumerate(metrics):
        with cols[i]:
            st.metric(
                label=f"{label} – Churned",
                value=f"{c_val:.1f}" if label != "Active %" else f"{c_val:.1f}%",
                delta=f"{c_val - r_val:+.1f}" if label != "Active %" else f"{c_val - r_val:+.1f}pp"
            )

# ============================================
# PAGE: HIGH-VALUE CUSTOMERS
# ============================================

elif page == "💰 High-Value Customers":
    st.markdown("## 💰 High-Value Customer Churn Analysis")
    
    threshold = summary['high_value_threshold'].values[0]
    filtered_df['Is_High_Value'] = filtered_df['Balance'] >= threshold
    
    hv_count = filtered_df['Is_High_Value'].sum()
    hv_churn_rate = filtered_df[filtered_df['Is_High_Value']]['Exited'].mean() * 100 if hv_count > 0 else 0
    overall_churn = filtered_df['Exited'].mean() * 100 if len(filtered_df) > 0 else 0
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("High-Value Threshold", f"€{threshold:,.0f}")
    with col2:
        st.metric("High-Value Churn Rate", f"{hv_churn_rate:.1f}%")
    with col3:
        st.metric("vs Overall", f"{hv_churn_rate - overall_churn:+.1f}%", 
                  delta_color="inverse" if hv_churn_rate > overall_churn else "normal")
    
    st.subheader("🌍 High-Value Churn by Geography")
    hv_geo = filtered_df[filtered_df['Is_High_Value']].groupby('Geography')['Exited'].mean() * 100
    if not hv_geo.empty:
        fig = px.bar(
            x=hv_geo.index,
            y=hv_geo.values,
            color=hv_geo.values,
            color_continuous_scale='Reds',
            text=[f'{x:.1f}%' for x in hv_geo.values],
            labels={'x': 'Geography', 'y': 'Churn Rate (%)'}
        )
        fig.update_layout(height=350, coloraxis_showscale=False, template='plotly_white')
        fig.update_traces(textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No high-value customers in this filter.")
    
    st.subheader("💰 Financial Profile Comparison (High-Value)")
    churned_hv = filtered_df[(filtered_df['Exited'] == True) & (filtered_df['Is_High_Value'] == True)]
    retained_hv = filtered_df[(filtered_df['Exited'] == False) & (filtered_df['Is_High_Value'] == True)]
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Churned High-Value**")
        st.write(f"Count: {len(churned_hv):,}")
        st.write(f"Avg Balance: €{churned_hv['Balance'].mean():,.0f}" if len(churned_hv) > 0 else "N/A")
        st.write(f"Avg Salary: €{churned_hv['EstimatedSalary'].mean():,.0f}" if len(churned_hv) > 0 else "N/A")
    with col2:
        st.markdown("**Retained High-Value**")
        st.write(f"Count: {len(retained_hv):,}")
        st.write(f"Avg Balance: €{retained_hv['Balance'].mean():,.0f}" if len(retained_hv) > 0 else "N/A")
        st.write(f"Avg Salary: €{retained_hv['EstimatedSalary'].mean():,.0f}" if len(retained_hv) > 0 else "N/A")

# ============================================
# PAGE: SEGMENT EXPLORER
# ============================================

elif page == "🔍 Segment Explorer":
    st.markdown("## 🔍 Customer Segment Explorer")
    st.markdown("Select a segmentation dimension to see detailed churn patterns.")
    
    col1, col2 = st.columns(2)
    with col1:
        segment_type = st.selectbox(
            "Choose Segment",
            ['Geography', 'Age_Group', 'Credit_Band', 'Tenure_Group', 'Balance_Segment']
        )
    
    # Show segment size
    segment_counts = filtered_df[segment_type].value_counts().reset_index()
    segment_counts.columns = [segment_type, 'Count']
    st.dataframe(segment_counts, use_container_width=True, height=200)
    
    # Churn by segment
    seg_churn = filtered_df.groupby(segment_type)['Exited'].agg(['count', 'mean'])
    seg_churn['churn_rate'] = seg_churn['mean'] * 100
    seg_churn = seg_churn.sort_values('churn_rate', ascending=False)
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(
        go.Bar(
            x=seg_churn.index,
            y=seg_churn['count'],
            name='Customers',
            marker_color='#1a4b7a',
            yaxis='y'
        ),
        secondary_y=False
    )
    fig.add_trace(
        go.Scatter(
            x=seg_churn.index,
            y=seg_churn['churn_rate'],
            name='Churn Rate (%)',
            mode='lines+markers',
            marker=dict(size=10, color='#dc3545'),
            yaxis='y2'
        ),
        secondary_y=True
    )
    fig.update_layout(
        title=f'Churn by {segment_type}',
        height=400,
        template='plotly_white',
        legend=dict(orientation='h', y=1.08)
    )
    fig.update_yaxes(title_text="Customer Count", secondary_y=False)
    fig.update_yaxes(title_text="Churn Rate (%)", secondary_y=True)
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("📋 Detailed Table")
    display_df = seg_churn.copy()
    display_df['churn_rate'] = display_df['churn_rate'].apply(lambda x: f"{x:.1f}%")
    st.dataframe(display_df, use_container_width=True)

# ============================================
# FOOTER
# ============================================

st.markdown("""
<div class="footer">
    <p>🏦 <strong>European Bank – Customer Segmentation &amp; Churn Analytics</strong> &nbsp;|&nbsp; 
    Data source: European Bank Customer Dataset &nbsp;|&nbsp; 
    Built with Streamlit &amp; Plotly</p>
    <p style="font-size:0.75rem; opacity:0.7;">© 2025 Unified Mentor Project &bull; For internal use only</p>
</div>
""", unsafe_allow_html=True)