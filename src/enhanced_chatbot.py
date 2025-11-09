"""
Enhanced AI Chatbot for Crime Intelligence Dashboard
==================================================

Advanced chatbot with:
- State-specific knowledge
- Multi-language support
- Voice interaction
- Emergency detection
- Contextual responses
"""

import streamlit as st
import json
from datetime import datetime
import re

class EnhancedChatbot:
    def __init__(self):
        self.conversation_history = []
        self.user_context = {}
        self.emergency_keywords = [
            'emergency', 'help', 'danger', 'attack', 'assault', 'robbery', 
            'kidnap', 'harassment', 'stalking', 'threat', 'violence', 'rape',
            'murder', 'fire', 'accident', 'medical emergency', 'police', 'ambulance'
        ]
        
        # State-specific data
        self.state_data = {
            "Delhi": {
                "police_stations": 180,
                "women_helpline": "011-23317004",
                "emergency_response_time": "8-12 minutes",
                "major_hospitals": ["AIIMS", "Safdarjung", "RML Hospital"],
                "safe_areas": ["Connaught Place", "Khan Market", "Karol Bagh"],
                "crime_rate": "Moderate",
                "languages": ["Hindi", "English", "Punjabi", "Urdu"]
            },
            "Maharashtra": {
                "police_stations": 1200,
                "women_helpline": "022-22027990", 
                "emergency_response_time": "10-15 minutes",
                "major_hospitals": ["KEM Hospital", "Tata Memorial", "Lilavati"],
                "safe_areas": ["Bandra West", "Juhu", "Powai"],
                "crime_rate": "Moderate to High",
                "languages": ["Marathi", "Hindi", "English", "Gujarati"]
            },
            "Karnataka": {
                "police_stations": 850,
                "women_helpline": "080-22943225",
                "emergency_response_time": "6-10 minutes", 
                "major_hospitals": ["Manipal", "Apollo", "Fortis"],
                "safe_areas": ["Koramangala", "HSR Layout", "Whitefield"],
                "crime_rate": "Low to Moderate",
                "languages": ["Kannada", "English", "Hindi", "Tamil"]
            }
        }
    
    def detect_emergency(self, message):
        """Detect if message contains emergency keywords"""
        message_lower = message.lower()
        for keyword in self.emergency_keywords:
            if keyword in message_lower:
                return True
        return False
    
    def get_emergency_response(self, state):
        """Generate emergency response"""
        return f"""
🚨 EMERGENCY DETECTED! 🚨

Immediate Actions:
• Call 112 (National Emergency) or 100 (Police)
• If you're in {state}, emergency response time is typically {self.state_data.get(state, {}).get('emergency_response_time', '10-15 minutes')}

{state} Specific Contacts:
• Police: 100
• Women Helpline: {self.state_data.get(state, {}).get('women_helpline', '181')}
• Ambulance: 108

Stay calm, stay safe, and help is on the way! 🚑👮‍♀️
        """
    
    def get_contextual_response(self, message, state, user_profile=None):
        """Generate contextual response based on message and state"""
        
        # Check for emergency first
        if self.detect_emergency(message):
            return self.get_emergency_response(state)
        
        message_lower = message.lower()
        
        # State-specific responses
        if 'police' in message_lower:
            return self.get_police_info(state)
        elif 'hospital' in message_lower or 'medical' in message_lower:
            return self.get_medical_info(state)
        elif 'safe' in message_lower and 'area' in message_lower:
            return self.get_safe_areas_info(state)
        elif 'women' in message_lower and ('safety' in message_lower or 'help' in message_lower):
            return self.get_women_safety_info(state)
        elif 'crime' in message_lower and 'rate' in message_lower:
            return self.get_crime_statistics(state)
        elif 'language' in message_lower or 'translate' in message_lower:
            return self.get_language_support(state)
        elif 'legal' in message_lower or 'lawyer' in message_lower:
            return self.get_legal_help(state)
        elif 'transport' in message_lower or 'travel' in message_lower:
            return self.get_transport_safety(state)
        elif 'cyber' in message_lower or 'online' in message_lower:
            return self.get_cyber_safety_info(state)
        elif 'domestic' in message_lower and 'violence' in message_lower:
            return self.get_domestic_violence_help(state)
        elif 'harassment' in message_lower or 'stalking' in message_lower:
            return self.get_harassment_help(state)
        else:
            return self.get_general_response(state)
    
    def get_police_info(self, state):
        """Get police information for the state"""
        state_info = self.state_data.get(state, {})
        return f"""
👮‍♀️ Police Information for {state}:

• Emergency: 100 (24/7 available)
• Total Police Stations: {state_info.get('police_stations', 'Multiple')}
• Average Response Time: {state_info.get('emergency_response_time', '10-15 minutes')}
• Women's Cell: {state_info.get('women_helpline', '181')}

To file a complaint:
1. Visit nearest police station
2. Call 100 for immediate help
3. Use online complaint portal
4. Contact women's helpline for gender-based crimes

Stay safe! 🛡️
        """
    
    def get_medical_info(self, state):
        """Get medical emergency information"""
        state_info = self.state_data.get(state, {})
        hospitals = state_info.get('major_hospitals', ['Government Hospital', 'District Hospital'])
        
        return f"""
🏥 Medical Emergency Information for {state}:

• Emergency Ambulance: 108
• Medical Helpline: 102
• Response Time: {state_info.get('emergency_response_time', '10-15 minutes')}

Major Hospitals:
{chr(10).join([f'• {hospital}' for hospital in hospitals])}

In Medical Emergency:
1. Call 108 immediately
2. Provide clear location
3. Stay calm and follow instructions
4. Keep patient comfortable
5. Don't move severely injured persons

First Aid Tips:
• Check breathing and pulse
• Control bleeding with pressure
• Keep airways clear
• Monitor consciousness level

Stay prepared! 🚑
        """
    
    def get_safe_areas_info(self, state):
        """Get safe areas information"""
        state_info = self.state_data.get(state, {})
        safe_areas = state_info.get('safe_areas', ['City Center', 'Main Market'])
        
        return f"""
🛡️ Safe Areas in {state}:

Well-Patrolled Areas:
{chr(10).join([f'• {area}' for area in safe_areas])}

Safety Features:
• Good lighting
• Regular police patrols
• CCTV coverage
• High foot traffic
• Emergency call boxes

General Safety Tips:
• Stay in well-lit areas
• Avoid isolated locations
• Travel in groups when possible
• Keep emergency contacts ready
• Trust your instincts
• Stay alert and aware

Remember: Even in safe areas, maintain vigilance! 👀
        """
    
    def get_women_safety_info(self, state):
        """Get women's safety information"""
        state_info = self.state_data.get(state, {})
        
        return f"""
👩 Women's Safety Resources for {state}:

Emergency Contacts:
• Women Helpline: {state_info.get('women_helpline', '181')}
• National Women Helpline: 181
• Police: 100
• Emergency: 112

Safety Apps:
• Himmat Plus (Delhi)
• Nirbhaya SOS
• bSafe
• My Safetipin

Self-Defense Tips:
• Target vulnerable areas (eyes, nose, throat)
• Use keys, pen, or phone as weapons
• Scream loudly to attract attention
• Create distance and run to safety
• Take self-defense classes

Legal Rights:
• Right to file FIR
• Right to female police officer
• Right to privacy during investigation
• Right to legal aid
• Right to compensation

You are strong, you are brave! 💪
        """
    
    def get_crime_statistics(self, state):
        """Get crime statistics for the state"""
        state_info = self.state_data.get(state, {})
        
        return f"""
📊 Crime Statistics for {state}:

Overall Crime Rate: {state_info.get('crime_rate', 'Moderate')}
Police Stations: {state_info.get('police_stations', 'Multiple')}
Response Time: {state_info.get('emergency_response_time', '10-15 minutes')}

Crime Prevention Measures:
• Increased police patrolling
• CCTV surveillance
• Community policing
• Women's safety initiatives
• Cyber crime cells

Reporting Mechanisms:
• Police stations (100)
• Online complaints
• Mobile apps
• Women's helplines
• Anonymous tip lines

Stay informed, stay safe! 📈
        """
    
    def get_language_support(self, state):
        """Get language support information"""
        state_info = self.state_data.get(state, {})
        languages = state_info.get('languages', ['Hindi', 'English'])
        
        return f"""
🗣️ Language Support in {state}:

Available Languages:
{chr(10).join([f'• {lang}' for lang in languages])}

Emergency Phrases:
• Help: "Madad" (Hindi), "Help" (English)
• Police: "Police" (Universal)
• Emergency: "Emergency" (Universal)
• Hospital: "Hospital" (Universal)

Translation Services:
• Google Translate app
• Police stations have interpreters
• Hospital staff multilingual
• Emergency services understand basic English

Communication Tips:
• Speak slowly and clearly
• Use simple words
• Point to important information
• Use translation apps
• Ask for interpreter if needed

Language should never be a barrier to safety! 🌐
        """
    
    def get_legal_help(self, state):
        """Get legal assistance information"""
        return f"""
⚖️ Legal Assistance in {state}:

Free Legal Aid:
• National Legal Services Authority (NALSA)
• {state} Legal Services Authority
• District Legal Services Authority
• Lok Adalats

Legal Rights:
• Right to legal representation
• Right to free legal aid (if eligible)
• Right to interpreter
• Right to bail (in bailable offenses)
• Right to appeal

How to Get Help:
1. Contact nearest legal aid office
2. Call legal helpline
3. Visit district court
4. Contact bar association
5. Approach NGOs for assistance

Documents Needed:
• Identity proof
• Income certificate (for free aid)
• Case documents
• Police complaint copy

Justice delayed is justice denied - seek help promptly! ⚖️
        """
    
    def get_transport_safety(self, state):
        """Get transportation safety information"""
        return f"""
🚗 Transportation Safety in {state}:

Safe Transport Options:
• Registered taxis/cabs
• App-based rides (Uber, Ola)
• Public transport during day hours
• Shared autos in groups

Safety Tips:
• Share ride details with contacts
• Sit behind driver in taxis
• Keep doors locked
• Avoid isolated stops
• Trust your instincts

Emergency Features:
• SOS buttons in app-based rides
• GPS tracking
• Driver verification
• 24/7 support helplines

Public Transport Safety:
• Travel during peak hours
• Stay near other passengers
• Keep valuables secure
• Know your route
• Have emergency contacts ready

Your safety is the priority! 🛡️
        """
    
    def get_cyber_safety_info(self, state):
        """Get cyber safety information"""
        return f"""
💻 Cyber Safety Information for {state}:

Cyber Crime Helpline: 1930
Online Reporting: cybercrime.gov.in

Common Cyber Crimes:
• Online harassment
• Identity theft
• Financial fraud
• Cyberbullying
• Phishing attacks

Prevention Tips:
• Use strong passwords
• Don't share personal info online
• Verify before clicking links
• Use secure networks
• Keep software updated

If You're a Victim:
1. Don't delete evidence
2. Take screenshots
3. Report to cyber cell
4. File police complaint
5. Contact bank (if financial fraud)

{state} Cyber Crime Cell:
• Visit nearest police station
• Online complaint portal
• Dedicated cyber crime units

Stay safe online! 🔒
        """
    
    def get_domestic_violence_help(self, state):
        """Get domestic violence assistance"""
        state_info = self.state_data.get(state, {})
        
        return f"""
🏠 Domestic Violence Help in {state}:

Immediate Help:
• Women Helpline: {state_info.get('women_helpline', '181')}
• Police: 100
• National Domestic Violence Hotline: 181

Legal Protection:
• Protection of Women from Domestic Violence Act
• Right to file complaint
• Right to protection order
• Right to residence order
• Right to maintenance

Support Services:
• Shelter homes
• Counseling services
• Legal aid
• Medical assistance
• Rehabilitation programs

Safety Planning:
• Keep important documents ready
• Have emergency bag packed
• Identify safe places to go
• Inform trusted contacts
• Know escape routes

You deserve to live without fear. Help is available! 💙
        """
    
    def get_harassment_help(self, state):
        """Get harassment assistance information"""
        return f"""
🚫 Harassment Help in {state}:

Types of Harassment:
• Workplace harassment
• Street harassment
• Online harassment
• Sexual harassment
• Stalking

Immediate Actions:
• Document everything
• Report to authorities
• Inform trusted contacts
• Seek legal advice
• File police complaint

Legal Provisions:
• Sexual Harassment of Women at Workplace Act
• Section 354 IPC (Assault on women)
• Section 509 IPC (Word, gesture to insult modesty)
• IT Act for cyber harassment

Reporting Mechanisms:
• Police complaint (100)
• Women's cell
• Internal complaints committee (workplace)
• Online portals
• NGO assistance

Support Available:
• Counseling services
• Legal aid
• Protection orders
• Witness protection
• Compensation

Stand up, speak out, seek help! 💪
        """
    
    def get_general_response(self, state):
        """Get general helpful response"""
        return f"""
🤖 I'm here to help with safety and security in {state}!

I can assist you with:
• 🚨 Emergency contacts and procedures
• 👮‍♀️ Police and law enforcement info
• 🏥 Medical emergency guidance
• 👩 Women's safety resources
• ⚖️ Legal assistance information
• 🚗 Transportation safety tips
• 💻 Cyber security guidance
• 🏠 Domestic violence support
• 📊 Crime statistics and trends

Quick Emergency Numbers:
• All Emergencies: 112
• Police: 100
• Women Helpline: 181
• Medical Emergency: 108

Just ask me anything about safety, and I'll provide state-specific information and guidance. Your safety is my priority! 🛡️

What would you like to know about?
        """

