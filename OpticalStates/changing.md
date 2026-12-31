# 44F · The total matters on every run

[Plan](../RESEARCH_PLAN.md) · [Prior work](changing-protocol.md) · [Proof](changing-proof.md) · [Checks](changing-check.md)

The [splitter result](divider.md) assumed that turning the dial leaves the whole histogram of the total unchanged. Suppose a meter always reports **two on average**. Is that good enough?

Try a coin with chance $p$ of heads. Count heads on the left and tails on the right. If the first toss is tails, finish after two tosses. If it is heads, use a separate fair coin to choose a total of one or three tosses. Ignore the fair coin in the totals.

| Setting | Total one | Total two | Total three | Mean |
|---|---:|---:|---:|---:|
| 10/90 | 5% | 90% | 5% | 2 |
| 70/30 | 35% | 30% | 35% | 2 |
| 90/10 | 45% | 10% | 45% | 2 |

Both geometric costs still reach their minima. But whenever the total is one, **the left side always gets it**. A genuine fixed source of one unit sent through a 70/30 splitter would go left 70% of the time. This adaptive device uses information about a result to decide how many more units to supply.

![Two counterexamples showing changing total distributions with a constant mean](changing.png)

A second example goes further. It reports a fractional total on some trials and compensates with rare, very large readings on others. The same two geometric costs agree exactly. This example is a mathematical test of the assumptions. It would need access to an unbounded supply.

## A useful separation

* At equality, a genuine hard upper bound on the amount available per trial forces **whole readings**. Even sufficiently strong bounds on the tail of the distribution suffice.
* The bounded coin example shows that whole readings alone still leave the **destination rule** open.
* Conservation of the full distribution of the total restores both conclusions. A passive splitter and ordinary photon counting already have this property.

In an experiment record both outputs on every attempt. Plot the histogram of their sum separately for each setting before looking at averages. If the detector can draw from an independent reservoir, a limit on light entering the splitter may place no limit on the energy paid out by that reservoir.
