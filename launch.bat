@echo off
echo Starting Crime Detection Dashboard...
cd src
streamlit run master_dashboard.py --server.port 8504
pause