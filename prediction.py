import pandas as pd
from sklearn.ensemble import IsolationForest

# ===============================
# 1️⃣ Load your crate data
# Replace this with your real data file or JSON
data = [
    {'crate_id': 'crate_001', 'ts': '2025-08-30T06:28:44.479590', 'temperature_c': 25.43, 'humidity_pct': 71.97, 'lat': 28.70802, 'lon': 77.09327, 'vib': 2.37},
    {'crate_id': 'crate_002', 'ts': '2025-08-30T06:28:44.479689', 'temperature_c': 25.56, 'humidity_pct': 74.74, 'lat': 28.70108, 'lon': 77.09655, 'vib': 4.72},
    {'crate_id': 'crate_003', 'ts': '2025-08-30T06:28:44.479717', 'temperature_c': 26.55, 'humidity_pct': 66.8, 'lat': 28.70483, 'lon': 77.10335, 'vib': 2.7},
    {'crate_id': 'crate_001', 'ts': '2025-08-30T06:28:46.479881', 'temperature_c': 28.8, 'humidity_pct': 70.1, 'lat': 28.69481, 'lon': 77.10043, 'vib': 0.57},
    {'crate_id': 'crate_002', 'ts': '2025-08-30T06:28:46.479972', 'temperature_c': 27.89, 'humidity_pct': 60.56, 'lat': 28.69582, 'lon': 77.1089, 'vib': 0.01},
    {'crate_id': 'crate_003', 'ts': '2025-08-30T06:28:46.479999', 'temperature_c': 25.75, 'humidity_pct': 74.92, 'lat': 28.69315, 'lon': 77.10279, 'vib': 4.55},
    {'crate_id': 'crate_001', 'ts': '2025-08-30T06:28:48.480446', 'temperature_c': 26.75, 'humidity_pct': 72.03, 'lat': 28.69688, 'lon': 77.10597, 'vib': 4.58},
    {'crate_id': 'crate_002', 'ts': '2025-08-30T06:28:48.480568', 'temperature_c': 28.22, 'humidity_pct': 63.89, 'lat': 28.69749, 'lon': 77.09923, 'vib': 4.89},
    {'crate_id': 'crate_003', 'ts': '2025-08-30T06:28:48.480610', 'temperature_c': 26.63, 'humidity_pct': 61.01, 'lat': 28.70877, 'lon': 77.10025, 'vib': 2.1},
]


df = pd.DataFrame(data)

# ===============================
# 2️⃣ Preprocessing
df['ts'] = pd.to_datetime(df['ts'])  # convert timestamp to datetime
df = df.sort_values(by=['crate_id', 'ts']).reset_index(drop=True)  # sort per crate

# ===============================
# 3️⃣ Feature engineering
# Compute difference from previous tick per crate
df['temp_diff'] = df.groupby('crate_id')['temperature_c'].diff().fillna(0)
df['humidity_diff'] = df.groupby('crate_id')['humidity_pct'].diff().fillna(0)
df['vib_diff'] = df.groupby('crate_id')['vib'].diff().fillna(0)

# Compute rolling mean and std for last 3 readings per crate
df['temp_roll_mean_3'] = df.groupby('crate_id')['temperature_c'].rolling(window=3, min_periods=1).mean().reset_index(0, drop=True)
df['humidity_roll_mean_3'] = df.groupby('crate_id')['humidity_pct'].rolling(window=3, min_periods=1).mean().reset_index(0, drop=True)
df['vib_roll_mean_3'] = df.groupby('crate_id')['vib'].rolling(window=3, min_periods=1).mean().reset_index(0, drop=True)

df['temp_roll_std_3'] = df.groupby('crate_id')['temperature_c'].rolling(window=3, min_periods=1).std().fillna(0).reset_index(0, drop=True)
df['humidity_roll_std_3'] = df.groupby('crate_id')['humidity_pct'].rolling(window=3, min_periods=1).std().fillna(0).reset_index(0, drop=True)
df['vib_roll_std_3'] = df.groupby('crate_id')['vib'].rolling(window=3, min_periods=1).std().fillna(0).reset_index(0, drop=True)

# ===============================
# 4️⃣ Prepare features for ML
features = ['temperature_c', 'humidity_pct', 'vib',
            'temp_diff', 'humidity_diff', 'vib_diff',
            'temp_roll_mean_3', 'humidity_roll_mean_3', 'vib_roll_mean_3',
            'temp_roll_std_3', 'humidity_roll_std_3', 'vib_roll_std_3']

X = df[features]

# ===============================
# 5️⃣ Train Isolation Forest (anomaly detector)
model = IsolationForest(contamination=0.1, random_state=42)
model.fit(X)

# ===============================
# 6️⃣ Predict anomalies
df['anomaly_score'] = model.decision_function(X)
df['is_bad'] = model.predict(X)  # -1 = anomaly, 1 = normal
df['is_bad'] = df['is_bad'].map({1: 0, -1: 1})  # 0 = good, 1 = bad

# ===============================
# 7️⃣ View results
print(df[['crate_id', 'ts', 'temperature_c', 'humidity_pct', 'vib', 'is_bad']])

# ===============================
# 8️⃣ Save results to CSV
df.to_csv('crate_anomalies_improved.csv', index=False)
