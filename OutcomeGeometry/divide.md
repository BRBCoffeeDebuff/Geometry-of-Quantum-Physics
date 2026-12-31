# 35I · Does dividing a wave make it countable?

[Sources and design](divide-protocol.md) · [Proof, best approximation and tests](divide-proof.md) · [Outputs](divide-data.csv)

Imagine a pulse spread over a row of detector cells. Each cell either lights up or stays dark. Put a loop around any group of cells. Ask how often **every flash is inside the loop**. An empty row always passes.

Here is a demanding symmetry. The answer depends only on the fraction of the wave sent inside the loop. It is the same for a single wide cell or many separate ones, at every resolution. A group with vanishingly little light outside should pass almost always.

Under those conditions the entire pattern can be simulated by drawing a whole number of marks and distributing them independently with the specified fractions. The number can change from trial to trial, including zero. The [underlying mathematics is established](divide-protocol.md). We can see it with a coin.

## One coin per cell

Keep each cell with probability one half, independently, **after** recording the row. If three cells lit up, the chance of keeping all three is one eighth. If only two lit up, it is one quarter. It does not matter how much energy each cell took. With enough equal cells, the kept fraction of the whole row is nearly one half. Repeat with a coin of any bias $x$. The powers $1,x,x^2,\ldots$ count the occupied cells as resolution improves.

The crucial premise is that physical regrouping and drawing the loop on the finished record agree for every division. Our [time-window example](../Retention/void.md) tests only connected arcs and admits more answers. A single calibration at a variable brightness is weaker still.

## Why not a count of one and a half?

Try the quiet probability $x^{3/2}$. It gives sensible answers for **every two-way split**. With equal arms each flashes alone 35.36% of the time. Both flash on the remaining 29.29%. A meter can generate this record.

Now ask for three equal outputs governed by exactly the same rule. Inclusion and exclusion give **−5.56%** for all three flashing. No apparatus can do that. Baslingker and Dan's [Theorem 3](divide-protocol.md) already covers this obstruction. It is the demand for consistency as we change the instrument that fails.

## A test with only two detectors

Compare one calibrated splitter to the predictions of **all** consistent counts. Direct 18.573% to the weaker arm. Give each launch +1 for the stronger arm alone, −1 for the weaker alone, and zero for silence or a double. The largest possible average for the count model is .62854. The fractional model gives .65473.

| Model | Neither | Weak alone | Strong alone | Both |
|---|---:|---:|---:|---:|
| One mark | 0 | 18.573% | 81.427% | 0 |
| Two marks | 0 | 3.450% | 66.304% | 30.247% |
| Fractional rule | 0 | 8.004% | 73.477% | 18.519% |
| Ordinary mixture at wrong splitter setting | 0 | 8.004% | 73.477% | 18.519% |

**An error in the splitter can imitate all four readings.** Give the weak arm 17.264% instead and mix 35.174% singles with pairs. In the proposed test the splitter, wavelength response and unequal losses need an independent check. The [design](divide-test.csv) uses 74,827 launches and a predeclared signed threshold .641634, with a .002 bias budget and .01 directional error. A crossing challenges the common splitting and readout model. A pass cannot establish its validity for all divisions.

![The best single split for a signed test is near 18.57%. The best common approximation by a count distribution errs by as much as 1.409 percentage points at two different fractions.](divide.png)

If we can vary the fraction, even the [closest ordinary count law](divide-uniform.csv) must miss the fractional quiet rate by at least **1.409 percentage points** somewhere. The closest uses 38.93% singles and the rest pairs. That comparison requires one common source distribution.

## What this buys us

We can remove a microscopic photon assumption from the *form of the quiet probabilities* by paying for a strong, testable symmetry of the instrument. It explains why integers arise in the calculation. The detector already has individual reports. We have supplied the squared optical fractions, their stability under arbitrary physical subdivisions, and a regularity condition at a vanishing tap.

A smooth wave driving ordinary Poisson receivers passes exactly. The electricity in each flash could come from a local battery, and doubling it changes none of these probabilities. The same argument cannot assign Planck's constant to the pulse, determine its phase upon recombination or explain why a particular cell actually fired. Those are three further tasks.
