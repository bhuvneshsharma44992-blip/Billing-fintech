import uuid
from .gst_engine import calculate_gst
from .database import SessionLocal, init_db
from .models import Product, Invoice

# Initialize DB tables on import (keeps usage simple for MBA users)
init_db()


def generate_invoice(product_name: str, category: str, base_price: float, buyer_state: str, seller_state: str) -> dict:
    """Create an invoice record and return a business-friendly dict.

    Simple behavior:
    - Ensure product is recorded (insert if new)
    - Compute GST via engine
    - Insert invoice row
    - Return invoice summary for display
    """
    session = SessionLocal()
    try:
        # Upsert product (simple approach: insert new row each time if not exact match)
        product = Product(name=product_name, category=category, base_price=base_price, seller_state=seller_state)
        session.add(product)
        session.commit()

        gst = calculate_gst(base_price, category, buyer_state, seller_state)

        invoice_id = str(uuid.uuid4())[:8]
        invoice = Invoice(
            id=invoice_id,
            product_name=product_name,
            category=category,
            base_price=base_price,
            gst_rate=gst["rate"],
            cgst=gst["cgst"],
            sgst=gst["sgst"],
            igst=gst["igst"],
            total_gst=gst["total_gst"],
            total_amount=gst["total_amount"],
            buyer_state=buyer_state,
            seller_state=seller_state,
        )
        session.add(invoice)
        session.commit()

        return {
            "invoice_id": invoice_id,
            "product_name": product_name,
            "category": category,
            "base_price": base_price,
            "gst_rate": gst["rate"],
            "cgst": gst["cgst"],
            "sgst": gst["sgst"],
            "igst": gst["igst"],
            "total_gst": gst["total_gst"],
            "total_amount": gst["total_amount"],
        }
    finally:
        session.close()
