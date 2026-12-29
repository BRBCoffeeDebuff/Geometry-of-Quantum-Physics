# 42D · Testing how hard it is to catch both notes

[Explanation](earlychirp.md) · [Derivation](earlychirp-proof.md) · [Fixed comparison](earlychirp-protocol.md)

## One preselected test

Compare an incident pair prepared as $\Phi_+$ with a single photon prepared from its normalized marginal. Use $D=1$, $\Lambda=256$, carrier $10\Lambda$, pitch $\Omega+\Lambda/2$, decay .5 and deadline .5. Recover physical units by multiplying the times by $D$ and dividing angular frequencies by $D$. Release the entire stored mode onto the [42C counters](spread-check.md) at a balanced splitter. Count all launches, including no registration, misses and multiple events. The single source has score expectation zero and the pair has expectation $Q(.70)(.60)(.999)^2/2$. This uses a pair on every pair trial. The factor for vacuum dilution in 42C is absent. The no-click formula in 42C gives the other records from the corresponding mean. The pair and single may differ in the mean stored number. The designated score isolates the two-particle contribution.

The [numerical primary probability](earlychirp-test.csv) is .000007642 before enforcing the frequency edge. Allowing the proven amplitude correction and a numerical tolerance $10^{-7}$ places the predicted score between 1.55 and 1.65 per million. The residual systematic allowance is ten per million per prediction. The planned test does not resolve these two hypotheses. No finite count guarantees the proposed .01 risk under those bias intervals.

There is also a check independent of numerical precision. In the first slot use $\int w=1/\sqrt3$ and at least .75 of waiting by the chosen deadline. This gives $|B_f|\le e^{-.375}/\sqrt3$. For the late half-slot at detuning 256 integrate twice. Its final endpoint contributes $w(0)/256$ and the remaining bound is at most

$$
 \frac{.5w(0)+\|w''\|_1+\|w'\|_1+.25\|w\|_1}{256^2}.
$$

This gives $|B_g|<.0101$. Even with the positive-frequency correction the score is below seven per million. The overlap of the error intervals is unavoidable for this design.

Assess absolute timing, carrier offset, chirp shape, coupler leakage, dark correlations, gate acceptance, recovery, and all transfer and detection losses independently. The score comparison requires these to fit the joint budget. Operational verification of such a narrow error bar has not been established. The comparison uses ordinary passive quantum optics. Classical waves have the same single-packet transfer, with no assigned photon-number law.

## Independent numerical checks

* [Direct integration](earlychirp-data.csv) uses the two time intervals. For the fixed controls as $\Lambda$ grows from 256 to 4096, the stored probability times $\Lambda^3$ approaches 131.49. With the chirp removed or moved to the later slot the same product grows. Those controls use the first slot's central pitch. Scaling the flat or reversed control by $\Lambda^2$ gives a finite nonzero limit numerically.
* [Refinement](earlychirp-grid.csv) doubles the quadrature and compares to two independent driven DOP853 evolutions in rotating frames. At relative tolerance $10^{-10}$ all amplitude discrepancies are below $10^{-12}$. The [retuning search](earlychirp-retune.csv) is local over four starts with bounded pitch offsets, positive decays and stops in the second slot. At 256 it finds .00001139 for the chirp. The proof covers other settings, including extreme decay.
* [Tail integrals](earlychirp-tail.csv) use a finite subinterval below the cutoff and record variation with numerical resolution. These oscillatory partial integrals are neither rigorous enclosures nor the full discarded probability. The analytic tail bound covers all omitted frequencies. The [plot](earlychirp.png) shows the two-sided comparison envelopes and uncorrected probabilities. The physical positive-frequency correction appears separately in the tables.

Run [earlychirp.py](earlychirp.py) and [earlychirp_plot.py](earlychirp_plot.py) under [Replay](README.md#replay). All five tables and one plot reproduced byte for byte.
