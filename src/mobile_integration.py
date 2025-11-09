"""
Mobile Integration Module for Crime Intelligence Dashboard
========================================================

This module provides mobile app integration features including:
- Emergency SOS functionality
- Location tracking
- Push notifications
- Offline safety features
"""

import streamlit as st
import qrcode
from io import BytesIO
import base64

def show_mobile_integration_features():
    """Display mobile integration features"""
    
    st.markdown("## 📱 Mobile App Integration")
    st.markdown("*Connect your mobile device for enhanced safety features*")
    
    # Mobile app download section
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📲 Download Mobile App")
        
        # Generate QR code for app download
        qr_data = "https://play.google.com/store/apps/details?id=com.crimeintelligence.safety"
        qr_code = generate_qr_code(qr_data)
        
        st.image(qr_code, caption="Scan to download Android App", width=200)
        
        st.markdown("""
        **Features:**
        - 🚨 One-tap emergency SOS
        - 📍 Real-time location sharing
        - 🔔 Smart safety notifications
        - 🤖 AI-powered threat detection
        - 👥 Trusted contacts network
        """)
    
    with col2:
        st.markdown("### ⚙️ Mobile Settings")
        
        # Mobile configuration
        enable_location = st.checkbox("📍 Enable Location Tracking", value=True)
        enable_notifications = st.checkbox("🔔 Enable Push Notifications", value=True)
        emergency_mode = st.checkbox("🚨 Emergency Mode", help="Activates enhanced monitoring")
        
        if enable_location:
            st.success("✅ Location services enabled")
            location_accuracy = st.selectbox("Location Accuracy", ["High", "Medium", "Low"])
        
        if enable_notifications:
            st.success("✅ Notifications enabled")
            notification_types = st.multiselect("Notification Types", [
                "Emergency Alerts",
                "Safety Reminders", 
                "Crime Updates",
                "Weather Warnings"
            ], default=["Emergency Alerts"])
        
        if emergency_mode:
            st.warning("⚠️ Emergency mode activated - Enhanced monitoring enabled")
    
    # Emergency features
    st.markdown("### 🚨 Emergency Features")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **🚨 SOS Button**
        - Press and hold for 3 seconds
        - Sends location to emergency contacts
        - Activates loud alarm
        - Auto-calls emergency services
        """)
        
        if st.button("🚨 Test SOS", type="primary"):
            show_sos_test()
    
    with col2:
        st.markdown("""
        **📍 Location Sharing**
        - Real-time GPS tracking
        - Share with trusted contacts
        - Geofencing alerts
        - Safe zone notifications
        """)
        
        if st.button("📍 Share Location"):
            show_location_sharing()
    
    with col3:
        st.markdown("""
        **🔔 Smart Alerts**
        - Crime area warnings
        - Weather emergencies
        - Safety check-ins
        - Suspicious activity alerts
        """)
        
        if st.button("🔔 Configure Alerts"):
            show_alert_configuration()
    
    # Integration code examples
    st.markdown("### 💻 Integration Code Examples")
    
    code_tabs = st.tabs(["Android", "iOS", "React Native", "Flutter"])
    
    with code_tabs[0]:
        st.markdown("#### Android Integration")
        st.code("""
// Android Emergency SOS Implementation
public class EmergencySOSService extends Service {
    private static final int SOS_HOLD_DURATION = 3000; // 3 seconds
    
    @Override
    public void onCreate() {
        super.onCreate();
        setupSOSButton();
        setupLocationServices();
    }
    
    private void setupSOSButton() {
        // Volume button combination for SOS
        registerReceiver(new BroadcastReceiver() {
            @Override
            public void onReceive(Context context, Intent intent) {
                if (Intent.ACTION_SCREEN_OFF.equals(intent.getAction())) {
                    startSOSCountdown();
                }
            }
        }, new IntentFilter(Intent.ACTION_SCREEN_OFF));
    }
    
    private void triggerEmergencySOS() {
        // Send location to emergency contacts
        LocationManager locationManager = (LocationManager) getSystemService(LOCATION_SERVICE);
        Location location = locationManager.getLastKnownLocation(LocationManager.GPS_PROVIDER);
        
        // Send SMS to emergency contacts
        sendEmergencySMS(location);
        
        // Play loud alarm
        playEmergencyAlarm();
        
        // Call emergency services
        if (autoCallEnabled) {
            callEmergencyServices();
        }
    }
    
