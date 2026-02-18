import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# App Title & Intro with Colors
st.markdown(
    """
    <style>
    .stApp { background-color: #f0f8ff; }
    .header { color: #004aad; font-size: 32px; font-weight: bold; }
    .subheader { color: #0066cc; }
    .stMetric { background-color: #e6f2ff; border-radius: 10px; padding: 10px; }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Campaign Strategy Dashboard for Kisumu County Governor 2027")
st.markdown("**Interactive tool for precise voter targeting using KNBS 2019 Census, CIDP III projections, and IEBC data.**")

# County Overview Container
with st.container():
    st.markdown('<div class="header">Kisumu County Overview (2027 Projection)</div>', unsafe_allow_html=True)
    county_data = {
        'Total Population': '1,329,805',
        'Male': '660,531',
        'Female': '669,274',
        'Youth % (18-35)': '≈32%',
        'Working Age % (18-64)': '≈57%',
        'Registered Voters (2022)': '606,754',
        'New Voters (as of Oct 2025)': '2,287',
        'Total Polling Stations (2022)': '1,165',
        'Avg Voters per Station (2022)': '521'
    }
    county_df = pd.DataFrame.from_dict(county_data, orient='index', columns=['Value'])
    # Removed .format("{:,.0f}") as values are already formatted strings
    st.dataframe(county_df.style.background_gradient(cmap='Blues'))

    # Gender Pie with Colors
    fig_gender = px.pie(values=[660531, 669274], names=['Male', 'Female'], title="Gender Split (2027 Proj)",
                        color_discrete_sequence=['#1f77b4', '#ff7f0e'])
    fig_gender.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig_gender, use_container_width=True)

    # Turnout Trends with Prediction
    st.subheader("Voter Turnout Trends & 2027 Prediction")
    trend_df = pd.DataFrame({
        'Year': [2013, 2017, 2022, 2027],
        'Turnout %': [86, 80, 71, 85]
    })
    fig_trend = px.line(trend_df, x='Year', y='Turnout %', markers=True, title="Turnout Trends (Strategies: +14%)",
                        color_discrete_sequence=['#2ca02c'])
    fig_trend.add_scatter(x=[2027], y=[85], mode='markers+text', text=['Predicted'], marker=dict(size=14, color='green'))
    st.plotly_chart(fig_trend, use_container_width=True)

# Age Group Targeting Section
with st.container():
    st.markdown('<div class="header">Age Group Targeting & Voter Needs</div>', unsafe_allow_html=True)
    st.markdown("**Detailed age segments with key needs and campaign focus (based on KNBS 2019 patterns & projections).**")

    age_groups = pd.DataFrame({
        'Age Group': ['0-14 (Children)', '15-17 (Pre-Voting Youth)', '18-24 (Young Voters/Gen Z)', '25-34 (Young Adults)', '35-49 (Mid-Age)', '50-64 (Mature Adults)', '65+ (Seniors)'],
        '% of Population (2019 Approx)': [39, 12, 18, 15, 10, 4, 2],
        'Estimated 2027 Voters': ['N/A', 'N/A', '~250,000', '~220,000', '~180,000', '~80,000', '~40,000'],
        'Key Needs & Concerns': [
            'Education, nutrition, child protection',
            'Education transition, skills training, youth opportunities',
            'Jobs, digital access, anti-corruption, education loans, climate action',
            'Employment, business support, family health, housing, youth empowerment',
            'Stable income, healthcare, education for children, infrastructure',
            'Pension, healthcare, security, community services',
            'Healthcare, social support, pension reliability, safety'
        ],
        'Campaign Strategy Focus': [
            'Indirect: Family-oriented policies',
            'Civic education, future promise',
            'Digital campaigns (TikTok/Instagram), job creation, innovation',
            'Economic empowerment, family health, anti-corruption',
            'Infrastructure, healthcare access, economic stability',
            'Reliable services, senior programs, security',
            'Healthcare, respect for elders, community care'
        ]
    })
    st.dataframe(age_groups.style.background_gradient(cmap='YlGn').format({'% of Population (2019 Approx)': '{:.0%}'}))

    # Age Distribution Pie
    age_pie = px.pie(age_groups, values='% of Population (2019 Approx)', names='Age Group',
                     title="Population Age Structure (2019 Base)", hole=0.3,
                     color_discrete_sequence=px.colors.qualitative.Pastel)
    st.plotly_chart(age_pie, use_container_width=True)

# Sub-County Section
with st.container():
    st.markdown('<div class="header">Sub-County Overview</div>', unsafe_allow_html=True)

    data = {
        'Sub-County': ['Kisumu Central', 'Kisumu East', 'Kisumu West', 'Muhoroni', 'Nyakach', 'Nyando', 'Seme'],
        '2027 Proj Total': [200402, 254318, 198878, 177353, 172984, 185859, 140011],
        '2022 Registered Voters': [130149, 93177, 82927, 79765, 77934, 80757, 62045],
        'Polling Stations (2022)': [222, 192, 189, 107, 161, 170, 125],
        'Est Voters per Station (2022)': [586, 485, 439, 745, 484, 475, 496],
        'New Voters (Oct 2025 est)': [491, 352, 313, 301, 294, 305, 234],
        'Youth Focus (18-35)': ['High: Tech/jobs', 'Medium: Infra', 'Medium: Health', 'Low: Agri', 'Low: Education', 'Low: Irrigation', 'Medium: Eco-tourism']
    }
    df = pd.DataFrame(data)

    # Apply formatting to numerical columns
    st.dataframe(df.style.background_gradient(cmap='YlGnBu', subset=['2027 Proj Total', '2022 Registered Voters', 'Est Voters per Station (2022)']).format("{:,.0f}", subset=df.select_dtypes(include='number').columns))

    # Improved Heatmap
    st.subheader("Sub-County Key Metrics Heatmap")
    heatmap_melt = df.melt(id_vars='Sub-County', value_vars=['2022 Registered Voters', 'Est Voters per Station (2022)', 'New Voters (Oct 2025 est)'])
    fig_heat = px.density_heatmap(heatmap_melt, x='Sub-County', y='variable', z='value',
                                  title="Heatmap: Voters & New Registrations", color_continuous_scale='Blues')
    st.plotly_chart(fig_heat, use_container_width=True)

    # Expanders for Details
    for sc in df['Sub-County']:
        with st.expander(f"{sc} Details"):
            row = df[df['Sub-County'] == sc].iloc[0]
            cols = st.columns(4)
            cols[0].metric("Population (2027)", f"{row['2027 Proj Total']:,}")
            cols[1].metric("Registered (2022)", f"{row['2022 Registered Voters']:,}")
            cols[2].metric("Stations", row['Polling Stations (2022)'])
            cols[3].metric("Voters/Station", row['Est Voters per Station (2022)'])
            st.info(f"New Voters est.: {row['New Voters (Oct 2025 est)']:,}")
            st.info(f"Youth Strategy: {row['Youth Focus (18-35)']}")

# Strategies Section
with st.container():
    st.markdown('<div class="header">Advanced Campaign Strategies</div>', unsafe_allow_html=True)
    st.markdown("**Targeted by age, gender, and sub-county for maximum turnout.**")

    st.subheader("Age-Specific Strategies")
    st.write("- **18-24 (Gen Z)**: Digital-first (TikTok, Instagram), jobs/tech, anti-corruption")
    st.write("- **25-34**: Economic empowerment, family health, business support")
    st.write("- **35-49**: Infrastructure, healthcare, child education")
    st.write("- **50+**: Reliable services, pension, senior care")

    st.subheader("Gender & Demographic Focus")
    st.write("- Women (51%): Empowerment, health, family issues")
    st.write("- Youth Males: Jobs, innovation, sports")
    st.write("- Rural: Radio/community events")
    st.write("- Urban: Social media/digital ads")

# Message Generator
with st.container():
    st.markdown('<div class="header">Campaign Message Generator</div>', unsafe_allow_html=True)
    issue = st.text_input("Key Issue/Promise")
    tone = st.selectbox("Tone", ["Inspirational", "Urgent", "Community-Focused"])
    if issue:
        msg = f"{'Together we rise!' if tone == 'Inspirational' else 'Time for change!' if tone == 'Urgent' else 'Our community unites'} for {issue} – building a better Kisumu for every family!"
        st.success(msg)

st.markdown("---")
st.caption("Data from KNBS 2019 Census, Kisumu CIDP III 2023-2027, IEBC records. Projections approximate. Compliant with data protection.")

# Full Data Table
st.header("Full Projections & IEBC Data", divider='blue')
# Apply formatting to numerical columns
st.dataframe(df.style.background_gradient(cmap='YlGnBu', subset=df.select_dtypes(include='number').columns).format("{:,.0f}", subset=df.select_dtypes(include='number').columns))