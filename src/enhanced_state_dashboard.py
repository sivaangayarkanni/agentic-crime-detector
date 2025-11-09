import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import time
import json

# Page config
st.set_page_config(
    page_title="🇮🇳 State-wise Crime Intelligence Dashboard",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS with animations
st.markdown("""
<style>
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-50px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
        animation: fadeIn 1s ease-in;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    
    .state-selector {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        animation: slideIn 0.8s ease-out;
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    }
    
    .feature-card {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        animation: pulse 2s infinite;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        transition: transform 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0,0,0,0.25);
    }
    
    .emergency-alert {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
        animation: pulse 1.5s infinite;
        text-align: center;
        font-weight: bold;
    }
    
    .safety-card {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        animation: slideIn 1s ease-out;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    }
    
    .chatbot-container {
        background: linear-gradient(135deg, #e0c3fc 0%, #9bb5ff 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        animation: fadeIn 1.2s ease-in;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    }
    
    .government-portal {
        background: linear-gradient(135deg, #ffd89b 0%, #19547b 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .government-portal:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        border-left: 5px solid #667eea;
        margin-bottom: 1rem;
        animation: slideIn 0.6s ease-out;
    }
    
    .video-container {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        margin: 1rem 0;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.3);
    }
</style>
""", unsafe_allow_html=True)

from backend_client import get_backend_client

# Initialize backend client
backend = get_backend_client()

# All Indian states and UTs
all_states = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh", 
    "Delhi", "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand", 
    "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", 
    "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab", "Rajasthan", 
    "Sikkim", "Tamil Nadu", "Telangana", "Tripura", "Uttar Pradesh", 
    "Uttarakhand", "West Bengal", "Jammu and Kashmir", "Ladakh", 
    "Chandigarh", "Dadra and Nagar Haveli", "Daman and Diu", "Lakshadweep", 
    "Puducherry", "Andaman and Nicobar Islands"
]

# Generate data for all states
from data_downloader import DataDownloader
downloader = DataDownloader()
for state in all_states:
    downloader.download_state_data(state)

INDIAN_STATES = {state: {"capital": "Capital", "code": state[:2].upper()} for state in all_states}

# Government portals
GOVERNMENT_PORTALS = {
    "National": {
        "🏛️ Ministry of Home Affairs": "https://www.mha.gov.in/",
        "👮 National Crime Records Bureau": "https://ncrb.gov.in/",
        "🚨 Emergency Services": "https://www.dial100.gov.in/",
        "👩 Women Safety Portal": "https://www.ncw.nic.in/",
        "⚖️ National Legal Services": "https://nalsa.gov.in/",
        "🔒 Cyber Crime Portal": "https://cybercrime.gov.in/"
    },
    "State Specific": {
        "Delhi": "https://delhipolice.nic.in/",
        "Maharashtra": "https://mahapolice.gov.in/",
        "Karnataka": "https://ksp.gov.in/",
        "Tamil Nadu": "https://tnpolice.gov.in/",
        "Uttar Pradesh": "https://uppolice.gov.in/"
    }
}

