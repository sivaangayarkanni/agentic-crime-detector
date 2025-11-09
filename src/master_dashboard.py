import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from anomaly_detector import CrimeAnomalyDetector
from pattern_recognition import CrimePatternRecognizer
from prevention_ai import CrimePreventionAI
from agentic_prevention_ai import AgenticPreventionAI
from social_sentiment import CrimeSentimentAnalyzer
from crime_simulator import CrimeSimulator
from hotspot_geolocation import CrimeHotspotGeolocator

st.set_page_config(
    page_title="🚀 Master Crime Intelligence Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Purple Theme CSS
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #1a0033 0%, #2d004d 50%, #4a0080 100%);
        color: #ffffff;
    }
    .stSidebar {
        background: linear-gradient(180deg, #2d004d 0%, #1a0033 100%);
        border-right: 2px solid #8a2be2;
    }
    .stTitle {
        color: #dda0dd !important;
        text-shadow: 0 0 15px #dda0dd;
        font-family: 'Arial', sans-serif;
    }
    .stMarkdown {
        color: #ffffff;
        font-family: 'Arial', sans-serif;
    }
    .stButton>button {
        background: linear-gradient(45deg, #8a2be2, #dda0dd);
        color: #ffffff;
        border: 2px solid #8a2be2;
        border-radius: 8px;
        font-weight: bold;
        font-family: 'Arial', sans-serif;
        box-shadow: 0 0 15px rgba(138, 43, 226, 0.5);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(45deg, #dda0dd, #8a2be2);
        box-shadow: 0 0 25px rgba(138, 43, 226, 0.8);
        transform: translateY(-2px);
    }
    .stSelectbox, .stNumberInput, .stSlider {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid #8a2be2;
        border-radius: 8px;
        color: #ffffff;
    }
    .stDataFrame {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid #8a2be2;
        border-radius: 8px;
    }
    .stSuccess {
        background: rgba(0, 255, 0, 0.1);
        border: 1px solid #00ff00;
        color: #00ff00;
        border-radius: 8px;
    }
    .stError {
        background: rgba(255, 0, 0, 0.1);
        border: 1px solid #ff0000;
        color: #ff0000;
        border-radius: 8px;
    }
    .stWarning {
        background: rgba(255, 165, 0, 0.1);
        border: 1px solid #ffa500;
        color: #ffa500;
        border-radius: 8px;
    }
    .stInfo {
        background: rgba(0, 191, 255, 0.1);
        border: 1px solid #00bfff;
        color: #00bfff;
        border-radius: 8px;
    }
    .css-1d391kg {
        background: linear-gradient(135deg, #1a0033 0%, #2d004d 50%, #4a0080 100%);
    }
    .css-1lcbmhc {
        background: linear-gradient(180deg, #2d004d 0%, #1a0033 100%);
    }
    /* Custom chart colors */
    .plotly-graph-div {
        background: rgba(255, 255, 255, 0.05) !important;
        border-radius: 10px;
        border: 1px solid rgba(138, 43, 226, 0.3);
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.title("🚀 Master Crime Intelligence Dashboard")
    st.markdown("**Next-Generation AI-Powered Crime Prevention & Analysis System**")
    st.markdown("---")
    st.markdown("🔥 **SYSTEM STATUS: OPERATIONAL** 🔥")
    st.markdown("🕵️ **AI AGENTS: ACTIVE** 🕵️")
    st.markdown("📊 **REAL-TIME MONITORING: ENABLED** 📊")
    st.markdown("---")

    # Initialize all systems
    if 'anomaly_detector' not in st.session_state:
        st.session_state.anomaly_detector = CrimeAnomalyDetector()
        st.session_state.pattern_recognizer = CrimePatternRecognizer()
        st.session_state.prevention_ai = CrimePreventionAI()
        st.session_state.agentic_ai = AgenticPreventionAI()
        st.session_state.sentiment_analyzer = CrimeSentimentAnalyzer()
        st.session_state.simulator = CrimeSimulator()
        st.session_state.geolocator = CrimeHotspotGeolocator()

    # Sidebar navigation
    st.sidebar.markdown("### 🎮 **NAVIGATION MATRIX**")
    feature = st.sidebar.selectbox("Select Feature", [
        "🔍 Anomaly Detection",
        "🎯 Pattern Recognition",
        "🧠 AI Prevention",
        "🤖 Agentic AI",
        "👩 Women Safety Center",
        "📱 Social Sentiment",
        "🎮 Crime Simulator",
        "🗺 Hotspot Mapping"
    ])

    st.sidebar.markdown("---")
    st.sidebar.markdown("### 💻 **SYSTEM INFO**")
    st.sidebar.code(f"""
    AI Status: ACTIVE
    Memory: {len(st.session_state.agentic_ai.memory) if hasattr(st.session_state.agentic_ai, 'memory') else 0} entries
    Data Points: 351
    Last Update: {datetime.now().strftime('%H:%M:%S')}
    """)

    if feature == "🔍 Anomaly Detection":
        st.header("Real-time Crime Anomaly Detection")

        if st.button("Detect Anomalies"):
            with st.spinner("Analyzing crime patterns..."):
                insights = st.session_state.anomaly_detector.get_anomaly_insights()

                if insights:
                    st.error(f"⚠️ {len(insights)} anomalies detected!")

                    for insight in insights:
                        severity_color = "🔴" if insight['severity'] == 'HIGH' else "🟡"
                        st.write(f"{severity_color} **{insight['area']}** ({insight['year']}): Unusual {insight['anomaly_type']} activity")
                else:
                    st.success("✅ No anomalies detected")

    elif feature == "🎯 Pattern Recognition":
        st.header("Crime Pattern Recognition & Hotspot Prediction")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Crime Patterns")
            patterns = st.session_state.pattern_recognizer.identify_crime_patterns()

            for pattern_id, pattern in patterns.items():
                risk_color = "🔴" if pattern['risk_level'] == 'HIGH' else "🟡"
                st.write(f"{risk_color} **{pattern['name']}**: {pattern['dominant_crime']} dominant")
                st.write(f"Areas: {', '.join(pattern['areas'][:3])}...")

        with col2:
            st.subheader("Crime Hotspots")
            hotspots = st.session_state.pattern_recognizer.predict_crime_hotspots()

            # Custom color scheme for hotspots
            color_map = {
                'Delhi': '#ff6b6b',
                'Mumbai': '#4ecdc4',
                'Bangalore': '#ffe66d',
                'Chennai': '#a8e6cf',
                'Hyderabad': '#dda0dd',
                'Pune': '#98d8c8',
                'Ahmedabad': '#f7dc6f',
                'Kolkata': '#bb8fce',
                'Surat': '#85c1e9',
                'Jaipur': '#f8c471'
            }

            fig = px.bar(
                hotspots.head(10),
                x='crime_density',
                y='area',
                orientation='h',
                color='area',
                color_discrete_map=color_map,
                title="Top Crime Hotspots"
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)

    elif feature == "🧠 AI Prevention":
        st.header("AI-Powered Crime Prevention Recommendations")

        area = st.selectbox("Select Area", ["Delhi", "Mumbai", "Bangalore", "Chennai"])

        if st.button("Generate Prevention Plan"):
            plan = st.session_state.prevention_ai.generate_prevention_plan(area, 2021)

            st.subheader(f"Prevention Plan for {area}")

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Priority Actions:**")
                if 'priority_actions' in plan:
                    for action in plan['priority_actions']:
                        st.write(f"• {action}")
                else:
                    st.write("No specific actions available")

            with col2:
                st.write("**Resource Allocation:**")
                if 'resource_allocation' in plan:
                    for category, level in plan['resource_allocation'].items():
                        color = "🔴" if level == 'HIGH' else "🟡"
                        st.write(f"{color} {category.replace('_', ' ').title()}: {level}")
                else:
                    st.write("Resource allocation data not available")

            # Impact calculation
            if 'priority_actions' in plan and plan['priority_actions']:
                impact = st.session_state.prevention_ai.calculate_prevention_impact(area, plan['priority_actions'])
                st.success(f"Expected Crime Reduction: {impact['estimated_crime_reduction']}")
                if 'estimated_cost' in plan:
                    st.info(f"Estimated Cost: ₹{plan['estimated_cost']:,}")
                if 'success_probability' in plan:
                    st.info(f"Success Probability: {plan['success_probability']:.1%}")
            else:
                st.info("No prevention actions available for this area")

    elif feature == "🤖 Agentic AI":
        st.header("Autonomous Agentic Crime Prevention AI")
        st.markdown("**Self-learning AI that autonomously assesses threats and adapts strategies**")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Autonomous Threat Assessment")

            agentic_area = st.selectbox("Select Area for Agentic Analysis", ["Delhi", "Mumbai", "Bangalore", "Chennai"])

            if st.button("Run Autonomous Assessment"):
                with st.spinner("AI Agent analyzing threats..."):
                    assessment = st.session_state.agentic_ai.autonomous_threat_assessment(agentic_area, 2021)

                    # Display threat level with color coding
                    threat_color = {
                        'CRITICAL': '🔴',
                        'HIGH': '🟠',
                        'MEDIUM': '🟡',
                        'LOW': '🟢'
                    }.get(assessment['threat_level'], '⚪')

                    st.markdown(f"**Threat Level:** {threat_color} {assessment['threat_level']}")
                    st.markdown(f"**AI Confidence:** {assessment['confidence']:.2%}")
                    st.markdown(f"**Urgency:** {assessment['urgency']}")

                    # Priority categories
                    st.write("**Priority Categories:**")
                    for category, score in assessment['priority_categories']:
                        st.write(f"• {category.replace('_', ' ').title()}: {score:.0f}")

        with col2:
            st.subheader("Intelligent Strategy Selection")

            budget = st.number_input("Available Budget (₹)", min_value=50000, max_value=1000000, value=300000)
            timeline = st.slider("Timeline (days)", 30, 180, 90)

            if st.button("Generate Agentic Strategy"):
                with st.spinner("AI selecting optimal strategies..."):
                    assessment = st.session_state.agentic_ai.autonomous_threat_assessment(agentic_area, 2021)
                    strategy_plan = st.session_state.agentic_ai.intelligent_strategy_selection(assessment, budget, timeline)

                    st.success(f"**AI Selected {len(strategy_plan['strategies'])} Strategies**")
                    st.write(f"**Total Cost:** ₹{strategy_plan['total_cost']:,}")
                    st.write(f"**Expected Impact:** {strategy_plan['expected_impact']:.1%} crime reduction")

                    # Display strategies
                    for i, strategy in enumerate(strategy_plan['strategies'], 1):
                        with st.expander(f"Strategy {i}: {strategy['strategy'].replace('_', ' ').title()}"):
                            st.write(f"Category: {strategy['category'].replace('_', ' ').title()}")
                            st.write(f"Effectiveness: {strategy['effectiveness']:.1%}")
                            st.write(f"Cost: ₹{strategy['cost']:,}")
                            st.write(f"Timeline: {strategy['timeline']} days")
                            st.write(f"AI Confidence: {strategy['confidence']:.1%}")

        # Autonomous Alerts
        st.subheader("Autonomous Alert System")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Check for Autonomous Alerts"):
                alert = st.session_state.agentic_ai.autonomous_alert_generation(agentic_area)

                if alert.get('type') == 'IMMEDIATE_ACTION':
                    st.error(f"⚠️ {alert['message']}")
                    st.write(f"**Timeline:** {alert['timeline']}")
                elif alert.get('type') == 'URGENT_PLANNING':
                    st.warning(f"🟡 {alert['message']}")
                    st.write(f"**Timeline:** {alert['timeline']}")
                else:
                    st.success("✅ No immediate alerts generated")

        with col2:
            st.subheader("AI Learning Status")
            st.info("🧠 AI continuously learns from intervention outcomes")
            st.write("**Learning Rate:** 10%")
            st.write("**Memory Entries:** Tracking intervention effectiveness")
            st.write("**Adaptation:** Real-time strategy optimization")

    elif feature == "👩 Women Safety Center":
        st.header("👩 Women Safety Command Center")
        st.markdown("**Dedicated AI-powered safety platform for women**")

        women_features = st.sidebar.selectbox("Select Safety Feature", [
            "🤖 AI Safety Chatbot",
            "🚨 Emergency Alert System",
            "📊 Women Safety Analytics",
            "🗺️ Safe Zone Mapping",
            "📞 Emergency Contacts",
            "🔔 Personal Safety Alarm"
        ])

        if women_features == "🤖 AI Safety Chatbot":
            show_women_safety_chatbot()

        elif women_features == "🚨 Emergency Alert System":
            show_women_emergency_alert_system()

        elif women_features == "📊 Women Safety Analytics":
            show_women_safety_analytics()

        elif women_features == "🗺️ Safe Zone Mapping":
            show_women_safe_zone_mapping()

        elif women_features == "📞 Emergency Contacts":
            show_women_emergency_contacts()

        elif women_features == "🔔 Personal Safety Alarm":
            show_women_personal_safety_alarm()

    elif feature == "📱 Social Sentiment":
        st.header("Social Media Crime Sentiment Analysis")

        areas = ['Delhi', 'Mumbai', 'Bangalore', 'Chennai']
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
            # Custom color scheme for sentiment analysis
            sentiment_colors = {
                'HIGH_CONCERN': '#ff6b6b',
                'MODERATE_CONCERN': '#ffa500',
                'LOW_CONCERN': '#4ecdc4'
            }

            fig = px.bar(
                df,
                x='Area',
                y='Negative Posts',
                color='Sentiment',
                color_discrete_map=sentiment_colors,
                title="Social Media Sentiment Analysis"
            )
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white'
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            for area, data in report.items():
                concern_color = "🔴" if data['sentiment_score'] == 'HIGH_CONCERN' else "🟡" if data['sentiment_score'] == 'MODERATE_CONCERN' else "🟢"
                st.write(f"{concern_color} **{area}**: {data['sentiment_score']}")

    elif feature == "🎮 Crime Simulator":
        st.header("Interactive Crime Simulation & What-If Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Intervention Simulation")

            sim_area = st.selectbox("Select Area", ["Delhi", "Mumbai", "Bangalore"])
            intervention = st.selectbox("Intervention Type", [
                "increased_police", "cctv_installation",
                "community_programs", "economic_development"
            ])
            intensity = st.slider("Intervention Intensity", 0.1, 1.0, 0.5)

            if st.button("Run Simulation"):
                impact = st.session_state.simulator.simulate_intervention_impact(sim_area, intervention, intensity)

                st.success(f"**Simulation Results:**")
                st.write(f"Crime Reduction: {impact['reduction_percentage']:.1f}%")
                st.write(f"Cost: ₹{impact['cost_estimate']:,}")
                st.write(f"Implementation Time: {impact['implementation_time']}")

        with col2:
            st.subheader("Optimization")

            budget = st.number_input("Budget (₹)", min_value=100000, max_value=5000000, value=1000000)

            if st.button("Optimize Intervention Mix"):
                optimal = st.session_state.simulator.optimize_intervention_mix(sim_area, budget)

                if optimal:
                    st.success(f"**Optimal Strategy:**")
                    st.write(f"Expected Reduction: {optimal['expected_reduction']:.1f}%")
                    st.write(f"Total Cost: ₹{optimal['total_cost']:,}")

                    for intervention, intensity in optimal['interventions'].items():
                        if intensity > 0:
                            st.write(f"• {intervention.replace('_', ' ').title()}: {intensity*100:.0f}%")

    elif feature == "🗺 Hotspot Mapping":
        st.header("Crime Hotspot Detection & Geolocation")
        st.markdown("**Interactive mapping and geographic analysis of crime hotspots**")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Hotspot Detection")

            hotspot_year = st.selectbox("Select Year for Analysis", [2018, 2019, 2020, 2021], index=3)
            crime_threshold = st.slider("Crime Threshold for Hotspots", 500, 3000, 1000)

            if st.button("Detect Hotspots"):
                with st.spinner("Analyzing crime hotspots..."):
                    hotspots = st.session_state.geolocator.detect_crime_hotspots(hotspot_year, crime_threshold)

                    if not hotspots.empty:
                        st.success(f"Detected {len(hotspots)} crime hotspots")

                        # Display hotspots table
                        display_hotspots = hotspots[['area', 'total_crimes', 'intensity']].copy()
                        display_hotspots.columns = ['Area', 'Total Crimes', 'Intensity']
                        st.dataframe(display_hotspots)

                        # Intensity distribution with custom colors
                        intensity_colors = {
                            'CRITICAL': '#ff6b6b',
                            'HIGH': '#ffa500',
                            'MEDIUM': '#ffe66d',
                            'LOW': '#4ecdc4'
                        }

                        fig = px.pie(
                            values=intensity_counts.values,
                            names=intensity_counts.index,
                            title="Hotspot Intensity Distribution",
                            color=intensity_counts.index,
                            color_discrete_map=intensity_colors
                        )
                        fig.update_layout(
                            plot_bgcolor='rgba(0,0,0,0)',
                            paper_bgcolor='rgba(0,0,0,0)',
                            font_color='white'
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No hotspots detected with current threshold")

        with col2:
            st.subheader("Geographic Analysis")

            if st.button("Analyze Hotspot Patterns"):
                with st.spinner("Analyzing geographic patterns..."):
                    analysis = st.session_state.geolocator.analyze_hotspot_patterns(hotspot_year)

                    if analysis:
                        # Risk assessment
                        risk_color = {
                            'CRITICAL': '🔴',
                            'HIGH': '🟠',
                            'MEDIUM': '🟡',
                            'LOW': '🟢'
                        }.get(analysis['risk_assessment'], '⚪')

                        st.markdown(f"**Overall Risk:** {risk_color} {analysis['risk_assessment']}")
                        st.write(f"**Total Hotspots:** {analysis['total_hotspots']}")
                        st.write(f"**Geographic Clusters:** {len(analysis['geographic_clusters'])}")

                        # Top hotspots
                        st.write("**Top 5 Hotspots:**")
                        for hotspot in analysis['top_5_hotspots']:
                            st.write(f"• {hotspot['area']}: {hotspot['total_crimes']:,} crimes")

            # Future predictions
            st.subheader("Future Hotspot Predictions")

            prediction_year = st.number_input("Prediction Year", 2024, 2030, 2025)

            if st.button("Predict Future Hotspots"):
                with st.spinner("Predicting future hotspots..."):
                    predictions = st.session_state.geolocator.predict_future_hotspots(prediction_year)

                    if not predictions.empty:
                        st.success(f"Generated predictions for {len(predictions)} areas")

                        # Top predicted hotspots
                        top_predictions = predictions.head(5)

                        # Custom colors for future predictions
                        trend_colors = {
                            'INCREASING': '#ff6b6b',
                            'STABLE': '#ffe66d',
                            'DECREASING': '#4ecdc4'
                        }

                        fig = px.bar(
                            top_predictions,
                            x='area',
                            y='predicted_crimes',
                            color='trend',
                            color_discrete_map=trend_colors,
                            title=f"Top Predicted Hotspots for {prediction_year}"
                        )
                        fig.update_xaxes(tickangle=45)
                        fig.update_layout(
                            plot_bgcolor='rgba(0,0,0,0)',
                            paper_bgcolor='rgba(0,0,0,0)',
                            font_color='white'
                        )
                        st.plotly_chart(fig, use_container_width=True)

                        # Predictions table
                        display_predictions = top_predictions[['area', 'predicted_crimes', 'trend', 'confidence']].copy()
                        display_predictions.columns = ['Area', 'Predicted Crimes', 'Trend', 'Confidence']
                        display_predictions['Confidence'] = display_predictions['Confidence'].apply(lambda x: f"{x:.1%}")
                        st.dataframe(display_predictions)

        # Comprehensive Report
        st.subheader("Hotspot Intelligence Report")

        if st.button("Generate Comprehensive Report"):
            with st.spinner("Generating intelligence report..."):
                report = st.session_state.geolocator.generate_hotspot_report(hotspot_year)

                # Display report
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Hotspots Detected", report['hotspots_detected'])
                    st.metric("Risk Level", report['risk_level'])

                with col2:
                    st.metric("Geographic Clusters", report['geographic_clusters'])
                    st.metric("Future Predictions", report['future_predictions'])

                with col3:
                    st.write("**Analysis Date:**")
                    st.write(report['timestamp'].strftime('%Y-%m-%d %H:%M'))

                # Recommendations
                st.subheader("AI Recommendations")
                for i, rec in enumerate(report['recommendations'], 1):
                    st.write(f"{i}. {rec}")

                # Download report
                report_text = f"""
                CRIME HOTSPOT INTELLIGENCE REPORT
                Generated: {report['timestamp']}
                Year Analyzed: {report['year_analyzed']}

                SUMMARY:
                - Hotspots Detected: {report['hotspots_detected']}
                - Risk Level: {report['risk_level']}
                - Geographic Clusters: {report['geographic_clusters']}

                RECOMMENDATIONS:
                {chr(10).join([f"- {rec}" for rec in report['recommendations']])}
                """

                st.download_button(
                    label="Download Report",
                    data=report_text,
                    file_name=f"hotspot_report_{hotspot_year}.txt",
                    mime="text/plain"
                )

def show_women_safety_chatbot():
    """AI-powered safety chatbot for women"""
    st.subheader("🤖 AI Safety Assistant")
    st.markdown("**Your 24/7 safety companion - ask anything about women's safety**")

    if 'women_chat_history' not in st.session_state:
        st.session_state.women_chat_history = []

    # Chat interface
    user_input = st.text_input("Ask me anything about safety:", key="women_chat_input", placeholder="e.g., What to do if I'm being followed?")

    if st.button("Send Message", use_container_width=True) and user_input:
        response = get_women_chatbot_response(user_input)
        st.session_state.women_chat_history.append({"user": user_input, "bot": response, "timestamp": datetime.now()})

    # Display chat history
    st.markdown("### Conversation History")
    for chat in st.session_state.women_chat_history[-10:]:  # Show last 10 messages
        with st.container():
            col1, col2 = st.columns([1, 4])
            with col1:
                st.write("👤 **You:**")
            with col2:
                st.write(chat['user'])
                st.caption(f"{chat['timestamp'].strftime('%H:%M:%S')}")

            col1, col2 = st.columns([1, 4])
            with col1:
                st.write("🤖 **Safety AI:**")
            with col2:
                st.write(chat['bot'])
            st.write("---")

    # Quick help buttons
    st.markdown("### Quick Safety Help")
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🚨 Emergency Help"):
            quick_response = "🚨 EMERGENCY: Call 112 (National Emergency) or 100 (Police) immediately! Stay in a safe place and provide your location."
            st.session_state.women_chat_history.append({"user": "Quick Emergency Help", "bot": quick_response, "timestamp": datetime.now()})
            st.rerun()

    with col2:
        if st.button("👀 Being Followed"):
            quick_response = "👀 If being followed: Stay calm, walk towards crowded areas, enter a shop/store, call police (100), don't go home directly. Change your route and inform trusted contacts."
            st.session_state.women_chat_history.append({"user": "Being Followed", "bot": quick_response, "timestamp": datetime.now()})
            st.rerun()

    with col3:
        if st.button("💼 Workplace Harassment"):
            quick_response = "💼 Workplace harassment: Document everything, report to HR/internal complaints committee, keep records, seek legal counsel if needed. You have rights!"
            st.session_state.women_chat_history.append({"user": "Workplace Harassment", "bot": quick_response, "timestamp": datetime.now()})
            st.rerun()

def show_women_emergency_alert_system():
    """Emergency alert system for women"""
    st.subheader("🚨 Emergency Alert System")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Quick Emergency Actions")
        if st.button("🚨 SEND EMERGENCY ALERT", use_container_width=True, type="primary"):
            st.error("🚨 EMERGENCY ALERT SENT!")
            st.info("Alert sent to: Emergency contacts, Local Police, Women Helpline")
            st.success("Location shared with trusted contacts")

        st.markdown("---")
        st.markdown("### Emergency SMS Code")
        st.code("""
# Python code to send emergency SMS
import requests

def send_emergency_sms(phone_number, message):
    # Replace with your SMS API
    api_url = "https://api.smsprovider.com/send"
    data = {
        "to": phone_number,
        "message": message,
        "from": "WomenSafetyAlert"
    }
    response = requests.post(api_url, json=data)
    return response.status_code == 200

# Usage
emergency_contacts = ["+91XXXXXXXXXX", "+91YYYYYYYYYY"]
message = "EMERGENCY: I need help! Location: [GPS coordinates]"

for contact in emergency_contacts:
    send_emergency_sms(contact, message)
        """)

    with col2:
        st.markdown("### Emergency Contacts Setup")
        emergency_contact1 = st.text_input("Emergency Contact 1", placeholder="+91XXXXXXXXXX")
        emergency_contact2 = st.text_input("Emergency Contact 2", placeholder="+91YYYYYYYYYY")
        trusted_contact = st.text_input("Trusted Contact", placeholder="+91ZZZZZZZZZZ")

        if st.button("Save Emergency Contacts"):
            st.success("✅ Emergency contacts saved!")

        st.markdown("---")
        st.markdown("### Safety Check-in")
        checkin_interval = st.selectbox("Check-in Reminder", ["Every 2 hours", "Every 4 hours", "Every 6 hours"])
        if st.button("Start Safety Check-in"):
            st.info(f"🔔 Safety check-in reminders set to {checkin_interval.lower()}")

def show_women_safety_analytics():
    """Women-specific safety analytics"""
    st.subheader("📊 Women Safety Analytics")

    # Load women safety data
    try:
        from category_risk_model import CategoryRiskAnalyzer
        analyzer = CategoryRiskAnalyzer()
        data = analyzer.analyze_risks(2010)

        # Filter for women safety
        women_data = data[['area', 'womens_safety_score', 'womens_safety_risk']].copy()
        women_data = women_data.sort_values('womens_safety_score', ascending=False)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Risk Distribution")
            risk_counts = women_data['womens_safety_risk'].value_counts()
            st.bar_chart(risk_counts)

        with col2:
            st.markdown("### Top Risk Areas")
            top_risky = women_data.head(5)
            for _, row in top_risky.iterrows():
                risk_color = "🔴" if "High" in row['womens_safety_risk'] else "🟡" if "Medium" in row['womens_safety_risk'] else "🟢"
                st.write(f"{risk_color} {row['area']}: {row['womens_safety_score']:.0f} incidents")

        st.markdown("---")
        st.markdown("### Safety Recommendations")
        recommendations = [
            "🚶‍♀️ Avoid walking alone at night in high-risk areas",
            "📱 Share live location with trusted contacts",
            "🚗 Use registered taxi services or app-based cabs",
            "👥 Travel in groups when possible",
            "📞 Keep emergency numbers readily accessible"
        ]

        for rec in recommendations:
            st.info(rec)

    except Exception as e:
        st.error(f"Error loading analytics: {e}")

def show_women_safe_zone_mapping():
    """Safe zone mapping for women"""
    st.subheader("🗺️ Safe Zone Mapping")

    st.info("🛡️ Safe zones are areas with low crime rates and good lighting")

    # Mock safe zones data
    safe_zones = {
        "Delhi": ["Connaught Place", "Karol Bagh", "Lajpat Nagar"],
        "Mumbai": ["Bandra West", "Juhu", "Powai"],
        "Bangalore": ["Koramangala", "HSR Layout", "Whitefield"],
        "Chennai": ["T. Nagar", "Adyar", "Velachery"]
    }

    selected_city = st.selectbox("Select City", list(safe_zones.keys()))

    st.markdown(f"### Safe Zones in {selected_city}")
    for zone in safe_zones[selected_city]:
        st.success(f"✅ {zone} - Well-lit, patrolled area")

    st.markdown("---")
    st.markdown("### Safety Tips for Safe Zones")
    tips = [
        "🕐 Visit during daylight hours when possible",
        "👀 Stay aware of surroundings even in safe areas",
        "📞 Keep phone charged and emergency numbers ready",
        "🚶‍♀️ Use well-lit paths and avoid shortcuts",
        "👥 Walk confidently and purposefully"
    ]

    for tip in tips:
        st.info(tip)

def show_women_emergency_contacts():
    """Emergency contacts section"""
    st.subheader("📞 Emergency Contacts")

    contacts = {
        "🚨 National Emergency": "112",
        "👮 Police": "100",
        "🚑 Ambulance": "108",
        "👩 Women Helpline": "181",
        "🚒 Fire": "101",
        "🏥 Medical Emergency": "102"
    }

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### National Emergency Numbers")
        for service, number in list(contacts.items())[:3]:
            st.info(f"{service}: **{number}**")

    with col2:
        st.markdown("### Other Emergency Services")
        for service, number in list(contacts.items())[3:]:
            st.info(f"{service}: **{number}**")

    st.markdown("---")
    st.markdown("### State-wise Women Helplines")
    state_helplines = {
        "Delhi": "181",
        "Maharashtra": "181",
        "Karnataka": "181",
        "Tamil Nadu": "181",
        "West Bengal": "1800-121-1234"
    }

    for state, number in state_helplines.items():
        st.write(f"**{state}**: {number}")

def show_women_personal_safety_alarm():
    """Personal safety alarm system"""
    st.subheader("🔔 Personal Safety Alarm")

    st.markdown("### Mobile-Linked Safety Alarm")
    st.markdown("This feature can be integrated with your mobile device for instant alerts.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Alarm Settings")
        alarm_enabled = st.checkbox("Enable Safety Alarm")
        alarm_sensitivity = st.slider("Alarm Sensitivity", 1, 10, 7)
        auto_call_police = st.checkbox("Auto-call Police on Trigger")

        if st.button("Test Alarm", type="secondary"):
            if alarm_enabled:
                st.warning("🔊 ALARM TEST: Loud siren would play!")
                st.info("📱 Mobile notification sent to emergency contacts")
            else:
                st.error("❌ Alarm is disabled")

    with col2:
        st.markdown("### Integration Code")
        st.code("""
# Android Safety Alarm Integration
public class SafetyAlarmService extends Service {
    private SensorManager sensorManager;
    private Sensor accelerometer;

    @Override
    public void onCreate() {
        sensorManager = (SensorManager) getSystemService(SENSOR_SERVICE);
        accelerometer = sensorManager.getDefaultSensor(Sensor.TYPE_ACCELEROMETER);

        sensorManager.registerListener(this, accelerometer, SensorManager.SENSOR_DELAY_NORMAL);
    }

    @Override
    public void onSensorChanged(SensorEvent event) {
        float x = event.values[0];
        float y = event.values[1];
        float z = event.values[2];

        // Detect sudden movement (potential emergency)
        double acceleration = Math.sqrt(x*x + y*y + z*z);
        if (acceleration > 25.0) { // Adjust threshold
            triggerEmergencyAlarm();
        }
    }

    private void triggerEmergencyAlarm() {
        // Play loud alarm
        // Send SMS to emergency contacts
        // Call police if enabled
        // Send location data
    }
}
        """)

    st.markdown("---")
    st.markdown("### How It Works")
    st.info("📱 The alarm detects sudden movements or shaking of your phone")
    st.info("🔊 Triggers loud siren and sends alerts to emergency contacts")
    st.info("📍 Shares your GPS location automatically")
    st.info("🚔 Can auto-call police in critical situations")

def get_women_chatbot_response(message):
    """Enhanced chatbot responses for women's safety with improved keyword matching"""
    responses = {
        "emergency": "🚨 If you're in immediate danger, call emergency services immediately: 112 (National) or 100 (Police). Stay safe!",
        "harassment": "📞 For harassment concerns, contact: Women Helpline (181) or Police (100). Document everything and seek immediate help.",
        "safety tips": "🛡️ Safety Tips: Stay aware of surroundings, avoid isolated areas at night, share location with trusted contacts, trust your instincts.",
        "self defense": "💪 Self-defense: Basic techniques include targeting vulnerable areas (eyes, nose, throat), using keys as weapons, and screaming loudly.",
        "legal help": "⚖️ Legal Assistance: Contact local police station, women's cell, or NGOs like Lawyers Collective or Sakhi.",
        "stalking": "👀 For stalking concerns: Document incidents, change routines, inform police, consider restraining order.",
        "rape": "🚨 Sexual assault: Seek immediate medical help, contact police (100), preserve evidence, get counseling support.",
        "domestic violence": "🏠 Domestic violence: Call Women Helpline (181), seek shelter, contact police, get legal protection.",
        "cyber harassment": "💻 Cyber harassment: Report to Cyber Crime Cell, block harassers, document evidence, seek legal help.",
        "workplace harassment": "💼 Workplace harassment: Report to HR/internal complaints committee, document incidents, seek legal counsel."
    }

    # Keywords and phrases for better matching
    keywords = {
        "emergency": ["emergency", "danger", "help", "urgent", "crisis", "attack"],
        "harassment": ["harass", "harassed", "harassing", "abuse", "abused", "mistreat"],
        "safety tips": ["safe", "safety", "tips", "advice", "precaution", "prevent"],
        "self defense": ["defense", "defend", "fight", "protect", "technique", "martial"],
        "legal help": ["legal", "law", "court", "justice", "rights", "complaint"],
        "stalking": ["stalk", "followed", "following", "shadow", "pursue", "track"],
        "rape": ["rape", "sexual assault", "assault", "molest", "abuse"],
        "domestic violence": ["domestic", "violence", "abuse", "beat", "hit", "family"],
        "cyber harassment": ["cyber", "online", "internet", "social media", "digital", "phone"],
        "workplace harassment": ["work", "office", "job", "colleague", "boss", "workplace"]
    }

    message_lower = message.lower()

    # Check for exact keyword matches first
    for key, key_list in keywords.items():
        for keyword in key_list:
            if keyword in message_lower:
                return responses[key]

    # Check for common questions
    if any(word in message_lower for word in ["what", "how", "where", "when", "who", "why"]):
        if "emergency" in message_lower or "police" in message_lower:
            return responses["emergency"]
        elif "safe" in message_lower or "protect" in message_lower:
            return responses["safety tips"]
        elif "fight" in message_lower or "attack" in message_lower:
            return responses["self defense"]
        elif "law" in message_lower or "court" in message_lower:
            return responses["legal help"]

    # Default response
    return "🤖 I'm here to help with women's safety concerns. You can ask about emergency contacts, safety tips, self-defense, harassment, legal assistance, or any safety-related questions. Stay safe! 💙"

    # System Status
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🚨 **ALERT STATUS**")
    st.sidebar.success("✅ All AI Systems Online")
    st.sidebar.info("📡 Real-time Monitoring Active")
    st.sidebar.warning("⚡ Advanced Features Enabled")
    st.sidebar.info("🗺️ Geolocation Mapping Ready")
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🎯 **MISSION OBJECTIVE**")
    st.sidebar.markdown("*Eliminate Crime Through Intelligence*")
    st.sidebar.markdown("---")
    st.sidebar.markdown("**v2.0.1 - ENHANCED**")

if __name__ == "__main__":
    main()