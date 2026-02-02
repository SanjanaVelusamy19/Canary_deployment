import requests
import subprocess
import time

PROM_ALERT_URL = "http://localhost:9090/api/v1/alerts"

def rollback():
    print("⚠️ Rolling back to app_v1 only")

    with open("nginx/nginx.conf", "r") as f:
        data = f.read()

    data = data.replace(
        "server app-v2:8000;",
        "# server app-v2:8000;"
    )

    with open("nginx/nginx.conf", "w") as f:
        f.write(data)

    subprocess.run(["docker", "compose", "restart", "nginx"])

while True:
    try:
        alerts = requests.get(PROM_ALERT_URL).json()
        for alert in alerts["data"]["alerts"]:
            if alert["labels"]["alertname"] == "AppV2HighErrorRate":
                rollback()
    except Exception as e:
        print("Error:", e)

    time.sleep(10)
