"""Question 2: CRM (CSV) -> Python objects -> ERP (JSON)."""
import csv
from pathlib import Path

from models import Item, Order, OrderExport, OrderRow

ROOT = Path(__file__).resolve().parent.parent


def read_rows(path: Path) -> list[OrderRow]:
    # utf-8-sig also accepts the invisible mark that Excel puts at the start
    with open(path, newline="", encoding="utf-8-sig") as f:
        # DictReader gives one dictionary per line, keyed by the header names
        return [OrderRow.model_validate(line) for line in csv.DictReader(f)]


def group_by_order(rows: list[OrderRow]) -> OrderExport:
    orders: dict[str, Order] = {}
    for row in rows:
        item = Item(product_id=row.product_id, quantity=row.quantity)
        order = orders.get(row.order_id)

        if order is None:  # first line of this order
            orders[row.order_id] = Order(
                order_id=row.order_id,
                customer_id=row.customer_id,
                order_date=row.order_date,
                items=[item],
            )
            continue

        # lines of the same order must agree with each other
        if (order.customer_id, order.order_date) != (row.customer_id, row.order_date):
            raise ValueError(f"Order {row.order_id}: conflicting customer or date")
        if any(i.product_id == row.product_id for i in order.items):
            raise ValueError(f"Order {row.order_id}: product {row.product_id} is repeated")
        order.items.append(item)

    return OrderExport(orders=list(orders.values()))


def main() -> None:
    export = group_by_order(read_rows(ROOT / "data" / "orders.csv"))
    target = ROOT / "output" / "orders.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(export.model_dump_json(indent=2), encoding="utf-8")
    print(f"{len(export.orders)} orders written to {target}")


if __name__ == "__main__":
    main()
