import main_data as md

ops = []  # Список кортежей: [("income", 1000.0, "salary"), s...]
cats = {"food": 0.0, "transport": 0.0, "salary": 0.0}  
used_cats = {"food", "transport", "salary"}  

print("-- Личный бюджет --")

while True:
    print(f"\nТекущий баланс: {md.balance(ops)} руб.")
    command = input("Введите команду (help, add_cat, income, expense, history, incomes, cats, random_tip, exit): ").strip().lower()
    
    if command == "exit":
        print("До свидания!")
        break
        
    elif command == "help":
        print("\nКоманды:\n> add_cat - создать категорию\n> income - доход\n> expense - расход\n> history - вся история" \
        "\n> incomes - только суммы доходов\n> cats - расходы по категориям\n> random_tip - случайный совет по бюджету" \
        "\n> exit - выход")
        
    elif command == "add_cat":
        c_name = input("Название новой категории: ")
        md.add_category(cats, used_cats, c_name)
        
    elif command == "income":
        try:
            amount = float(input("Сумма дохода: "))
            cat = input("Категория дохода (например, salary): ")
            if md.add_op(ops, cats, used_cats, "income", amount, cat):
                print("Доход добавлен.")
        except ValueError:
            print("Ошибка: введите число.")
            
    elif command == "expense":
        try:
            amount = float(input("Сумма расхода: "))
            cat = input("Категория расхода (например, food): ")
            if md.add_op(ops, cats, used_cats, "expense", amount, cat):
                print("Расход добавлен.")
        except ValueError:
            print("Ошибка: введите число.")
            
    elif command == "history":
        if not ops:
            print("История пуста.")
        else:
            print("--- История ---")
            for record in md.history_generator(ops):
                print(record)
                
    elif command == "incomes":
        # Демонстрация работы генератора списков доходов
        income_list = md.get_incomes(ops)
        print(f"Список всех поступлений: {income_list}")
                
    elif command == "cats":
        print("\n--- Расходы по категориям ---")
        for c, total_spent in cats.items():
            print(f"- {c}: {total_spent} руб.")
    elif command == "random_tip":
        print(md.random_tip())
