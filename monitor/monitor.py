
import time
import requests
from dotenv import load_dotenv
from monitor.alerts import send_alert

# Load email settings from .env
load_dotenv()

APP_URL = "http://127.0.0.1:5003/health"


def monitor_application():

    print("================================")
    print("   CLOUDOPS SCOPE MONITORING SYSTEM")
    print("================================")
    print("Monitoring started...")
    print("Checking application every 10 seconds.\n")

    was_online = None

    while True:
        try:
            response = requests.get(APP_URL, timeout=5)

            if response.status_code == 200:

                print("CloudOps Scope is ONLINE")

                if was_online is False:
                    send_alert(
                        "CloudOps Scope: Application Recovered",
                        "CloudOps Scope is ONLINE again. "
                        "The application is responding successfully."
                    )

                was_online = True

            else:

                print("CloudOps Scope is OFFLINE")

                if was_online is not False:
                    send_alert(
                        "CloudOps Scope Alert: Application Offline",
                        "CloudOps Scope health check failed. "
                        "Please check the application."
                    )

                was_online = False

        except requests.RequestException:

            print("CloudOps Scope is OFFLINE")

            if was_online is not False:
                send_alert(
                    "CloudOps Scope Alert: Application Offline",
                    "CloudOps Scope is not responding. "
                    "Please check the application."
                )

            was_online = False

        time.sleep(10)


if __name__ == "__main__":
    monitor_application()
