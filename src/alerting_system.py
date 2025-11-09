import pandas as pd
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import json
from data_pipeline import CrimeDataPipeline
from category_risk_model import CategoryRiskAnalyzer

class CrimeAlertingSystem:
    def __init__(self, config=None):
        self.pipeline = CrimeDataPipeline()
        self.analyzer = CategoryRiskAnalyzer()
        
        # Default config
        self.config = config or {
            'email': {
                'smtp_server': 'smtp.gmail.com',
                'smtp_port': 587,
                'username': '',
                'password': '',
                'from_email': ''
            },
            'telegram': {
                'bot_token': '',
                'chat_id': ''
            },
            'slack': {
                'webhook_url': ''
            },
            'twilio': {
                'account_sid': '',
                'auth_token': '',
                'from_phone': '',
                'to_phone': ''
            }
        }
        
        # Alert thresholds
        self.thresholds = {
            'total_crimes': 1500,
            'womens_safety_score': 200,
            'property_crime_score': 500,
            'fraud_financial_score': 100,
            'police_justice_score': 150
        }
    
    def check_alerts(self, year=None):
        """Check for areas exceeding risk thresholds"""
        risk_data = self.analyzer.analyze_risks(year)
        alerts = []
        
        for _, row in risk_data.iterrows():
            area_alerts = []
            
            # Check each threshold
            for metric, threshold in self.thresholds.items():
                if metric in row and row[metric] > threshold:
                    risk_level = "HIGH RISK"
                    if metric == 'total_crimes':
                        area_alerts.append(f"Total crimes: {row[metric]:.0f} (threshold: {threshold})")
                    else:
                        category = metric.replace('_score', '').replace('_', ' ').title()
                        area_alerts.append(f"{category}: {row[metric]:.0f} (threshold: {threshold})")
            
            if area_alerts:
                alerts.append({
                    'area': row['area'],
                    'year': row.get('year', 'N/A'),
                    'alerts': area_alerts,
                    'severity': 'HIGH' if len(area_alerts) >= 3 else 'MEDIUM'
                })
        
        return alerts
    
    def format_alert_message(self, alerts):
        """Format alerts into readable message"""
        if not alerts:
            return "No high-risk areas detected."
        
        message = f"🚨 CRIME RISK ALERT - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        
        high_priority = [a for a in alerts if a['severity'] == 'HIGH']
        medium_priority = [a for a in alerts if a['severity'] == 'MEDIUM']
        
        if high_priority:
            message += "🔴 HIGH PRIORITY AREAS:\n"
            for alert in high_priority:
                message += f"\n📍 {alert['area']} ({alert['year']}):\n"
                for item in alert['alerts']:
                    message += f"  • {item}\n"
        
        if medium_priority:
            message += "\n🟡 MEDIUM PRIORITY AREAS:\n"
            for alert in medium_priority:
                message += f"\n📍 {alert['area']} ({alert['year']}):\n"
                for item in alert['alerts']:
                    message += f"  • {item}\n"
        
        message += f"\nTotal areas requiring attention: {len(alerts)}"
        return message
    
    def send_email_alert(self, alerts, recipients):
        """Send email alerts"""
        if not self.config['email']['username']:
            return False, "Email configuration not set"
        
        try:
            message = self.format_alert_message(alerts)
            
            msg = MIMEMultipart()
            msg['From'] = self.config['email']['from_email']
            msg['To'] = ', '.join(recipients)
            msg['Subject'] = f"Crime Risk Alert - {len(alerts)} Areas Need Attention"
            
            msg.attach(MIMEText(message, 'plain'))
            
            server = smtplib.SMTP(self.config['email']['smtp_server'], self.config['email']['smtp_port'])
            server.starttls()
            server.login(self.config['email']['username'], self.config['email']['password'])
            
            for recipient in recipients:
                server.sendmail(self.config['email']['from_email'], recipient, msg.as_string())
            
            server.quit()
            return True, f"Email sent to {len(recipients)} recipients"
            
        except Exception as e:
            return False, f"Email error: {str(e)}"
    
    def send_telegram_alert(self, alerts):
        """Send Telegram alerts"""
        if not self.config['telegram']['bot_token']:
            return False, "Telegram configuration not set"
        
        try:
            message = self.format_alert_message(alerts)
            
            url = f"https://api.telegram.org/bot{self.config['telegram']['bot_token']}/sendMessage"
            data = {
                'chat_id': self.config['telegram']['chat_id'],
                'text': message,
                'parse_mode': 'HTML'
            }
            
            response = requests.post(url, data=data)
            
            if response.status_code == 200:
                return True, "Telegram alert sent"
            else:
                return False, f"Telegram error: {response.text}"
                
        except Exception as e:
            return False, f"Telegram error: {str(e)}"
    
    def send_slack_alert(self, alerts):
        """Send Slack alerts"""
        if not self.config['slack']['webhook_url']:
            return False, "Slack configuration not set"
        
        try:
            message = self.format_alert_message(alerts)
            
            payload = {
                'text': 'Crime Risk Alert',
                'attachments': [{
                    'color': 'danger' if any(a['severity'] == 'HIGH' for a in alerts) else 'warning',
                    'text': message,
                    'footer': 'Crime Detection System',
                    'ts': int(datetime.now().timestamp())
                }]
            }
            
            response = requests.post(
                self.config['slack']['webhook_url'],
                data=json.dumps(payload),
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                return True, "Slack alert sent"
            else:
                return False, f"Slack error: {response.text}"
                
        except Exception as e:
            return False, f"Slack error: {str(e)}"
    
    def send_sms_alert(self, alerts, phone_numbers):
        """Send SMS alerts via Twilio"""
        if not self.config['twilio']['account_sid']:
            return False, "Twilio configuration not set"
        
        try:
            from twilio.rest import Client
            
            client = Client(
                self.config['twilio']['account_sid'],
                self.config['twilio']['auth_token']
            )
            
            # Shortened message for SMS
            high_risk_areas = [a['area'] for a in alerts if a['severity'] == 'HIGH']
            message = f"CRIME ALERT: {len(alerts)} areas need attention. High risk: {', '.join(high_risk_areas[:3])}"
            
            sent_count = 0
            for phone in phone_numbers:
                client.messages.create(
                    body=message,
                    from_=self.config['twilio']['from_phone'],
                    to=phone
                )
                sent_count += 1
            
            return True, f"SMS sent to {sent_count} numbers"
            
        except Exception as e:
            return False, f"SMS error: {str(e)}"
    
    def send_all_alerts(self, year=None, email_recipients=None, phone_numbers=None):
        """Send alerts via all configured channels"""
        alerts = self.check_alerts(year)
        
        if not alerts:
            return {"status": "success", "message": "No alerts to send", "alerts": 0}
        
        results = {
            "alerts_count": len(alerts),
            "high_priority": len([a for a in alerts if a['severity'] == 'HIGH']),
            "channels": {}
        }
        
        # Send email alerts
        if email_recipients:
            success, message = self.send_email_alert(alerts, email_recipients)
            results["channels"]["email"] = {"success": success, "message": message}
        
        # Send Telegram alerts
        success, message = self.send_telegram_alert(alerts)
        results["channels"]["telegram"] = {"success": success, "message": message}
        
        # Send Slack alerts
        success, message = self.send_slack_alert(alerts)
        results["channels"]["slack"] = {"success": success, "message": message}
        
        # Send SMS alerts
        if phone_numbers:
            success, message = self.send_sms_alert(alerts, phone_numbers)
            results["channels"]["sms"] = {"success": success, "message": message}
        
        return results
    
    def schedule_alerts(self, schedule_config):
        """Schedule regular alert checks"""
        # This would integrate with a scheduler like APScheduler
        pass

if __name__ == "__main__":
    # Demo usage
    alerting = CrimeAlertingSystem()
    
    # Check for alerts
    alerts = alerting.check_alerts(2021)
    
    print(f"Found {len(alerts)} areas requiring attention:")
    for alert in alerts:
        print(f"\n{alert['area']} ({alert['severity']} priority):")
        for item in alert['alerts']:
            print(f"  • {item}")
    
    # Format message
    message = alerting.format_alert_message(alerts)
    print(f"\nAlert Message:\n{message}")
    
    # Demo sending (without actual credentials)
    print(f"\nDemo alert sending...")
    results = alerting.send_all_alerts(
        year=2021,
        email_recipients=["admin@example.com"],
        phone_numbers=["+1234567890"]
    )
    print(f"Results: {results}")