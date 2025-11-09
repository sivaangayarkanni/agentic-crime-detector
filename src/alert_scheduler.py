import schedule
import time
from datetime import datetime
from alerting_system import CrimeAlertingSystem
from alert_config import ALERT_CONFIG, ALERT_RECIPIENTS, SCHEDULE_CONFIG

class AlertScheduler:
    def __init__(self):
        self.alerting = CrimeAlertingSystem(ALERT_CONFIG)
    
    def daily_check(self):
        """Daily crime risk check"""
        print(f"[{datetime.now()}] Running daily crime risk check...")
        
        results = self.alerting.send_all_alerts(
            email_recipients=ALERT_RECIPIENTS['email'],
            phone_numbers=ALERT_RECIPIENTS['phone']
        )
        
        print(f"Daily check results: {results}")
    
    def weekly_report(self):
        """Weekly comprehensive report"""
        print(f"[{datetime.now()}] Generating weekly crime report...")
        
        # Generate more detailed weekly analysis
        alerts = self.alerting.check_alerts()
        
        if alerts:
            print(f"Weekly report: {len(alerts)} areas need attention")
            # Send detailed report
            self.alerting.send_all_alerts(
                email_recipients=ALERT_RECIPIENTS['email']
            )
        else:
            print("Weekly report: All areas within safe thresholds")
    
    def setup_schedule(self):
        """Setup scheduled tasks"""
        # Daily check at 8 AM
        schedule.every().day.at("08:00").do(self.daily_check)
        
        # Weekly report on Monday at 9 AM
        schedule.every().monday.at("09:00").do(self.weekly_report)
        
        print("Alert scheduler configured:")
        print("- Daily checks at 8:00 AM")
        print("- Weekly reports on Monday at 9:00 AM")
    
    def run(self):
        """Run the scheduler"""
        self.setup_schedule()
        
        print("Alert scheduler started. Press Ctrl+C to stop.")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except KeyboardInterrupt:
            print("Alert scheduler stopped.")

if __name__ == "__main__":
    scheduler = AlertScheduler()
    
    # For demo, run immediate check
    print("Running immediate alert check...")
    scheduler.daily_check()
    
    # Uncomment to run continuous scheduler
    # scheduler.run()