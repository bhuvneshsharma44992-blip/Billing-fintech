from fastapi import FastAPI
from pydantic import BaseModel
from .billing import generate_invoice

app = FastAPI(title="FinTech Billing & GST")


class InvoiceRequest(BaseModel):
    product_name: str
    category: str
    base_price: float
    buyer_state: str
    seller_state: str


@app.post("/invoice")
def create_invoice(req: InvoiceRequest):
    # Minimal API wrapper; UI uses direct function calls so API is optional
    invoice = generate_invoice(req.product_name, req.category, req.base_price, req.buyer_state, req.seller_state)
    return invoice
