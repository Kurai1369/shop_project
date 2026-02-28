import pytest

from src.models import Category, Product


@pytest.fixture(autouse=True)
def reset_counters():
    """Фикстура для сброса счетчиков перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0
    yield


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


def test_product_price_setter_zero(capsys):
    """Проверка сеттера цены с нулевым значением."""
    product = Product("Test", "Desc", 100.0, 10)
    product.price = 0
    assert product.price == 100.0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


def test_product_new_product():
    """Проверка класс-метода new_product."""
    product_data = {
        "name": "Test Phone",
        "description": "Good phone",
        "price": 500.0,
        "quantity": 20,
    }
    product = Product.new_product(product_data)
    assert product.name == "Test Phone"
    assert product.description == "Good phone"
    assert product.price == 500.0
    assert product.quantity == 20


def test_category_initialization():
    """Проверка инициализации категории."""
    product = Product("Test", "Desc", 100.0, 1)
    category = Category("Electronics", "Devices", [product])
    assert category.name == "Electronics"
    assert category.description == "Devices"


def test_category_products_private():
    """Проверка приватности атрибута products."""
    product = Product("Test", "Desc", 100.0, 1)
    category = Category("Electronics", "Devices", [product])
    assert not hasattr(category, "products") or isinstance(category.products, str)


def test_category_products_getter():
    """Проверка геттера products."""
    product1 = Product("Phone", "Desc", 100.0, 5)
    product2 = Product("Tablet", "Desc", 200.0, 3)
    category = Category("Electronics", "Devices", [product1, product2])
    result = category.products
    assert "Phone, 100.0 руб. Остаток: 5 шт." in result
    assert "Tablet, 200.0 руб. Остаток: 3 шт." in result


def test_category_add_product():
    """Проверка метода add_product."""
    product1 = Product("Phone", "Desc", 100.0, 5)
    category = Category("Electronics", "Devices", [product1])
    product2 = Product("Tablet", "Desc", 200.0, 3)
    category.add_product(product2)
    assert "Tablet" in category.products


def test_category_product_count_increment():
    """Проверка увеличения счетчика продуктов."""
    product1 = Product("Phone", "Desc", 100.0, 5)
    category = Category("Electronics", "Devices", [product1])
    initial_count = Category.product_count
    product2 = Product("Tablet", "Desc", 200.0, 3)
    category.add_product(product2)
    assert Category.product_count == initial_count + 1


def test_category_count_increment():
    """Проверка увеличения счетчика категорий."""
    assert Category.category_count == 0
    product = Product("Test", "Desc", 100.0, 1)
    Category("Cat 1", "Desc", [product])
    assert Category.category_count == 1
    Category("Cat 2", "Desc", [product])
    assert Category.category_count == 2
