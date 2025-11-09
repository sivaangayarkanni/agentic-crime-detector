#!/usr/bin/env python3
"""
Backend Server Launcher
=======================
Starts the FastAPI backend server for the Crime Intelligence Dashboard
"""

import subprocess
import sys
import os

def start_backend():
    """Start the FastAPI backend server"""
    try:
        # Change to src directory
        os.chdir(os.path.join(os.path.dirname(__file__), 'src'))
        
        print("🚀 Starting Crime Intelligence Backend Server...")
        print("📡 API will be available at: http://localhost:8000")
        print("📖 API Documentation: http://localhost:8000/docs")
        print("=" * 50)
        
        # Start the FastAPI server
        subprocess.run([sys.executable, "-m", "uvicorn", "backend_api:app", "--reload", "--host", "0.0.0.0", "--port", "8000"])
        
    except KeyboardInterrupt:
        print("\n🛑 Backend server stopped")
    except Exception as e:
        print(f"❌ Error starting backend: {e}")

if __name__ == "__main__":
    start_backend()