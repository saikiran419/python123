import argparse
import json
import time
import uuid

from logger_setup import get_logger


class FakeExchange:
	def place_market_order(self, symbol: str, side: str, quantity: float) -> dict:
		order_id = str(uuid.uuid4())
		ts = time.time()
		return {
			"id": order_id,
			"symbol": symbol,
			"side": side,
			"quantity": quantity,
			"status": "FILLED",
			"filled_qty": quantity,
			"timestamp": ts,
		}


def validate_inputs(symbol: str, side: str, quantity: float):
	if not symbol or not isinstance(symbol, str):
		raise ValueError("`symbol` must be a non-empty string")
	if side.upper() not in ("BUY", "SELL"):
		raise ValueError("`side` must be either BUY or SELL")
	if quantity <= 0:
		raise ValueError("`quantity` must be greater than 0")


def main():
	parser = argparse.ArgumentParser(description="Place a simulated market order")
	parser.add_argument("symbol", help="Market symbol, e.g. BTCUSDT")
	parser.add_argument("side", help="BUY or SELL")
	parser.add_argument("quantity", type=float, help="Order quantity (float)")
	parser.add_argument("--dry-run", action="store_true", help="Do not actually place order; just simulate")

	args = parser.parse_args()
	logger = get_logger()

	try:
		validate_inputs(args.symbol, args.side, args.quantity)
		logger.info("Placing market order: %s %s %s", args.symbol, args.side, args.quantity)

		exchange = FakeExchange()
		if args.dry_run:
			resp = {"status": "DRY_RUN", "symbol": args.symbol, "side": args.side, "quantity": args.quantity}
		else:
			resp = exchange.place_market_order(args.symbol, args.side.upper(), args.quantity)

		logger.info("Order response: %s", resp)
		print(json.dumps(resp, indent=2))

	except Exception as e:
		logger.exception("Failed to place market order: %s", e)
		print({"error": str(e)})


if __name__ == "__main__":
	main()

