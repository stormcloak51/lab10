def add_note(text: str):
    with open("notes.txt", "a", encoding="utf-8") as file:
        file.write(text + "\n")


def show_notes():
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            print("все строчки:")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("строчек пока нет")


while True:
    s = input("введите строчку (enter чтобы выйти): ").strip()
    if not s:
        break
    add_note(s)

show_notes()
