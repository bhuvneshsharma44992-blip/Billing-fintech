# GST calculation engine
# Business-friendly functions to compute GST breakup

def get_gst_rate(category: str) -> float:
    """Return GST rate (%) based on product category.
    Keep categories simple and explainable for MBA users.
    """
    mapping = {
        "food": 5.0,
        "books": 0.0,
        "financial_service": 18.0,
        "electronics": 18.0,
        "luxury": 28.0,
        "clothing": 12.0,
    }
    return mapping.get(category.lower(), 18.0)


def calculate_gst(base_price: float, category: str, buyer_state: str, seller_state: str) -> dict:
    """Calculate GST breakup and totals.

    Business logic (plain):
    - Determine GST rate by category
    - If buyer_state == seller_state -> split into CGST and SGST
    - Else -> IGST (single tax across states)
    """
    rate = get_gst_rate(category)
    total_gst = round(base_price * rate / 100.0, 2)

    if buyer_state.strip().lower() == seller_state.strip().lower():
        # Intra-state: CGST + SGST (split equally)
        cgst = round(total_gst / 2.0, 2)
        sgst = round(total_gst / 2.0, 2)
        igst = 0.0
    else:
        # Inter-state: IGST applies
        cgst = 0.0
        sgst = 0.0
        igst = total_gst

    total_amount = round(base_price + total_gst, 2)

    return {
        "rate": rate,
        "cgst": cgst,
        "sgst": sgst,
        "igst": igst,
        "total_gst": total_gst,
        "total_amount": total_amount,
    }
