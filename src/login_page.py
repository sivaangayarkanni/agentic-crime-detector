import streamlit as st
import hashlib
import json
from datetime import datetime

class LoginSystem:
    def __init__(self):
        self.users_file = "data/users.json"
        self._initialize_users()

    def _initialize_users(self):
        """Initialize default users"""
        default_users = {
            "admin": {
                "password": self._hash_password("admin123"),
                "role": "admin",
                "name": "System Administrator",
                "permissions": ["all"],
                "last_login": None
            },
            "user": {
                "password": self._hash_password("user123"),
                "role": "user",
                "name": "Regular User",
                "permissions": ["read", "basic_analysis"],
                "last_login": None
            },
            "police_officer": {
                "password": self._hash_password("police123"),
                "role": "police",
                "name": "Police Officer",
                "permissions": ["read", "police_reports", "hotspot_analysis"],
                "last_login": None
            },
            "women_safety": {
                "password": self._hash_password("women123"),
                "role": "women_safety",
                "name": "Women Safety Officer",
                "permissions": ["read", "women_safety", "chatbot", "emergency_alerts"],
                "last_login": None
            }
        }

        try:
            with open(self.users_file, 'r') as f:
                existing_users = json.load(f)
        except:
            existing_users = {}

        # Merge with existing users
        for username, user_data in default_users.items():
            if username not in existing_users:
                existing_users[username] = user_data

        with open(self.users_file, 'w') as f:
            json.dump(existing_users, f, indent=4)

    def _hash_password(self, password):
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()

    def authenticate(self, username, password):
        """Authenticate user"""
        try:
            with open(self.users_file, 'r') as f:
                users = json.load(f)

            if username in users:
                if users[username]["password"] == self._hash_password(password):
                    # Update last login
                    users[username]["last_login"] = datetime.now().isoformat()
                    with open(self.users_file, 'w') as f:
                        json.dump(users, f, indent=4)
                    return users[username]
        except:
            pass
        return None

