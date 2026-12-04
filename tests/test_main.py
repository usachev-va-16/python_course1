import pytest
import main_data as md

@pytest.fixture
def setup_data():
    """фикстура для инициализации чистых структур перед каждым тестом."""
    return {
        "ops": [],
        "cats": {"food": 0.0, "salary": 0.0},
        "used_cats": {"food", "salary"}
    }

def test_add_category(setup_data):
    # тест функции add_category на добавление уникального элемента.
    res = md.add_category(setup_data["cats"], setup_data["used_cats"], "Transport")
    assert res is True
    assert "transport" in setup_data["cats"]
    assert "transport" in setup_data["used_cats"]
    
    # повторный ввод существующей категории должен вернуть False
    res_duplicate = md.add_category(setup_data["cats"], setup_data["used_cats"], "food")
    assert res_duplicate is False

def test_add_op(setup_data):
    # тест функции add_op на корректную запись и проверку лимитов.
    # успешный доход
    res_inc = md.add_op(setup_data["ops"], setup_data["cats"], setup_data["used_cats"], "income", 1000.0, "salary")
    assert res_inc is True
    assert setup_data["ops"][0] == ("income", 1000.0, "salary")
    
    # расход свыше баланса (должен отклониться)
    res_exp_fail = md.add_op(setup_data["ops"], setup_data["cats"], setup_data["used_cats"], "expense", 1500.0, "food")
    assert res_exp_fail is False

def test_balance(setup_data):
    # тест функции balance на основе генераторного выражения со знаками.
    # исходный баланс равен 0
    assert md.balance(setup_data["ops"]) == 0.0
    
    # начисляем доход и списываем расход
    md.add_op(setup_data["ops"], setup_data["cats"], setup_data["used_cats"], "income", 500.0, "salary")
    md.add_op(setup_data["ops"], setup_data["cats"], setup_data["used_cats"], "expense", 200.0, "food")
    
    # проверка генератора знаков: 500 - 200 = 300
    assert md.balance(setup_data["ops"]) == 300.0

def test_incomes(setup_data):
    # тест фильтрующего генератора списков доходов [a for k, a in ops...].
    md.add_op(setup_data["ops"], setup_data["cats"], setup_data["used_cats"], "income", 1200.0, "salary")
    md.add_op(setup_data["ops"], setup_data["cats"], setup_data["used_cats"], "expense", 300.0, "food")
    md.add_op(setup_data["ops"], setup_data["cats"], setup_data["used_cats"], "income", 450.0, "salary")
    
    incomes = md.get_incomes(setup_data["ops"])
    # расходы должны быть отфильтрованы, в списке только доходы
    assert incomes == [1200.0, 450.0]
