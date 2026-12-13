"""Data structures shared by the two Python scripts."""
from datetime import date

from pydantic import BaseModel, Field


class OrderRow(BaseModel):
    """One line of the CRM CSV file."""
    order_id: str = Field(min_length=1)
    customer_id: str = Field(min_length=1)
    product_id: str = Field(min_length=1)
    quantity: int = Field(gt=0)   # the text "2" becomes the number 2
    order_date: date              # the text "2026-12-01" becomes a date


class Item(BaseModel):
    product_id: str = Field(min_length=1)
    quantity: int = Field(gt=0)


class Order(BaseModel):
    order_id: str = Field(min_length=1)
    customer_id: str = Field(min_length=1)
    order_date: date
    items: list[Item] = Field(min_length=1)


class OrderExport(BaseModel):
    """The whole JSON file sent to the ERP."""
    orders: list[Order]
