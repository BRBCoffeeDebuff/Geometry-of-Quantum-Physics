# 52X · Why four paths pick a different zero

[Proof](fourpaths-proof.md) · [Checks](fourpaths-check.md) · [Literature and protocol](fourpaths-protocol.md)

Give one path two more phase turns than every other path. Leave the common starting value unknown. Fill each path's time history with the least gradient energy and add the costs, averaging over mixers. A twist of one unit costs one, in either direction.

| Physical paths | Lowest cost | Orders that attain it on the input |
|---|---:|---|
| Two | 4/3 | $(1,-1)$ |
| Three | 2 | $(2+f,f,f)$ for any $-1\le f\le0$ |
| Four or more | 2 | $(2,0,\ldots,0)$ |

All minimizers use the usual symmetric pair rotation, allowing the stated common shifts and mixtures. With four or more paths the minimum also fixes the absolute phase orders. Neither an empty path nor positivity was imposed.

![The two-path signed minimum gives way to a three-path tie and a four-path ordinary minimum](fourpaths.png)

**Why four?** Two units can be spread across at most two occupied paths if every contribution is a whole positive number. Subtracting a little from all four paths saves at most twice that amount on the occupied ones. It costs at least as much on the others. Whenever both units arrive together, the saving is smaller still. The proof below makes that argument work even when the candidate wave can carry negative and fractional orders.

**Where it fails.** Suppose adding two untouched paths has to leave the original input alone. The two-path rule wants $(1,-1)$, but the four-path rule requires $(2,0)$ on the same two paths. The two prescriptions disagree about what went in. A principle that simply minimizes afresh in each apparatus cannot explain one modular source. We still need a reason to specify which paths belong to the physical problem, or a rule that works across extensions.
