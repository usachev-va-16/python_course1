import main_data as md

# Базовые переменные
balance = 0.0
history = ""

print("-- Личный бюджет --")

while True:
    command_input = input("Введите команду(Введите show_help для помощи): ").strip().lower()
    # прощаемся и закрываем программу
    if command_input == "exit":
        print("Программа завершена. До свидания!")
        break
            
    # показываем сколько денег на счету прямо сейчас
    elif command_input == "balance":
        print("Текущий баланс:", balance)
        continue
            
    # Выводим историю
    elif command_input == "history":
        if history == "":
            print("История операций пуста.")
        else:
            print("--- История операций ---")
            print(history, end="")
            print("------------------------")
        continue
            
    # команда пополнения баланса
    elif command_input == ("add_income"):
        summa = float(input("Введите сумму пополнения: "))
        amount = md.add_income(balance, summa)

        if amount != -1:
            balance += amount
            history += f"+ Доход: {summa} (Баланс: {balance})\n"
            print("доход добавлен")
        continue

    # снятие денег с баланса
    elif command_input == ("add_expense"):
        summa = float(input("Введите сумму расхода: "))
        amount = md.add_expense(balance, summa)

        if amount != -1:
            balance -= amount
            history += f"- Расход: {summa} (Баланс: {balance})\n"
            print("расход добавлен")    
        continue

    # команда помощи выводит все доступные функции
    elif command_input == "show_help":
        md.show_help()
        continue

    #рандомная подсказка по бюджету
    elif command_input == "random_tip":
        print(md.random_tip())
        continue

    
    else:
        print("Неизвестная команда. Попробуйте еще раз.")
        continue