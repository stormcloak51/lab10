def filter_errors(filename: str) -> None:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line_num, line_content in enumerate(f, 1):
                if "ERROR" in line_content:
                    print(f"Строка №{line_num}: {line_content.strip()}")

    except FileNotFoundError:
        print(f"Файл {filename} не найден!")


filter_errors("example1.log")
