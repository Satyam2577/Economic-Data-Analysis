import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="📊 Economic Sales Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.3rem;
        color: #4ECDC4;
        text-align: center;
        margin-top: 0;
    }
    .insight-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
    .metric-container {
        background-color: #f8f9fa;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #667eea;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="main-header">📊 Economic Sales Data Analysis</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Comprehensive Business Intelligence & Financial Analytics</p>', unsafe_allow_html=True)

# Generate sample data
@st.cache_data
def generate_sample_data():
    np.random.seed(42)
    
    # Date range
    start_date = datetime(2015, 1, 1)
    end_date = datetime(2016, 7, 31)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    countries = ['United States', 'Germany', 'United Kingdom', 'France']
    states = {
        'United States': ['California', 'Texas', 'New York', 'Florida', 'Washington'],
        'Germany': ['Bavaria', 'Berlin', 'Hamburg', 'Hesse'],
        'United Kingdom': ['England', 'Scotland', 'Wales'],
        'France': ['Ile-de-France', 'Hauts de Seine', 'Provence']
    }
    
    categories = {
        'Bikes': ['Mountain Bikes', 'Road Bikes', 'Touring Bikes'],
        'Accessories': ['Bike Racks', 'Bike Stands', 'Bottles and Cages', 'Fenders', 'Tires and Tubes', 'Hydration Packs'],
        'Clothing': ['Jerseys', 'Shorts', 'Gloves', 'Helmets', 'Caps', 'Socks', 'Vests', 'Cleaners']
    }
    
    data = []
    
    for _ in range(35000):
        # ✅ FIX: Convert numpy.datetime64 → pandas.Timestamp
        date = pd.Timestamp(np.random.choice(dates))
        
        country = np.random.choice(countries, p=[0.35, 0.30, 0.20, 0.15])
        state = np.random.choice(states[country])
        
        category = np.random.choice(list(categories.keys()), p=[0.45, 0.35, 0.20])
        sub_category = np.random.choice(categories[category])
        
        age = np.random.randint(17, 88)
        gender = np.random.choice(['M', 'F'])
        quantity = np.random.randint(1, 4)
        
        # Price logic based on category
        if category == 'Bikes':
            unit_cost = np.random.uniform(800, 2500)
            margin = np.random.uniform(0.01, 0.15)
        elif category == 'Accessories':
            unit_cost = np.random.uniform(5, 300)
            margin = np.random.uniform(0.15, 0.25)
        else:  # Clothing
            unit_cost = np.random.uniform(10, 150)
            margin = np.random.uniform(0.12, 0.22)
        
        unit_price = unit_cost * (1 + margin)
        cost = unit_cost * quantity
        revenue = unit_price * quantity
        profit = revenue - cost
        profit_margin = profit / revenue if revenue > 0 else 0
        
        data.append({
            'Date': date,
            'Year': date.year,
            'Month': date.strftime('%B'),
            'Year_Month': date.strftime('%Y-%m'),
            'Customer Age': age,
            'Customer Gender': gender,
            'Country': country,
            'State': state,
            'Product Category': category,
            'Sub Category': sub_category,
            'Quantity': quantity,
            'Unit Cost': round(unit_cost, 2),
            'Unit Price': round(unit_price, 2),
            'Cost': round(cost, 2),
            'Revenue': round(revenue, 2),
            'Profit': round(profit, 2),
            'Profit Margin': round(profit_margin, 4)
        })
    
    df = pd.DataFrame(data)
    df = df.sort_values('Date').reset_index(drop=True)
    return df

# Load data
with st.spinner('Loading economic sales data...'):
    df = generate_sample_data()

# Sidebar filters
st.sidebar.header("🎛️ Data Filters")

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(df['Date'].min(), df['Date'].max()),
    min_value=df['Date'].min(),
    max_value=df['Date'].max()
)

countries = st.sidebar.multiselect(
    "Select Countries",
    options=df['Country'].unique(),
    default=df['Country'].unique()
)

