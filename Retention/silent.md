# 31U · What did we learn when the detector stayed quiet?

[Research record](README.md) · [Proof, alternatives and instrument](silent-proof.md) · [Literature and test plan](silent-protocol.md)

We know how much of a wave has reached a detector by a certain time. Why should that tell us how often a photon has already been detected?

Suppose we know three things about an ideal instrument that gives one record somewhere in a packet.

1. Changing what comes later leaves the chance of an earlier report alone.
2. Divide the packet into two blocks and exchange them. Each **whole block** keeps its chance of containing the report.
3. If the first half of the packet's weight has gone by in silence, the remaining wave behaves for timing purposes like a fresh packet of the same shape, scaled to full size.

Then **the chance of a report by any cut equals the fraction of wave weight already received**. Weight means the integrated square of a calibrated wave amplitude. The halfway mark can be very different from the midpoint in clock time.

## Follow a third

Make one packet from three short pulses. Call them A, H and Y. Their weights are one third, one half and one sixth respectively. Y is a smaller copy of A. Let $p$ be the unknown chance of an A report in the first arrangement.

~~~text
First order       A A A A   H H H H H H   Y Y
Second order      H H H H H H   Y Y   A A A A
                  ←  half   →   ← other half →
~~~

Each letter represents one twelfth of the weight. The block swap keeps the chance of A at $p$ when it moves to the end. In the second order, H has half the chance. To check that step, send two copies of H. They must be equally likely by the swap rule. Changing the later half cannot affect the first.

If H went by quietly, Y is now one third of the remaining weight. Scaling the remainder to full size makes its first pulse identical to the original A. The fresh-start rule and the unchanged early response give Y chance $p$ **among these remaining trials**. Its chance among all launches is $p/2$.

That accounts for the whole packet. Half plus $p/2$ plus $p$ must equal one. So $p=1/3$.

![Three causal timing laws agree at a half. A pair of equal blue bars shows why the quiet-half test by itself is insufficient.](silent.png)

## How the argument can fail

A detector can accumulate the passing wave and fire when it crosses a random threshold. Give it more thresholds near the middle. It can respect the swap rule yet fail the fresh-start test. In our example it reports A first on 25.9% of launches and Y in the middle on 24.1%. The latter should be half the former. Another detector passes the fresh-start test perfectly and still assigns only 22.2% to A. It fails the swap.

A real missed detection can look like silence. At 90% efficiency, even the standard model gives a misleading 27.3% if we divide observed Y reports by trials where H was not seen. Comparing the raw A count with twice the raw Y count avoids that mistake if both have the same response efficiency.

## What this explains

The general argument repeats one operation. Zoom in on the remainder after a quiet half. Each repetition halves the largest possible error. No independent choice of a timing curve survives both comparisons and causality.

The familiar quantum calculation is much shorter. Project the normalized packet onto the time interval of interest and take the squared length. Our argument instead exposes what that rule would demand of a sequence of detector records. It assumes a divisible wave, a particular normalization, ordinary probabilities, an exhaustive single record and the three comparisons. These are substantial inputs. We still have no reason from geometry alone for **one** record, a fixed amount of action, or which particular launch registers early.
