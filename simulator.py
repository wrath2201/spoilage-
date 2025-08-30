# simulator.py
# Main entry point for the simulation.
# Loads settings, applies selected scenario, generates telemetry for all crates,
# prints the data, and sends it to the backend in a loop.
import time
import csv
from config import settings
from utils.telemetry_generator import generate_telemetry
from utils.sender import send_to_backend

# Select scenario
scenario_func = None
if settings.SCENARIO == "hot_truck":
    from scenarios.hot_truck import hot_truck as scenario_func

MAX_TICKS = 3  # number of iterations

# Open CSV file once
with open("telemetry_data.csv", mode="w", newline="") as csvfile:
    fieldnames = ["crate_id", "ts", "temperature_c", "humidity_pct", "lat", "lon", "vib"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    tick = 0
    i = 0
    while tick < MAX_TICKS:
        for crate in settings.CRATES:
            data = generate_telemetry(crate, scenario_func, tick)

            # Always print to console (for debugging / demo)
            print(i, data)

            # Save to CSV
            writer.writerow(data)

            # Send only if SEND_TO_BACKEND is True
            if settings.SEND_TO_BACKEND:
                send_to_backend(data, settings.BACKEND_URL)
            i += 1

        tick += 1
        time.sleep(settings.UPDATE_INTERVAL)