categories = st.sidebar.multiselect(
    "Select Product Categories",
    options=df['Product Category'].unique(),
    default=df['Product Category'].unique()
)

gender = st.sidebar.multiselect(
    "Select Gender",
    options=df['Customer Gender'].unique(),
    default=df['Customer Gender'].unique()
)

age_range = st.sidebar.slider(
    "Customer Age Range",
    int(df['Customer Age'].min()),
    int(df['Customer Age'].max()),
    (int(df['Customer Age'].min()), int(df['Customer Age'].max()))
)

# Apply filters
if len(date_range) == 2:
    df_filtered = df[
        (df['Date'] >= pd.Timestamp(date_range[0])) &
        (df['Date'] <= pd.Timestamp(date_range[1])) &
        (df['Country'].isin(countries)) &
        (df['Product Category'].isin(categories)) &
        (df['Customer Gender'].isin(gender)) &
        (df['Customer Age'] >= age_range[0]) &
        (df['Customer Age'] <= age_range[1])
    ]
else:
    df_filtered = df[
        (df['Country'].isin(countries)) &
        (df['Product Category'].isin(categories)) &
        (df['Customer Gender'].isin(gender)) &
        (df['Customer Age'] >= age_range[0]) &
        (df['Customer Age'] <= age_range[1])
    ]

# KPIs
st.header("📈 Key Performance Indicators")

col1, col2, col3, col4, col5, col6 = st.columns(6)

total_revenue = df_filtered['Revenue'].sum()
total_cost = df_filtered['Cost'].sum()
total_profit = df_filtered['Profit'].sum()
avg_profit_margin = df_filtered['Profit Margin'].mean() * 100
total_transactions = len(df_filtered)
avg_order_value = total_revenue / total_transactions if total_transactions > 0 else 0

with col1:
    st.metric("💰 Total Revenue", f"${total_revenue:,.0f}")

with col2:
    st.metric("💵 Total Profit", f"${total_profit:,.0f}")

with col3:
    st.metric("📊 Avg Profit Margin", f"{avg_profit_margin:.2f}%")

with col4:
    st.metric("💸 Total Cost", f"${total_cost:,.0f}")

with col5:
    st.metric("📦 Transactions", f"{total_transactions:,}")

with col6:
    st.metric("🛒 Avg Order Value", f"${avg_order_value:.2f}")

st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Revenue Analysis", 
    "🌍 Geographic Analysis", 
    "🏆 Product Performance", 
    "👥 Customer Analytics",
    "💡 Insights & Forecasting"
])

