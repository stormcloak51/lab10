def safe_read(path: str) -> list[str]:
    try:
        with open(path, "r", encoding="utf-8") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        print(f"ошибка: файла {path} нет")
    except PermissionError:
        print(f"нет прав чтобы прочитать {path}")
    except Exception as e:
        print(f"неизвестная ошибкa: {e}")
    return []


print(safe_read("app.log"))
print(safe_read("no_file.txt"))
