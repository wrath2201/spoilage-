# telemetry_generator.py
# Defines a function that generates one telemetry JSON payload for a crate.
# Handles random base values for temp/humidity/GPS and applies scenario logic if provided.
import random
from datetime import datetime

def generate_telemetry(crate_id, scenario_func=None, tick=0):
    temp = round(random.uniform(25, 30), 2)
    humidity = round(random.uniform(60, 75), 2)
    lat = round(28.7 + random.uniform(-0.01, 0.01), 5)
    lon = round(77.1 + random.uniform(-0.01, 0.01), 5)

    # Simple vibration metric (0 = no vibration, higher = more shake)
    vibration = round(random.uniform(0, 5), 2)

    if scenario_func:
        temp, humidity = scenario_func(temp, humidity, tick)

    return {
        "crate_id": crate_id,
        "ts": datetime.utcnow().isoformat(),
        "temperature_c": temp,
        "humidity_pct": humidity,
        "lat": lat,
        "lon": lon,
        "vib":vibration
    }
