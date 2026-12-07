# from starlette.routing import Router
# from starlette.requests import Request
# from starlette.responses import JSONResponse
# from starlette.exceptions import HTTPException
# from uuid import UUID
# from data_store import get_product
#
# router = Router()
#
#
# async def add_to_cart(request: Request):
#     """Добавляет товар в корзину"""
#     product_id = str(request.path_params['product_id'])
#     product = get_product(product_id)
#
#     if not product:
#         raise HTTPException(404, detail="Товар не найден")
#
#     cart = request.session.get('cart', [])
#     if product_id not in cart:
#         cart.append(product_id)
#         request.session['cart'] = cart
#
#     return JSONResponse({
#         "message": f"Товар {product['name']} добавлен в корзину",
#         "cart_size": len(cart)
#     })
#
#
# async def view_cart(request: Request):
#     """Показывает содержимое корзины"""
#     cart = request.session.get('cart', [])
#     products = []
#     total = 0
#
#     for product_id in cart:
#         product = get_product(product_id)
#         if product:
#             products.append({
#                 "id": product_id,
#                 "name": product["name"],
#                 "price": product["price"]
#             })
#             total += product["price"]
#
#     return JSONResponse({
#         "items": products,
#         "total": total,
#         "count": len(products)
#     })
#
#
# async def remove_from_cart(request: Request):
#     """Удаляет товар из корзины"""
#     product_id = str(request.path_params['product_id'])
#     cart = request.session.get('cart', [])
#
#     if product_id in cart:
#         cart.remove(product_id)
#         request.session['cart'] = cart
#         return JSONResponse({
#             "message": "Товар удален из корзины",
#             "cart_size": len(cart)
#         })
#     raise HTTPException(404, detail="Товар не найден в корзине")
#
#
# async def clear_cart(request: Request):
#     """Очищает корзину"""
#     if 'cart' in request.session:
#         del request.session['cart']
#     return JSONResponse({"message": "Корзина очищена"})
#
#
# # Регистрируем маршруты
# router.add_route('/add/{product_id}', add_to_cart, methods=['POST'])
# router.add_route('/', view_cart, methods=['GET'])
# router.add_route('/remove/{product_id}', remove_from_cart, methods=['DELETE'])
# router.add_route('/clear', clear_cart, methods=['POST'])

from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse
from data_store import get_product

router = APIRouter(
    prefix="/cart",
    tags=["Cart"],
    responses={404: {"description": "Not found"}}
)


@router.post("/add/{product_id}")
def add_to_cart(request: Request, product_id: str):
    """Добавить товар в корзину"""
    product = get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Товар не найден")

    cart = request.session.get('cart', [])
    if product_id not in cart:
        cart.append(product_id)
        request.session['cart'] = cart

    return JSONResponse({
        "message": f"Товар {product['name']} добавлен в корзину",
        "cart_size": len(cart)
    })


@router.get("/")
def view_cart(request: Request):
    """Просмотреть содержимое корзины"""
    cart = request.session.get('cart', [])
    products = []
    total = 0

    for product_id in cart:
        product = get_product(product_id)
        if product:
            products.append({
                "id": product_id,
                "name": product["name"],
                "price": product["price"]
            })
            total += product["price"]

    return JSONResponse({
        "items": products,
        "total": total,
        "count": len(products)
    })


@router.delete("/remove/{product_id}")
def remove_from_cart(request: Request, product_id: str):
    """Удалить товар из корзины"""
    cart = request.session.get('cart', [])

    if product_id in cart:
        cart.remove(product_id)
        request.session['cart'] = cart
        return JSONResponse({
            "message": "Товар удален из корзины",
            "cart_size": len(cart)
        })

    raise HTTPException(status_code=404, detail="Товар не найден в корзине")


@router.post("/clear")
def clear_cart(request: Request):
    """Очистить корзину"""
    if 'cart' in request.session:
        del request.session['cart']
    return JSONResponse({"message": "Корзина очищена"})