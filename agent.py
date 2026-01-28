from validator import validate_invoice
from logger import log_event

def invoice_agent(invoice):
    log_event("Invoice received")

    valid, message = validate_invoice(invoice)
    log_event(message)

    if not valid:
        return {
            "status": "REJECTED",
            "reason": message
        }

    # Simple decision rule (can later be LLM-based)
    if invoice["amount"] > 100000:
        decision = "HUMAN_REVIEW"
    else:
        decision = "APPROVED"

    log_event(f"Decision: {decision}")

    return {
        "status": decision,
        "invoice_id": invoice["invoice_id"]
    }


if __name__ == "__main__":
    sample_invoice = {
        "invoice_id": "INV-101",
        "vendor": "ABC Pvt Ltd",
        "amount": 45000,
        "currency": "INR"
    }

    result = invoice_agent(sample_invoice)
    print(result)