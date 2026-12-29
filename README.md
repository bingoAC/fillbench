# Fillbench

Compare the average price of an order's fills with market VWAP in two small CSV files. Uses Python 3.10+ and the standard library.

## Try the synthetic example

```sh
python3 fillbench.py buy fills.csv market.csv
```

```text
Fill VWAP     100.0300
Market VWAP   100.0000
Cost (bps)    +3.00
```

The buyer paid three basis points above the market benchmark. Change `buy` to `sell` and the same prices give a cost of −3 bps. Positive costs mean worse execution.

## Bring your own trades

Use the header `price,quantity` in both files. Each row represents a trade with a positive price and quantity. Supply fills for one order and market trades for the same instrument, currency and execution window. Filter the window before running the command. Keep private data outside this repository.

Each VWAP is the sum of price times quantity divided by total quantity. Buy cost is 10,000 × (fill VWAP − market VWAP) / market VWAP. Sell cost reverses the sign. The calculation excludes fees and unfilled quantities.

## Contributing

Run `python3 -m unittest -v` from the repository root. Include a small synthetic example and a regression test with calculation changes.

Released under the MIT License.
