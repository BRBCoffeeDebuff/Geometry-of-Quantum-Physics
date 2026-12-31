# 32L · The closest wave that pays a different pad

[Plain-language account](returngap.md) · [Prior theorem and registered test](returngap-protocol.md) · [Code](returngap.py)

## One boundary, two choices

At the last common plane use $n$ blue paths and one orange. The reference normalized amplitude is $c=(\sqrt{p/n},\ldots,\sqrt{p/n},\sqrt{1-p})$ up to calibrated phases. The ordinary quantum comparator is a photon in mode $c$, with all orthogonal modes empty. Direct projective detection gives combined probability $p$. The other setting is a passive mode sorter with first row $c^\dagger$ and an orthonormal completion. It returns the full photon to that first output. Both settings are selected independently after the pulse reaches the plane.

For the wave model let $z_i$ be arbitrary vectors of unresolved components at path $i$. They must undergo the same optical transformation. Let $T=\sum_i\|z_i\|^2$ in a fixed reference energy unit, for example $\hbar\omega$ at a narrow carrier. The reference scale is calibrated, not derived. No restriction on $T$ beyond nonnegativity and finiteness per launch. Set $x_i=\|z_i\|/\sqrt T$ for $T>0$. The zero case gives both true scores zero. The direct side moves the whole available energy to one pad with maximal $x_i$, after which $V$ is the blue payment capped at one. The return side measures the **unredistributed** energy in the orthogonal outputs as a group, capped at one, giving $R$. These are assumptions about two instruments. The inverse is of the specified preparation optics, not of an unknown interaction that produced $z$.

## Sharp comparison

By the triangle inequality the collected fraction is at most
$$
\frac{\|\sum_i\bar c_i z_i\|^2}{T}\le(|c|\cdot x)^2.
$$
This is equality for aligned components with the reference phases. Suppose the orange amplitude $b=\sqrt{1-p}$ exceeds $a=\sqrt{p/n}$. If a blue pad $j$ can win, $x_j\ge x_o$ for the orange index $o$. Decompose $|c|$ along the normal $(e_o-e_j)/\sqrt2$ and its orthogonal plane. The positive normal component has nonpositive inner product with $x$. The plane component has squared norm $1-(b-a)^2/2$. Cauchy–Schwarz now gives the sharp bound
$$
d=\frac{(b-a)_+^2}{2},\qquad
R\ge d V,\qquad E R\ge d E V .
$$
Indeed when blue wins, the uncapped residual is at least $Td$ and $\min(1,Td)\ge d\min(1,T)$. Otherwise $V=0$. The means refer to different randomized groups sharing a common incoming distribution. No joint observation of two incompatible settings is invoked.

