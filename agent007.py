name=input("Введи имя агента: ")
secret=int(input("Введи секретный код (число): "))

if "Д" in name or "д" in name:
    print("Агент опознан по букве Д")
    name_ok = True
else:
    print("Ты не агент! У тебя нет буквы Д.")
    name_ok = False

match secret:
    case 7|77:
        print("Код верный")
        code_ok = True
    case _:
        print ("Код неверный")
        code_ok = False

if code_ok and code_ok:
    print(f"Добро пожаловать агент {name}")
else:
    print(f"Доступ запрещён {name} добро пожаловать!ы") 