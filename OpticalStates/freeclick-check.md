# Integer verification and independent optical examples

[Reader](freeclick.md) · [Proof](freeclick-proof.md) · [Literature and protocol](freeclick-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B freeclick.py
OPENBLAS_NUM_THREADS=1 python3 -B freeclick_plot.py
~~~

[Code](freeclick.py) · [Mixer](splitbit.py) · [Figure](freeclick_plot.py) · [333 rows](freeclick-data.csv)

Use Python arbitrary precision for all nonnegativity checks. In the integer rows value is the displayed floating estimate of the sector maximum $B_k-256D_k$ at efficiency 0.8. Extra contains the minimum exact determinant as a decimal integer. Trials is a count of interval checks, never a sample size. The walk rows compare the lattice bound to exact binomial masses at its peaks through $h=100$.

Seed 55609. Test 12 zero-dark directions and 96 arbitrary complex vectors with binary response patterns by matrix exponentiation of the splitter, compared with the two-column formula at absolute tolerance $10^{-8}$. Sector tests need not individually obey the maximally mixed bypass marginal. The 21 mixtures with the four-photon example do and attain the full zero-dark tradeoff. For these rows value is the fidelity bound. Elsewhere the sector value is the penalized score divided by efficiency.

**Broken control.** At fixed $k$ incoherently mix $|k,0\rangle$ and $|k-1,1\rangle$ equally, realizable by a channel with orthogonal environment records. Both readers have one-photon response 0.8. The bright reader clicks on every occupation above one while the dark reader never does. At large $k$ the bright response approaches one and dark approaches zero, even with zero fidelity. The last mismatch row gives a spurious bound near 1.5. Independent random exchange of the two physical readers erases this particular asymmetry when their responses and the channel are fixed and swapping is ideal.

## Calibration and test

The reference quantum device gives $B=\eta,D=0$. A coherent state of mean one in the bright mode gives $B=e^{-1}\sum_j f(j)/j!$ and $D=0$ for the same reader, which requires a full curve for an exact prediction. Calibrate vacuum and one photon independently. Test phase independence or physically dephase the output modes locally before counting. Control bypass access, splitter balance, response drift, cross-talk, dead time and extra occupied modes. The proof treats one local number per detector and a genuinely quiet vacuum. A residual background must be removed within a justified error budget.

Use a single preselected decision. With $10^6$ independent launches and no dark events the one-sided upper limit at error 0.003 is $1-0.003^{1/10^6}<5.81\times10^{-6}$. At error 0.003 the one-sided Hoeffding bright allowance is below 0.001705. Reserve 0.004 for joint calibrations. For observed bright fraction 0.81, efficiency in $[0.805,0.815]$, and additional calibrated absolute allowances 0.001 bright and $10^{-6}$ dark, insert the smaller bright and larger dark and efficiency values. The lower bound exceeds 0.97. Reject fidelity at most 0.95 only if the actual simultaneous lower bound clears 0.95. For nonzero dark totals use an exact one-sided binomial upper bound. Saturation within a trial is allowed by the response model. Silently discarding a trial is not.

A large penalty makes undetected spurious light especially consequential. A trusted source, a known optical transformation and a protected reference still enter the result.
