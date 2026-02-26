import json
from typing import List, Dict, Any


class Product:
    """Класс для представления продукта."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name: str = name
        self.description: str = description
        self.price: float = price
        self.quantity: int = quantity


class Category:
    """Класс для представления категории товаров."""

    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str, products: List[Product]):
        self.name: str = name
        self.description: str = description
        self.products: List[Product] = products

        # Обновляем атрибуты класса
        Category.category_count += 1
        Category.product_count += len(products)


def load_products_from_json(filepath: str = "data/products.json") -> List[Category]:
    """
    Загружает данные о категориях и товарах из JSON файла.
    Возвращает список объектов Category.
    """
    categories: List[Category] = []
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            data: List[Dict[str, Any]] = json.load(file)

        for category_data in data:
            products: List[Product] = []
            for product_data in category_data.get("products", []):
                product = Product(
                    name=product_data["name"],
                    description=product_data["description"],
                    price=product_data["price"],
                    quantity=product_data["quantity"]
                )
                products.append(product)

            category = Category(
                name=category_data["name"],
                description=category_data["description"],
                products=products
            )
            categories.append(category)

    except FileNotFoundError:
        print(f"Файл {filepath} не найден.")
    except json.JSONDecodeError:
        print(f"Ошибка при чтении JSON из файла {filepath}.")

    return categories
