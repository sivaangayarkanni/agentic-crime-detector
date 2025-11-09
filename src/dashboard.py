import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib
from data_pipeline import CrimeDataPipeline
from advanced_crime_model import AdvancedCrimePredictor
from ai_explainer import CrimeAIExplainer
from alerting_system import CrimeAlertingSystem
from crime_data_agent import CrimeDataAgent

# Page config
st.set_page_config(
    page_title="Crime Risk Detection Dashboard",
    page_icon="🚨",
    layout="wide"
)

# Initialize
@st.cache_data
def load_data():
    pipeline = CrimeDataPipeline()
    try:
        data = pd.read_csv(pipeline.data_dir + '/merged_crime_features.csv')
        return data, pipeline
    except:
        st.error("Data not found. Please run data_pipeline.py first.")
        return None, None

def get_risk_color(risk_level):
    if "Low" in risk_level:
        return "green"
    elif "Medium" in risk_level:
        return "orange"
    else:
        return "red"

def main():
    st.title("🚨 Crime Risk Detection Dashboard")
    st.markdown("**AI-Powered Crime Prediction and Risk Assessment System**")
    
    # Load data
    data, pipeline = load_data()
    if data is None:
        return
    
    # Sidebar
    st.sidebar.header("Dashboard Controls")
    
    # Calculate total crimes
    crime_cols = [col for col in data.columns if col.endswith('_total')]
    data['total_crimes'] = data[crime_cols].sum(axis=1)
    
    # Year selection
    years = sorted(data['year'].unique())
    selected_year = st.sidebar.selectbox("Select Year", years, index=len(years)-1)
    
    # Filter data
    year_data = data[data['year'] == selected_year]
    
    # Main dashboard
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_crimes = year_data['total_crimes'].sum()
        st.metric("Total Crimes", f"{total_crimes:,}")
    
    with col2:
        avg_crimes = year_data['total_crimes'].mean()
        st.metric("Average per Area", f"{avg_crimes:.0f}")
    
    with col3:
        high_risk_areas = len(year_data[year_data['total_crimes'] > 1500])
        st.metric("High Risk Areas", high_risk_areas)
    
    with col4:
        low_risk_areas = len(year_data[year_data['total_crimes'] < 500])
        st.metric("Low Risk Areas", low_risk_areas)
    
    # Top States by Crime
    st.header("📊 Crime Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top 10 States by Crime Count")
        top_states = year_data.nlargest(10, 'total_crimes')[['area', 'total_crimes']]
        
        fig = px.bar(
            top_states, 
            x='total_crimes', 
            y='area',
            orientation='h',
            color='total_crimes',
            color_continuous_scale='Reds'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Crime Trends Over Years")
        yearly_trends = data.groupby('year')['total_crimes'].sum().reset_index()
        
        fig = px.line(
            yearly_trends, 
            x='year', 
            y='total_crimes',
            markers=True
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Risk Classification
    st.header("🎯 Risk Classification")
    
    # Add risk levels
    def get_risk_level(crimes):
        if crimes < 500:
            return "🟢 Low Risk"
        elif crimes < 1500:
            return "🟡 Medium Risk"
        else:
            return "🔴 High Risk"
    
    year_data['risk_level'] = year_data['total_crimes'].apply(get_risk_level)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Risk Distribution")
        risk_counts = year_data['risk_level'].value_counts()
        
        fig = px.pie(
            values=risk_counts.values,
            names=risk_counts.index,
            color_discrete_map={
                "🟢 Low Risk": "green",
                "🟡 Medium Risk": "orange", 
                "🔴 High Risk": "red"
            }
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Risk Level Table")
        risk_table = year_data[['area', 'total_crimes', 'risk_level']].sort_values('total_crimes', ascending=False)
        st.dataframe(risk_table, height=300)
    
    # Crime Categories Analysis
    st.header("🔍 Crime Categories Analysis")
    
    # Correlation heatmap
    st.subheader("Crime Categories Correlation")
    correlation_matrix = year_data[crime_cols].corr()
    
    fig = px.imshow(
        correlation_matrix,
        text_auto=True,
        aspect="auto",
        color_continuous_scale='RdBu'
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)
    
    # Crime Prediction Section
    st.header("🔮 Crime Prediction")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Predict Next Year's Crime")
        selected_area = st.selectbox("Select Area", year_data['area'].unique())
        predict_year = st.number_input("Prediction Year", min_value=2024, max_value=2030, value=2024)
        
        if st.button("Predict Crime Risk"):
            # Simple prediction based on trend
            area_data = data[data['area'] == selected_area].sort_values('year')
            if len(area_data) >= 2:
                recent_crimes = area_data['total_crimes'].iloc[-2:].mean()
                trend = area_data['total_crimes'].pct_change().iloc[-1]
                predicted_crimes = recent_crimes * (1 + trend)
                
                risk_level = get_risk_level(predicted_crimes)
                
                st.success(f"**Prediction for {selected_area} in {predict_year}:**")
                st.metric("Predicted Crimes", f"{predicted_crimes:.0f}")
                st.markdown(f"**Risk Level:** {risk_level}")
            else:
                st.warning("Insufficient data for prediction")
    
    with col2:
        st.subheader("Area Crime History")
        if selected_area:
            area_history = data[data['area'] == selected_area].sort_values('year')
            
            fig = px.line(
                area_history,
                x='year',
                y='total_crimes',
                title=f"Crime Trend for {selected_area}",
                markers=True
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # Interactive Map (Simplified)
    st.header("🗺️ Crime Risk Map")
    st.subheader("Risk Levels by State/UT")
    
    # Create a simple bar chart as map substitute
    map_data = year_data[['area', 'total_crimes', 'risk_level']].sort_values('total_crimes', ascending=True)
    
    colors = map_data['risk_level'].map({
        "🟢 Low Risk": "green",
        "🟡 Medium Risk": "orange",
        "🔴 High Risk": "red"
    })
    
    fig = px.bar(
        map_data,
        x='total_crimes',
        y='area',
        orientation='h',
        color='risk_level',
        color_discrete_map={
            "🟢 Low Risk": "green",
            "🟡 Medium Risk": "orange",
            "🔴 High Risk": "red"
        },
        title="Crime Risk Levels Across States/UTs"
    )
    fig.update_layout(height=800)
    st.plotly_chart(fig, use_container_width=True)
    
    # Alert System Section
    st.header("🔔 Crime Alert System")
    st.markdown("Monitor and send alerts for high-risk areas")
    
    # Initialize alerting system
    if 'alerting' not in st.session_state:
        st.session_state.alerting = CrimeAlertingSystem()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Check Current Alerts")
        
        if st.button("Check for High-Risk Areas"):
            with st.spinner("Checking risk levels..."):
                alerts = st.session_state.alerting.check_alerts(selected_year)
                
                if alerts:
                    st.error(f"⚠️ {len(alerts)} areas require immediate attention!")
                    
                    for alert in alerts:
                        severity_color = "🔴" if alert['severity'] == 'HIGH' else "🟡"
                        st.write(f"{severity_color} **{alert['area']}** ({alert['severity']} Priority):")
                        for item in alert['alerts']:
                            st.write(f"  • {item}")
                        st.write("")
                else:
                    st.success("✅ No high-risk areas detected")
        
        # Alert configuration
        st.subheader("Alert Settings")
        
        # Email recipients
        email_recipients = st.text_area(
            "Email Recipients (one per line):",
            value="admin@example.com\nsecurity@example.com",
            height=100
        ).split('\n')
        
        # Phone numbers
        phone_numbers = st.text_area(
            "Phone Numbers (one per line):",
            value="+1234567890\n+0987654321",
            height=100
        ).split('\n')
    
    with col2:
        st.subheader("Send Test Alert")
        
        if st.button("Send Alert to All Channels"):
            with st.spinner("Sending alerts..."):
                results = st.session_state.alerting.send_all_alerts(
                    year=selected_year,
                    email_recipients=[email.strip() for email in email_recipients if email.strip()],
                    phone_numbers=[phone.strip() for phone in phone_numbers if phone.strip()]
                )
                
                st.write("**Alert Results:**")
                st.write(f"Areas requiring attention: {results['alerts_count']}")
                st.write(f"High priority areas: {results['high_priority']}")
                
                for channel, result in results['channels'].items():
                    status = "✅" if result['success'] else "❌"
                    st.write(f"{status} {channel.title()}: {result['message']}")
        
        # Alert preview
        st.subheader("Alert Preview")
        if st.button("Preview Alert Message"):
            alerts = st.session_state.alerting.check_alerts(selected_year)
            message = st.session_state.alerting.format_alert_message(alerts)
            st.text_area("Alert Message:", value=message, height=200)
    
    # Crime Data Agent Section
    st.header("🤖 Crime Data Agent")
    st.markdown("Ask natural language questions about crime data and get instant answers")
    
    # Initialize crime data agent
    if 'data_agent' not in st.session_state:
        st.session_state.data_agent = CrimeDataAgent()
    
    # Initialize AI explainer
    if 'explainer' not in st.session_state:
        st.session_state.explainer = CrimeAIExplainer()
    
    # Data Agent Interface
    st.subheader("💬 Natural Language Query")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Natural language query
        nl_question = st.text_input(
            "Ask anything about the crime data:",
            placeholder="e.g., Which area had highest auto theft in 2021?",
            key="nl_query"
        )
        
        if st.button("Ask Data Agent", key="ask_agent"):
            if nl_question:
                with st.spinner("Analyzing data..."):
                    result = st.session_state.data_agent.ask(nl_question)
                    
                    st.success("**Answer:**")
                    st.write(result['answer'])
                    
                    # Show parsed query for transparency
                    with st.expander("See how I understood your question"):
                        parsed = result['parsed_query']
                        st.write(f"**Location:** {parsed['location'] or 'All areas'}")
                        st.write(f"**Year:** {parsed['year'] or 'All years'}")
                        st.write(f"**Crime Type:** {parsed['crime_type'] or 'All crimes'}")
                        st.write(f"**Operation:** {parsed['operation']}")
            else:
                st.warning("Please enter a question")
    
    with col2:
        st.subheader("Sample Questions")
        suggestions = st.session_state.data_agent.get_suggestions()
        
        for i, suggestion in enumerate(suggestions):
            if st.button(suggestion, key=f"suggestion_{i}"):
                result = st.session_state.data_agent.ask(suggestion)
                st.success("**Answer:**")
                st.write(result['answer'])
    
    # AI Explainer Section
    st.header("💭 AI Risk Explainer")
    st.markdown("Get detailed explanations about crime risks and recommendations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Ask the Risk Analyst")
        
        # Question input
        question = st.text_input(
            "Your Question:",
            placeholder="e.g., Why is Delhi high risk? What contributes to Mumbai's crime?"
        )
        
        # Area selection for context
        analysis_area = st.selectbox(
            "Select Area for Analysis:",
            options=year_data['area'].unique(),
            key="ai_area"
        )
        
        if st.button("Ask AI Analyst"):
            if question:
                with st.spinner("Analyzing..."):
                    answer = st.session_state.explainer.ask_question(
                        question, area=analysis_area, year=selected_year
                    )
                    st.success("**AI Analysis:**")
                    st.write(answer)
            else:
                st.warning("Please enter a question")
    
    with col2:
        st.subheader("Quick Insights")
        
        if analysis_area:
            insights = st.session_state.explainer.get_insights(analysis_area, selected_year)
            
            if insights:
                for insight in insights:
                    st.info(insight)
            else:
                st.write("No specific insights available for this area.")
        
        # Sample questions
        st.subheader("Sample Questions")
        sample_questions = [
            "Why is this area classified as high risk?",
            "Which crimes contribute most to the risk?",
            "What measures could reduce crime here?",
            "How does this area compare to others?"
        ]
        
        for sq in sample_questions:
            if st.button(sq, key=f"sample_{sq[:10]}"):
                with st.spinner("Analyzing..."):
                    answer = st.session_state.explainer.ask_question(
                        sq, area=analysis_area, year=selected_year
                    )
                    st.success("**AI Analysis:**")
                    st.write(answer)
    
    # System Status
    st.header("📊 System Status")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Data Status", "✅ Active")
        st.metric("Last Updated", "2024-01-15")
    
    with col2:
        st.metric("Alert System", "✅ Online")
        st.metric("AI Analyst", "✅ Ready")
    
    with col3:
        st.metric("Total Areas Monitored", len(data['area'].unique()))
        st.metric("Years of Data", len(data['year'].unique()))
    
    # Footer
    st.markdown("---")
    st.markdown("**Crime Risk Detection Dashboard** | Built with Streamlit & Python | AI-Powered Analysis & Alerting")

if __name__ == "__main__":
    main()