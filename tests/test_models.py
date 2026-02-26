import pytest

from src.models import Category, Product, load_products_from_json


@pytest.fixture(autouse=True)
def reset_counters():
    """Фикстура для сброса счетчиков категорий и продуктов перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0
    yield


def test_product_initialization():
    """Проверка корректной инициализации продукта."""
    product = Product("Test Phone", "Good phone", 1000.0, 10)
    assert product.name == "Test Phone"
    assert product.description == "Good phone"
    assert product.price == 1000.0
    assert product.quantity == 10


def test_category_initialization():
    """Проверка корректной инициализации категории."""
    product = Product("Test", "Desc", 100.0, 1)
    category = Category("Electronics", "Devices", [product])

    assert category.name == "Electronics"
    assert category.description == "Devices"
    assert len(category.products) == 1
    assert category.products[0] == product


def test_category_count_increment():
    """Проверка подсчета количества категорий."""
    assert Category.category_count == 0

    product = Product("Test", "Desc", 100.0, 1)
    Category("Cat 1", "Desc", [product])
    assert Category.category_count == 1

    Category("Cat 2", "Desc", [product])
    assert Category.category_count == 2


def test_product_count_increment():
    """Проверка подсчета количества товаров."""
    assert Category.product_count == 0

    p1 = Product("P1", "D", 10.0, 1)
    p2 = Product("P2", "D", 20.0, 2)

    Category("Cat 1", "Desc", [p1, p2])
    assert Category.product_count == 2

    Category("Cat 2", "Desc", [p1])
    assert Category.product_count == 3


def test_load_from_json():
    """Проверка загрузки из JSON (требуется файл data/products.json в корне)."""
    categories = load_products_from_json("data/products.json")
    assert len(categories) == 2
    assert len(categories[0].products) == 3
    assert len(categories[1].products) == 1
    assert categories[0].name == "Смартфоны"
    assert categories[1].name == "Телевизоры"
