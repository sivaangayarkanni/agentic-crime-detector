import requests
import streamlit as st
import json

class BackendClient:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
    
    def get_states(self):
        try:
            response = requests.get(f"{self.base_url}/api/states")
            return response.json()["states"]
        except:
            return ["Delhi", "Maharashtra", "Karnataka", "Tamil Nadu"]
    
    def get_state_stats(self, state):
        try:
            response = requests.get(f"{self.base_url}/api/state/{state}/stats")
            return response.json()
        except:
            return {"total_crimes": 1247, "resolution_rate": "89%", "police_stations": 156}
    
    def get_emergency_contacts(self, state):
        try:
            response = requests.get(f"{self.base_url}/api/state/{state}/emergency")
            return response.json()
        except:
            return {"police": "100", "women": "181"}
    
    def send_sos_alert(self, location, contacts):
        try:
            data = {"location": location, "contacts": contacts}
            response = requests.post(f"{self.base_url}/api/emergency/sos", json=data)
            return response.json()
        except:
            return {"status": "error", "message": "Backend unavailable"}
    
    def get_chatbot_response(self, message, state):
        try:
            params = {"message": message, "state": state}
            response = requests.get(f"{self.base_url}/api/chatbot/response", params=params)
            return response.json()["response"]
        except:
            return f"I'm here to help with safety in {state}. Backend is currently offline."

# Initialize client
@st.cache_resource
def get_backend_client():
    return BackendClient()