[Guan, Fang and Ying, Lemma 1](https://arxiv.org/pdf/2008.07230#page=10) gives precisely the required infidelity lower bound using the two largest probabilities. Here projecting to the plane replaces entries $b,a$ by their average. Normalizing gives a wave in which $j$ ties for first, including comparison with every other blue pad. At unit energy and a favorable tie it saturates the bound. Strict wins approach it by an arbitrarily small move toward $j$. Mixing this pulse with the reference in any desired proportion realizes the entire lower frontier at fixed mean $V$ for $b>a$. For $b\le a$ the reference itself permits a blue win at zero residual. The inequality then gives no information. Common rescaling and overall phase cannot create a universal quantum of energy.

### Design choice

For the photon the ideal discrepancy $d E V-E R=pd$ in the nontrivial interval is
$$
\tfrac12\left[\sqrt{p(1-p)}-p/\sqrt n\right]^2 .
$$
Write $p=\sin^2 t$. The bracket is $(\sin2t+\cos2t/\sqrt n-1/\sqrt n)/2$. Its maximum is at $\cos 2t=1/\sqrt{n+1}$. Thus
$$
p_*=(1-1/\sqrt{n+1})/2,\qquad
(pd)_*=(\sqrt{n+1}-1)^2/(8n).
$$
With two blue pads, $p_*=.2113248654$, $d=.1584936491$ and $pd=.0334936491$. Keeping the [earlier 5/8 setting](divide.md) would produce a much smaller gap. Eight blue pads give .0625. The limiting value as the hardware grows is 1/8. These choices optimize this mean gap. Actual power depends on readout and systematic errors. Only the two-blue test was registered for inference.

## An indistinguishable click record

Use the closest blue wave with probability $p$ (choose the tied daughter uniformly by symmetry) and the reference otherwise. In a direct measurement choose blue on the first type and orange on the second. Each paid pulse is exactly one unit. On returning the first type to the collected mode the energy share $1-d>.5$ guarantees that the collected exit is brightest. The reference returns perfectly. Paying the brightest **also** on the return side therefore reproduces every ideal one-photon click distribution in both settings. Independent detector noise applied after the same labels will not distinguish them. This failure depends on how the reverse apparatus works. It does not require a permanently stored choice. A separate setting leak can simply supply the reference on all inverse trials.

## Experimental and numerical checks

Use one reference unit per photon and record all pad occupations on each ready launch. Group the direct blue energies or the inverse orthogonal energies **before** capping that group at one. Multiple photons, dark events and zero readings remain in the sample. With photon registration probability $\lambda=.96$ and independent dark probability $f=.000002$ per pad per gate, a two-pad group of ideal one-photon probability $x$ has mean capped signal
$$
1-(1-f)^2(1-\lambda x)^j
$$
for $j=0,1,2$ photons in the same input mode. For the direct group $x=p$ and for the inverse $x=0$. The code enumerates the detected allocations, losses and every background pattern and checks this expression. The resulting [counts](returngap-counts.csv) include occupations larger than one and coincidences. There are four model checks with simultaneous 99% prediction limits by Bonferroni. The [one-photon score](returngap-test.csv) has mean .03215 and simulated estimate .03223. Contamination controls are separate.

Let the total systematic contribution increasing the observed difference be bounded above by .004. It must include any overstatement of blue payments weighted by $d$, understatement of the unmatched energy, failure of the inverse, mode mismatch, misassignment of the largest pad, switch dependence, losses, clipping and offsets. For instance an error .002 per capped reading contributes at most $(1+d).002$, leaving .00168 for other failures. A small error on the energy *before* deciding a winner can still flip a tie. Use effective reference modes calibrated at the actual direct pads, or explicitly bound the event probability of unaccounted changes. Do not count such changes as an additive calorimeter uncertainty without justification. Independently characterize the optical network and the spectral, temporal and polarization acceptance. Calibrate both meters across the range including dim pulses and saturation. Verify blank and bright controls, gate alignment, dark events and readiness. A hidden transfer on the return side defeats a calibration made only from bright winner counts. Unbounded out-of-range behavior needs a bound on its incidence.

For two independent groups of $N=32768$ trials the probability of an upward deviation $u$ of the difference of weighted bounded means is at most $\exp(-2Nu^2/(1+d^2))$. The lower tail obeys the same bound. At the registered cutoff .016 the [conditional size and miss](returngap-size.csv) are each below .000101 for null mean at most .004 and alternative at least .028. Reserve remaining size for calibration uncertainty. [Analog controls](returngap-control.csv) add independent uniform errors of magnitude at most .001 and model two levels of differential attenuation. The 75% residual loss and winner-only readout both create spurious evidence if their calibration failures are ignored. These are synthetic designs.

[Complex multiport propagation](returngap-waves.csv) draws one and three unresolved components with energies spanning ten orders of magnitude, plus zero. The orthogonal collection modes are computed by a null-space routine. [Constrained optimization](returngap-data.csv) searches the entire positive unit sphere with one competitor constrained to lead, testing the analytic distance to $10^{-7}$. The [octant mesh](returngap-mesh.csv) refines separately, resolving the minimum only to .000101 at its two finest levels. No independent trial count attaches to that mesh. [Independent scalar optimization](returngap-optimum.csv) verifies the chosen ratios for each number of outputs. [Curve values](returngap-curve.csv) are deterministic. No evidence about an actual device is inferred.
