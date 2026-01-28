from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn, os, base64, uuid

app = FastAPI()

# Базовая директория
baseDir = os.path.dirname(os.path.abspath(__file__))

# Разрешенные браузеры
browserTrue = "Chrome"

# Монтируем статическую директорию
app.mount("/static", StaticFiles(directory=os.path.join(baseDir, "static")), name="static")

# Функция для чтения HTML из файла
def readHtmlFile(version):
    filePath = os.path.join(baseDir, f"v{version}", "index.html")
    with open(filePath, "r", encoding="utf-8") as f:
        return f.read()

# Корень
@app.get("/", response_class=HTMLResponse)
async def main():
    return """
    <center>
    <p>Страница без защиты</p>
    <a href=/v1>Перейти на v1</a><br><br>
    <p>Страница с проверкой заголовка</p>
    <a href=/v2>Перейти на v2</a><br><br>
    <p>Страница с динамической постройкой JS</p>
    <a href=/v3>Перейти на v3</a><br><br>
    <p>Страница с искаженной объектной моделью документа</p>
    <a href=/v4>Перейти на v4</a><br><br>
    <p>Страница с задержкой</p>
    <a href=/v5>Перейти на v5</a><br><br>
    <p>Страница с генерацией уникальных классов и атрибутов с шифрованием</p>
    <a href=/v6>Перейти на v6</a><br><br>
    </center>
"""

# Страница без защиты
@app.get("/v1", response_class=HTMLResponse)
async def readV1():
    return readHtmlFile(1)

# Страница с проверкой заголовка
@app.get("/v2", response_class=HTMLResponse)
async def readV2(request: Request):
    user_agent = request.headers.get("user-agent", "")
    if browserTrue not in user_agent:
        return HTMLResponse(
            "<h2 style='color:red;'>Доступ запрещен</h2>", 
            status_code=200
        )
    return readHtmlFile(2)

# Страница с динамической постройкой JS
templates = Jinja2Templates(directory=baseDir)
@app.get("/v3", response_class=HTMLResponse)
async def readV3(request: Request):
    user_agent = request.headers.get("user-agent", "")
    if browserTrue not in user_agent:
        return HTMLResponse(
            "<h2 style='color:red;'>Доступ запрещен</h2>", 
            status_code=200
        )

    products = [
        {"name": "Ноутбук игровой", "image": "/static/laptop.png", "price": "150 000", "stock": "Да"},
    ]

    return templates.TemplateResponse("v3/index.html", {
        "request": request,
        "products": products
    })

# Страница с искаженной объектной моделью документа
@app.get("/v4", response_class=HTMLResponse)
async def readV4(request: Request):
    user_agent = request.headers.get("user-agent", "")
    if browserTrue not in user_agent:
        return HTMLResponse(
            "<h2 style='color:red;'>Доступ запрещен</h2>", 
            status_code=200
        )

    real_products = [
        {"name": "Ноутбук игровой", "image": "/static/laptop.png", "price": "150000", "stock": "Да"}
    ]

    fake_products = [
        {"name": "Ложный товар", "image": "/static/laptop.png", "price": "99999", "stock": "Да"}
    ]

    return templates.TemplateResponse("v4/index.html", {
        "request": request,
        "real_products": real_products,
        "fake_products": fake_products
    })

# Страница с задержкой
@app.get("/v5", response_class=HTMLResponse)
async def readV5(request: Request):
    user_agent = request.headers.get("user-agent", "")
    if browserTrue not in user_agent:
        return HTMLResponse(
            "<h2 style='color:red;'>Доступ запрещен</h2>", 
            status_code=200
        )

    products = [
        {"name": "Ноутбук игровой", "image": "/static/laptop.png", "price": "150000", "stock": "Да"},
        {"name": "Смартфон", "image": "/static/phone.png", "price": "80000", "stock": "Да"}
    ]

    fake_products = [
        {"name": "Ложный товар", "image": "/static/laptop.png", "price": "99999", "stock": "Да"}
    ]

    return templates.TemplateResponse("v5/index.html", {
        "request": request,
        "products": products,
        "fake_products": fake_products
    })

# Страница с генерацией уникальных классов и атрибутов с шифрованием
@app.get("/v6", response_class=HTMLResponse)
async def readV6(request: Request):
    user_agent = request.headers.get("user-agent", "")
    if browserTrue not in user_agent:
        return HTMLResponse(
            "<h2 style='color:red;'>Доступ запрещен</h2>", 
            status_code=200
        )

    products = [
        {"name": "Ноутбук игровой", "image": "/static/laptop.png", "price": "150000", "stock": "Да"},
        {"name": "Смартфон", "image": "/static/phone.png", "price": "80000", "stock": "Да"}
    ]

    fake_products = [
        {"name": "Поддельный ноутбук", "image": "/static/laptop.png", "price": "50000", "stock": "Нет"},
        {"name": "Копия смартфона", "image": "/static/phone.png", "price": "30000", "stock": "Да"}
    ]

    for p in products:
        p["uid"] = f"{uuid.uuid4().hex[:6]}"
        p["b64_name"] = base64.b64encode(p["name"].encode("utf-8")).decode("ascii")
        p["b64_price"] = base64.b64encode(p["price"].encode("utf-8")).decode("ascii")
        p["b64_stock"] = base64.b64encode(p["stock"].encode("utf-8")).decode("ascii")

    return templates.TemplateResponse("v6/index.html", {
        "request": request,
        "products": products,
        "fake_products": fake_products
    })

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)