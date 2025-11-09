# 🚀 Deployment Guide

## Quick Start

```bash
git clone https://github.com/yourusername/agentic-crime-detector.git
cd agentic-crime-detector
pip install -r requirements.txt
python run_enhanced_dashboard.py
```

## Docker Deployment

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501 8000
CMD ["python", "start_full_system.py"]
```

## Environment Variables

```bash
# .env file
DATABASE_URL=sqlite:///crime_data.db
DEBUG=True
LOG_LEVEL=INFO
```

## Production Setup

1. **Backend**: `uvicorn src.backend_api:app --host 0.0.0.0 --port 8000`
2. **Frontend**: `streamlit run run_dashboard.py --server.port 8501`

## Cloud Deployment

- **Heroku**: Use `Procfile`
- **AWS**: Deploy on EC2 or ECS
- **Azure**: Use Container Instances
- **GCP**: Deploy on Cloud Run