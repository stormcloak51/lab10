tasks_path = "selfwork/tasks.txt"


def load_tasks(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(path: str, tasks: list):
    with open(path, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(t + "\n")


tasks = load_tasks(tasks_path)

while True:
    print("1 - список, 2 - добавить, 3 - отметить, 0 - выход")
    cmd = input("выбери действие: ").strip()
    match cmd:
        case "1":
            if not tasks:
                print("задач нет")
            for task in tasks:
                print(task)
        case "2":
            task_name = input("новая задача: ").strip()
            if task_name:
                tasks.append(f"[] {task_name}")
                save_tasks(tasks_path, tasks)
        case "3":
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
            try:
                idx = int(input("номер задачи: ")) - 1
                if 0 <= idx < len(tasks):
                    tasks[idx] = tasks[idx].replace("[]", "[X]", 1)
                    save_tasks(tasks_path, tasks)
                else:
                    print("нет такой задачи")
            except ValueError:
                print("надо ввести число")
        case "0":
            break
