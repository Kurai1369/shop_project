from io import StringIO
from unittest.mock import patch

import pytest

from src.models import BaseProduct, Category, LawnGrass, Product, Smartphone


@pytest.fixture(autouse=True)
def reset_counters():
    """Фикстура для сброса счетчиков перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0
    Product.product_count = 0
    yield


def test_base_product_is_abstract():
    """Проверка, что BaseProduct является абстрактным классом."""
    with pytest.raises(TypeError):
        BaseProduct("Test", "Desc", 100.0, 10)


def test_product_implements_abstract_methods():
    """Проверка, что Product реализует все абстрактные методы."""
    product = Product("Test", "Desc", 100.0, 10)
    assert isinstance(product, BaseProduct)
    assert hasattr(product, "price")
    assert hasattr(product, "__str__")
    assert hasattr(product, "__add__")


def test_log_mixin_prints_on_creation():
    """Проверка, что миксин печатает информацию при создании объекта."""
    with patch("sys.stdout", new=StringIO()) as fake_out:
        Product("Test", "Desc", 100.0, 10)
        output = fake_out.getvalue()
        assert "Product(" in output
        assert "'Test'" in output
        assert "'Desc'" in output
        assert "100.0" in output
        assert "10" in output


def test_smartphone_inherits_from_product():
    """Проверка наследования Smartphone от Product."""
    smartphone = Smartphone("Test", "Desc", 100.0, 5, 95.0, "M1", 128, "Black")
    assert isinstance(smartphone, Product)
    assert isinstance(smartphone, BaseProduct)


def test_lawn_grass_inherits_from_product():
    """Проверка наследования LawnGrass от Product."""
    grass = LawnGrass("Grass", "Desc", 50.0, 10, "USA", "5 days", "Green")
    assert isinstance(grass, Product)
    assert isinstance(grass, BaseProduct)


def test_product_price_property():
    """Проверка работы свойства price."""
    product = Product("Test", "Desc", 100.0, 10)
    assert product.price == 100.0
    product.price = 200.0
    assert product.price == 200.0


def test_product_price_setter_invalid(capsys):
    """Проверка сеттера цены с невалидным значением."""
    product = Product("Test", "Desc", 100.0, 10)
    product.price = -50.0
    assert product.price == 100.0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


def test_product_str():
    """Проверка строкового представления."""
    product = Product("Phone", "Desc", 1000.0, 5)
    expected = "Phone, 1000.0 руб. Остаток: 5 шт."
    assert str(product) == expected


def test_product_add_same_type():
    """Проверка сложения продуктов одного типа."""
    p1 = Product("A", "D", 100.0, 10)
    p2 = Product("B", "D", 200.0, 5)
    result = p1 + p2
    assert result == 100.0 * 10 + 200.0 * 5


def test_product_add_different_type():
    """Проверка ошибки при сложении разных типов."""
    smartphone = Smartphone("Phone", "D", 100.0, 10, 95.0, "M1", 128, "Black")
    grass = LawnGrass("Grass", "D", 50.0, 20, "USA", "5 days", "Green")
    with pytest.raises(TypeError):
        smartphone + grass


def test_category_initialization():
    """Проверка инициализации категории."""
    product = Product("Test", "Desc", 100.0, 5)
    category = Category("Phones", "Smartphones", [product])
    assert category.name == "Phones"
    assert len(category.products) == 1


def test_category_counters():
    """Проверка счетчиков категорий и продуктов."""
    assert Category.category_count == 0
    assert Category.product_count == 0

    p1 = Product("A", "D", 100.0, 5)
    p2 = Product("B", "D", 200.0, 10)
    Category("Cat1", "Desc", [p1, p2])

    assert Category.category_count == 1
    assert Category.product_count == 2

    p3 = Product("C", "D", 300.0, 3)
    Category("Cat2", "Desc", [p3])

    assert Category.category_count == 2
    assert Category.product_count == 3


def test_category_add_product():
    """Проверка добавления продукта в категорию."""
    category = Category("Phones", "Smartphones", [])
    product = Product("Test", "Desc", 100.0, 5)
    category.add_product(product)
    assert len(category.products) == 1
    assert category.products[0] == product


def test_category_add_product_invalid():
    """Проверка ошибки при добавлении не продукта."""
    category = Category("Phones", "Smartphones", [])
    with pytest.raises(TypeError):
        category.add_product("Not a product")
