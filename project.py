import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="Neubyte | Employee Attrition Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    /* Main background gradient */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Card styling */
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        text-align: center;
        margin: 10px 0;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #1e3a8a !important;
        font-weight: 700 !important;
    }
    
    /* Sidebar */
    .css-1d391kg, [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #4338ca 0%, #6366f1 100%);
    }
    
    .css-1d391kg p, [data-testid="stSidebar"] p,
    .css-1d391kg label, [data-testid="stSidebar"] label {
        color: white !important;
        font-weight: 600 !important;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 28px !important;
        font-weight: 700 !important;
    }
    
    /* Custom metric styling for percentages */
    .positive-metric {
        color: #10b981 !important;
        font-weight: bold;
    }
    
    .negative-metric {
        color: #ef4444 !important;
        font-weight: bold;
    }
    
    /* Action items */
    .action-box {
        background: white;
        padding: 20px;
        border-left: 6px solid #f59e0b;
        border-radius: 10px;
        margin: 15px 0;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    }
    
    .high-priority {
        background: white;
        border-left-color: #ef4444;
    }
    
    .medium-priority {
        background: white;
        border-left-color: #f59e0b;
    }
    
    .low-priority {
        background: white;
        border-left-color: #3b82f6;
    }
    
    .action-box h4 {
        color: #1e3a8a !important;
        margin-top: 0 !important;
    }
    
    .action-box p {
        color: #334155 !important;
        margin: 8px 0 !important;
    }
    
    /* Health Score Card - Enhanced Styling */
    .health-score-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        margin: 20px 0;
        border: 3px solid;
        animation: pulse-border 2s infinite;
    }
    
    .health-score-critical {
        border-color: #ef4444;
        background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
    }
    
    .health-score-attention {
        border-color: #f59e0b;
        background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
    }
    
    .health-score-excellent {
        border-color: #10b981;
        background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
    }
    
    @keyframes pulse-border {
        0%, 100% { box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2); }
        50% { box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3), 0 0 20px currentColor; }
    }
    
    .health-metric {
        font-size: 48px;
        font-weight: 900;
        text-align: center;
        margin: 15px 0;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .health-label {
        font-size: 18px;
        font-weight: 600;
        color: #64748b;
        text-align: center;
        margin-bottom: 10px;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 24px;
        font-weight: 600;
        transition: all 0.3s;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
    }
    
    /* Tables */
    .dataframe {
        font-size: 14px !important;
    }
    
    /* Website Link Styling */
    .website-link {
        color: #667eea !important;
        text-decoration: none;
        font-weight: 600;
        transition: all 0.3s;
    }
    
    .website-link:hover {
        color: #764ba2 !important;
        text-decoration: underline;
    }
    
    /* Footer logo and link container */
    .footer-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 12px;
        margin-top: 10px;
    }
    
    .footer-logo {
        height: 40px;
        width: auto;
    }
    
    .footer-text {
        font-size: 24px;
        font-weight: 600;
        color: #667eea;
        text-decoration: none;
        margin: 0;
        padding: 0;
        line-height: 40px;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------
# LOAD DATA
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv(r"C:\VSCODE\CSVVVVV\HR_comma_sep.csv")
    df = df.drop_duplicates()
    # Remove RandD from the dataset
    df = df[df['sales'] != 'RandD']
    return df

df = load_data()

# -------------------------------
# HEADER WITH LOGO
# -------------------------------
col_title, col_logo_right = st.columns([4, 1])

with col_title:
    st.markdown("<h1 style='margin-top: 20px;'>👥 Employee Attrition Executive Dashboard</h1>", unsafe_allow_html=True)

with col_logo_right:
    try:
        logo_right = Image.open("lightmode.png")
        st.image(logo_right, width=180)
    except:
        st.write("")

st.markdown("---")

# -------------------------------
# SIDEBAR FILTERS
# -------------------------------
try:
    st.sidebar.image("neubyte_logo.png", width=150)
except:
    pass

st.sidebar.markdown("<h2 style='color: white;'>🔍 Filters</h2>", unsafe_allow_html=True)

st.sidebar.markdown("---")

department = st.sidebar.selectbox(
    "Department",
    ["All"] + sorted(df["sales"].unique())
)

salary = st.sidebar.selectbox(
    "Salary Level",
    ["All"] + sorted(df["salary"].unique())
)

# Hours filter - range slider starting from actual minimum
hours_range = st.sidebar.slider(
    "Monthly Hours Range",
    min_value=int(df["average_montly_hours"].min()),
    max_value=int(df["average_montly_hours"].max()),
    value=(int(df["average_montly_hours"].min()), int(df["average_montly_hours"].max())),
    help="Filter employees by their monthly working hours"
)

# Satisfaction filter
satisfaction_range = st.sidebar.slider(
    "Satisfaction Level Range",
    min_value=0.0,
    max_value=1.0,
    value=(0.0, 1.0),
    step=0.1,
    help="Filter by employee satisfaction scores (0 = Very Unsatisfied, 1 = Very Satisfied)"
)

# Projects filter
projects_range = st.sidebar.slider(
    "Number of Projects",
    min_value=int(df["number_project"].min()),
    max_value=int(df["number_project"].max()),
    value=(int(df["number_project"].min()), int(df["number_project"].max())),
    help="Filter by number of projects assigned"
)

# Tenure filter
tenure_range = st.sidebar.slider(
    "Years at Company",
    min_value=int(df["time_spend_company"].min()),
    max_value=int(df["time_spend_company"].max()),
    value=(int(df["time_spend_company"].min()), int(df["time_spend_company"].max())),
    help="Filter by employee tenure"
)

# Apply all filters
filtered_df = df.copy()

if department != "All":
    filtered_df = filtered_df[filtered_df["sales"] == department]

if salary != "All":
    filtered_df = filtered_df[filtered_df["salary"] == salary]

# Apply range filters
filtered_df = filtered_df[
    (filtered_df["average_montly_hours"] >= hours_range[0]) &
    (filtered_df["average_montly_hours"] <= hours_range[1]) &
    (filtered_df["satisfaction_level"] >= satisfaction_range[0]) &
    (filtered_df["satisfaction_level"] <= satisfaction_range[1]) &
    (filtered_df["number_project"] >= projects_range[0]) &
    (filtered_df["number_project"] <= projects_range[1]) &
    (filtered_df["time_spend_company"] >= tenure_range[0]) &
    (filtered_df["time_spend_company"] <= tenure_range[1])
]

# Show filter summary in sidebar
st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Current Selection")
st.sidebar.info(f"**{len(filtered_df):,}** employees match your filters")

# -------------------------------
# KPI CALCULATIONS
# -------------------------------
attrition_rate = filtered_df["left"].mean() * 100 if len(filtered_df) > 0 else 0
avg_satisfaction = filtered_df["satisfaction_level"].mean() if len(filtered_df) > 0 else 0
avg_hours = filtered_df["average_montly_hours"].mean() if len(filtered_df) > 0 else 0
promotion_rate = filtered_df["promotion_last_5years"].mean() * 100 if len(filtered_df) > 0 else 0

high_risk_count = len(
    filtered_df[
        (filtered_df["satisfaction_level"] < 0.4) &
        (filtered_df["average_montly_hours"] > 200)
    ]
)

total_employees = len(filtered_df)

# Calculate deltas (comparing to overall average)
overall_attrition = df["left"].mean() * 100
attrition_delta = attrition_rate - overall_attrition

overall_satisfaction = df["satisfaction_level"].mean()
satisfaction_delta = avg_satisfaction - overall_satisfaction

overall_hours = df["average_montly_hours"].mean()
hours_delta = avg_hours - overall_hours

overall_promotion = df["promotion_last_5years"].mean() * 100
promotion_delta = promotion_rate - overall_promotion

# -------------------------------
# KPI CARDS WITH COLOR CODING
# -------------------------------
st.markdown("### 📊 Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Attrition Rate", f"{attrition_rate:.1f}%")
    st.markdown(f"<p style='color: #f59e0b; font-weight: bold; text-align: center; margin-top: -15px;'>{attrition_delta:+.1f}%</p>", unsafe_allow_html=True)

with col2:
    st.metric("Avg Satisfaction", f"{avg_satisfaction:.2f}")
    st.markdown(f"<p style='color: #f59e0b; font-weight: bold; text-align: center; margin-top: -15px;'>{satisfaction_delta:+.2f}</p>", unsafe_allow_html=True)

with col3:
    st.metric("Avg Monthly Hours", f"{avg_hours:.0f} hrs")
    st.markdown(f"<p style='color: #f59e0b; font-weight: bold; text-align: center; margin-top: -15px;'>{hours_delta:+.0f} hrs</p>", unsafe_allow_html=True)

with col4:
    st.metric("Promotion Rate", f"{promotion_rate:.1f}%")
    st.markdown(f"<p style='color: #f59e0b; font-weight: bold; text-align: center; margin-top: -15px;'>{promotion_delta:+.1f}%</p>", unsafe_allow_html=True)

with col5:
    st.metric("⚠️ High-Risk Employees", high_risk_count)
    high_risk_pct = (high_risk_count / total_employees * 100) if total_employees > 0 else 0
    st.markdown(f"<p style='color: #f59e0b; font-weight: bold; text-align: center; margin-top: -15px;'>{high_risk_pct:.1f}%</p>", unsafe_allow_html=True)

# -------------------------------
# BUSINESS HEALTH INDICATOR - ENHANCED
# -------------------------------
st.markdown("---")
st.markdown("### 🎯 Workforce Health Status")

if attrition_rate > 25:
    st.error("🔴 **HIGH ATTRITION RISK** – Immediate Action Required!")
    health_score = "Critical"
    health_color = "#ef4444"
    health_card_class = "health-score-critical"
elif attrition_rate > 15:
    st.warning("🟡 **MODERATE ATTRITION RISK** – Monitor Closely")
    health_score = "Needs Attention"
    health_color = "#f59e0b"
    health_card_class = "health-score-attention"
else:
    st.success("🟢 **HEALTHY WORKFORCE** – Continue Current Practices")
    health_score = "Excellent"
    health_color = "#10b981"
    health_card_class = "health-score-excellent"

# Enhanced Health Score Card - Clean approach
col_health1, col_health2 = st.columns(2)

with col_health1:
    st.markdown(f"""
    <div class='health-score-card {health_card_class}' style='border-color: {health_color};'>
        <p style='text-align: center; font-size: 18px; font-weight: 600; color: #64748b; margin-bottom: 10px;'>Total Employees Analyzed</p>
        <p style='text-align: center; font-size: 48px; font-weight: 900; color: #1e3a8a; margin: 15px 0; text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);'>{total_employees:,}</p>
    </div>
    """, unsafe_allow_html=True)

with col_health2:
    st.markdown(f"""
    <div class='health-score-card {health_card_class}' style='border-color: {health_color};'>
        <p style='text-align: center; font-size: 18px; font-weight: 600; color: #64748b; margin-bottom: 10px;'>Overall Health Score</p>
        <p style='text-align: center; font-size: 48px; font-weight: 900; color: {health_color}; margin: 15px 0; text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);'>{health_score}</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------
# DETAILED ANALYSIS - EASY TO UNDERSTAND
# -------------------------------
st.markdown("---")
st.markdown("### 📈 Detailed Analysis - What's Happening?")

# Create tabs for different analyses
tab1, tab2, tab3 = st.tabs(["👥 Employee Comparison", "📊 Department & Salary Analysis", "⏱️ Workload & Tenure"])

with tab1:
    st.markdown("#### 🔍 Comparing Employees Who Left vs. Stayed")
    
    if len(filtered_df) > 0:
        left_employees = filtered_df[filtered_df["left"] == 1]
        stayed_employees = filtered_df[filtered_df["left"] == 0]
        
        # Satisfaction
        avg_sat_left = left_employees["satisfaction_level"].mean() if len(left_employees) > 0 else 0
        avg_sat_stayed = stayed_employees["satisfaction_level"].mean() if len(stayed_employees) > 0 else 0
        
        # Workload
        avg_hours_left = left_employees["average_montly_hours"].mean() if len(left_employees) > 0 else 0
        avg_hours_stayed = stayed_employees["average_montly_hours"].mean() if len(stayed_employees) > 0 else 0
        
        # Projects
        avg_projects_left = left_employees["number_project"].mean() if len(left_employees) > 0 else 0
        avg_projects_stayed = stayed_employees["number_project"].mean() if len(stayed_employees) > 0 else 0
        
        colA, colB, colC = st.columns(3)
        
        with colA:
            st.markdown("**😊 Satisfaction Level**")
            satisfaction_diff = avg_sat_left - avg_sat_stayed
            st.metric("Employees Who Left", f"{avg_sat_left:.2f}")
            st.metric("Employees Who Stayed", f"{avg_sat_stayed:.2f}")
            st.markdown(f"<p style='color: #f59e0b; font-weight: bold;'>Difference: {satisfaction_diff:+.2f}</p>", unsafe_allow_html=True)
        
        with colB:
            st.markdown("**⏰ Average Monthly Hours**")
            hours_diff = avg_hours_left - avg_hours_stayed
            st.metric("Employees Who Left", f"{avg_hours_left:.0f} hrs")
            st.metric("Employees Who Stayed", f"{avg_hours_stayed:.0f} hrs")
            st.markdown(f"<p style='color: #f59e0b; font-weight: bold;'>Difference: {hours_diff:+.0f} hrs</p>", unsafe_allow_html=True)
        
        with colC:
            st.markdown("**📁 Number of Projects**")
            projects_diff = avg_projects_left - avg_projects_stayed
            st.metric("Employees Who Left", f"{avg_projects_left:.1f}")
            st.metric("Employees Who Stayed", f"{avg_projects_stayed:.1f}")
            st.markdown(f"<p style='color: #f59e0b; font-weight: bold;'>Difference: {projects_diff:+.1f}</p>", unsafe_allow_html=True)
        
        # Key insights
        st.markdown("#### 💡 What This Tells Us:")
        insights = []
        
        if avg_sat_left < 0.5:
            insights.append("🔴 **Low satisfaction** is a major factor - employees leaving have very low satisfaction scores!")
        if avg_hours_left > 220:
            insights.append("🔴 **Overwork alert** - employees leaving are working significantly longer hours!")
        if avg_projects_left > 5:
            insights.append("🟡 **Project overload** - those leaving are handling too many projects!")
        if not insights:
            insights.append("🟢 No critical warning signs detected in this segment.")
        
        for insight in insights:
            st.markdown(insight)

with tab2:
    st.markdown("#### 📊 Attrition Patterns by Groups")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🏢 Attrition Rate by Department**")
        if len(filtered_df) > 0:
            dept_attrition = (
                filtered_df
                .groupby("sales")["left"]
                .agg(['mean', 'count'])
                .reset_index()
            )
            dept_attrition['attrition_rate'] = dept_attrition['mean'] * 100
            dept_attrition.columns = ['Department', 'mean', 'Number of Employees', 'Attrition Rate (%)']
            dept_attrition = dept_attrition.sort_values('Attrition Rate (%)', ascending=False)
            
            # Display as simple bar chart
            st.bar_chart(dept_attrition.set_index('Department')['Attrition Rate (%)'])
            
            # Show table
            st.dataframe(
                dept_attrition[['Department', 'Attrition Rate (%)', 'Number of Employees']].style.format({
                    'Attrition Rate (%)': '{:.1f}%',
                    'Number of Employees': '{:,.0f}'
                }),
                hide_index=True,
                use_container_width=True
            )
    
    with col2:
        st.markdown("**💰 Attrition Rate by Salary Level**")
        if len(filtered_df) > 0:
            salary_attrition = (
                filtered_df
                .groupby("salary")["left"]
                .agg(['mean', 'count'])
                .reset_index()
            )
            salary_attrition['attrition_rate'] = salary_attrition['mean'] * 100
            salary_attrition.columns = ['Salary Level', 'mean', 'Number of Employees', 'Attrition Rate (%)']
            
            # Set the order to low, medium, high
            salary_order = ['low', 'medium', 'high']
            salary_attrition['Salary Level'] = pd.Categorical(
                salary_attrition['Salary Level'], 
                categories=salary_order, 
                ordered=True
            )
            salary_attrition = salary_attrition.sort_values('Salary Level')
            
            # Display as simple bar chart
            st.bar_chart(salary_attrition.set_index('Salary Level')['Attrition Rate (%)'])
            
            # Show table
            st.dataframe(
                salary_attrition[['Salary Level', 'Attrition Rate (%)', 'Number of Employees']].style.format({
                    'Attrition Rate (%)': '{:.1f}%',
                    'Number of Employees': '{:,.0f}'
                }),
                hide_index=True,
                use_container_width=True
            )

with tab3:
    st.markdown("#### ⏱️ Impact of Workload and Company Tenure")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🚀 Promotion Impact on Attrition**")
        if len(filtered_df) > 0:
            promotion_data = filtered_df.groupby("promotion_last_5years")["left"].agg(['mean', 'count']).reset_index()
            promotion_data['attrition_rate'] = promotion_data['mean'] * 100
            promotion_data['promotion_last_5years'] = promotion_data['promotion_last_5years'].map({0: 'No Promotion', 1: 'Promoted'})
            promotion_data.columns = ['Promotion Status', 'mean', 'Number of Employees', 'Attrition Rate (%)']
            
            st.bar_chart(promotion_data.set_index('Promotion Status')['Attrition Rate (%)'])
            
            st.dataframe(
                promotion_data[['Promotion Status', 'Attrition Rate (%)', 'Number of Employees']].style.format({
                    'Attrition Rate (%)': '{:.1f}%',
                    'Number of Employees': '{:,.0f}'
                }),
                hide_index=True,
                use_container_width=True
            )
    
    with col2:
        st.markdown("**📅 Attrition by Years at Company**")
        if len(filtered_df) > 0:
            tenure_data = filtered_df.groupby("time_spend_company")["left"].agg(['mean', 'count']).reset_index()
            tenure_data['attrition_rate'] = tenure_data['mean'] * 100
            tenure_data.columns = ['Years', 'mean', 'Number of Employees', 'Attrition Rate (%)']
            tenure_data = tenure_data.sort_values('Years')
            
            st.line_chart(tenure_data.set_index('Years')['Attrition Rate (%)'])
            
            st.dataframe(
                tenure_data[['Years', 'Attrition Rate (%)', 'Number of Employees']].style.format({
                    'Attrition Rate (%)': '{:.1f}%',
                    'Number of Employees': '{:,.0f}',
                    'Years': '{:.0f}'
                }),
                hide_index=True,
                use_container_width=True
            )

# -------------------------------
# SATISFACTION vs WORKLOAD SCATTER
# -------------------------------
st.markdown("---")
st.markdown("### ⚠️ Risk Assessment: Satisfaction vs Workload")

if len(filtered_df) > 0:
    # Create scatter data
    scatter_df = filtered_df[['satisfaction_level', 'average_montly_hours', 'left']].copy()
    scatter_df['Status'] = scatter_df['left'].map({0: 'Stayed', 1: 'Left'})
    
    # Show scatter chart (without color_map for compatibility)
    st.scatter_chart(
        scatter_df,
        x='satisfaction_level',
        y='average_montly_hours',
        color='Status'
    )
    
    st.markdown("""
    **How to read this chart:**
    - <span style='color: #06b6d4; font-weight: bold;'> Employees who left</span> (Cyan)
    - <span style='color: #3b82f6; font-weight: bold;'> Employees who stayed</span> (Blue)
    - **High Risk Zone:** Low satisfaction (left side) + High hours (top)
    - **Safe Zone:** High satisfaction (right side) + Reasonable hours (middle)
    """, unsafe_allow_html=True)

# -------------------------------
# IMMEDIATE ACTIONS - EASY TO FOLLOW
# -------------------------------
st.markdown("---")
st.markdown("### 🚨 Immediate Actions Required")

# Calculate action priorities
actions = []

# Check for low satisfaction
low_sat_employees = filtered_df[filtered_df['satisfaction_level'] < 0.4]
if len(low_sat_employees) > 0:
    low_sat_pct = (len(low_sat_employees) / len(filtered_df)) * 100
    actions.append({
        'priority': 'HIGH',
        'action': f'Address Low Satisfaction',
        'details': f'{len(low_sat_employees)} employees ({low_sat_pct:.1f}%) have satisfaction scores below 0.4',
        'recommendation': 'Conduct immediate 1-on-1 meetings to understand concerns'
    })

# Check for overwork
overworked = filtered_df[filtered_df['average_montly_hours'] > 250]
if len(overworked) > 0:
    actions.append({
        'priority': 'HIGH',
        'action': 'Reduce Workload for Overworked Employees',
        'details': f'{len(overworked)} employees working over 250 hours/month',
        'recommendation': 'Redistribute work or hire additional staff immediately'
    })

# Check for low salary attrition
low_salary_df = filtered_df[filtered_df['salary'] == 'low']
if len(low_salary_df) > 0:
    low_salary_attrition = (low_salary_df['left'].mean() * 100)
    if low_salary_attrition > 20:
        actions.append({
            'priority': 'MEDIUM',
            'action': 'Review Compensation for Low-Salary Employees',
            'details': f'Low-salary employees have {low_salary_attrition:.1f}% attrition rate',
            'recommendation': 'Conduct salary benchmarking and adjust compensation'
        })

# Check for promotion impact
no_promotion_df = filtered_df[filtered_df['promotion_last_5years'] == 0]
if len(no_promotion_df) > 0:
    no_promo_attrition = (no_promotion_df['left'].mean() * 100)
    if no_promo_attrition > 20:
        actions.append({
            'priority': 'MEDIUM',
            'action': 'Increase Career Development Opportunities',
            'details': f'Employees without promotions have {no_promo_attrition:.1f}% attrition',
            'recommendation': 'Create clear career paths and promotion criteria'
        })

# Display actions
if actions:
    for action in actions:
        priority_class = action['priority'].lower() + '-priority'
        st.markdown(f"""
        <div class='action-box {priority_class}'>
            <h4>🎯 {action['action']} <span style='float: right; font-size: 14px;'>Priority: {action['priority']}</span></h4>
            <p><strong>Issue:</strong> {action['details']}</p>
            <p><strong>What to do:</strong> {action['recommendation']}</p>
        </div>
        """, unsafe_allow_html=True)
else:
    st.success("✅ No immediate actions required - workforce is healthy!")

# -------------------------------
# DATA PREVIEW
# -------------------------------
st.markdown("---")
with st.expander("🔍 View Detailed Employee Data"):
    st.markdown("**Filtered Dataset:**")
    st.dataframe(
        filtered_df.head(100).style.format({
            'satisfaction_level': '{:.2f}',
            'last_evaluation': '{:.2f}',
            'average_montly_hours': '{:.0f}',
            'time_spend_company': '{:.0f}',
            'number_project': '{:.0f}'
        }),
        use_container_width=True
    )
    st.markdown(f"*Showing first 100 of {len(filtered_df):,} employees*")

# -------------------------------
# EXPORT OPTIONS
# -------------------------------
st.markdown("---")
st.markdown("### 📥 Export Data")

col_exp1, col_exp2, col_exp3 = st.columns(3)

with col_exp1:
    if st.button("📊 Download Filtered Data"):
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="Click to Download CSV",
            data=csv,
            file_name="filtered_employee_data.csv",
            mime="text/csv"
        )

with col_exp2:
    if st.button("📈 Download Department Analysis"):
        if len(filtered_df) > 0:
            dept_analysis = filtered_df.groupby('sales').agg({
                'left': 'mean',
                'satisfaction_level': 'mean',
                'average_montly_hours': 'mean'
            }).reset_index()
            dept_analysis.columns = ['Department', 'Attrition Rate', 'Avg Satisfaction', 'Avg Hours']
            dept_analysis['Attrition Rate'] = dept_analysis['Attrition Rate'] * 100
            
            csv = dept_analysis.to_csv(index=False)
            st.download_button(
                label="Click to Download CSV",
                data=csv,
                file_name="department_analysis.csv",
                mime="text/csv"
            )

with col_exp3:
    if st.button("📋 Download Action Plan"):
        if actions:
            action_df = pd.DataFrame(actions)
            csv = action_df.to_csv(index=False)
            st.download_button(
                label="Click to Download CSV",
                data=csv,
                file_name="action_plan.csv",
                mime="text/csv"
            )

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("---")

st.markdown("""
<div style='text-align: center; padding: 20px; color: white;'>
    <p><strong>Powered by Neubyte Analytics</strong></p>
    <p>Advanced Data Analysis for Better Business Decisions</p>
</div>
""", unsafe_allow_html=True)

# Logo and website link - tightly adjacent
col_left, col_logo, col_text, col_right = st.columns([3, 0.3, 1, 3])

with col_text:
    st.markdown("""
    <div style='padding-top: 8px;'>
        <a href='https://neubyte.tech' target='_blank' class='footer-text' style='font-size: 20px;'>neubyte.tech</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style='text-align: center; color: white;'>
    <p style='font-size: 12px; margin-top: 10px;'>Dashboard v1.0 | Last Updated: 2026 </p>
</div>
""", unsafe_allow_html=True)