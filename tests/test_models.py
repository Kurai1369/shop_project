import pytest
from src.models import Product, Category, CategoryIterator


@pytest.fixture(autouse=True)
def reset_counters():
    """Фикстура для сброса счетчиков перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0
    yield


def test_product_str():
    """Проверка строкового представления продукта."""
    product = Product("Test Phone", "Good phone", 1000.0, 10)
    expected = "Test Phone, 1000.0 руб. Остаток: 10 шт."
    assert str(product) == expected


def test_category_str():
    """Проверка строкового представления категории."""
    product1 = Product("Phone", "Desc", 100.0, 5)
    product2 = Product("Tablet", "Desc", 200.0, 3)
    category = Category("Electronics", "Devices", [product1, product2])
    expected = "Electronics, количество продуктов: 8 шт."
    assert str(category) == expected


def test_product_add():
    """Проверка сложения двух продуктов."""
    product1 = Product("Phone", "Desc", 100.0, 10)
    product2 = Product("Tablet", "Desc", 200.0, 5)
    result = product1 + product2
    expected = 100.0 * 10 + 200.0 * 5
    assert result == expected


def test_product_add_different_values():
    """Проверка сложения с разными значениями."""
    product1 = Product("A", "Desc", 50.0, 2)
    product2 = Product("B", "Desc", 30.0, 4)
    result = product1 + product2
    expected = 50.0 * 2 + 30.0 * 4
    assert result == expected


def test_category_iterator():
    """Проверка итератора по категории."""
    product1 = Product("Phone", "Desc", 100.0, 5)
    product2 = Product("Tablet", "Desc", 200.0, 3)
    category = Category("Electronics", "Devices", [product1, product2])

    products_list = [p for p in category]
    assert len(products_list) == 2
    assert products_list[0].name == "Phone"
    assert products_list[1].name == "Tablet"


def test_category_iterator_direct():
    """Проверка работы CategoryIterator напрямую."""
    product1 = Product("Phone", "Desc", 100.0, 5)
    product2 = Product("Tablet", "Desc", 200.0, 3)
    category = Category("Electronics", "Devices", [product1, product2])

    iterator = CategoryIterator(category._Category__products)
    assert next(iterator).name == "Phone"
    assert next(iterator).name == "Tablet"


def test_product_initialization():
    """Проверка инициализации продукта."""
    product = Product("Test", "Desc", 100.0, 10)
    assert product.name == "Test"
    assert product.description == "Desc"
    assert product.quantity == 10


def test_product_price_getter():
    """Проверка геттера цены."""
    product = Product("Test", "Desc", 100.0, 10)
    assert product.price == 100.0


def test_product_price_setter_valid():
    """Проверка сеттера цены с валидным значением."""
    product = Product("Test", "Desc", 100.0, 10)
    product.price = 200.0
    assert product.price == 200.0


def test_product_price_setter_negative(capsys):
    """Проверка сеттера цены с отрицательным значением."""
    product = Product("Test", "Desc", 100.0, 10)
    product.price = -50.0
    assert product.price == 100.0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


def test_product_new_product():
    """Проверка класс-метода new_product."""
    product_data = {
        "name": "Test Phone",
        "description": "Good phone",
        "price": 500.0,
        "quantity": 20
    }
    product = Product.new_product(product_data)
    assert product.name == "Test Phone"
    assert product.price == 500.0


def test_category_add_product():
    """Проверка метода add_product."""
    product1 = Product("Phone", "Desc", 100.0, 5)
    category = Category("Electronics", "Devices", [product1])
    product2 = Product("Tablet", "Desc", 200.0, 3)
    category.add_product(product2)
    assert "Tablet" in category.products


def test_category_count_increment():
    """Проверка увеличения счетчика категорий."""
    assert Category.category_count == 0
    product = Product("Test", "Desc", 100.0, 1)
    Category("Cat 1", "Desc", [product])
    assert Category.category_count == 1
