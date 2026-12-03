from extractor import extract_invoice


def test_extracts_invoice_fields_accurately():
    sample = """
    Invoice #: INV-2026-089
    Vendor: CloudScale Labs
    Subtotal: $1200.00
    Tax: $216.00
    Total: $1416.00
    """
    parsed = extract_invoice(sample)
    assert parsed.invoice_number == "INV-2026-089"
    assert parsed.vendor == "CloudScale Labs"
    assert parsed.total == 1416.0
