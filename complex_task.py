from re import compile
from collections import Counter

log_pattern = compile(
    r"(?P<date>\d{4}-\d{2}-\d{2}) "
    r"(?P<time>\d{2}:\d{2}:\d{2}) "
    r"\[(?P<level>\w+)\] "
    r"(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) - "
    r"(?P<message>.*)"
)


def parse_log_line(line: str):
    match = log_pattern.search(line)
    if match:
        return match.groupdict()
    return None


# test
line = "2026-10-15 14:23:01 [ERROR] 192.168.1.5 - Database connection failed"
print(parse_log_line(line))

# ==== АНАЛИЗ ДАННЫХ ====

levels = Counter()
error_ips = Counter()
unique_ips = set()

with open("app.log", "r", encoding="utf-8") as f:
    for line in f:
        data = parse_log_line(line.strip())
        if not data:
            continue

        levels[data["level"]] += 1
        unique_ips.add(data["ip"])
        if data["level"] == "ERROR":
            error_ips[data["ip"]] += 1

print(f"Всего записей: {sum(levels.values())}")
print(f"Ошибки: {levels['ERROR']}")
print(f"Уникальные IP: {len(unique_ips)}")
if error_ips:
    worst_ip = error_ips.most_common(1)[0]
    print(f"Больше всего ошибок с IP: {worst_ip[0]} ({worst_ip[1]})")
