from typing import Any, cast

import pytest

from src.models import Category, LawnGrass, Product, Smartphone


@pytest.fixture(autouse=True)
def reset_counters():
    """Фикстура для сброса счетчиков перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0
    yield


def test_smartphone_initialization():
    """Проверка инициализации смартфона."""
    smartphone = Smartphone(
        "Test Phone", "Good phone", 1000.0, 10, 95.5, "S23", 256, "Gray"
    )
    assert smartphone.name == "Test Phone"
    assert smartphone.efficiency == 95.5
    assert smartphone.model == "S23"
    assert smartphone.memory == 256
    assert smartphone.color == "Gray"


def test_lawn_grass_initialization():
    """Проверка инициализации газонной травы."""
    grass = LawnGrass("Grass", "Good grass", 500.0, 20, "Russia", "7 days", "Green")
    assert grass.name == "Grass"
    assert grass.country == "Russia"
    assert grass.germination_period == "7 days"
    assert grass.color == "Green"


def test_smartphone_inherits_from_product():
    """Проверка наследования Smartphone от Product."""
    smartphone = Smartphone("Test", "Desc", 100.0, 5, 90.0, "M1", 128, "Black")
    assert isinstance(smartphone, Product)


def test_lawn_grass_inherits_from_product():
    """Проверка наследования LawnGrass от Product."""
    grass = LawnGrass("Grass", "Desc", 100.0, 5, "USA", "5 days", "Green")
    assert isinstance(grass, Product)


def test_add_same_class_products():
    """Проверка сложения продуктов одного класса."""
    smartphone1 = Smartphone("Phone1", "Desc", 100.0, 10, 95.0, "M1", 128, "Black")
    smartphone2 = Smartphone("Phone2", "Desc", 200.0, 5, 90.0, "M2", 256, "White")
    result = smartphone1 + smartphone2
    expected = 100.0 * 10 + 200.0 * 5
    assert result == expected


def test_add_different_class_products():
    """Проверка ошибки при сложении разных классов."""
    smartphone = Smartphone("Phone", "Desc", 100.0, 10, 95.0, "M1", 128, "Black")
    grass = LawnGrass("Grass", "Desc", 50.0, 20, "USA", "5 days", "Green")
    with pytest.raises(TypeError):
        smartphone + grass


def test_add_product_valid():
    """Проверка добавления продукта в категорию."""
    smartphone = Smartphone("Phone", "Desc", 100.0, 5, 95.0, "M1", 128, "Black")
    category = Category("Phones", "Smartphones", [])
    category.add_product(smartphone)
    assert "Phone" in category.products


def test_add_product_invalid():
    """Проверка ошибки при добавлении не продукта."""
    category = Category("Phones", "Smartphones", [])
    with pytest.raises(TypeError):
        category.add_product(cast(Any, "Not a product"))


def test_add_product_with_isinstance():
    """Проверка добавления наследника Product."""
    grass = LawnGrass("Grass", "Desc", 50.0, 10, "USA", "5 days", "Green")
    category = Category("Grass", "Lawn", [])
    category.add_product(grass)
    assert "Grass" in category.products


def test_product_count_increment():
    """Проверка увеличения счетчика продуктов."""
    smartphone = Smartphone("Phone", "Desc", 100.0, 5, 95.0, "M1", 128, "Black")
    category = Category("Phones", "Smartphones", [smartphone])
    initial_count = Category.product_count
    smartphone2 = Smartphone("Phone2", "Desc", 200.0, 10, 90.0, "M2", 256, "White")
    category.add_product(smartphone2)
    assert Category.product_count == initial_count + 1


def test_category_iterator():
    """Проверка итератора по категории."""
    smartphone1 = Smartphone("Phone1", "Desc", 100.0, 5, 95.0, "M1", 128, "Black")
    smartphone2 = Smartphone("Phone2", "Desc", 200.0, 10, 90.0, "M2", 256, "White")
    category = Category("Phones", "Smartphones", [smartphone1, smartphone2])
    products_list = [p for p in category]
    assert len(products_list) == 2
    assert products_list[0].name == "Phone1"
    assert products_list[1].name == "Phone2"


def test_product_str():
    """Проверка строкового представления продукта."""
    smartphone = Smartphone("Phone", "Desc", 1000.0, 10, 95.0, "M1", 128, "Black")
    expected = "Phone, 1000.0 руб. Остаток: 10 шт."
    assert str(smartphone) == expected


def test_category_str():
    """Проверка строкового представления категории."""
    smartphone = Smartphone("Phone", "Desc", 100.0, 5, 95.0, "M1", 128, "Black")
    category = Category("Phones", "Smartphones", [smartphone])
    expected = "Phones, количество продуктов: 5 шт."
    assert str(category) == expected