def main():
    # Animated header
    st.markdown("""
    <div class="main-header">
        <h1>🇮🇳 State-wise Crime Intelligence Dashboard</h1>
        <p>AI-Powered Crime Prevention & Analysis System for India</p>
        <p>Select your state for personalized crime intelligence and safety features</p>
    </div>
    """, unsafe_allow_html=True)
    
    # State selection with enhanced UI
    st.markdown('<div class="state-selector">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2, 2, 1])
    
    with col1:
        selected_state = st.selectbox(
            "🗺️ Select Your State/UT",
            list(INDIAN_STATES.keys()),
            index=list(INDIAN_STATES.keys()).index("Delhi")
        )
    
    with col2:
        # Get real-time stats from backend
        stats = backend.get_state_stats(selected_state)
        st.info(f"📊 Crimes: {stats.get('total_crimes', 'N/A')} | Resolution: {stats.get('resolution_rate', 'N/A')}")
    
    with col3:
        if st.button("🔄 Refresh Data"):
            st.cache_resource.clear()
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Initialize session state
    if 'selected_state' not in st.session_state:
        st.session_state.selected_state = selected_state
    
    if st.session_state.selected_state != selected_state:
        st.session_state.selected_state = selected_state
        st.rerun()
    
    # Sidebar with enhanced features
    with st.sidebar:
        st.markdown(f'<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; color: white; margin-bottom: 1rem;"><h3>🏛️ {selected_state}</h3></div>', unsafe_allow_html=True)
        
        feature = st.selectbox("🎛️ Select Feature", [
            "🏠 State Dashboard",
            "🤖 Enhanced AI Chatbot",
            "👩 Women Safety Center",
            "🚨 Emergency Services",
            "🗺️ Crime Hotspots",
            "📊 Analytics & Reports",
            "🎥 Safety Videos",
            "🏛️ Government Portals",
            "📱 Mobile Integration"
        ])
        
        st.markdown("---")
        
        # Emergency quick access
        st.markdown("""
        <div class="emergency-alert">
            🚨 EMERGENCY: 112
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚨 EMERGENCY ALERT", type="primary"):
            show_emergency_alert()
    
    # Main content based on selected feature
    if feature == "🏠 State Dashboard":
        show_state_dashboard(selected_state)
    elif feature == "🤖 Enhanced AI Chatbot":
        show_enhanced_chatbot(selected_state)
    elif feature == "👩 Women Safety Center":
        show_women_safety_center(selected_state)
    elif feature == "🚨 Emergency Services":
        show_emergency_services(selected_state)
    elif feature == "🗺️ Crime Hotspots":
        show_crime_hotspots(selected_state)
    elif feature == "📊 Analytics & Reports":
        show_analytics_reports(selected_state)
    elif feature == "🎥 Safety Videos":
        show_safety_videos(selected_state)
    elif feature == "🏛️ Government Portals":
        show_government_portals(selected_state)
    elif feature == "📱 Mobile Integration":
        show_mobile_integration(selected_state)

def show_state_dashboard(state):
    st.markdown(f'<div class="section-header">🏛️ {state} Crime Intelligence Overview</div>', unsafe_allow_html=True)
    
    # Key metrics for the state
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #667eea; font-size: 2rem; margin: 0;">1,247</h3>
            <p style="color: #5a6c7d; margin: 0.5rem 0 0 0;">Total Cases (2023)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #667eea; font-size: 2rem; margin: 0;">89%</h3>
            <p style="color: #5a6c7d; margin: 0.5rem 0 0 0;">Resolution Rate</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #667eea; font-size: 2rem; margin: 0;">23</h3>
            <p style="color: #5a6c7d; margin: 0.5rem 0 0 0;">Active Hotspots</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #667eea; font-size: 2rem; margin: 0;">156</h3>
            <p style="color: #5a6c7d; margin: 0.5rem 0 0 0;">Police Stations</p>
        </div>
        """, unsafe_allow_html=True)
    
    # State-specific features
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>🎯 State-Specific Crime Patterns</h4>
            <p>Analyze crime patterns unique to your state</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("📊 View State Analytics"):
            show_state_analytics(state)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>🚔 Local Police Integration</h4>
            <p>Connect with local police departments</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("👮 Contact Local Police"):
            show_local_police_contacts(state)

def show_enhanced_chatbot(state):
    """Show enhanced chatbot with advanced AI capabilities"""
    from enhanced_chatbot import show_enhanced_chatbot_interface
    show_enhanced_chatbot_interface(state)

def show_women_safety_center(state):
    st.markdown(f"## 👩 Women Safety Center - {state}")
    st.markdown("*Comprehensive safety platform designed specifically for women*")
    
    # Emergency alert section
    st.markdown("""
    <div class="emergency-alert">
        🚨 IN EMERGENCY: Press and hold the button below for 3 seconds
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚨 EMERGENCY SOS", key="women_emergency", help="Hold for 3 seconds to activate"):
        st.error("🚨 EMERGENCY ALERT ACTIVATED!")
        st.info("📱 Sending alerts to emergency contacts...")
        st.info("📍 Sharing location with trusted contacts...")
        st.info("🚔 Notifying local police...")
    
    # Safety features
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="safety-card">
            <h4>🛡️ Personal Safety Features</h4>
        </div>
        """, unsafe_allow_html=True)
        
        # Safety checklist
        st.markdown("### ✅ Daily Safety Checklist")
        safety_items = [
            "Phone fully charged",
            "Emergency contacts updated",
            "Location sharing enabled",
            "Safety app installed",
            "Trusted contact informed"
        ]
        
        for item in safety_items:
            st.checkbox(item, key=f"safety_{item}")
        
        # Safety timer
        st.markdown("### ⏰ Safety Timer")
        timer_duration = st.selectbox("Set safety check-in timer:", ["30 minutes", "1 hour", "2 hours", "4 hours"])
        
        if st.button("⏰ Start Safety Timer"):
            st.success(f"✅ Safety timer set for {timer_duration}")
            st.info("You'll receive a check-in reminder")
    
    with col2:
        st.markdown("""
        <div class="safety-card">
            <h4>📞 Emergency Contacts</h4>
        </div>
        """, unsafe_allow_html=True)
        
        # Emergency contacts specific to state
        emergency_contacts = {
            "🚨 National Emergency": "112",
            "👮 Police": "100", 
            "👩 Women Helpline": "181",
            "🚑 Ambulance": "108",
            f"🏛️ {state} Police": get_state_police_number(state),
            f"👩 {state} Women Cell": get_state_women_cell(state)
        }
        
        for service, number in emergency_contacts.items():
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%); padding: 0.8rem; border-radius: 10px; margin: 0.3rem 0; display: flex; justify-content: space-between; align-items: center;">
                <span><strong>{service}</strong></span>
                <span style="background: white; padding: 0.3rem 0.8rem; border-radius: 15px; color: #333; font-weight: bold;">{number}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Quick dial buttons
        st.markdown("### 📞 Quick Dial")
        col_a, col_b = st.columns(2)
        
        with col_a:
            if st.button("🚔 Police (100)", use_container_width=True):
                st.info("📞 Dialing Police...")
        
        with col_b:
            if st.button("👩 Women Helpline (181)", use_container_width=True):
                st.info("📞 Dialing Women Helpline...")
    
    # Safety resources
    st.markdown("### 📚 Safety Resources & Training")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h5>🥋 Self-Defense Training</h5>
            <p>Learn basic self-defense techniques</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("📹 Watch Training Videos"):
            show_self_defense_videos()
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h5>⚖️ Legal Rights</h5>
            <p>Know your legal rights and protections</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("📖 Legal Information"):
            show_legal_rights_info()
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h5>🏥 Support Services</h5>
            <p>Counseling and support resources</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🤝 Find Support"):
            show_support_services(state)

