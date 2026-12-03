"""Structured invoice parser and validator producing schema-safe financial JSON records."""

from __future__ import annotations

import re
from pydantic import BaseModel, Field


class InvoiceSummary(BaseModel):
    invoice_number: str
    vendor: str
    currency: str = Field(default="USD")
    subtotal: float = Field(ge=0)
    tax: float = Field(ge=0)
    total: float = Field(ge=0)


def extract_invoice(raw_text: str) -> InvoiceSummary:
    inv_match = re.search(r"Invoice\s*#?:?\s*([A-Z0-9-]+)", raw_text, re.I)
    vendor_match = re.search(r"Vendor\s*:\s*(.+)", raw_text, re.I)
    sub_match = re.search(r"Subtotal\s*:\s*\$?([0-9]+(?:\.[0-9]+)?)", raw_text, re.I)
    tax_match = re.search(r"Tax\s*:\s*\$?([0-9]+(?:\.[0-9]+)?)", raw_text, re.I)
    tot_match = re.search(r"Total\s*:\s*\$?([0-9]+(?:\.[0-9]+)?)", raw_text, re.I)

    subtotal = float(sub_match.group(1)) if sub_match else 0.0
    tax = float(tax_match.group(1)) if tax_match else 0.0
    total = float(tot_match.group(1)) if tot_match else round(subtotal + tax, 2)

    return InvoiceSummary(
        invoice_number=inv_match.group(1).strip() if inv_match else "UNKNOWN",
        vendor=vendor_match.group(1).strip() if vendor_match else "UNKNOWN",
        subtotal=subtotal,
        tax=tax,
        total=total,
    )
