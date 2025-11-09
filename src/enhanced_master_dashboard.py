import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from anomaly_detector import CrimeAnomalyDetector
from pattern_recognition import CrimePatternRecognizer
from prevention_ai import CrimePreventionAI
from enhanced_agentic_ai import EnhancedAgenticAI
from social_sentiment import CrimeSentimentAnalyzer
from crime_simulator import CrimeSimulator
from hotspot_geolocation import CrimeHotspotGeolocator

# Page config with custom styling
st.set_page_config(
    page_title="Crime Intelligence Dashboard",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern design
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        border-left: 4px solid #2a5298;
        margin-bottom: 1rem;
        color: #2c3e50;
    }
    
    .metric-card h3 {
        color: #2c3e50;
        font-size: 2rem;
        font-weight: bold;
        margin: 0;
    }
    
    .metric-card p {
        color: #5a6c7d;
        margin: 0.5rem 0 0 0;
        font-size: 0.9rem;
    }
    
    .feature-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .alert-critical {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
    
    .alert-success {
        background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #2c3e50 0%, #34495e 100%);
    }
    
    .stSelectbox > div > div {
        background-color: #f8f9fa;
        border-radius: 8px;
        color: #2c3e50;
    }
    
    .stSelectbox label {
        color: #2c3e50 !important;
        font-weight: 600;
    }
    
    .stSelectbox > div > div > div {
        color: #2c3e50 !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .section-header {
        color: #2c3e50;
        font-size: 1.5rem;
        font-weight: 600;
        margin: 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e9ecef;
    }
    
    .stMarkdown h3 {
        color: #2c3e50 !important;
    }
    
    .stMarkdown h4 {
        color: #2c3e50 !important;
    }
    
    .stText {
        color: #2c3e50 !important;
    }
</style>
""", unsafe_allow_html=True)

# Currency conversion (1 USD = 83 INR approximately)
USD_TO_INR = 83

def format_inr(amount_usd):
    """Convert USD to INR and format"""
    inr_amount = amount_usd * USD_TO_INR
    if inr_amount >= 10000000:  # 1 crore
        return f"₹{inr_amount/10000000:.1f} Cr"
    elif inr_amount >= 100000:  # 1 lakh
        return f"₹{inr_amount/100000:.1f} L"
    else:
        return f"₹{inr_amount:,.0f}"

def main():
    # Modern header
    st.markdown("""
    <div class="main-header">
        <h1>🚨 Crime Intelligence Dashboard</h1>
        <p>AI-Powered Crime Prevention & Analysis System for India</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize all systems
    if 'anomaly_detector' not in st.session_state:
        st.session_state.anomaly_detector = CrimeAnomalyDetector()
        st.session_state.pattern_recognizer = CrimePatternRecognizer()
        st.session_state.prevention_ai = CrimePreventionAI()
        st.session_state.agentic_ai = EnhancedAgenticAI()
        st.session_state.sentiment_analyzer = CrimeSentimentAnalyzer()
        st.session_state.simulator = CrimeSimulator()
        st.session_state.geolocator = CrimeHotspotGeolocator()
    
    # Modern sidebar
    with st.sidebar:
        st.markdown('<div style="color: #2c3e50; font-weight: 600; font-size: 1.2rem; margin-bottom: 1rem;">🎛️ Control Panel</div>', unsafe_allow_html=True)
        feature = st.selectbox("Select Feature", [
            "🏠 Dashboard Overview",
            "🔍 Anomaly Detection",
            "🎯 Pattern Recognition", 
            "🧠 AI Prevention",
            "🤖 Agentic AI",
            "📱 Social Sentiment",
            "🎮 Crime Simulator",
            "🗺️ Hotspot Mapping"
        ])
        
        st.markdown("---")
        st.markdown('<div style="color: #2c3e50; font-weight: 600; font-size: 1.2rem; margin-bottom: 1rem;">📊 System Status</div>', unsafe_allow_html=True)
        st.success("✅ All Systems Online")
        st.info("🔄 Real-time Monitoring")
        st.warning("⚡ Advanced AI Active")
    
    if feature == "🏠 Dashboard Overview":
        st.markdown('<div class="section-header">📊 System Overview</div>', unsafe_allow_html=True)
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("""
            <div class="metric-card">
                <h3 style="color: #2c3e50; font-size: 2rem; margin: 0;">35</h3>
                <p style="color: #5a6c7d; margin: 0.5rem 0 0 0;">Anomalies Detected</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="metric-card">
                <h3 style="color: #2c3e50; font-size: 2rem; margin: 0;">28</h3>
                <p style="color: #5a6c7d; margin: 0.5rem 0 0 0;">Future Predictions</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="metric-card">
                <h3 style="color: #2c3e50; font-size: 2rem; margin: 0;">5</h3>
                <p style="color: #5a6c7d; margin: 0.5rem 0 0 0;">Crime Patterns</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown("""
            <div class="metric-card">
                <h3 style="color: #2c3e50; font-size: 2rem; margin: 0;">19</h3>
                <p style="color: #5a6c7d; margin: 0.5rem 0 0 0;">Data Sources</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Feature showcase
        st.markdown('<div class="section-header">🚀 Advanced Features</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="feature-card">
                <h4>🤖 Agentic AI</h4>
                <p>Autonomous decision-making with self-learning capabilities</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="feature-card">
                <h4>🗺️ Hotspot Mapping</h4>
                <p>Real-time geographic analysis with interactive maps</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="feature-card">
                <h4>🎮 Crime Simulation</h4>
                <p>What-if analysis with budget optimization in ₹</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="feature-card">
                <h4>📱 Social Intelligence</h4>
                <p>Sentiment analysis from social media platforms</p>
            </div>
            """, unsafe_allow_html=True)
    
    elif feature == "🔍 Anomaly Detection":
        st.markdown('<div class="section-header">🔍 Real-time Crime Anomaly Detection</div>', unsafe_allow_html=True)
        
        if st.button("🔍 Detect Anomalies", key="detect_anomalies"):
            with st.spinner("🔄 Analyzing crime patterns..."):
                insights = st.session_state.anomaly_detector.get_anomaly_insights()
                
                if insights:
                    st.markdown(f"""
                    <div class="alert-critical">
                        <h4>⚠️ {len(insights)} Anomalies Detected!</h4>
                        <p>Immediate attention required for unusual crime patterns</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    for insight in insights[:5]:  # Show top 5
                        severity_icon = "🔴" if insight['severity'] == 'HIGH' else "🟡"
                        st.write(f"{severity_icon} **{insight['area']}** ({insight['year']}): Unusual {insight['anomaly_type']} activity")
                else:
                    st.markdown("""
                    <div class="alert-success">
                        <h4>✅ No Anomalies Detected</h4>
                        <p>All crime patterns within normal parameters</p>
                    </div>
                    """, unsafe_allow_html=True)
    
    elif feature == "🎮 Crime Simulator":
        st.markdown('<div class="section-header">🎮 Interactive Crime Simulation & Budget Optimization</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🎯 Intervention Simulation")
            
            sim_area = st.selectbox("Select Area", ["Delhi", "Mumbai", "Bangalore", "Chennai"])
            intervention = st.selectbox("Intervention Type", [
                "increased_police", "cctv_installation", 
                "community_programs", "economic_development"
            ])
            intensity = st.slider("Intervention Intensity", 0.1, 1.0, 0.5)
            
            if st.button("🚀 Run Simulation"):
                with st.spinner("🔄 AI simulating intervention..."):
                    impact = st.session_state.simulator.simulate_intervention_impact(sim_area, intervention, intensity)
                    
                    # Display results with INR
                    st.markdown("#### 📊 Simulation Results")
                    
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.metric("Crime Reduction", f"{impact['reduction_percentage']:.1f}%")
                        st.metric("Implementation Time", impact['implementation_time'])
                    
                    with col_b:
                        st.metric("Cost (INR)", format_inr(impact['cost_estimate']))
                        st.metric("ROI", "High" if impact['reduction_percentage'] > 15 else "Medium")
        
        with col2:
            st.markdown("#### 💰 Budget Optimization (INR)")
            
            # Budget in INR
            budget_inr = st.number_input(
                "Available Budget (₹)", 
                min_value=500000, 
                max_value=50000000, 
                value=2500000,  # 25 lakh default
                step=100000,
                format="%d"
            )
            
            budget_usd = budget_inr / USD_TO_INR  # Convert to USD for internal calculations
            
            st.write(f"**Budget:** {format_inr(budget_usd)}")
            
            if st.button("🎯 Optimize Strategy"):
                with st.spinner("🤖 AI optimizing intervention mix..."):
                    optimal = st.session_state.simulator.optimize_intervention_mix(sim_area, budget_usd)
                    
                    if optimal:
                        st.markdown("#### 🏆 Optimal Strategy")
                        
                        st.metric("Expected Reduction", f"{optimal['expected_reduction']:.1f}%")
                        st.metric("Total Cost", format_inr(optimal['total_cost']))
                        
                        st.markdown("**Intervention Mix:**")
                        for intervention, intensity in optimal['interventions'].items():
                            if intensity > 0:
                                st.write(f"• {intervention.replace('_', ' ').title()}: {intensity*100:.0f}%")
    
    elif feature == "🤖 Agentic AI":
        st.markdown('<div class="section-header">🤖 Autonomous Agentic Crime Prevention AI</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🧠 Autonomous Threat Assessment")
            
            agentic_area = st.selectbox("Select Area", ["Delhi", "Mumbai", "Bangalore", "Chennai"])
            
            if st.button("🤖 Run AI Assessment"):
                with st.spinner("🧠 AI Agent analyzing threats..."):
                    assessment = st.session_state.agentic_ai.autonomous_threat_assessment(agentic_area, 2021)
                    
                    # Modern threat display
                    threat_colors = {
                        'CRITICAL': '#ff4757',
                        'HIGH': '#ff6348', 
                        'MEDIUM': '#ffa502',
                        'LOW': '#2ed573'
                    }
                    
                    threat_color = threat_colors.get(assessment['threat_level'], '#747d8c')
                    
                    st.markdown(f"""
                    <div style="background: {threat_color}; padding: 1rem; border-radius: 10px; color: white; margin: 1rem 0;">
                        <h4>Threat Level: {assessment['threat_level']}</h4>
                        <p>AI Confidence: {assessment['confidence']:.1%}</p>
                        <p>Urgency: {assessment['urgency']}</p>
                    </div>
                    """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("#### 💡 Intelligent Strategy Selection")
            
            # Budget in INR for agentic AI
            ai_budget_inr = st.number_input(
                "AI Budget (₹)", 
                min_value=1000000, 
                max_value=10000000, 
                value=5000000,
                step=500000
            )
            
            ai_budget_usd = ai_budget_inr / USD_TO_INR
            timeline = st.slider("Timeline (days)", 30, 180, 90)
            
            if st.button("🚀 Generate AI Strategy"):
                with st.spinner("🤖 AI selecting optimal strategies..."):
                    assessment = st.session_state.agentic_ai.autonomous_threat_assessment(agentic_area, 2021)
                    strategy_plan = st.session_state.agentic_ai.intelligent_strategy_selection(assessment, ai_budget_usd, timeline)
                    
                    st.markdown("#### 🎯 AI-Generated Strategy")
                    
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.metric("Strategies Selected", len(strategy_plan['strategies']))
                        st.metric("Expected Impact", f"{strategy_plan['expected_impact']:.1%}")
                    
                    with col_b:
                        st.metric("Total Cost", format_inr(strategy_plan['total_cost']))
                        st.metric("Budget Utilization", f"{(strategy_plan['total_cost']/ai_budget_usd)*100:.1f}%")
    
    elif feature == "🗺️ Hotspot Mapping":
        st.markdown('<div class="section-header">🗺️ Crime Hotspot Detection & Geographic Intelligence</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📍 Hotspot Detection")
            
            hotspot_year = st.selectbox("Analysis Year", [2018, 2019, 2020, 2021], index=3)
            crime_threshold = st.slider("Crime Threshold", 500, 3000, 1000)
            
            if st.button("🔍 Detect Hotspots"):
                with st.spinner("🗺️ Analyzing geographic patterns..."):
                    hotspots = st.session_state.geolocator.detect_crime_hotspots(hotspot_year, crime_threshold)
                    
                    if not hotspots.empty:
                        st.markdown(f"""
                        <div class="alert-success">
                            <h4>📍 {len(hotspots)} Hotspots Detected</h4>
                            <p>Geographic analysis completed successfully</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Modern hotspots display
                        for _, hotspot in hotspots.head(5).iterrows():
                            intensity_colors = {
                                'Critical': '#ff4757',
                                'High': '#ff6348',
                                'Medium': '#ffa502',
                                'Low': '#2ed573'
                            }
                            
                            color = intensity_colors.get(hotspot['intensity'], '#747d8c')
                            
                            st.markdown(f"""
                            <div style="background: {color}; padding: 0.8rem; border-radius: 8px; color: white; margin: 0.5rem 0;">
                                <strong>{hotspot['area']}</strong> - {hotspot['total_crimes']:,} crimes ({hotspot['intensity']})
                            </div>
                            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("#### 🔮 Future Predictions")
            
            prediction_year = st.number_input("Prediction Year", 2024, 2030, 2025)
            
            if st.button("🔮 Predict Future Hotspots"):
                with st.spinner("🤖 AI predicting future patterns..."):
                    predictions = st.session_state.geolocator.predict_future_hotspots(prediction_year)
                    
                    if not predictions.empty:
                        st.markdown(f"""
                        <div class="alert-success">
                            <h4>🔮 {len(predictions)} Predictions Generated</h4>
                            <p>Future hotspot analysis for {prediction_year}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Top predictions chart
                        top_predictions = predictions.head(5)
                        
                        fig = px.bar(
                            top_predictions, 
                            x='area', 
                            y='predicted_crimes',
                            color='trend',
                            title=f"Top Predicted Hotspots for {prediction_year}",
                            color_discrete_map={'Increasing': '#ff6b6b', 'Decreasing': '#51cf66'}
                        )
                        fig.update_layout(
                            plot_bgcolor='rgba(0,0,0,0)',
                            paper_bgcolor='rgba(0,0,0,0)',
                            font=dict(color='#2c3e50')
                        )
                        st.plotly_chart(fig, use_container_width=True)
    
    elif feature == "🎯 Pattern Recognition":
        st.markdown('<div class="section-header">🎯 Crime Pattern Recognition & Hotspot Prediction</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🔍 Crime Patterns")
            if st.button("🎯 Identify Patterns"):
                with st.spinner("🔄 Analyzing crime patterns..."):
                    patterns = st.session_state.pattern_recognizer.identify_crime_patterns()
                    
                    for pattern_id, pattern in patterns.items():
                        risk_color = "#ff4757" if pattern['risk_level'] == 'HIGH' else "#ffa502"
                        st.markdown(f"""
                        <div style="background: {risk_color}; padding: 0.8rem; border-radius: 8px; color: white; margin: 0.5rem 0;">
                            <strong>{pattern['name']}</strong>: {pattern['dominant_crime']} dominant<br>
                            Areas: {', '.join(pattern['areas'][:3])}...
                        </div>
                        """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("#### 🔥 Crime Hotspots")
            if st.button("🔥 Predict Hotspots"):
                with st.spinner("🔄 Predicting hotspots..."):
                    hotspots = st.session_state.pattern_recognizer.predict_crime_hotspots()
                    
                    if not hotspots.empty:
                        fig = px.bar(hotspots.head(10), x='crime_density', y='area', orientation='h',
                                   title="Top Crime Hotspots")
                        fig.update_layout(font=dict(color='#2c3e50'))
                        st.plotly_chart(fig, use_container_width=True)
    
    elif feature == "🧠 AI Prevention":
        st.markdown('<div class="section-header">🧠 AI-Powered Crime Prevention Recommendations</div>', unsafe_allow_html=True)
        
        area = st.selectbox("Select Area for Prevention Analysis", ["Delhi", "Mumbai", "Bangalore", "Chennai"])
        
        if st.button("🧠 Generate Prevention Plan"):
            with st.spinner("🤖 AI generating prevention strategies..."):
                plan = st.session_state.prevention_ai.generate_prevention_plan(area, 2021)
                
                st.markdown(f"#### 📋 Prevention Plan for {area}")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**Priority Actions:**")
                    if 'priority_actions' in plan:
                        for action in plan['priority_actions']:
                            st.write(f"• {action}")
                    else:
                        st.write("No specific actions available")
                
                with col2:
                    st.markdown("**Resource Allocation:**")
                    if 'resource_allocation' in plan:
                        for category, level in plan['resource_allocation'].items():
                            color = "🔴" if level == 'HIGH' else "🟡"
                            st.write(f"{color} {category.replace('_', ' ').title()}: {level}")
                    else:
                        st.write("Resource allocation data not available")
                
                if 'priority_actions' in plan:
                    impact = st.session_state.prevention_ai.calculate_prevention_impact(area, plan['priority_actions'])
                    st.success(f"Expected Crime Reduction: {impact['estimated_crime_reduction']}")
                else:
                    st.info("Impact calculation not available for this area")
    
    elif feature == "📱 Social Sentiment":
        st.markdown('<div class="section-header">📱 Social Media Crime Sentiment Analysis</div>', unsafe_allow_html=True)
        
        areas = ['Delhi', 'Mumbai', 'Bangalore', 'Chennai']
        
        if st.button("📱 Analyze Social Sentiment"):
            with st.spinner("🔄 Analyzing social media sentiment..."):
                report = st.session_state.sentiment_analyzer.generate_sentiment_report(areas)
                
                sentiment_data = []
                for area, data in report.items():
                    sentiment_data.append({
                        'Area': area,
                        'Sentiment': data['sentiment_score'],
                        'Negative Posts': data['negative_posts'],
                        'Total Posts': data['total_posts']
                    })
                
                df = pd.DataFrame(sentiment_data)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    fig = px.bar(df, x='Area', y='Negative Posts', color='Sentiment',
                               title="Social Media Sentiment Analysis")
                    fig.update_layout(font=dict(color='#2c3e50'))
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    for area, data in report.items():
                        concern_colors = {
                            'HIGH_CONCERN': '#ff4757',
                            'MODERATE_CONCERN': '#ffa502',
                            'LOW_CONCERN': '#2ed573'
                        }
                        color = concern_colors.get(data['sentiment_score'], '#747d8c')
                        
                        st.markdown(f"""
                        <div style="background: {color}; padding: 0.8rem; border-radius: 8px; color: white; margin: 0.5rem 0;">
                            <strong>{area}</strong>: {data['sentiment_score']}
                        </div>
                        """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%); border-radius: 10px; color: white; margin-top: 2rem;">
        <h4>🚨 Crime Intelligence Dashboard</h4>
        <p>AI-Powered Crime Prevention System for India | Built with Advanced Machine Learning</p>
        <p>💰 Budget Optimization in ₹ | 🗺️ Geographic Intelligence | 🤖 Autonomous AI</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()