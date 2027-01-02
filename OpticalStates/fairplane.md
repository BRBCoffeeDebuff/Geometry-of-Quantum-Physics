# 58I · From fluctuating gains to whole readings

[Proof](fairplane-proof.md) · [Checks](fairplane-check.md) · [Literature and protocol](fairplane-protocol.md)

Picture a sheet stretched along two independent wave directions in a space of four outputs. Look at the sheet edge-on along each port. The four readings are between zero and one and sum to two. A sheet lined up with two of the axes gives exactly two ones.

Try changing just one gain. Stretch that coordinate by two or shrink it by half, then describe the new plane with perpendicular unit vectors. Pick the stretch probability so that this port's reading stays unchanged **on average, at this step**. A meter currently at 0.2 should get the stretch with probability 0.32. Its two possible readings are 0.5 and about 0.05882. Their weighted mean is 0.2.

A single rule now controls every pair. Project the sheet onto any two output directions. Its squared area either contains the changed coordinate or it doesn't. Within either group all squared areas change in the same ratio. The two group totals are exactly the meter reading and its complement. Preserving one mean therefore preserves every squared area on average.

![Local feedback sharpens the pattern if every port is visited. State-independent coin flips distort the distribution on an asymmetric plane.](fairplane.png)

Visit all ports repeatedly. The plane approaches two coordinate axes with probabilities given by those original squared areas. This reproduces the usual prediction for a filled pair of fermion modes. The calculation needs no advance draw of a winning pair. **It does require a special random feedback law.** It is also the ordinary weak occupation measurement in different coordinates.

Two failures help locate the assumptions. Changing several gains together can keep every individual mean right and badly distort the pair rates. Finite nonzero gains never make a generic plane align exactly after finitely many steps. The gain rule describes conditional estimates or controlled waves. It still owes us the source of the randomness, the work of readjustment, an irreversible report and an explanation of the chosen unit.
