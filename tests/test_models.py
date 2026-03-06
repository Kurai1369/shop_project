import pytest

from src.models import (
    BaseProduct,
    Category,
    LawnGrass,
    Product,
    Smartphone,
)


@pytest.fixture(autouse=True)
def reset_counters():
    """Фикстура для сброса счетчиков перед каждым тестом."""
    yield


def test_product_zero_quantity_raises_valueerror():
    """Проверка, что продукт с нулевым количеством выбрасывает ValueError."""
    with pytest.raises(ValueError) as exc_info:
        Product("Test", "Desc", 100.0, 0)
    assert "Товар с нулевым количеством не может быть добавлен" in str(exc_info.value)


def test_product_valid_quantity():
    """Проверка создания продукта с валидным количеством."""
    product = Product("Test", "Desc", 100.0, 5)
    assert product.quantity == 5
    assert product.name == "Test"


def test_category_middle_price():
    """Проверка подсчета средней цены в категории."""
    product1 = Product("Phone1", "Desc", 100.0, 5)
    product2 = Product("Phone2", "Desc", 200.0, 5)
    product3 = Product("Phone3", "Desc", 300.0, 5)
    category = Category("Phones", "Smartphones", [product1, product2, product3])
    assert category.middle_price() == 200.0


def test_category_middle_price_empty():
    """Проверка подсчета средней цены в пустой категории."""
    category = Category("Empty", "No products", [])
    assert category.middle_price() == 0


def test_category_middle_price_single_product():
    """Проверка подсчета средней цены с одним продуктом."""
    product = Product("Phone", "Desc", 150.0, 5)
    category = Category("Phones", "Smartphones", [product])
    assert category.middle_price() == 150.0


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
