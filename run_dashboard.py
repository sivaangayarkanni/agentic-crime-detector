#!/usr/bin/env python3
"""
Crime Intelligence Dashboard Launcher
====================================

This script launches the Crime Intelligence Dashboard with authentication.

Usage:
    python run_dashboard.py

Features:
- Multi-role authentication (Admin, Police, Women Safety, User)
- Role-based access control
- Purple-themed UI
- AI-powered crime prevention system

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
    """Main launcher function"""
    try:
        # Import and run login page
        from login_page import login_page
        login_page()

    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("Please ensure all required packages are installed:")
        print("pip install -r requirements.txt")
        sys.exit(1)

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("Starting Crime Intelligence Dashboard...")
    print("Authentication Required")
    print("=" * 50)
    main()