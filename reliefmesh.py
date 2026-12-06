from collections import defaultdict
from validation import integer, label, rows


def analyze(data):
    balances = defaultdict(lambda: [0, 0])
    for column, key in enumerate(("stock", "needs")):
        for row in rows(data, key):
            item = label(row, "site"), label(row, "supply")
            balances[item][column] += integer(row, "units")
    return [
        {"Site": site, "Supply": supply, "Stock": stock, "Need": need,
         "Shortfall": max(need - stock, 0), "Surplus": max(stock - need, 0)}
        for (site, supply), (stock, need) in sorted(balances.items())
    ]