def show_enhanced_chatbot_interface(state):
    """Display the enhanced chatbot interface"""
    
    # Initialize chatbot
    if 'enhanced_chatbot' not in st.session_state:
        st.session_state.enhanced_chatbot = EnhancedChatbot()
    
    chatbot = st.session_state.enhanced_chatbot
    
    # Chat interface
    st.markdown(f"## 🤖 Enhanced AI Safety Assistant - {state}")
    st.markdown("*Advanced AI with state-specific knowledge and emergency detection*")
    
    # Quick action buttons
    st.markdown("### 🚀 Quick Actions")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    quick_actions = [
        ("🚨 Emergency", "I need emergency help right now!"),
        ("👩 Women Safety", "Tell me about women's safety resources"),
        ("🏥 Medical Help", "I need medical emergency information"),
        ("👮‍♀️ Police Info", "Give me police contact information"),
        ("⚖️ Legal Aid", "I need legal assistance information")
    ]
    
    for i, (button_text, message) in enumerate(quick_actions):
        col = [col1, col2, col3, col4, col5][i]
        with col:
            if st.button(button_text, key=f"quick_{i}"):
                response = chatbot.get_contextual_response(message, state)
                st.session_state.chat_messages = st.session_state.get('chat_messages', [])
                st.session_state.chat_messages.append({"role": "user", "content": message})
                st.session_state.chat_messages.append({"role": "assistant", "content": response})
                st.rerun()
    
    # Chat input
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_message = st.text_input("💬 Type your message:", key="chat_input", placeholder="Ask me about safety, emergencies, or any security concerns...")
    
    with col2:
        if st.button("🚀 Send", key="send_message"):
            if user_message:
                response = chatbot.get_contextual_response(user_message, state)
                
                # Store conversation
                if 'chat_messages' not in st.session_state:
                    st.session_state.chat_messages = []
                
                st.session_state.chat_messages.append({"role": "user", "content": user_message})
                st.session_state.chat_messages.append({"role": "assistant", "content": response})
                
                st.rerun()
    
    # Display chat history
    if 'chat_messages' in st.session_state and st.session_state.chat_messages:
        st.markdown("### 💬 Conversation History")
        
        # Show last 10 messages
        recent_messages = st.session_state.chat_messages[-10:]
        
        for message in recent_messages:
            if message["role"] == "user":
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1rem; border-radius: 15px; margin: 0.5rem 0; color: white;">
                    <strong>👤 You:</strong> {message["content"]}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); padding: 1rem; border-radius: 15px; margin: 0.5rem 0;">
                    <strong>🤖 AI Assistant:</strong><br>{message["content"]}
                </div>
                """, unsafe_allow_html=True)
    
    # Voice input section (placeholder)
    st.markdown("### 🎤 Voice Interaction")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🎤 Start Voice Input", key="voice_input"):
            st.info("🎤 Voice input activated")
            st.write("Speak your question after clicking the button below:")
            
            # Voice input placeholder
            voice_text = st.text_input("Voice will be converted to text here:", key="voice_converted")
            
            if voice_text:
                # Process voice input as regular chat
                response = chatbot.get_contextual_response(voice_text, state)
                
                if 'chat_messages' not in st.session_state:
                    st.session_state.chat_messages = []
                
                st.session_state.chat_messages.append({"role": "user", "content": voice_text})
                st.session_state.chat_messages.append({"role": "assistant", "content": response})
                
                # Auto-speak the response
                from text_to_speech import speak_message
                speak_message(response)
                
                st.rerun()
    
    with col2:
        if st.button("🔊 Text to Speech", key="text_to_speech"):
            from text_to_speech import speak_message
            if 'chat_messages' in st.session_state and st.session_state.chat_messages:
                last_message = st.session_state.chat_messages[-1]
                if last_message['role'] == 'assistant':
                    speak_message(last_message['content'])
                else:
                    speak_message("No AI response to read")
            else:
                speak_message("Welcome to the AI Safety Assistant")
    
    # Language selection
    st.markdown("### 🌐 Language Support")
    state_info = chatbot.state_data.get(state, {})
    available_languages = state_info.get('languages', ['English', 'Hindi'])
    
    selected_language = st.selectbox("Select Language:", available_languages)
    
    if selected_language != 'English':
        st.info(f"🌐 Chatbot responses would be translated to {selected_language}")
    
    # Clear chat history
    if st.button("🗑️ Clear Chat History", key="clear_chat"):
        st.session_state.chat_messages = []
        st.success("✅ Chat history cleared!")
        st.rerun()

if __name__ == "__main__":
    # Test the chatbot
    show_enhanced_chatbot_interface("Delhi")