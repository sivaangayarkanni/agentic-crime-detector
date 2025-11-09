import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Alert configuration
ALERT_CONFIG = {
    'email': {
        'smtp_server': 'smtp.gmail.com',
        'smtp_port': 587,
        'username': os.getenv('EMAIL_USERNAME', ''),
        'password': os.getenv('EMAIL_PASSWORD', ''),
        'from_email': os.getenv('FROM_EMAIL', '')
    },
    'telegram': {
        'bot_token': os.getenv('TELEGRAM_BOT_TOKEN', ''),
        'chat_id': os.getenv('TELEGRAM_CHAT_ID', '')
    },
    'slack': {
        'webhook_url': os.getenv('SLACK_WEBHOOK_URL', '')
    },
    'twilio': {
        'account_sid': os.getenv('TWILIO_ACCOUNT_SID', ''),
        'auth_token': os.getenv('TWILIO_AUTH_TOKEN', ''),
        'from_phone': os.getenv('TWILIO_FROM_PHONE', ''),
        'to_phone': os.getenv('TWILIO_TO_PHONE', '')
    }
}

# Alert recipients
ALERT_RECIPIENTS = {
    'email': [
        'police.chief@example.com',
        'security.admin@example.com',
        'crime.analyst@example.com'
    ],
    'phone': [
        '+1234567890',  # Police chief
        '+0987654321'   # Security admin
    ]
}

# Alert thresholds (can be customized)
ALERT_THRESHOLDS = {
    'total_crimes': 1500,
    'womens_safety_score': 200,
    'property_crime_score': 500,
    'fraud_financial_score': 100,
    'police_justice_score': 150
}

# Schedule configuration
SCHEDULE_CONFIG = {
    'daily_check': '08:00',      # Daily at 8 AM
    'weekly_report': 'MON 09:00', # Monday at 9 AM
    'monthly_report': '1 10:00'   # 1st of month at 10 AM
}