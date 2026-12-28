# 32B · Blur the difference between the two arms

[Research record](README.md) · [Prior work and fixed comparison](blur-protocol.md) · [Proof and controls](blur-proof.md)

In [the last test](pair.md), a telltale sign of which path the light took let a classical wave explain every predicted count. How much can we hide that sign?

Imagine two almost equal flashes. Each goes through its own optical filter. Give each filter a fresh independent random setting and keep it private from the receivers. Make the **range** of the added dimming five times as wide as the original difference in brightness, measuring brightness on a logarithmic scale. Also randomize the phase. If both flashes have the same shape, spectrum and polarization, the two possible intensity ranges at any receiver overlap for at least four fifths of their width.

~~~text
Possible log losses in the first role    |--------------------|
Possible log losses in the second role       |--------------------|
                                             |---- overlap ---|
~~~

Whatever rule a receiver uses, its probability of firing in the two roles can differ by at most 20 percentage points, even if it knows the original brightness. It can use a random threshold, a complicated waveform test or a plan shared with the other stations before the choices.

## A flat stretch in the answer

Choose two distinct receivers at random from four and ask whether just one reported. The maximum for identical classical input laws was two thirds. With **independent private** controls it remains exactly **two thirds** all the way up to a 50 percentage point difference in input laws, measured by the largest change in probability of any event.

![The maximum classical single-report frequency stays level up to half distinguishability and the predicted photon signal falls with random attenuation](blur.png)

One way to reach the limit is just to have two stations always answer yes, two always no. For a small path clue, trying to profit from the clue introduces enough uncertainty that the best such strategy cannot improve on that simple one. The [proof](blur-proof.md) covers every number of receivers and does not require a fixed source brightness.

## What happens to a photon?

It can be lost in the extra optics. At the planned setting each arm keeps on average 94.23% of its power. The standard photon mixture with 80% initial efficiency, 2% vacuum, 97% single photons, 1% pairs and a dark probability of .0001 per gate predicts

| Outcome | Probability | Simulated count out of 16,384 |
|---|---:|---:|
| Neither | 25.931% | 4,220 |
| First only | 36.889% | 6,126 |
| Second only | 36.889% | 5,989 |
| Both | 0.292% | 49 |

Exactly one station reports in **73.78%** of the prediction, 73.94% of the simulation. A matched coherent pulse predicts 42.89%. The frozen cutoff was 70%. All these fractions use every launch, even those where both stations miss. [Test and calibration](blur-proof.md#apparatus-and-statistics) · [All seven simulated cases](blur-test.csv)

## The failure that matters

Use the same random dimming on both arms. Keep their log brightnesses a small fixed step apart. Paint the brightness scale with alternating yes and no stripes exactly one step wide. One flash always lands on yes, the other on no. A common coin can reverse both answers to disguise the pattern locally. **Every launch now gives just one report**, even with the same 80% overlap of the two local distributions.

A visible switch, a polarization mark or even a fine finite list of loss settings can also give the path away. Two slightly shifted lists can have no identical levels at all. The simulation keeps those failures. The [discrete example](blur-discrete.csv) is a reason to test hardware before treating any ideal probability law as established.

**What survives.** The geometry of two overlapping intervals and a few receiver responses makes a conditional separation possible without choosing a threshold law. It needs a trusted description of all local information and the independent fluctuations. It supplies no reason for a photon to carry a fixed action. Standard quantum optics predicts the photon column directly. None of these data came from an experiment.

## Important restriction from the earlier receiver work

[30O, “First bound from overlap”](../Absorption/shuffle-proof.md#first-bound-from-overlap), already gives this random optical operation in multiple modes. [30P](../Absorption/noise.md) checks additive noise. The internal overlap was located during the later comparison with 32A. The interval construction, mode assumptions, loss moments and failure of finite controls are prior within this project. The distinct step here is the **arm-only ceiling**. Each station has two possible local laws across all choices of partner. The [earlier apparatus](../Absorption/shuffle.md) also allows the law at a station to vary with **which other station** received light. Do not use the plateau for that larger model.

**Follow-up.** [32C](partner.md) breaks the single-report cutoff for that larger model. Its direct classical example reaches 77.33%. Counting doubles against the score restores a conditional separation.
