# 41J · Why a real pulse needs longer than the ring

[On a ring](halftime.md) there is a lowest frequency step. A difference of half a period between two paths gives that step a relative sign change. A particle and its vacancy then land in the same stream and make exactly one wave.

Now let the same pulse travel along an open line. The two spectra reach right up to the filled edge from opposite sides. There are components so close in frequency that any finite set of delays must treat them almost alike. To put them in the same stream we would have to turn one almost a quarter cycle relative to the other.

**No finite delay span can make the exact matched wave with certainty.** But the best possible failure probability falls in proportion to the pulse width divided by the allowed delay span at long delays. The numerical coefficient of the optimum is still open.

![Two paths peak near 53% at the center time. With a larger network both bounds on the best possible error decline.](linewait.png)

## An example

Let one pulse width be our unit of time. Any passive network with delay spread at most four units succeeds at most 77.86% of the time. A constructed filter spread over nearly 128 units reaches about 85.6%. This is a large mathematical device with 4,093 possible delay coefficients. The construction proves that improvement is possible. It is far from the known best-case limit and would be expensive to build.

What counts as success is unusually strict. The receiver has to verify one **particular** traveling wave and no other excitations. A click that leaves everything else unexamined does not perform this test. The charge-only argument also rules out certainty for the entire neutral one-wave sector at finite span.

## A lesson for the geometry

The time line can be drawn around a disk for calculations. Choosing a convenient circumference on that drawing does not put a physical gap in a traveling wave. The ring and line answer different questions. A shortest arc in channel space remains useful for both. The approximation on the line also requires ordinary filter theory. The construction assumes the fermionic source, the meaning of a single quantum and the detector coupling.

[Proof](linewait-proof.md) · [Design and checks](linewait-check.md) · [Literature](linewait-protocol.md) · [Index](README.md)
