@echo off
echo Starting Crime Intelligence System...
echo =====================================

echo Starting Backend Server...
start "Backend Server" python start_backend.py

echo Waiting for backend to start...
timeout /t 5 /nobreak > nul

echo Starting Frontend Dashboard...
start "Frontend Dashboard" python run_enhanced_dashboard.py

echo System started successfully!
echo Backend: http://localhost:8000
echo Frontend: http://localhost:8501
pause