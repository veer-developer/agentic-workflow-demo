def validate_invoice(invoice):
    required_fields = ["invoice_id", "vendor", "amount", "currency"]

    missing = [f for f in required_fields if f not in invoice]
    if missing:
        return False, f"Missing fields: {missing}"

    if invoice["amount"] <= 0:
        return False, "Invalid invoice amount"

    return True, "Validation passed"