with tab1:
    st.subheader("Revenue, Cost & Profit Trends")
    
    # Monthly performance
    monthly_perf = df_filtered.groupby('Year_Month').agg({
        'Revenue': 'sum',
        'Cost': 'sum',
        'Profit': 'sum'
    }).reset_index()
    
    fig_monthly = go.Figure()
    fig_monthly.add_trace(go.Scatter(
        x=monthly_perf['Year_Month'],
        y=monthly_perf['Revenue'],
        name='Revenue',
        mode='lines+markers',
        line=dict(color='#4CAF50', width=3),
        marker=dict(size=8)
    ))
    fig_monthly.add_trace(go.Scatter(
        x=monthly_perf['Year_Month'],
        y=monthly_perf['Cost'],
        name='Cost',
        mode='lines+markers',
        line=dict(color='#FF5252', width=3),
        marker=dict(size=8)
    ))
    fig_monthly.add_trace(go.Scatter(
        x=monthly_perf['Year_Month'],
        y=monthly_perf['Profit'],
        name='Profit',
        mode='lines+markers',
        line=dict(color='#2196F3', width=3),
        marker=dict(size=8)
    ))
    
    fig_monthly.update_layout(
        title='Monthly Performance: Revenue, Cost & Profit',
        xaxis_title='Year-Month',
        yaxis_title='Amount ($)',
        hovermode='x unified',
        height=500
    )
    st.plotly_chart(fig_monthly, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue by quarter
        df_filtered['Quarter'] = df_filtered['Date'].dt.to_period('Q').astype(str)
        quarterly_rev = df_filtered.groupby('Quarter')['Revenue'].sum().reset_index()
        
        fig_quarter = px.bar(
            quarterly_rev,
            x='Quarter',
            y='Revenue',
            title='Quarterly Revenue Distribution',
            color='Revenue',
            color_continuous_scale='Blues',
            text_auto='.2s'
        )
        fig_quarter.update_layout(height=400)
        st.plotly_chart(fig_quarter, use_container_width=True)
    
    with col2:
        # Revenue by category
        cat_rev = df_filtered.groupby('Product Category')['Revenue'].sum().reset_index()
        
        fig_cat = px.pie(
            cat_rev,
            values='Revenue',
            names='Product Category',
            title='Revenue Distribution by Category',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_cat.update_traces(textposition='inside', textinfo='percent+label')
        fig_cat.update_layout(height=400)
        st.plotly_chart(fig_cat, use_container_width=True)

with tab2:
    st.subheader("Geographic Performance Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Profit by country
        country_profit = df_filtered.groupby('Country')['Profit'].sum().reset_index()
        country_profit = country_profit.sort_values('Profit', ascending=True)
        
        fig_country = px.bar(
            country_profit,
            y='Country',
            x='Profit',
            title='Total Profit by Country',
            orientation='h',
            color='Profit',
            color_continuous_scale='Viridis',
            text_auto='.3s'
        )
        fig_country.update_layout(height=400)
        st.plotly_chart(fig_country, use_container_width=True)
    
    with col2:
        # Revenue by country - Pie chart
        country_rev = df_filtered.groupby('Country')['Revenue'].sum().reset_index()
        
        fig_country_pie = px.pie(
            country_rev,
            values='Revenue',
            names='Country',
            title='Revenue Share by Country',
            color_discrete_sequence=px.colors.sequential.RdBu
        )
        fig_country_pie.update_traces(textposition='inside', textinfo='percent+label')
        fig_country_pie.update_layout(height=400)
        st.plotly_chart(fig_country_pie, use_container_width=True)
    
    # State performance
    st.subheader("Top 10 States by Revenue")
    state_perf = df_filtered.groupby(['Country', 'State']).agg({
        'Revenue': 'sum',
        'Profit': 'sum',
        'Profit Margin': 'mean'
    }).reset_index()
    state_perf = state_perf.sort_values('Revenue', ascending=False).head(10)
    
    fig_state = px.bar(
        state_perf,
        x='State',
        y='Revenue',
        color='Country',
        title='Top 10 States by Revenue',
        text_auto='.3s',
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig_state.update_layout(height=400, xaxis_tickangle=-45)
    st.plotly_chart(fig_state, use_container_width=True)

with tab3:
    st.subheader("Product Performance Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Best selling sub-categories by quantity
        sub_cat_qty = df_filtered.groupby('Sub Category')['Quantity'].sum().reset_index()
        sub_cat_qty = sub_cat_qty.sort_values('Quantity', ascending=True).tail(10)
        
        fig_qty = px.bar(
            sub_cat_qty,
            y='Sub Category',
            x='Quantity',
            title='Top 10 Products by Quantity Sold',
            orientation='h',
            color='Quantity',
            color_continuous_scale='Greens',
            text_auto=True
        )
        fig_qty.update_layout(height=500)
        st.plotly_chart(fig_qty, use_container_width=True)
    
    with col2:
        # Profit by sub-category
        sub_cat_profit = df_filtered.groupby('Sub Category')['Profit'].sum().reset_index()
        sub_cat_profit = sub_cat_profit.sort_values('Profit', ascending=True).tail(10)
        
        fig_profit = px.bar(
            sub_cat_profit,
            y='Sub Category',
            x='Profit',
            title='Top 10 Products by Profit',
            orientation='h',
            color='Profit',
            color_continuous_scale='Blues',
            text_auto='.3s'
        )
        fig_profit.update_layout(height=500)
        st.plotly_chart(fig_profit, use_container_width=True)
    
    # Profit margin analysis
    st.subheader("Profit Margin Analysis by Sub-Category")
    
    sub_cat_margin = df_filtered.groupby('Sub Category')['Profit Margin'].mean().reset_index()
    sub_cat_margin['Profit Margin %'] = sub_cat_margin['Profit Margin'] * 100
    sub_cat_margin = sub_cat_margin.sort_values('Profit Margin %', ascending=True)
    
    fig_margin = px.bar(
        sub_cat_margin,
        y='Sub Category',
        x='Profit Margin %',
        title='Average Profit Margin by Product Sub-Category',
        orientation='h',
        color='Profit Margin %',
        color_continuous_scale='RdYlGn',
        text_auto='.2f'
    )
    fig_margin.update_layout(height=600)
    st.plotly_chart(fig_margin, use_container_width=True)
    
    # Product performance table
    st.subheader("📊 Detailed Product Metrics")
    
    product_metrics = df_filtered.groupby('Sub Category').agg({
        'Revenue': 'sum',
        'Cost': 'sum',
        'Profit': 'sum',
        'Quantity': 'sum',
        'Profit Margin': 'mean'
    }).round(2)
    product_metrics['Profit Margin %'] = (product_metrics['Profit Margin'] * 100).round(2)
    product_metrics = product_metrics.sort_values('Profit', ascending=False)
    product_metrics = product_metrics[['Revenue', 'Cost', 'Profit', 'Quantity', 'Profit Margin %']]
    
    st.dataframe(product_metrics, use_container_width=True)

with tab4:
    st.subheader("Customer Demographics & Behavior")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Age distribution
        fig_age = px.histogram(
            df_filtered,
            x='Customer Age',
            nbins=30,
            title='Customer Age Distribution',
            color_discrete_sequence=['#667eea']
        )
        fig_age.update_layout(
            xaxis_title='Age',
            yaxis_title='Count',
            height=400
        )
        st.plotly_chart(fig_age, use_container_width=True)
    
    with col2:
        # Revenue by gender
        gender_rev = df_filtered.groupby('Customer Gender')['Revenue'].sum().reset_index()
        
        fig_gender = px.pie(
            gender_rev,
            values='Revenue',
            names='Customer Gender',
            title='Revenue Distribution by Gender',
            color_discrete_sequence=['#FF6B6B', '#4ECDC4']
        )
        fig_gender.update_traces(textposition='inside', textinfo='percent+label+value')
        fig_gender.update_layout(height=400)
        st.plotly_chart(fig_gender, use_container_width=True)
    
    # Top products by age group
    st.subheader("Product Preferences by Age Group")
    
    df_filtered['Age Group'] = pd.cut(
        df_filtered['Customer Age'],
        bins=[0, 25, 35, 45, 55, 65, 100],
        labels=['<25', '25-35', '35-45', '45-55', '55-65', '65+']
    )
    
    age_category = df_filtered.groupby(['Age Group', 'Product Category'])['Quantity'].sum().reset_index()
    
    fig_age_cat = px.bar(
        age_category,
        x='Age Group',
        y='Quantity',
        color='Product Category',
        title='Product Category Preferences by Age Group',
        barmode='group',
        text_auto=True,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_age_cat.update_layout(height=500)
    st.plotly_chart(fig_age_cat, use_container_width=True)
    
    # Top selling sub-category by age
    st.subheader("Top Selling Sub-Category by Customer Age")
    
    age_sub_cat = df_filtered.groupby(['Customer Age', 'Sub Category'])['Quantity'].sum().reset_index()
    top_per_age = age_sub_cat.loc[age_sub_cat.groupby('Customer Age')['Quantity'].idxmax()]
    
    fig_top_age = px.bar(
        top_per_age,
        x='Customer Age',
        y='Quantity',
        color='Sub Category',
        title='Most Popular Product by Customer Age',
        text_auto=True
    )
    fig_top_age.update_layout(height=500, showlegend=True)
    st.plotly_chart(fig_top_age, use_container_width=True)

with tab5:
    st.subheader("💡 Business Insights & Recommendations")
    
    # Calculate key insights
    best_country = df_filtered.groupby('Country')['Profit'].sum().idxmax()
    best_product = df_filtered.groupby('Sub Category')['Profit'].sum().idxmax()
    best_month = df_filtered.groupby('Year_Month')['Revenue'].sum().idxmax()
    worst_month = df_filtered.groupby('Year_Month')['Revenue'].sum().idxmin()
    
    highest_margin_product = df_filtered.groupby('Sub Category')['Profit Margin'].mean().idxmax()
    lowest_margin_product = df_filtered.groupby('Sub Category')['Profit Margin'].mean().idxmin()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="insight-card">', unsafe_allow_html=True)
        st.markdown("### 🌍 Geographic Insights")
        st.write(f"""
        - **Top Performing Country:** {best_country}
        - **Recommendation:** Focus marketing efforts and inventory in {best_country}
        - Consider expanding operations in underperforming regions
        - Analyze local preferences for product customization
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="insight-card">', unsafe_allow_html=True)
        st.markdown("### 📅 Seasonal Trends")
        st.write(f"""
        - **Best Month:** {best_month}
        - **Worst Month:** {worst_month}
        - **Recommendation:** Increase inventory before peak season
        - Plan promotional campaigns during slow months
        - Seasonal hiring for peak periods
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="insight-card">', unsafe_allow_html=True)
        st.markdown("### 🏆 Product Strategy")
        st.write(f"""
        - **Top Profit Generator:** {best_product}
        - **Highest Margin:** {highest_margin_product}
        - **Lowest Margin:** {lowest_margin_product}
        - **Recommendation:** Bundle high-margin items with popular products
        - Review pricing strategy for {lowest_margin_product}
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="insight-card">', unsafe_allow_html=True)
        st.markdown("### 💰 Financial Performance")
        st.write(f"""
        - **Average Profit Margin:** {avg_profit_margin:.2f}%
        - **Total Profit:** ${total_profit:,.0f}
        - **Recommendation:** Target minimum 15% profit margin
        - Optimize supply chain to reduce costs
        - Implement dynamic pricing strategies
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.divider()
    
    # Correlation analysis
    st.subheader("📊 Correlation Analysis")
    
    corr_data = df_filtered[['Customer Age', 'Quantity', 'Unit Price', 'Revenue', 'Profit', 'Profit Margin']].corr()
    
    fig_corr = px.imshow(
        corr_data,
        text_auto='.2f',
        color_continuous_scale='RdBu_r',
        title='Correlation Matrix of Key Variables',
        aspect='auto'
    )
    fig_corr.update_layout(height=500)
    st.plotly_chart(fig_corr, use_container_width=True)
    
    # Action items
    st.subheader("📋 Strategic Action Items")
    
    action_items = pd.DataFrame({
        'Priority': ['🔴 High', '🔴 High', '🟡 Medium', '🟡 Medium', '🟢 Low'],
        'Action Item': [
            f'Expand marketing in {best_country}',
            f'Increase inventory of {best_product} before peak season',
            f'Review pricing strategy for {lowest_margin_product}',
            'Implement customer loyalty program',
            'Analyze competitor pricing strategies'
        ],
        'Expected Impact': [
            '20-25% revenue increase',
            'Prevent stockouts, 15% revenue boost',
            'Improve margin by 5-8%',
            'Increase repeat purchases by 30%',
            'Better market positioning'
        ],
        'Timeline': [
            'Q1 2024',
            'Before peak season',
            'Q2 2024',
            'Q3 2024',
            'Q4 2024'
        ]
    })
    
    st.dataframe(action_items, use_container_width=True, hide_index=True)

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; color: #888; padding: 20px;'>
        <p>📊 Economic Sales Data Analysis Dashboard</p>
        <p>Built with Streamlit, Plotly & Python | Data-Driven Business Intelligence</p>
    </div>
""", unsafe_allow_html=True)