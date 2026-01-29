import pandas as pd

df = pd.read_csv("logs/parsed_logs.csv")

patterns = ["'", "union", "select", "--", " or ", " and "]

df["sqli"] = df["url"].str.lower().apply(
    lambda x: any(p in x for p in patterns)
)

alerts = df[df["sqli"] == True]

print("\n[!] Posibles intentos de SQL Injection:")
print(alerts[["ip", "url"]] if not alerts.empty else "No detectados")
