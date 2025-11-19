import argparse
import json
import time
import uuid

from logger_setup import get_logger


class OCOOrder:
    def __init__(self, symbol: str, side: str, quantity: float, stop_price: float, take_profit: float):
        self.symbol = symbol
        self.side = side
        self.quantity = quantity
        self.stop_price = stop_price
        self.take_profit = take_profit

    def place(self) -> dict:
        # Simulate placing an OCO: return both child orders and a parent id
        parent_id = str(uuid.uuid4())
        ts = time.time()
        return {
            "parent_id": parent_id,
            "symbol": self.symbol,
            "side": self.side,
            "quantity": self.quantity,
            "stop_order": {"price": self.stop_price, "status": "OPEN"},
            "take_profit_order": {"price": self.take_profit, "status": "OPEN"},
            "timestamp": ts,
        }


def main():
    parser = argparse.ArgumentParser(description="Simulated OCO order (One-Cancels-the-Other)")
    parser.add_argument("symbol")
    parser.add_argument("side")
    parser.add_argument("quantity", type=float)
    parser.add_argument("stop_price", type=float)
    parser.add_argument("take_profit", type=float)
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()
    logger = get_logger()
    try:
        oco = OCOOrder(args.symbol, args.side.upper(), args.quantity, args.stop_price, args.take_profit)
        logger.info("Placing OCO: %s", vars(args))
        if args.dry_run:
            resp = {"status": "DRY_RUN", "args": vars(args)}
        else:
            resp = oco.place()
        logger.info("OCO response: %s", resp)
        print(json.dumps(resp, indent=2))
    except Exception as e:
        logger.exception("Failed to place OCO: %s", e)
        print({"error": str(e)})


if __name__ == "__main__":
    main()
