import pandas as pd

df = pd.read_csv("logs/parsed_logs.csv")

attempts = df.groupby("ip").size()
suspects = attempts[attempts > 5]

print("\n[!] Posibles ataques de fuerza bruta:")
print(suspects if not suspects.empty else "No detectados")
