# hot_truck.py
# Scenario where the transport truck gets hot over time.
# Temperature and humidity gradually rise with each simulation tick.
def hot_truck(temp, humidity, tick):
    # temp rises 0.05°C per tick, humidity rises 0.02% per tick
    temp += tick * 0.05
    humidity += tick * 0.02
    return round(temp, 2), round(humidity, 2)
