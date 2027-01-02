# Testing what two time groups reveal

[Reader](paritytime.md) · [Derivation](paritytime-proof.md) · [Protocol](paritytime-protocol.md)

Run [paritytime.py](paritytime.py) and [paritytime_plot.py](paritytime_plot.py) per [Replay](README.md#replay), Python 3.12.14. Three tables and the figure reproduced byte for byte.

* [Two mixtures](paritytime-data.csv) use explicit alternating and identical-time wavefunctions. Rectangular propagation through both exits gives exactly the same collected total histogram (.35, .50, .15) to $10^{-9}$ at all four settings. Opposite-group pairs give .100 and .075. For these inputs no more than one pair per pulse is possible.
* [Independent controls](paritytime-controls.csv) compare the two-particle operator and the full distribution obtained by propagating the input through the interferometer then sorting output tuples. Use ten complex tensors per size, seeds $4816+10M+n$, $M=3,4,5$ and $n=2,3,4$. Testing the larger unsymmetrized space includes every temporal sector. Maximum error on the first two factorial moments below $6\times10^{-15}$ against tolerance $10^{-8}$. Keeping one sign, grouping the early half against the late half, and omitting the final slot all fail. A naive third-order estimator misses by as much as 18% among the sampled inputs. All masks are enumerated, with no independent-trial interpretation.

## Proposed experiment

Use two detectors reached by a calibrated fast switch at the observed exit, or the equivalent fully time-resolved record. Count every launch with a registration in **both** classes. At .90 efficiency per quantum, the [48O mixtures](onein.md) predict .081 and .06075. Use the two specified stable alternatives only. In [4,320 independent launches](paritytime-test.csv) at least 305 such events favor the source with no singles. Fewer favor the 40% singles source. The two worst binomial risks are .00952 and .00962 including .001 absolute error each. The stated count comes from a search in tens before any data. There is one decision.

Budget, for example, .0004 for higher-number contamination by requiring a separately certified admixture below that fraction in either preparation. A bounded event can change by at most its admixture fraction. Reserve .0006 for all other rate errors including pair preparation, odd/even assignment, independent efficiency, timing jitter, missing ends, dark counts, phase setting and recovery. Verify with isolated bins, adjacent coherent pulses, calibrated pairs and empty pulses before the test. If these bounds cannot be met, the decision loses its stated risks. These assumptions are demanding. This is a feasibility calculation, not a reported experiment or a distribution-free test on unknown sources.