def show_safety_videos(state):
    st.markdown(f"## 🎥 Safety & Training Videos - {state}")
    
    # Video categories
    video_categories = st.tabs(["🥋 Self-Defense", "🚨 Emergency Response", "🛡️ Personal Safety", "⚖️ Legal Awareness"])
    
    with video_categories[0]:
        st.markdown("### 🥋 Self-Defense Training Videos")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="video-container">
                <h5>Basic Self-Defense Techniques</h5>
                <p>Learn essential self-defense moves</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Placeholder for video embed
            st.video("https://www.youtube.com/watch?v=T7aNSRoDCmg")  # Example self-defense video
        
        with col2:
            st.markdown("""
            <div class="video-container">
                <h5>Situational Awareness</h5>
                <p>How to stay alert and safe</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.video("https://www.youtube.com/watch?v=p6cz8bAZAQM")  # Example awareness video
    
    with video_categories[1]:
        st.markdown("### 🚨 Emergency Response Training")
        
        emergency_videos = [
            {"title": "How to Call for Help", "description": "Proper emergency calling procedures", "url": "https://www.youtube.com/watch?v=example1"},
            {"title": "First Aid Basics", "description": "Essential first aid techniques", "url": "https://www.youtube.com/watch?v=example2"},
            {"title": "Emergency Evacuation", "description": "Safe evacuation procedures", "url": "https://www.youtube.com/watch?v=example3"}
        ]
        
        for video in emergency_videos:
            with st.expander(f"📹 {video['title']}"):
                st.write(video['description'])
                st.info("Video content would be embedded here")
    
    with video_categories[2]:
        st.markdown("### 🛡️ Personal Safety Guidelines")
        
        safety_topics = [
            "🚶‍♀️ Safe Walking Practices",
            "🚗 Transportation Safety", 
            "🏠 Home Security",
            "💻 Cyber Safety",
            "📱 Mobile App Safety"
        ]
        
        for topic in safety_topics:
            if st.button(topic, key=f"safety_video_{topic}"):
                st.info(f"Loading {topic} training module...")
    
    with video_categories[3]:
        st.markdown("### ⚖️ Legal Rights & Awareness")
        
        legal_videos = [
            "Know Your Rights",
            "Filing a Complaint", 
            "Legal Procedures",
            "Court Processes",
            "Victim Support"
        ]
        
        for video in legal_videos:
            st.markdown(f"📹 **{video}**")
            st.write("Educational content on legal rights and procedures")

def show_government_portals(state):
    st.markdown(f"## 🏛️ Government Portals & Official Resources - {state}")
    
    # National portals
    st.markdown("### 🇮🇳 National Government Portals")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        for portal, url in list(GOVERNMENT_PORTALS["National"].items())[:2]:
            st.markdown(f"""
            <div class="government-portal">
                <a href="{url}" target="_blank" style="color: white; text-decoration: none;">
                    <strong>{portal}</strong>
                </a>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        for portal, url in list(GOVERNMENT_PORTALS["National"].items())[2:4]:
            st.markdown(f"""
            <div class="government-portal">
                <a href="{url}" target="_blank" style="color: white; text-decoration: none;">
                    <strong>{portal}</strong>
                </a>
            </div>
            """, unsafe_allow_html=True)
    
    with col3:
        for portal, url in list(GOVERNMENT_PORTALS["National"].items())[4:]:
            st.markdown(f"""
            <div class="government-portal">
                <a href="{url}" target="_blank" style="color: white; text-decoration: none;">
                    <strong>{portal}</strong>
                </a>
            </div>
            """, unsafe_allow_html=True)
    
    # State-specific portals
    st.markdown(f"### 🏛️ {state} Government Portals")
    
    state_portals = get_state_specific_portals(state)
    
    for portal_name, portal_url in state_portals.items():
        st.markdown(f"""
        <div class="government-portal">
            <a href="{portal_url}" target="_blank" style="color: white; text-decoration: none;">
                <strong>{portal_name}</strong>
            </a>
        </div>
        """, unsafe_allow_html=True)
    
    # Online services
    st.markdown("### 💻 Online Services")
    
    online_services = [
        "📝 File Online Complaint",
        "📋 Check Complaint Status", 
        "🆔 Verify Police Officer",
        "📊 Crime Statistics",
        "🚔 Locate Police Station",
        "📞 Emergency Contacts"
    ]
    
    col1, col2, col3 = st.columns(3)
    
    for i, service in enumerate(online_services):
        col = [col1, col2, col3][i % 3]
        with col:
            if st.button(service, key=f"service_{i}"):
                st.info(f"Redirecting to {service} portal...")

def show_emergency_alert():
    st.error("🚨 EMERGENCY ALERT ACTIVATED!")
    
    # Simulate emergency response
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    steps = [
        "📍 Getting your location...",
        "📱 Sending SMS to emergency contacts...",
        "🚔 Notifying local police...",
        "🚑 Alerting medical services...",
        "✅ Emergency response initiated!"
    ]
    
    for i, step in enumerate(steps):
        time.sleep(1)
        progress_bar.progress((i + 1) / len(steps))
        status_text.text(step)
    
    st.success("🚨 Emergency services have been notified!")
    st.info("📞 Stay on the line if contacted by emergency services")

def get_enhanced_chatbot_response(message, state):
    """Enhanced chatbot with state-specific responses"""
    message_lower = message.lower()
    
    # State-specific responses
    state_responses = {
        "police": f"👮 For police assistance in {state}, call 100 or contact your nearest police station. {state} police are well-trained and responsive.",
        "emergency": f"🚨 Emergency services in {state}: Call 112 for all emergencies. Local {state} emergency response time is typically 8-12 minutes.",
        "women safety": f"👩 Women safety in {state}: Call 181 for women's helpline. {state} has dedicated women's cells in all major police stations.",
        "hospital": f"🏥 Medical emergency in {state}: Call 108 for ambulance. Major hospitals in {state} are well-equipped for emergencies.",
        "legal help": f"⚖️ Legal assistance in {state}: Contact {state} Legal Services Authority or call the national legal helpline.",
        "crime report": f"📝 To report crime in {state}: Visit nearest police station, call 100, or use the online complaint portal for {state} police."
    }
    
    # Check for state-specific keywords
    for keyword, response in state_responses.items():
        if keyword in message_lower:
            return response
    
    # General safety responses
    general_responses = {
        "safety tips": "🛡️ General Safety Tips: Stay alert, avoid isolated areas, share location with trusted contacts, keep emergency numbers handy, trust your instincts.",
        "self defense": "🥋 Self-defense basics: Target vulnerable areas (eyes, nose, throat), use keys as weapons, scream loudly, create distance, seek help immediately.",
        "harassment": "📞 For harassment: Document everything, report to police, contact women's helpline (181), seek legal advice, inform trusted contacts.",
        "stalking": "👀 If being stalked: Change routines, document incidents, inform police, avoid predictable patterns, seek restraining order if needed.",
        "cyber crime": "💻 Cyber crime: Report to cybercrime.gov.in, preserve evidence, change passwords, contact local cyber cell, avoid sharing personal info."
    }
    
    for keyword, response in general_responses.items():
        if keyword in message_lower:
            return response
    
    return f"🤖 I'm here to help with safety and security in {state}. You can ask about emergency contacts, safety tips, crime reporting, legal help, or any safety concerns. How can I assist you today?"

def get_state_police_number(state):
    """Get state-specific police numbers"""
    state_police = {
        "Delhi": "011-23490000",
        "Maharashtra": "022-22621855", 
        "Karnataka": "080-22942444",
        "Tamil Nadu": "044-28447700",
        "Uttar Pradesh": "0522-2393939"
    }
    return state_police.get(state, "100")

def get_state_women_cell(state):
    """Get state-specific women's cell numbers"""
    women_cells = {
        "Delhi": "011-23317004",
        "Maharashtra": "022-22027990",
        "Karnataka": "080-22943225", 
        "Tamil Nadu": "044-28447999",
        "Uttar Pradesh": "0522-2393737"
    }
    return women_cells.get(state, "181")

def get_state_specific_portals(state):
    """Get state-specific government portals"""
    portals = {
        "Delhi": {
            "🚔 Delhi Police": "https://delhipolice.nic.in/",
            "🏛️ Delhi Government": "https://delhi.gov.in/",
            "👩 Delhi Women Commission": "https://dcw.delhi.gov.in/"
        },
        "Maharashtra": {
            "🚔 Maharashtra Police": "https://mahapolice.gov.in/",
            "🏛️ Maharashtra Government": "https://www.maharashtra.gov.in/",
            "👩 Maharashtra Women Commission": "https://mscw.gov.in/"
        },
        "Karnataka": {
            "🚔 Karnataka Police": "https://ksp.gov.in/",
            "🏛️ Karnataka Government": "https://www.karnataka.gov.in/",
            "👩 Karnataka Women Commission": "https://kswc.kar.nic.in/"
        }
    }
    
    return portals.get(state, {
        "🚔 State Police": f"https://{state.lower().replace(' ', '')}.gov.in/police",
        "🏛️ State Government": f"https://{state.lower().replace(' ', '')}.gov.in/",
        "👩 Women Commission": f"https://{state.lower().replace(' ', '')}.gov.in/women"
    })

# Additional helper functions for other features
def show_state_analytics(state):
    try:
        # Load state-specific data
        state_file = f"data/{state.lower().replace(' ', '_')}_crime_data.csv"
        data = pd.read_csv(state_file)
        
        st.success(f"📊 Analytics for {state} loaded successfully!")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Crime distribution chart
            fig = px.bar(data, x='area', y='total_crimes', 
                        title=f"Crime Distribution in {state}")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Resolution rate metrics
            avg_resolution = data['resolution_rate'].mean()
            st.metric("Average Resolution Rate", f"{avg_resolution:.1%}")
            st.metric("Total Districts", len(data))
            st.metric("Highest Crime Area", data.loc[data['total_crimes'].idxmax(), 'area'])
        
        # Top crime areas table
        st.subheader(f"Top Crime Areas in {state}")
        top_areas = data.nlargest(5, 'total_crimes')[['area', 'total_crimes', 'resolution_rate']]
        st.dataframe(top_areas, use_container_width=True)
        
    except Exception as e:
        st.error(f"Error loading analytics for {state}: {str(e)}")
        st.info("Using default analytics data...")
        
        # Default metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Crimes", "1,247")
        with col2:
            st.metric("Resolution Rate", "89%")
        with col3:
            st.metric("Districts", "10")

def show_local_police_contacts(state):
    try:
        # Load emergency contacts
        with open("data/emergency_contacts.json", 'r') as f:
            contacts = json.load(f)
        
        state_contacts = contacts.get(state, {})
        
        st.success(f"👮 Police contacts for {state}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🚨 Emergency Numbers")
            st.info(f"**Police Control Room:** {state_contacts.get('police', '100')}")
            st.info(f"**Women Helpline:** {state_contacts.get('women', '181')}")
            st.info(f"**Ambulance:** {state_contacts.get('ambulance', '108')}")
        
        with col2:
            st.markdown("### 📍 Quick Actions")
            if st.button(f"Call {state} Police"):
                st.success(f"📞 Dialing {state_contacts.get('police', '100')}...")
            if st.button("Report Crime Online"):
                st.info("📝 Redirecting to online complaint portal...")
            if st.button("Find Nearest Station"):
                st.info("🗺️ Locating nearest police station...")
        
    except Exception as e:
        st.error(f"Error loading contacts: {str(e)}")
        st.info("**Emergency:** 100 | **Women Helpline:** 181")

def show_crime_hotspots(state):
    try:
        data = pd.read_csv(f"data/{state.lower().replace(' ', '_')}_crime_data.csv")
        st.markdown(f"## 🗺️ Crime Hotspots - {state}")
        
        # Hotspot map
        fig = px.scatter(data, x='area', y='total_crimes', size='violent_crimes',
                        color='resolution_rate', title=f"{state} Crime Hotspots")
        st.plotly_chart(fig, use_container_width=True)
        
        # Top hotspots
        hotspots = data.nlargest(3, 'total_crimes')
        for _, row in hotspots.iterrows():
            st.error(f"🔴 {row['area']}: {row['total_crimes']} crimes")
    except:
        st.info(f"Loading hotspot data for {state}...")

def show_analytics_reports(state):
    try:
        data = pd.read_csv(f"data/{state.lower().replace(' ', '_')}_crime_data.csv")
        st.markdown(f"## 📊 Analytics & Reports - {state}")
        
        col1, col2 = st.columns(2)
        with col1:
            fig = px.pie(data, values='total_crimes', names='area', title="Crime Distribution")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(data, x='area', y='resolution_rate', title="Resolution Rates")
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(data, use_container_width=True)
    except:
        st.info(f"Loading analytics for {state}...")

def show_emergency_services(state):
    try:
        with open("data/emergency_contacts.json", 'r') as f:
            contacts = json.load(f)
        
        st.markdown(f"## 🚨 Emergency Services - {state}")
        state_contacts = contacts.get(state, {})
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.error(f"🚔 Police: {state_contacts.get('police', '100')}")
        with col2:
            st.warning(f"👩 Women: {state_contacts.get('women', '181')}")
        with col3:
            st.info(f"🚑 Ambulance: {state_contacts.get('ambulance', '108')}")
        
        if st.button("🚨 EMERGENCY ALERT"):
            st.error("Emergency alert sent to all services!")
    except:
        st.info(f"Loading emergency services for {state}...")

def show_mobile_integration(state):
    """Show mobile integration features"""
    from mobile_integration import show_mobile_integration_features
    show_mobile_integration_features()

def show_self_defense_videos():
    st.markdown("### 🥋 Self-Defense Training")
    videos = [
        {"title": "Basic Self-Defense Moves", "url": "https://www.youtube.com/watch?v=T7aNSRoDCmg"},
        {"title": "Women's Safety Techniques", "url": "https://www.youtube.com/watch?v=KVpxP3ZZtAc"},
        {"title": "Escape Techniques", "url": "https://www.youtube.com/watch?v=x1HSF1SqSx8"}
    ]
    
    for video in videos:
        with st.expander(f"📹 {video['title']}"):
            st.video(video['url'])
            st.write("Learn essential self-defense techniques for personal safety.")

def show_legal_rights_info():
    st.markdown("### ⚖️ Legal Rights Information")
    
    rights = [
        "Right to file FIR without delay",
        "Right to female police officer for women",
        "Right to free legal aid if eligible",
        "Right to privacy during investigation",
        "Right to compensation for victims"
    ]
    
    for right in rights:
        st.success(f"✅ {right}")
    
    st.markdown("**Legal Helpline:** 15100")
    st.markdown("**Women Legal Aid:** 181")

def show_support_services(state):
    try:
        women_data = pd.read_csv("data/women_safety_data.csv")
        state_data = women_data[women_data['state'] == state]
        
        if not state_data.empty:
            row = state_data.iloc[0]
            st.metric("Safety Index", f"{row['safety_index']}/10")
            st.metric("Helpline Calls", f"{row['helpline_calls']:,}")
            st.metric("Resolution Rate", f"{row['resolution_rate']:.1%}")
        
        services = [
            "Counseling Services", "Legal Aid", "Shelter Homes", 
            "Medical Support", "Rehabilitation Programs"
        ]
        
        for service in services:
            st.info(f"🤝 {service} - Available 24/7")
    except:
        st.info(f"Loading support services for {state}...")

if __name__ == "__main__":
    main()