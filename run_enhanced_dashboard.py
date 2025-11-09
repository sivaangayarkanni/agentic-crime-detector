#!/usr/bin/env python3
"""
Enhanced Crime Intelligence Dashboard Launcher
=============================================

This script launches the Enhanced Crime Intelligence Dashboard with:
- State-based selection and features
- Enhanced AI chatbot with emergency detection
- Advanced women's safety features
- Mobile integration capabilities
- Government portals integration
- Animations and interactive elements

Usage:
    python run_enhanced_dashboard.py

Features:
- Multi-role authentication (Admin, Police, Women Safety, User)
- State-specific crime intelligence
- Enhanced AI chatbot with voice support
- Mobile app integration with QR codes
- Government portals and official resources
- Advanced women's safety center
- Emergency SOS functionality
- Real-time animations and videos

Default Accounts:
- Admin: admin / admin123
- Police: police_officer / police123
- Women Safety: women_safety / women123
- User: user / user123
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Main launcher function for enhanced dashboard"""
    try:
        # Import and run enhanced login page
        from login_page import login_page
        
        print("🚀 Starting Enhanced Crime Intelligence Dashboard...")
        print("🇮🇳 State-based Crime Prevention System")
        print("🤖 Enhanced AI Chatbot with Emergency Detection")
        print("👩 Advanced Women's Safety Features")
        print("📱 Mobile Integration & QR Codes")
        print("🏛️ Government Portals Integration")
        print("🎥 Safety Videos & Training")
        print("=" * 60)
        print("Authentication Required")
        print("=" * 60)
        
        login_page()

    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("Please ensure all required packages are installed:")
        print("pip install -r requirements.txt")
        print("\nMissing packages might include:")
        print("- qrcode[pil] (for QR code generation)")
        print("- Pillow (for image processing)")
        print("- streamlit-webrtc (for voice features)")
        print("- speech-recognition (for voice input)")
        print("- pyttsx3 (for text-to-speech)")
        print("- gtts (for Google text-to-speech)")
        sys.exit(1)

    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please check your installation and try again.")
        sys.exit(1)

if __name__ == "__main__":
    print("Enhanced Crime Intelligence Dashboard")
    print("State-based AI-Powered Crime Prevention System")
    print("=" * 60)
    main()