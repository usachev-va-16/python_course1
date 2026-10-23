# Базовые переменные
balance = 0.0
history = ""

print("-- Личный бюджет --")
print("Доступные команды:")
print("  income   - добавить доход")
print("  expense  - добавить расход")
print("  balance  - показать текущий баланс")
print("  history  - показать историю операций")
print("  exit     - выход из программы\n")

# Крутим бесконечный цикл, пока пользователь не решит выйти
while True:
    command_input = input("Введите команду: ").strip()
    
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
        
    # команда добавления денег
    elif command_input == ("income"):
        summa = float(input("Введите сумму пополнения: "))
        
        #проверяем чтобы сумма была не отрицательная
        if summa <= 0:
            print("Ошибка: сумма должна быть больше нуля.")
            continue
            
        # прибавляем к балансу и фиксируем в истории
        balance += summa
        history += f"+ Доход: {summa} (Баланс: {balance})\n"
        print("Доход успешно добавлен.")
        continue
        
    # команда траты денег
    elif command_input == ("expense"):
        summa = float(input("Введите сумму снятия: "))

        #проверяем чтобы сумма была не отрицательная
        if summa <= 0:
            print("Ошибка: сумма должна быть больше нуля!")
            continue
            
        # проверка чтобы сумма снятия была не больше баланса
        if summa > balance:
            print("Ошибка: недостаточно средств! Расход больше текущего баланса.")
            continue
            
        # списываем сумму и фиксируем это в истории
        balance -= summa
        history += f"- Расход: {summa} (Баланс: {balance})\n"
        print("Расход успешно добавлен.")
        continue
        
    # если команда не распознанна или является ошибочной
    else:
        print("Неизвестная команда. Попробуйте еще раз.")
        continue
