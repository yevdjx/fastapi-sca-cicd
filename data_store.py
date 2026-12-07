# import uuid
# from typing import Dict, List
#
# # генерируем тестовые данные товаров
# def generate_products() -> Dict[str, Dict]:
#     """создает словарь с тестовыми товарами, где ключ - id товара"""
#     products = {
#         str(uuid.uuid4()): {
#             "name": "ноутбук",
#             "price": 45000,
#             "description": "мощный игровой ноутбук"
#         },
#         str(uuid.uuid4()): {
#             "name": "смартфон",
#             "price": 35000,
#             "description": "новейший смартфон"
#         },
#         str(uuid.uuid4()): {
#             "name": "наушники",
#             "price": 5000,
#             "description": "беспроводные наушники"
#         },
#         str(uuid.uuid4()): {
#             "name": "монитор",
#             "price": 25000,
#             "description": "4k монитор 27 дюймов"
#         },
#         str(uuid.uuid4()): {
#             "name": "клавиатура",
#             "price": 3000,
#             "description": "механическая клавиатура"
#         }
#     }
#     return products
#
# # словарь для хранения товаров (имитация базы данных)
# products_db = generate_products()
#
# def get_products() -> Dict[str, Dict]:
#     """возвращает все товары"""
#     return products_db
#
# def get_product(product_id: str) -> Dict:
#     """возвращает товар по id или None если не найден"""
#     return products_db.get(product_id)

import uuid
from typing import Dict

def generate_products() -> Dict[str, Dict]:
    products = {
        str(uuid.uuid4()): {
            "name": "ноутбук",
            "price": 45000,
            "description": "мощный игровой ноутбук"
        },
        str(uuid.uuid4()): {
            "name": "смартфон",
            "price": 35000,
            "description": "новейший смартфон"
        },
        str(uuid.uuid4()): {
            "name": "наушники",
            "price": 5000,
            "description": "беспроводные наушники"
        },
        str(uuid.uuid4()): {
            "name": "монитор",
            "price": 25000,
            "description": "4k монитор 27 дюймов"
        },
        str(uuid.uuid4()): {
            "name": "клавиатура",
            "price": 3000,
            "description": "механическая клавиатура"
        }
    }
    return products

products_db = generate_products()

def get_products() -> Dict[str, Dict]:
    return products_db

def get_product(product_id: str) -> Dict:
    return products_db.get(product_id)