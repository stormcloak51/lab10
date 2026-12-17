try:
    with (
        open("app.log", "r", encoding="utf-8") as inp,
        open("errors.log", "w", encoding="utf-8") as outp,
    ):
        cnt = 0
        for line in inp:
            if "ERROR" in line:
                outp.write(line)
                cnt += 1
    print(f"Записано строк с ERROR: {cnt}")
except FileNotFoundError:
    print("лог файл не найден")
