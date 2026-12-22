import csv
import statistics

CSV_FILE = "attachments/case4_outbound_campaign_hourly.csv"

with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

print("Години, де abandon_rate_pct > 3:")
for row in rows:
    if float(row["abandon_rate_pct"]) > 3:
        print(f"  {row['hour']} - {float(row['abandon_rate_pct']):.1f}%")

median = statistics.median(float(row["avg_talk_time_sec"]) for row in rows)

print(f"\nГодини, де avg_talk_time_sec відхиляється від медіани ({median} с) більш ніж на 40%:")
for row in rows:
    talk_time = float(row["avg_talk_time_sec"])
    deviation = abs(talk_time - median) / median
    if deviation > 0.4:
        print(f"  {row['hour']} - {talk_time:.0f} с (відхилення {deviation:.0%})")