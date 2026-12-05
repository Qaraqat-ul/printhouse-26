from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
from psycopg2.extras import RealDictCursor
from app.database import get_connection, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="PrintHouse-26",
    description="Printing Order Management System",
    version="1.0",
    lifespan=lifespan
)


class Order(BaseModel):
    customer: str = Field(min_length=1, max_length=100)
    product: str = Field(min_length=1, max_length=100)
    quantity: int = Field(gt=0)
    paper_type: str = Field(min_length=1, max_length=100)
    paper_format: str = Field(min_length=1, max_length=20)
    price: float = Field(ge=0, lt=10000000000)


class StatusUpdate(BaseModel):
    status: Literal["Pending", "In Progress", "Completed"]


def query(sql, params=()):
    conn = get_connection()
    try:
        with conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(sql, params)
                return cur.fetchall()
    finally:
        conn.close()


@app.get("/")
def home():
    return {
        "project": "PrintHouse-26",
        "variant": 26,
        "message": "Printing Order Management System"
    }


@app.get("/health")
def health():
    try:
        query("SELECT 1")
        return {"status": "healthy", "database": "connected"}
    except Exception:
        raise HTTPException(503, "Database unavailable")


@app.get("/orders")
def get_orders():
    return query("SELECT * FROM orders ORDER BY id")


@app.post("/orders", status_code=201)
def create_order(order: Order):
    result = query(
        """
        INSERT INTO orders
        (customer, product, quantity, paper_type, paper_format, price)
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING *
        """,
        (
            order.customer,
            order.product,
            order.quantity,
            order.paper_type,
            order.paper_format,
            order.price
        )
    )
    return result[0]


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    result = query(
        "SELECT * FROM orders WHERE id = %s",
        (order_id,)
    )
    if not result:
        raise HTTPException(404, "Order not found")
    return result[0]


@app.patch("/orders/{order_id}/status")
def update_status(order_id: int, data: StatusUpdate):
    result = query(
        "UPDATE orders SET status = %s WHERE id = %s RETURNING *",
        (data.status, order_id)
    )
    if not result:
        raise HTTPException(404, "Order not found")
    return result[0]


@app.delete("/orders/{order_id}")
def delete_order(order_id: int):
    result = query(
        "DELETE FROM orders WHERE id = %s RETURNING id",
        (order_id,)
    )
    if not result:
        raise HTTPException(404, "Order not found")
    return {"message": "Order deleted"}
