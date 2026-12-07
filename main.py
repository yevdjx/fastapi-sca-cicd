from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
import json
import os
from uuid import UUID
from data_store import get_products, get_product
from cart import router as cart_router
import os
import secrets

app = FastAPI(
    title="Online Store API",
    description="API for online store with product catalog and shopping cart",
    version="1.0.0"
)

# Добавляем поддержку сессий
app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SESSION_SECRET_KEY") or secrets.token_hex(32),
    session_cookie="session_id"
)

# Подключаем роутер корзины
app.include_router(cart_router)

os.makedirs("static", exist_ok=True)
os.makedirs("templates", exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse, tags=["Frontend"])
def read_root(request: Request):
    """Главная страница со списком товаров"""
    products = get_products()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"products": products}
    )

@app.get("/products", tags=["Products"])
def get_all_products():
    """Получить список всех товаров в формате JSON"""
    return JSONResponse(content=get_products())

@app.get("/product/{product_id}", response_class=HTMLResponse, tags=["Frontend"])
def read_product(request: Request, product_id: UUID):
    """Страница товара с подробной информацией"""
    product_id_str = str(product_id)
    product = get_product(product_id_str)

    if not product:
        return templates.TemplateResponse(
            request=request,
            name="404.html",
            context={},
            status_code=404
        )

    response = templates.TemplateResponse(
        request=request,
        name="product.html",
        context={
            "product": product,
            "product_id": product_id_str
        }
    )

    # Обновляем список просмотренных товаров в cookies
    last_viewed = request.cookies.get("last_viewed")
    last_viewed_list = json.loads(last_viewed) if last_viewed else []

    if product_id_str not in last_viewed_list:
        last_viewed_list.insert(0, product_id_str)
        last_viewed_list = last_viewed_list[:5]
        response.set_cookie(
            key="last_viewed",
            value=json.dumps(last_viewed_list),
            max_age=30*24*60*60
        )

    return response

@app.get("/last_viewed", tags=["Products"])
def get_last_viewed(request: Request):
    """Получить список недавно просмотренных товаров"""
    last_viewed = request.cookies.get("last_viewed")
    return {"last_viewed": json.loads(last_viewed) if last_viewed else []}