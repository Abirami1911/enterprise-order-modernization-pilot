from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Orders API")

class OrderRequest(BaseModel):
    customer_id: str
    product_code: str
    quantity: int

@app.get("/health")
def health():
    return {"status": "ok", "service": "orders_api"}

@app.post("/orders")
def create_order(order: OrderRequest):
    return {
        "message": "order accepted",
        "order": order.model_dump(),
        "order_id": "ORD-1001"
    }
