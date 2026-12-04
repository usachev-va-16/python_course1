import random

def add_category(cats: dict, used_cats: set, cat_name: str) -> bool:
    #Добавляет новую категорию для отслеживания расходов.
    c_clean = cat_name.strip().lower()
    if not c_clean:
        print("Ошибка: название категории не может быть пустым.")
        return False
    if c_clean in cats:
        print(f"Категория '{c_clean}' уже существует.")
        return False
    
    cats[c_clean] = 0.0
    used_cats.add(c_clean)
    print(f"Категория '{c_clean}' успешно создана.")
    return True

def add_op(ops: list, cats: dict, used_cats: set, kind: str, amount: float, category: str) -> bool:
    #Добавляет операцию (income/expense) в виде кортежа (kind, amount, category).
    if amount <= 0:
        print("Ошибка: сумма должна быть больше нуля.")
        return False
    
    kind_clean = kind.strip().lower()
    cat_clean = category.strip().lower()
    
    if cat_clean not in cats:
        print(f"Ошибка: категории '{cat_clean}' не существует. Сначала добавьте её.")
        return False
    
    if kind_clean == "expense" and amount > balance(ops):
        print("Ошибка: недостаточно средств!")
        return False
    
    # Сохраняем операцию в виде упорядоченной структуры (kind, amount, category)
    ops.append((kind_clean, amount, cat_clean))
    
    if kind_clean == "expense":
        cats[cat_clean] += amount
        
    used_cats.add(cat_clean)
    return True
 
def balance(ops: list) -> float:
    #Вычисляет текущий баланс с помощью генераторного выражения со знаками.
    # Использует ваше выражение: a if k == "income" else -a
    return sum([amount if kind == "income" else -amount for kind, amount, cat in ops])


def get_incomes(ops: list) -> list:
    #Возвращает список всех сумм доходов, используя генератор списков.
    # Использует ваше выражение: [a for k, a in ops if k == "income"]
    return [amount for kind, amount, cat in ops if kind == "income"]

def history_generator(ops: list):
    #Функция-генератор для последовательного вывода истории операций.
    for kind, amount, cat in ops:
        sign = "+" if kind == "income" else "-"
        yield f"{sign} {kind.upper()}: {amount} руб. [{cat}]"

def random_tip() -> str:
    hints = [
        "1. Правило 50/30/20: Делите доход на три части: половину отдавайте на обязательные нужды, треть — на личные желания, а пятую часть — копите.",
        "2. Платите сначала себе: Переводите фиксированный процент в накопления сразу в день получения зарплаты, а не в конце месяца.",
        "3. Подушка безопасности: Сформируйте неприкосновенный денежный запас, равный трем или шести вашим ежемесячным расходам.",
        "4. Аудит подписок: Регулярно проверяйте и отключайте платные сервисы, которыми вы перестали активно пользоваться.",
        "5. • Лимит на долги: Следите, чтобы общие платежи по кредитам никогда не превышали сорок процентов от вашего чистого дохода."
    ]
    return random.choice(hints)