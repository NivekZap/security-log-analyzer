import pandas as pd
import re

log_file = "logs/access.log"
output_file = "logs/parsed_logs.csv"

pattern = re.compile(
    r'(?P<ip>\S+) .* "(?P<method>\S+) (?P<url>\S+).*" (?P<status>\d+)'
)

rows = []

with open(log_file, "r", encoding="utf-8") as file:
    for line in file:
        match = pattern.search(line)
        if match:
            rows.append(match.groupdict())

df = pd.DataFrame(rows)
df.to_csv(output_file, index=False)

print("[+] Logs parseados y guardados en parsed_logs.csv")
