"""Compare one order's fills with a market trade sample."""
import argparse
import csv
from decimal import Decimal, InvalidOperation


def vwap(rows):
    """Return volume-weighted price for an iterable of (price, quantity) pairs."""
    value = volume = Decimal(0)
    for index, (price, quantity) in enumerate(rows, 1):
        try:
            p, q = Decimal(str(price)), Decimal(str(quantity))
        except InvalidOperation as exc:
            raise ValueError(f"row {index}: expected numeric price and quantity") from exc
        if not (p.is_finite() and q.is_finite() and p > 0 and q > 0):
            raise ValueError(f"row {index}: price and quantity must be positive and finite")
        value += p * q
        volume += q
    if not volume:
        raise ValueError("no trades")
    return value / volume


def cost_bps(fills, market, side):
    """Positive costs indicate worse execution for either side."""
    if side not in ("buy", "sell"):
        raise ValueError("side must be buy or sell")
    direction = 1 if side == "buy" else -1
    return direction * (fills - market) * 10000 / market


def read_vwap(path):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != ["price", "quantity"]:
            raise ValueError(f"{path}: expected header price,quantity")
        try:
            return vwap((row["price"], row["quantity"]) for row in rows)
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("side", choices=["buy", "sell"])
    parser.add_argument("fills")
    parser.add_argument("market")
    args = parser.parse_args()
    try:
        fills = read_vwap(args.fills)
        market = read_vwap(args.market)
        cost = cost_bps(fills, market, args.side)
    except (OSError, ValueError, ArithmeticError, csv.Error) as exc:
        parser.error(str(exc))
    print(f"Fill VWAP     {fills:.4f}")
    print(f"Market VWAP   {market:.4f}")
    print(f"Cost (bps)    {cost:+.2f}")


if __name__ == "__main__":
    main()
