from setuptools import setup, find_packages

setup(
    name="agentic-crime-detector",
    version="3.0.0",
    description="AI-Powered Crime Intelligence Dashboard for India",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "streamlit>=1.28.0",
        "pandas>=1.5.0",
        "numpy>=1.21.0",
        "plotly>=5.0.0",
        "fastapi>=0.68.0",
        "uvicorn>=0.15.0",
        "requests>=2.25.0",
        "qrcode[pil]>=7.0.0",
        "pyttsx3>=2.90",
        "gtts>=2.2.0",
        "scikit-learn>=1.0.0"
    ],
    python_requires=">=3.8",
)