    private void sendEmergencySMS(Location location) {
        SmsManager smsManager = SmsManager.getDefault();
        String message = "EMERGENCY! I need help. Location: " + 
                        location.getLatitude() + "," + location.getLongitude();
        
        for (String contact : emergencyContacts) {
            smsManager.sendTextMessage(contact, null, message, null, null);
        }
    }
}
        """, language="java")
    
    with code_tabs[1]:
        st.markdown("#### iOS Integration")
        st.code("""
// iOS Emergency SOS Implementation
import CoreLocation
import MessageUI

class EmergencySOSManager: NSObject, CLLocationManagerDelegate {
    private let locationManager = CLLocationManager()
    private var emergencyContacts: [String] = []
    
    override init() {
        super.init()
        setupLocationServices()
        setupSOSGesture()
    }
    
    private func setupLocationServices() {
        locationManager.delegate = self
        locationManager.requestWhenInUseAuthorization()
        locationManager.desiredAccuracy = kCLLocationAccuracyBest
    }
    
    private func setupSOSGesture() {
        // Triple press side button for SOS
        let sosGesture = UITapGestureRecognizer(target: self, action: #selector(handleSOSGesture))
        sosGesture.numberOfTapsRequired = 3
        // Add to main window
    }
    
    @objc private func handleSOSGesture() {
        triggerEmergencySOS()
    }
    
    private func triggerEmergencySOS() {
        // Get current location
        locationManager.requestLocation()
        
        // Send emergency messages
        sendEmergencyMessages()
        
        // Play alarm sound
        playEmergencyAlarm()
        
        // Optionally call emergency services
        if autoCallEnabled {
            callEmergencyServices()
        }
    }
    
    private func sendEmergencyMessages() {
        guard let location = locationManager.location else { return }
        
        let message = "EMERGENCY! I need help. Location: \\(location.coordinate.latitude),\\(location.coordinate.longitude)"
        
        for contact in emergencyContacts {
            // Send SMS using MessageUI framework
            sendSMS(to: contact, message: message)
        }
    }
}
        """, language="swift")
    
    with code_tabs[2]:
        st.markdown("#### React Native Integration")
        st.code("""
// React Native Emergency SOS Implementation
import React, { useEffect, useState } from 'react';
import { Alert, Vibration } from 'react-native';
import Geolocation from '@react-native-community/geolocation';
import SendSMS from 'react-native-sms';

const EmergencySOSComponent = () => {
  const [location, setLocation] = useState(null);
  const [emergencyContacts, setEmergencyContacts] = useState([]);
  
  useEffect(() => {
    setupLocationTracking();
    setupSOSListener();
  }, []);
  
  const setupLocationTracking = () => {
    Geolocation.getCurrentPosition(
      (position) => {
        setLocation(position.coords);
      },
      (error) => console.log(error),
      { enableHighAccuracy: true, timeout: 20000, maximumAge: 1000 }
    );
  };
  
  const triggerEmergencySOS = async () => {
    try {
      // Vibrate phone
      Vibration.vibrate([1000, 2000, 3000], true);
      
      // Get current location
      const currentLocation = await getCurrentLocation();
      
      // Send emergency SMS
      await sendEmergencySMS(currentLocation);
      
      // Play alarm sound
      playEmergencyAlarm();
      
      // Show emergency alert
      Alert.alert(
        'Emergency SOS Activated',
        'Emergency contacts have been notified',
        [{ text: 'OK' }]
      );
      
    } catch (error) {
      console.error('SOS Error:', error);
    }
  };
  
  const sendEmergencySMS = async (location) => {
    const message = `EMERGENCY! I need help. Location: ${location.latitude},${location.longitude}`;
    
    for (const contact of emergencyContacts) {
      await SendSMS.send({
        body: message,
        recipients: [contact],
        successTypes: ['sent', 'queued'],
      });
    }
  };
  
  return (
    // SOS Button Component
    <TouchableOpacity
      onLongPress={triggerEmergencySOS}
      delayLongPress={3000}
      style={styles.sosButton}
    >
      <Text style={styles.sosText}>SOS</Text>
    </TouchableOpacity>
  );
};
        """, language="javascript")
    
    with code_tabs[3]:
        st.markdown("#### Flutter Integration")
        st.code("""
// Flutter Emergency SOS Implementation
import 'package:flutter/material.dart';
import 'package:geolocator/geolocator.dart';
import 'package:telephony/telephony.dart';
import 'package:vibration/vibration.dart';

class EmergencySOSService {
  final Telephony telephony = Telephony.instance;
  List<String> emergencyContacts = [];
  
