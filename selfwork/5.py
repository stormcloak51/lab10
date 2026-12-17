counts = {"ERROR": 0, "WARNING": 0, "INFO": 0}

try:
    with open("app.log", "r", encoding="utf-8") as f:
        for line in f:
            for lvl in counts:
                if f"[{lvl}]" in line:
                    counts[lvl] += 1

    text = "\n".join(f"{k}: {v}" for k, v in counts.items())
    print("Статистика по логу:")
    print(text)

    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(text)
except FileNotFoundError:
    print("фалй app.log не найден")
