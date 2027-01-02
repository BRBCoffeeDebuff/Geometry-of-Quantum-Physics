# 76S · Read the other port

[Index](README.md) · [Prior work and test design](readtheotherport-protocol.md) · [Program](readtheotherport.py) · [Data](readtheotherport-data.csv) · [Checks](readtheotherport-controls.csv) · [Trials](readtheotherport-trials.csv) · [Replay](README.md#replay)

For a two-level signal and a two-level memory with the same energy spacing, **one ordinary counter can estimate how often the hidden memory got the wrong level**. Send low and high with equal chances. Count matches between the input and the returned signal. Subtract 50 percentage points. If the signal matches in 52% of trials, the memory was wrong in 2% on average.

The subtraction uses energy balance and independence of the preparation. No entangled reference, phase measurement or knowledge of the starting memory temperature is needed. A hidden source that flips the final memory can defeat the inference completely.

![With conserved energy all the simulations fall on one line. A hidden flip leaves the returned signal unchanged. Two phase choices have the same energy accuracy but different quantum channel errors.](readtheotherport.png)

This is a simpler way to test the energy part of [76R](wheretheenergywent.md). It gives up the ability to tell whether the signal retains a phase label. The extra measurements in [76Q](roomforlabels.md) answer that separate question.

## Three lines for two levels

Use centered energy labels $x,y,z=\pm1/2$ in units of one spacing, respectively incident, returned and stored. Let $c$ be the initial memory label. Only its independently prepared mean enters. Assume conditional mean balance $E[y+z\mid x]=x+E[c]$ for **both** inputs. Then
$$
 E[xz]+E[xy]=E[x^2]=1/4,\qquad
 \Pr(z\ne x)=1/2-2E[xz]=2E[xy]=\Pr(y=x)-1/2 .
$$
This works for classical bits and quantum energy measurements alike. A conditional mean defect $\epsilon_x$ on the right adds $-2E[x\epsilon_x]$ to the inference. This is bounded in magnitude by $\max_x|\epsilon_x|$. Balance only after pooling both input classes can miss this error entirely. A fair hidden memory, ideal exchange and a subsequent final memory flip give 50% returned matches and 100% memory errors. The unconditional mean is unchanged.

Ordinary two-qubit collision theory gives the [same populations](readtheotherport-protocol.md). In the one-excitation subspace take the real rotation with rows $(r,s),(-s,r)$, $r^2+s^2=1$, leave $00$ unchanged and give $11$ a sign. With the memory equally mixed the error is $r^2/2$. The outgoing population contrast is $r^2$ and the outgoing off-diagonal multiplier is $r(1\pm1)/2$. The extra sign can remove the second term entirely without altering any energy reading.

## A bound for arbitrary spectra

Use the unitary setup of [76Q](roomforlabels.md), input and output dimension $L$, memory dimension $m$, and exact additive energy conservation. Take $m\ge L$. The memory can be mixed, coherent or singular. Subtract each operator's own normalized trace. The conservation equation still holds by taking its trace before centering. Denote the centered observables by lower-case letters, as above, and their **unnormalized** Frobenius norms by $s_x,s_c,s_y,s_z$. Use uniform incident energy eigenvectors, including each multiplicity once. Define the average error $M=E[(z-x)^2]$ from the final memory reading. For the normalized entangled probe let $J$ be the joint reference and return state and $v$ its return marginal. Both purities are measured by the two exchange signs. Set
$$
 \eta^2=P_J-P_v/L,\qquad \chi^2=P_J-LP_v/m^2 .
$$
Then
$$
 M\le s_xs_y\,\eta+
 s_z\sqrt{s_c^2+(m/L)s_y^2}\,\chi .
$$
Every term has energy squared units. If nonzero centered differences are at least $g$, the probability of any mismatch is at most $M/g^2$. Otherwise this bound controls a mean square, with no fixed resolution asserted.

**Proof.** Apply the [energy averaging argument](wheretheenergywent.md) to the initial memory. For each sharp input the measured outputs in the energy basis are unchanged. Write bars for this averaged implementation. Its $\bar\eta$ cannot increase because the centered reference matrix $J-I/L\otimes v$ undergoes an average of unitary conjugations (the input rotation is transposed on the reference). Also $\bar\chi\le\chi$ for $m\ge L$ since
$$
 \chi^2=\eta^2+(1/L-L/m^2)P_v
$$
and averaging decreases purity. **Use the bound as stated for $m\ge L$.** If $m<L$ one may perform the average in the experiment and use $\bar\eta,\bar\chi$ directly. Such memories cannot hide every input.

In the averaged experiment use the ordinary transition probabilities of 76R. The two squared product errors there are $a=\|\rho_{ZE}-I/m\otimes\rho_E\|_F^2$ and $b=\|\rho_{YZ}-v\otimes I/m\|_F^2$, now evaluated for the averaged channel. By the two identities of 76Q, $a+(L/m)b=\bar\chi^2$. The purified memory reference $E$ can carry the initial energy eigenvector index, including extra zero-weight labels. On expanding
$$
 M=E[(z-x)(c-y)]=E[zc]-E[zy]+E[xy]
$$
the $xc$ term vanishes by preparation. Each surviving expectation vanishes on the corresponding product with its uniform factor. Frobenius Cauchy–Schwarz bounds the three by $s_zs_c\sqrt a$, $s_zs_y\sqrt b$ and $s_xs_y\bar\eta$. Combine the first two by weighted Cauchy–Schwarz. At $m=L$, both errors of the probe coincide and there is no factor depending on the smallest eigenvalue of the memory.

**Tighter for two levels.** Since $z^2=x^2=1/4$, the direct identity gives $M=2E[xy]\le2s_xs_y\eta=\eta$. The negative-sign rotation above has $\eta=r^2/2$ by substituting the purely diagonal population channel into $J$. Thus the binary coefficient is sharp throughout $0\le M\le1/2$. The converse fails. A sign-modified exchange with a balanced pure memory can store every input energy correctly while the outgoing phase distinguishes the input energies perfectly. The program finds $M=0,\eta=1/2$.

## One experimental decision

For 4,000 independent fair preparations, the single declared test rejects memory error at least .10 if **at most 2,283** returned labels match. Use a fixed convention treating missing labels as matches for this upper bound. Check the loss budget separately for power. The total allowance of .005 includes conditional energy imbalance in spacing units, input dependence, gain and bin assignment errors and lost records. Qualify jointly with independent energy standards, bypass trials, separate balance checks at high and low input, and fresh preparations, with .001 calibration risk. If hidden work cannot be bounded, no inference about the concealed memory is justified.

The largest rejection probability at a least favorable match probability .595 is .000968 by the exact binomial tail. At error .02 with adverse bias the match probability is at most .525 and the miss probability is below $3\times10^{-9}$. The [20,000-campaign check](readtheotherport-trials.csv) gives .00125 for the first tail, within Monte Carlo uncertainty of about .00022 standard error. The decision uses the exact distribution.

For comparison, the two-copy score $s_Rs_Y-s_Y/2$ has mean $\eta^2$ and range $[-1.5,1.5]$. Resolving .01 from .0004 by a midpoint rule, with no systematic error and one-sided .001 for either tail, takes a sufficient $\lceil 9\log(1000)/(2\cdot .0048^2)\rceil$ pairs, about 1.35 million. This comparison presumes the stronger alternative of small channel error. Small memory error alone need not give it. No optimal sample count is claimed.

Run **python3 LocalExchange/readtheotherport.py** under [replay](README.md#replay), seed 76019. The checks use exact amplitudes with a reference, a separate energy-block calculation, explicit rotations saturating the binary bound, and 540 random gates including degenerate, unmatched and larger memory spectra. Tolerance $10^{-9}$. A measurement in this model diagnoses energy exchange in a chosen apparatus. It leaves the origin of its level spacing open.
