import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("logs/parsed_logs.csv")

df["url_length"] = df["url"].str.len()
features = df[["url_length"]]

model = IsolationForest(contamination=0.2, random_state=42)
df["anomaly"] = model.fit_predict(features)

anomalies = df[df["anomaly"] == -1]

print("\n[!] Eventos anómalos detectados:")
print(anomalies[["ip", "url"]] if not anomalies.empty else "No detectados")
