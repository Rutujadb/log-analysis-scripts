from collections import Counter
import os

log_file = r"..\samples\security-auth-last1000.txt"
abs_path = os.path.abspath(log_file)

counts = Counter()

# This export is UTF-16LE (common for wevtutil /f:text output).
with open(log_file, "r", encoding="utf-16", errors="ignore") as f:
    for raw in f:
        line = raw.strip()
        if line.startswith("Event ID:"):
            event_id = line.split("Event ID:", 1)[1].strip().split()[0]
            if event_id in {"4624", "4625"}:
                counts[event_id] += 1

print("Authentication Event Summary")
print("-" * 30)
print(f"Input: {abs_path}")
print(f"Successful Logons (4624): {counts.get('4624', 0)}")
print(f"Failed Logons (4625): {counts.get('4625', 0)}")
