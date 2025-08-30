# sender.py
# Responsible for sending generated telemetry data to the backend via HTTP POST.
# Contains error handling if backend is unavailable.
import requests

def send_to_backend(data, url):
    try:
        requests.post(url, json=data)
    except:
        print("Backend not reachable, skipping")
