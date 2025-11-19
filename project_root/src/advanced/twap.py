import argparse
import json
import time
from typing import List

from logger_setup import get_logger


class TWAPStrategy:
    def __init__(self, symbol: str, side: str, total_quantity: float, slices: int = 5):
        self.symbol = symbol
        self.side = side
        self.total_quantity = total_quantity
        self.slices = max(1, int(slices))

    def slice_quantities(self) -> List[float]:
        base = self.total_quantity / self.slices
        # small rounding adjustment
        return [round(base, 8) for _ in range(self.slices)]

    def run(self, dry_run: bool = False):
        logger = get_logger()
        parts = self.slice_quantities()
        results = []
        for i, q in enumerate(parts, 1):
            logger.info("TWAP placing slice %s/%s: %s %s", i, self.slices, q, self.symbol)
            if dry_run:
                results.append({"slice": i, "quantity": q, "status": "DRY_RUN"})
            else:
                # Simulate immediate placement
                results.append({"slice": i, "quantity": q, "status": "SUBMITTED"})
            time.sleep(0.1)
        return results


def main():
    parser = argparse.ArgumentParser(description="Simulated TWAP strategy")
    parser.add_argument("symbol")
    parser.add_argument("side")
    parser.add_argument("quantity", type=float)
    parser.add_argument("--slices", type=int, default=5)
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()
    logger = get_logger()
    try:
        twap = TWAPStrategy(args.symbol, args.side.upper(), args.quantity, args.slices)
        logger.info("Starting TWAP: %s", vars(args))
        resp = twap.run(dry_run=args.dry_run)
        logger.info("TWAP result: %s", resp)
        print(json.dumps(resp, indent=2))
    except Exception as e:
        logger.exception("TWAP failed: %s", e)
        print({"error": str(e)})


if __name__ == "__main__":
    main()
