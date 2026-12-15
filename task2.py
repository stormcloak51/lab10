def analyze_nums(path: str) -> dict:
    nums = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    num = float(line.strip())
                    nums.append(num)
                except ValueError:
                    print(f"Пропущено некорректное значение: {line}")

    except FileNotFoundError:
        return {"error": "File Not Found"}

    if not len(nums):
        return {"error": "нет корректных чисел"}

    return {
        "sum": sum(nums),
        "avg": sum(nums) / len(nums),
        "max": max(nums),
        "min": min(nums),
    }


print(analyze_nums("example2.txt"))
