from random import randint

with open("selfwork/numbers.txt", "w", encoding="utf-8") as f:
    for _ in range(10):
        f.write(f"{randint(1, 100)}\n")

result = []

with open("selfwork/numbers.txt", "r", encoding="utf-8") as f:
    for line in f:
        result.append(int(line.strip()))

with open("selfwork/result.txt", "w", encoding="utf-8") as f:
    f.write(
        f"Сумма: {sum(result)}; Среднее арифметическое: {sum(result) / len(result)}"
    )


print(f"Сумма: {sum(result)}; Среднее арифметическое: {sum(result) / len(result)}")
