import time
from datetime import datetime
from alerting_system import CrimeAlertingSystem

class CrimeMonitor:
    def __init__(self):
        self.alerting = CrimeAlertingSystem()
    
    def run_monitoring(self):
        print("Crime monitoring started...")
        while True:
            alerts = self.alerting.check_alerts()
            if alerts:
                print(f"[{datetime.now()}] {len(alerts)} high-risk areas detected")
                # Send alerts
                self.alerting.send_all_alerts()
            time.sleep(3600)  # Check every hour

if __name__ == "__main__":
    monitor = CrimeMonitor()
    monitor.run_monitoring()