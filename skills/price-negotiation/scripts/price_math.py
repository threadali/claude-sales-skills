#!/usr/bin/env python3
"""Show what a lower price or a changed scope does to the profit. Standard library only.

Usage:
    python scripts/price_math.py --price 9000 --cost 5400 --ask 7000
    python scripts/price_math.py --price 9000 --margin 40 --ask 7000 --floor 7600
    python scripts/price_math.py --price 9000 --cost 5400 --ask 7000 --trade "No landing pages,7200,4100"

    --price   the quote
    --cost    what the work costs you, your own hours included
    --margin  use this in place of --cost, as a percentage of the price
    --ask     the price the buyer asked for
    --floor   the lowest price you accept for this same scope
    --trade   a name, a new price and a new cost, separated by commas. Repeat it for each option

It does sums on the figures you give it. It cannot tell whether the cost is honest.
Exit code 0 means the sums were done, 2 means the input needs fixing.
"""
import argparse
import sys


def stop(message):
    print("Cannot do the sums. " + message)
    sys.exit(2)


def money(value):
    return ("-" if value < 0 else "") + "{:,.0f}".format(abs(value))


def share(part, whole):
    return "%.0f percent" % (100.0 * part / whole)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Show what a lower price does to the profit.")
    parser.add_argument("--price", type=float, required=True)
    parser.add_argument("--cost", type=float)
    parser.add_argument("--margin", type=float)
    parser.add_argument("--ask", type=float)
    parser.add_argument("--floor", type=float)
    parser.add_argument("--trade", action="append", default=[], metavar="NAME,PRICE,COST")
    args = parser.parse_args()

    if args.price <= 0:
        stop("The price must be more than zero.")
    if (args.cost is None) == (args.margin is None):
        stop("Give either --cost or --margin, not both and not neither.")
    if args.margin is not None and not 0 < args.margin < 100:
        stop("The margin is a percentage between 0 and 100.")
    cost = args.cost if args.cost is not None else args.price * (1 - args.margin / 100.0)
    if cost < 0:
        stop("The cost cannot be below zero.")
    profit = args.price - cost
    if profit <= 0:
        stop("The quote does not cover the cost, so there is nothing to give away.")

    rows = [("The quote", args.price, cost)]
    if args.ask is not None:
        rows.append(("Same scope at their price", args.ask, cost))
    if args.floor is not None:
        rows.append(("Same scope at your floor", args.floor, cost))
    for raw in args.trade:
        parts = [p.strip() for p in raw.rsplit(",", 2)]
        try:
            rows.append((parts[0], float(parts[1]), float(parts[2])))
        except (IndexError, ValueError):
            stop("Write each trade as name,price,cost with plain numbers. Got %r." % raw)
    if any(r[1] <= 0 or r[2] < 0 for r in rows):
        stop("Every price must be more than zero and no cost can be below zero.")

    print("| Option | Price | Cost | Profit | Margin | Profit against the quote |")
    print("|---|---|---|---|---|---|")
    for name, price, its_cost in rows:
        gain = price - its_cost
        change = "" if name == "The quote" else ("%+.0f percent" % (100.0 * (gain - profit) / profit))
        print("| %s | %s | %s | %s | %s | %s |" % (name, money(price), money(its_cost), money(gain), share(gain, price), change))

    print()
    if args.ask is not None and args.ask < args.price:
        cut = args.price - args.ask
        print("They ask for %s off, which is %s of the price and %s of the profit."
              % (money(cut), share(cut, args.price), share(cut, profit)))
        left = args.ask - cost
        if left > 0:
            print("At that price you need %.1f jobs like this to earn what one earns at the quote." % (profit / left))
        else:
            print("At that price the job earns nothing." if left == 0 else "At that price the job loses %s." % money(-left))
        print("To keep the same margin at their price, the work must cost %s less." % money(cost - args.ask * cost / args.price))
    if args.floor is not None:
        if args.floor < cost:
            print("Your floor is below your cost.")
        if args.ask is not None:
            print("Their price is %s your floor." % ("below" if args.ask < args.floor else "at or above"))
    print("Sums only. Check that the cost holds every hour, your own included.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
