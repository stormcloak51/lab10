import csv

grades = {}
try:
    with open("selfwork/grades.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for line in reader:
            name = line["ФИО"]
            val = float(line["Оценка"])
            if name not in grades:
                grades[name] = []
            grades[name].append(val)

    for student, scores in grades.items():
        avg = sum(scores) / len(scores)
        print(f"{student} - средний балл: {avg:.2f}")
except FileNotFoundError:
    print("файл grades.csv не найден")
