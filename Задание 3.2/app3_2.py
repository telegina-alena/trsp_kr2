from fastapi import FastAPI, HTTPException, Query
from typing import Optional

main = FastAPI()

SAMPLE_PRODUCTS = [
    {"product_id": 123, "name": "Smartphone", "category": "Electronics", "price": 599.99},
    {"product_id": 456, "name": "Phone Case", "category": "Accessories", "price": 19.99},
    {"product_id": 789, "name": "Iphone", "category": "Electronics", "price": 1299.99},
    {"product_id": 101, "name": "Headphones", "category": "Accessories", "price": 99.99},
    {"product_id": 202, "name": "Smartwatch", "category": "Electronics", "price": 299.99}
]

@main.get("/product/{product_id}")
def get_product(product_id: int):
    for p in SAMPLE_PRODUCTS:
        if p["product_id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="Продукт не найден")


@main.get("/products/search")
def search_products(
        keyword: str = Query(..., description="Ключевое слово для поиска"),
        category: Optional[str] = Query(None, description="Фильтр по категории"),
        limit: int = Query(..., description="Макс. кол-во товаров")
):
    results = []
    keyword_lower = keyword.lower()

    for p in SAMPLE_PRODUCTS:
        kw_match = keyword_lower in p["name"].lower() or keyword_lower in p["category"].lower()
        cat_match = (category is None) or (category.lower() == p["category"].lower())
        if kw_match and cat_match:
            results.append(p)

    return results[:limit]