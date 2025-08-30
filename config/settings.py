# settings.py
# Stores all configuration values for the simulator such as
# crate IDs, backend URL, update interval, and active scenario.
# Makes it easy to tweak simulation without touching main code.
CRATES = ["crate_001", "crate_002", "crate_003"]
BACKEND_URL = "http://localhost:5000/api/telemetry"
SEND_TO_BACKEND = False
UPDATE_INTERVAL = 2  # seconds
SCENARIO = "hot_truck"  # choose scenario: normal, hot_truck, delay
