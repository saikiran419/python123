import argparse
import json
import time
import uuid

from logger_setup import get_logger


class FakeExchange:
	def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> dict:
		order_id = str(uuid.uuid4())
		ts = time.time()
		return {
			"id": order_id,
			"symbol": symbol,
			"side": side,
			"quantity": quantity,
			"price": price,
			"status": "OPEN",
			"filled_qty": 0.0,
			"timestamp": ts,
		}


def validate_inputs(symbol: str, side: str, quantity: float, price: float):
	if not symbol or not isinstance(symbol, str):
		raise ValueError("`symbol` must be a non-empty string")
	if side.upper() not in ("BUY", "SELL"):
		raise ValueError("`side` must be either BUY or SELL")
	if quantity <= 0:
		raise ValueError("`quantity` must be greater than 0")
	if price <= 0:
		raise ValueError("`price` must be greater than 0")


def main():
	parser = argparse.ArgumentParser(description="Place a simulated limit order")
	parser.add_argument("symbol", help="Market symbol, e.g. BTCUSDT")
	parser.add_argument("side", help="BUY or SELL")
	parser.add_argument("quantity", type=float, help="Order quantity (float)")
	parser.add_argument("price", type=float, help="Limit price")
	parser.add_argument("--dry-run", action="store_true", help="Do not actually place order; just simulate")

	args = parser.parse_args()
	logger = get_logger()

	try:
		validate_inputs(args.symbol, args.side, args.quantity, args.price)
		logger.info("Placing limit order: %s %s %s @ %s", args.symbol, args.side, args.quantity, args.price)

		exchange = FakeExchange()
		if args.dry_run:
			resp = {"status": "DRY_RUN", "symbol": args.symbol, "side": args.side, "quantity": args.quantity, "price": args.price}
		else:
			resp = exchange.place_limit_order(args.symbol, args.side.upper(), args.quantity, args.price)

		logger.info("Order response: %s", resp)
		print(json.dumps(resp, indent=2))

	except Exception as e:
		logger.exception("Failed to place limit order: %s", e)
		print({"error": str(e)})


if __name__ == "__main__":
	main()

