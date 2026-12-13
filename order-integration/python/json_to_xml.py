"""Question 3: ERP orders (JSON) -> stock availability request (XML)."""
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from models import OrderExport

ROOT = Path(__file__).resolve().parent.parent


def total_quantities(export: OrderExport) -> Counter:
    totals = Counter()  # a dictionary whose missing keys start at 0
    for order in export.orders:
        for item in order.items:
            totals[item.product_id] += item.quantity
    return totals


def build_xml(totals: Counter) -> ET.ElementTree:
    root = ET.Element("availabilityRequest")
    for product_id, quantity in sorted(totals.items()):
        # XML attributes must be text, hence str()
        ET.SubElement(root, "product", id=product_id, quantity=str(quantity))
    ET.indent(root)  # pretty printing (Python 3.9+)
    return ET.ElementTree(root)


def main() -> None:
    text = (ROOT / "output" / "orders.json").read_text(encoding="utf-8")
    export = OrderExport.model_validate_json(text)
    target = ROOT / "output" / "availability.xml"
    build_xml(total_quantities(export)).write(target, encoding="UTF-8", xml_declaration=True)
    print(f"XML written to {target}")


if __name__ == "__main__":
    main()
