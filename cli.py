import argparse

from bot.orders import place_market, place_limit
from bot.validators import *

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

try:

    validate_side(args.side)
    validate_order_type(args.type)
    validate_quantity(args.quantity)

    print("\nOrder Summary")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Qty: {args.quantity}")

    if args.type == "MARKET":
        result = place_market(
            args.symbol,
            args.side,
            args.quantity
        )

    else:

        if not args.price:
            raise ValueError(
                "Price required for LIMIT order"
            )

        result = place_limit(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    print("\nSUCCESS")
    print("Order ID:", result.get("orderId"))
    print("Status:", result.get("status"))
    print("Executed Qty:", result.get("executedQty"))

except Exception as e:
    print("FAILED:", e)