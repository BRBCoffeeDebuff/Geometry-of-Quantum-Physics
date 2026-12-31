# 59U · Knowing how old a mark is

[Proof](tickprice-proof.md) · [Checks](tickprice-check.md) · [Literature and protocol](tickprice-protocol.md)

Picture a single ready state coupled to a row of empty positions. At each step a fraction of the wave enters position one. Everything that entered on earlier steps moves one position farther down. No external switch has to choose which position to address. One fixed motion does the job.

At a **known** stop the position tells you when the report occurred. We can make this clock with exactly the desired exponential survival on every tick of a finite run. With twice the number of checks over the same duration, the least mean energy grows asymptotically by a factor of $\sqrt2$.

![A sequence of unitary clocks approaches the leading square-root energy law.](tickprice.png)

There is a catch. Position one always means “just reported.” If nobody knows when the tape was inspected, it cannot say whether the mark was made at tick three or tick twenty. A single ready state cannot write two different dates directly from identical inputs. That part of the original proposal fails.

The mathematics connects this price to a familiar shape in our geometry. The required overlaps fix the first ripples of a distribution on a circle. The [Poisson kernel](clocklaw.md), which fills in harmonic boundary data, supplies all the ripples at once. The clock can save some energy by matching just the first few. As the timing grid becomes fine, that saving becomes a small fraction of the price.

The result prices the generator of the motion. It does not price the energy of an ink mark, a reset, or the external choice of stopping time.