  Future<void> triggerEmergencySOS() async {
    try {
      // Start vibration
      if (await Vibration.hasVibrator()) {
        Vibration.vibrate(pattern: [500, 1000, 500, 2000]);
      }
      
      // Get current location
      Position position = await Geolocator.getCurrentPosition(
        desiredAccuracy: LocationAccuracy.high
      );
      
      // Send emergency SMS
      await sendEmergencySMS(position);
      
      // Play alarm sound
      await playEmergencyAlarm();
      
      // Show notification
      showEmergencyNotification();
      
    } catch (e) {
      print('Emergency SOS Error: $e');
    }
  }
  
  Future<void> sendEmergencySMS(Position position) async {
    String message = 'EMERGENCY! I need help. Location: ${position.latitude},${position.longitude}';
    
    for (String contact in emergencyContacts) {
      await telephony.sendSms(
        to: contact,
        message: message,
      );
    }
  }
  
  Future<void> playEmergencyAlarm() async {
    // Implementation for playing loud alarm sound
    // Using audio players package
  }
  
  void showEmergencyNotification() {
    // Show local notification that SOS has been activated
  }
}

class SOSButton extends StatefulWidget {
  @override
  _SOSButtonState createState() => _SOSButtonState();
}

class _SOSButtonState extends State<SOSButton> {
  final EmergencySOSService _sosService = EmergencySOSService();
  
  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onLongPress: () {
        _sosService.triggerEmergencySOS();
      },
      child: Container(
        width: 100,
        height: 100,
        decoration: BoxDecoration(
          color: Colors.red,
          shape: BoxShape.circle,
        ),
        child: Center(
          child: Text(
            'SOS',
            style: TextStyle(
              color: Colors.white,
              fontSize: 24,
              fontWeight: FontWeight.bold,
            ),
          ),
        ),
      ),
    );
  }
}
        """, language="dart")

def generate_qr_code(data):
    """Generate QR code for mobile app download"""
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to base64 for display
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    img_str = base64.b64encode(buffer.getvalue()).decode()
    
    return f"data:image/png;base64,{img_str}"

def show_sos_test():
    """Show SOS test functionality"""
    st.warning("🚨 SOS TEST MODE")
    st.info("📱 In real emergency, this would:")
    st.write("• Send location to emergency contacts")
    st.write("• Play loud alarm sound")
    st.write("• Vibrate phone continuously")
    st.write("• Auto-call emergency services (if enabled)")
    st.success("✅ SOS test completed successfully")

def show_location_sharing():
    """Show location sharing options"""
    st.info("📍 Location Sharing Options")
    
    sharing_options = st.multiselect("Share location with:", [
        "Emergency Contacts",
        "Family Members", 
        "Trusted Friends",
        "Local Police (Emergency Only)"
    ])
    
    duration = st.selectbox("Sharing Duration:", [
        "1 hour",
        "4 hours", 
        "8 hours",
        "24 hours",
        "Until manually stopped"
    ])
    
    if st.button("Start Sharing"):
        st.success(f"✅ Location sharing started for {duration}")

def show_alert_configuration():
    """Show alert configuration options"""
    st.info("🔔 Configure Smart Alerts")
    
    alert_types = {
        "Crime Alerts": st.checkbox("Crime in nearby area", value=True),
        "Weather Warnings": st.checkbox("Severe weather alerts", value=True),
        "Safety Check-ins": st.checkbox("Periodic safety reminders", value=False),
        "Geofence Alerts": st.checkbox("Entering/leaving safe zones", value=True),
        "Emergency Broadcasts": st.checkbox("Government emergency alerts", value=True)
    }
    
    notification_sound = st.selectbox("Alert Sound:", [
        "Default",
        "Loud Siren",
        "Gentle Chime", 
        "Vibration Only"
    ])
    
    if st.button("Save Alert Settings"):
        enabled_alerts = [alert for alert, enabled in alert_types.items() if enabled]
        st.success(f"✅ Configured {len(enabled_alerts)} alert types")

if __name__ == "__main__":
    show_mobile_integration_features()