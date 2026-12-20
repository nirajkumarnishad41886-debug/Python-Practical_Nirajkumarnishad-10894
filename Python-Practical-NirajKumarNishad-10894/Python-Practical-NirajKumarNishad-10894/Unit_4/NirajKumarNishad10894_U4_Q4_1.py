# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 4
# Question Number: 4.1

from datetime import datetime, timedelta
from collections import Counter
import random

log_file = "server.log"
report_file = "report.txt"
audit_file = "audit.txt"

levels = ["INFO", "WARNING", "ERROR"]
messages = ["User login successful", "Disk usage is high", "Request completed",
            "Database connection failed", "Cache refreshed", "Service restarted"]
start = datetime.now() - timedelta(minutes=20)
with open(log_file, "w", encoding="utf-8") as file:
    for i in range(25):
        timestamp = start + timedelta(minutes=i)
        level = random.choice(levels)
        message = random.choice(messages)
        file.write(f"{timestamp:%Y-%m-%d %H:%M:%S} {level} {message}\n")

with open(log_file, "r", encoding="utf-8") as file:
    content = file.read()
lines = content.splitlines()
severity = Counter()
words = Counter()
for line in lines:
    parts = line.split()
    if len(parts) >= 3:
        severity[parts[2]] += 1
        words.update(word.lower().strip(".,:;!?") for word in parts[3:])

report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {len(content.split())}",
    f"Total characters: {len(content)}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    "Top 5 frequent words:"
]
report.extend(f"{word}: {count}" for word, count in words.most_common(5))
with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))
with open(audit_file, "a", encoding="utf-8") as file:
    file.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
print("\n".join(report))
print("Created server.log, report.txt, and appended audit.txt")