def login_page():
    """Main login page"""
    st.set_page_config(
        page_title="🔐 Crime Intelligence Login",
        layout="centered",
        initial_sidebar_state="collapsed"
    )

    # Purple theme CSS
    st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(135deg, #1a0033 0%, #2d004d 50%, #4a0080 100%);
            color: #ffffff;
        }
        .login-container {
            background: rgba(255, 255, 255, 0.1);
            padding: 2rem;
            border-radius: 15px;
            border: 2px solid #8a2be2;
            box-shadow: 0 0 20px rgba(138, 43, 226, 0.3);
            backdrop-filter: blur(10px);
        }
        .login-title {
            color: #dda0dd;
            text-align: center;
            font-size: 2.5rem;
            margin-bottom: 2rem;
            text-shadow: 0 0 15px #dda0dd;
        }
        .stTextInput>div>div>input {
            background: rgba(255, 255, 255, 0.9);
            color: #4a0080;
            border: 2px solid #8a2be2;
            border-radius: 10px;
            padding: 10px;
        }
        .stButton>button {
            background: linear-gradient(45deg, #8a2be2, #dda0dd);
            color: white;
            border: none;
            border-radius: 25px;
            padding: 12px 30px;
            font-weight: bold;
            font-size: 1.1rem;
            box-shadow: 0 0 15px rgba(138, 43, 226, 0.5);
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            background: linear-gradient(45deg, #dda0dd, #8a2be2);
            box-shadow: 0 0 25px rgba(138, 43, 226, 0.8);
            transform: translateY(-2px);
        }
        .role-badge {
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: bold;
            margin: 5px;
        }
        .admin-badge { background: #ff6b6b; color: white; }
        .police-badge { background: #4ecdc4; color: white; }
        .women-badge { background: #ffe66d; color: #4a0080; }
        .user-badge { background: #a8e6cf; color: #4a0080; }
        .feature-card {
            background: rgba(255, 255, 255, 0.1);
            padding: 1rem;
            border-radius: 10px;
            margin: 10px 0;
            border: 1px solid rgba(138, 43, 226, 0.3);
        }
    </style>
    """, unsafe_allow_html=True)

    # Initialize login system
    if 'login_system' not in st.session_state:
        st.session_state.login_system = LoginSystem()

    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
        st.session_state.user_info = None

    # Check if already authenticated
    if st.session_state.authenticated:
        show_dashboard()
        return

    # Login form
    st.markdown('<div class="login-container">', unsafe_allow_html=True)

    st.markdown('<h1 class="login-title">🔐 Crime Intelligence Portal</h1>', unsafe_allow_html=True)

    st.markdown("### **Access the Most Advanced Crime Prevention System**")
    st.markdown("---")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("🔑 Login Credentials")

        username = st.text_input("Username", placeholder="Enter your username")
        password = st.text_input("Password", type="password", placeholder="Enter your password")

        if st.button("🚀 Login", use_container_width=True):
            if username and password:
                user_info = st.session_state.login_system.authenticate(username, password)
                if user_info:
                    st.session_state.authenticated = True
                    st.session_state.user_info = user_info
                    st.success(f"✅ Welcome back, {user_info['name']}!")
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password")
            else:
                st.warning("⚠️ Please enter both username and password")

        st.markdown("---")
        st.markdown("**Default Accounts:**")
        st.code("""
Admin: admin / admin123
User: user / user123
Police: police_officer / police123
Women Safety: women_safety / women123
        """)

    with col2:
        st.subheader("👥 User Roles")

        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.markdown('<span class="role-badge admin-badge">👑 ADMIN</span>', unsafe_allow_html=True)
        st.markdown("**Full System Access**")
        st.markdown("- All features & analytics")
        st.markdown("- System configuration")
        st.markdown("- Advanced AI controls")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.markdown('<span class="role-badge police-badge">👮 POLICE</span>', unsafe_allow_html=True)
        st.markdown("**Law Enforcement**")
        st.markdown("- Crime hotspot analysis")
        st.markdown("- Emergency alerts")
        st.markdown("- Police reports")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.markdown('<span class="role-badge women-badge">👩 WOMEN SAFETY</span>', unsafe_allow_html=True)
        st.markdown("**Women Protection**")
        st.markdown("- Safety chatbot")
        st.markdown("- Emergency contacts")
        st.markdown("- Safety analytics")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.markdown('<span class="role-badge user-badge">👤 USER</span>', unsafe_allow_html=True)
        st.markdown("**Basic Access**")
        st.markdown("- Crime statistics")
        st.markdown("- Basic analytics")
        st.markdown("- Public reports")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Footer
    st.markdown("---")
    st.markdown("**🛡️ Crime Intelligence System v2.0.1** | *Securing Communities Through AI*")

def show_dashboard():
    """Show the main dashboard based on user role"""
    user_info = st.session_state.user_info

    # Set page config based on role
    role_colors = {
        "admin": "#ff6b6b",
        "police": "#4ecdc4",
        "women_safety": "#ffe66d",
        "user": "#a8e6cf"
    }

    role_color = role_colors.get(user_info['role'], "#8a2be2")

    st.set_page_config(
        page_title=f"🚀 Crime Intelligence - {user_info['role'].title()}",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Role-based theme
    st.markdown(f"""
    <style>
        .stApp {{
            background: linear-gradient(135deg, #1a0033 0%, #2d004d 50%, #4a0080 100%);
            color: #ffffff;
        }}
        .role-header {{
            background: linear-gradient(45deg, {role_color}, #8a2be2);
            color: white;
            padding: 1rem;
            border-radius: 10px;
            margin-bottom: 2rem;
            text-align: center;
        }}
        .stSidebar {{
            background: linear-gradient(180deg, #2d004d 0%, #1a0033 100%);
            border-right: 2px solid {role_color};
        }}
        .stButton>button {{
            background: linear-gradient(45deg, {role_color}, #8a2be2);
            border: 2px solid {role_color};
        }}
        .stButton>button:hover {{
            background: linear-gradient(45deg, #8a2be2, {role_color});
            box-shadow: 0 0 20px {role_color};
        }}
    </style>
    """, unsafe_allow_html=True)

    # Header with user info
    st.markdown(f"""
    <div class="role-header">
        <h1>🚀 Crime Intelligence Dashboard</h1>
        <h3>Welcome, {user_info['name']} ({user_info['role'].title()})</h3>
        <p>Last Login: {user_info.get('last_login', 'First time')[:19].replace('T', ' ')}</p>
    </div>
    """, unsafe_allow_html=True)

    # Role-based navigation
    role_permissions = user_info.get('permissions', [])

    if "all" in role_permissions or user_info['role'] == "admin":
        # Admin gets all features
        show_full_dashboard()
    elif user_info['role'] == "police":
        show_police_dashboard()
    elif user_info['role'] == "women_safety":
        show_women_safety_dashboard()
    else:
        show_basic_dashboard()

    # Logout button
    if st.sidebar.button("🚪 Logout"):
        st.session_state.authenticated = False
        st.session_state.user_info = None
        st.rerun()

def show_full_dashboard():
    """Show complete dashboard for admin"""
    # Import and run the enhanced state-based dashboard
    from enhanced_state_dashboard import main as enhanced_main
    enhanced_main()

def show_police_dashboard():
    """Police-specific dashboard"""
    st.header("👮 Police Command Center")

    features = st.sidebar.selectbox("Select Feature", [
        "🚨 Emergency Alerts",
        "🗺️ Crime Hotspots",
        "📊 Police Reports",
        "🎯 Pattern Analysis"
    ])

    if features == "🚨 Emergency Alerts":
        st.subheader("Emergency Alert System")
        st.info("🔴 HIGH PRIORITY: Multiple incidents reported in Delhi area")
        st.warning("🟡 MEDIUM: Suspicious activity in Mumbai district")

    elif features == "🗺️ Crime Hotspots":
        st.subheader("Crime Hotspot Mapping")
        # Add police-specific hotspot features

    elif features == "📊 Police Reports":
        st.subheader("Police Intelligence Reports")
        # Add reporting features

    elif features == "🎯 Pattern Analysis":
        st.subheader("Crime Pattern Recognition")
        # Add pattern analysis

def show_women_safety_dashboard():
    """Women safety specific dashboard with enhanced features"""
    # Import and run the enhanced state-based dashboard with women safety focus
    from enhanced_state_dashboard import main as enhanced_main
    
    # Set session state to show women safety center by default
    if 'women_safety_mode' not in st.session_state:
        st.session_state.women_safety_mode = True
    
    enhanced_main()

def show_safety_chatbot():
    """AI-powered safety chatbot for women"""
    st.subheader("🤖 AI Safety Assistant")

    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    # Chat interface
    user_input = st.text_input("Ask me anything about safety:", key="chat_input")

    if st.button("Send") and user_input:
        response = get_chatbot_response(user_input)
        st.session_state.chat_history.append({"user": user_input, "bot": response})

    # Display chat history
    for chat in st.session_state.chat_history[-5:]:  # Show last 5 messages
        st.write(f"👤 **You:** {chat['user']}")
        st.write(f"🤖 **Safety AI:** {chat['bot']}")
        st.write("---")

def show_emergency_alert_system():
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

def show_safe_zone_mapping():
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

def show_emergency_contacts():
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

def show_personal_safety_alarm():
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

def get_chatbot_response(message):
    """Enhanced chatbot responses for safety"""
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

    message_lower = message.lower()

    for key, response in responses.items():
        if key in message_lower:
            return response

    return "🤖 I'm here to help with women's safety concerns. You can ask about emergency contacts, safety tips, self-defense, harassment, legal assistance, or any safety-related questions. Stay safe! 💙"

def show_basic_dashboard():
    """Basic dashboard for regular users"""
    st.header("📊 Crime Intelligence Overview")

    features = st.sidebar.selectbox("Select Feature", [
        "📈 Crime Statistics",
        "🗺️ Crime Map",
        "📊 Trends Analysis"
    ])

    if features == "📈 Crime Statistics":
        st.subheader("Crime Statistics Overview")
        st.info("📊 Access to basic crime statistics and trends")

    elif features == "🗺️ Crime Map":
        st.subheader("Crime Mapping")
        st.info("🗺️ View crime hotspots and safety zones")

    elif features == "📊 Trends Analysis":
        st.subheader("Crime Trends")
        st.info("📈 Analyze crime patterns and trends")

if __name__ == "__main__":
    login_page()