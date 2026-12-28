# 33B · What would convince us that two clocks use the same energy scale?

[Research record](README.md) · [Comparison and earlier work](order-protocol.md) · [Proof and decision rule](order-proof.md)

Imagine two kinds of clock, each with a low state and a high state. B ticks one and a half times as fast as A. At one bath temperature a larger energy cost makes a particular excited configuration less likely. Suppose that **every** group of clocks also respects this rule when we order configurations by their total ticking frequency. Does that force the energy ratio to be one and a half?

Yes, if the rule holds for arbitrarily large groups under the assumptions below. This is a version of a [known result about thermal equilibrium](order-protocol.md). The catch is the word **also**. Ordinary thermodynamics excludes an inversion in energy order. Asking it to exclude inversions in frequency order introduces a second physical requirement.

![The range of allowed ratios narrows as group size grows. The chance of seeing either of two special patterns rapidly becomes too small to use.](order.png)

## Try eight clocks

Give A an excitation cost of one energy unit and B a cost of 1.8. Keep their ticking frequencies at 1 and 1.5. Put five A clocks and three B clocks at a temperature where raising an A halves the statistical weight. Compare two particular patterns.

| Which clocks are high? | Total angular frequency | Total energy | Probability per group |
|---|---:|---:|---:|
| All five A, no B | 5 | 5 | .001930 |
| No A, all three B | 4.5 | 5.4 | .001462 |

The faster pattern is more common. Exchanging the patterns reduces mean clock frequency while **increasing** mean mechanical energy. That operation costs work. The bath law is intact.

Five clocks already allow a tie between three A and two B. Those patterns have unequal probabilities. Insisting on equal probabilities there would resolve the ratio at once, but requires an extra rule. With ordinary strict ordering there is no reversal until eight clocks. [Direct enumeration](order-check.csv) checks every labeled string for small groups.

## Why abandon the large-group experiment?

If the energy ratio were 1.51, the first reversal would pit 77 A clocks against 51 B clocks. Seeing even one of those two strings takes [about $1.27\times10^{43}$ groups on average](order-cost.csv). That is a cost of this particular witness. It is **not** a lower bound on learning the ratio. Under the product Gibbs hypothesis one can instead count high and low states locally. The ratio of the logs of the low-to-high odds gives the ratio of energies directly. A calibrated thermometer is needed for the absolute energy.

For the eight-clock case the [prespecified design](order-test.csv) uses a million independent groups, includes every missed readout, and tests whether the faster pattern is more frequent. With the stated frequency and relative response bounds the false alarm risk is at most .001 and calculated power exceeds .984 for the 1.8 alternative. The simulated mismatch gives 1,929 faster and 1,410 slower patterns. These are synthetic records. A 20% larger inverse temperature for B gives exactly the same ideal populations even with a common action scale. Changing the temperature in the opposite direction can conceal the mismatch.

## What survives?

Independent time and energy measurements still matter. The clock rule translates a common scale into a statement about the slope of a line, and gives the [exact finite range](order-data.csv) if only a few order checks are known. A conventional Gibbs calculation needs only two odds. It is much shorter for prediction. This argument explains neither why nature should impose the extra ordering nor where quantized levels, the absolute scale or a single recorded answer come from. It uses the same mathematics for a classical binary device.

[Reproduce](README.md#replay) · [Enumeration and statistical code](order.py) · [Figure code](order_plot.py)
