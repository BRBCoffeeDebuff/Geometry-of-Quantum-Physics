# 84D · Two work readings bound a dark port

[Index](README.md) · [Prior work and test design](workwindow-protocol.md) · [Program](workwindow.py) · [Data](workwindow-data.csv) · [Mesh](workwindow-mesh.csv) · [Controls](workwindow-controls.csv) · [Samples](workwindow-trials.csv) · [Replay](README.md#replay)

**Listen to a slower tone before testing a faster one.** A moving gate can shift a wave out of a receiver's range. In one model of an action-preserving gate those shifts cost the drive extra energy when the test tone is low enough. Comparing the work on two nearby low tones tells us exactly how much of the gate's response varies faster than a chosen rate.

In the example, a narrow receiver at a much higher frequency must collect at least **8.2% of the input action** if the gate is almost fully open or closed and meets a specified work budget. One smooth simulation gives 9.03%. A gate on the electric field itself can evade the test. It can preserve energy even as it changes action.

![The excess work falls as the carrier rises. Its slope on the lower test interval bounds the action collected at a higher frequency.](workwindow.png)

This conditional distinction matters to [84C](halffield.md). A limit on drive work does not apply to arbitrary black and clear spatial screens. Here the control acts in time and the physical location of its multiplication in the wave model matters.

## Two fields with different costs

Use the two [83G](turngain.md) coordinates of an ideal traveling channel. The real field $v$ has squared integral equal to energy. The real coordinate $q$ is its retarded half integral, so $|\widehat q|^2=|\widehat v|^2/|\omega|$. Its squared integral is action. A component of action $A$ at either Fourier sign costs energy $|\omega|A$. This first absolute frequency moment is also the minimum Dirichlet energy of the harmonic extension of $q$ into the auxiliary half-plane. The argument below is classical. It assigns no photon to a Fourier sign.

Let the gate period be $2\pi/\Omega$, write $t$ for phase in the period and use a real periodic column $u(t)$ with $\sum_j u_j(t)^2=1$. In the gate alone a single incident $q$ gives outgoing coordinates $u_j q$. Other inputs are empty. Include **all** outputs, even those usually sent to a dump. Assume this same column for every calibration and signal carrier. The transfer into the tested output is $b=u_1\in[0,1]$. Require the proposed near-binary property
$$
 M=\langle(2b-1)^2\rangle\ge .90
$$
as a hypothesis about the gate, where brackets mean uniform period average. Equivalently $\langle b(1-b)\rangle\le.025$. We are testing that premise jointly with the calibrated work, linear transfer and receiver model. This is an action isometry. A time-dependent real rotation of filtered histories need not preserve the physical canonical phase operation. [83I](turnnoise.md) explains the additional quantum noise issue.

## Work identity

Use real tones at frequency $\nu\Omega$, normalized to common incident action $A$ in the observation interval. Use long-time means, or complete common periods for rational $\nu$. Average cosine and sine probes to cancel interference of their two shifted Fourier copies. For $2\nu$ nonintegral the copies already have disjoint frequencies. Avoid any static component. Let
$$
 u(t)=\sum_{k\in\mathbb Z}u_k e^{ikt},\qquad
 P_0=\|u_0\|^2,\qquad P_k=2\|u_k\|^2\quad(k>0).
$$
Reality and Parseval give $\sum_{k\ge0}P_k=1$. The input energy is $A\Omega\nu$. The net wave energy gain, in units of $A\Omega$, is exactly
$$
 W(\nu)=\sum_{k\ge0}P_k\left(\frac{|\nu+k|+|\nu-k|}{2}-\nu\right)
       =\sum_{k>\nu}(k-\nu)P_k. \tag{1}
$$
This follows by multiplying the real input and shifting each coefficient to the two sidebands. A downshift through zero turns back into positive energy at the absolute frequency. Until that happens the two shifts average to the incident energy. Finite work at one carrier is equivalent to $\sum kP_k<\infty$. A nontrivial abrupt square gate has a divergent harmonic sum, so the finite-work comparison concerns smooth approximations. Equal weighting of the two signs comes from the real gate. The absolute-value sum also occurs in [electronic shot noise](workwindow-protocol.md).

Tracking supply work requires accounting for return to the drive, other power sources, losses and stored energy. With cyclic operation and otherwise passive losses the net work supplied bounds the net wave gain above. A difference between two **upper bounds** on work cannot be used as the work difference. The slope test requires the actual gains or certified one-sided endpoints in opposite directions.

## Bound at a different carrier

Choose integer $K$ and $K<\nu_1<\nu_2<K+1$. If work is finite,
$$
 T_K=\sum_{k>K}P_k
 =\frac{W(\nu_1)-W(\nu_2)}{\nu_2-\nu_1}
 \le\frac{W(\nu_1)}{K+1-\nu_1}.
$$
No derivative estimation or resolution of the individual high-frequency components is required. Now install the [84C reference](halffield.md) in these same coordinates. At the difference exit $q_d=(2b-1)q_{\rm in}/\sqrt{10}$ where $q_{\rm in}$ precedes the initial 4:1 split. Let $D$ be the action in the band of half-width $K\Omega$ around a higher carrier $\nu_h\Omega$ with $\nu_h>K$, divided by the incident action. This uses measured energies divided by the corresponding physical angular frequencies. All shifts $|k|\le K$ enter the band, and additional folded components can only increase the phase-averaged result. The residual coefficients above $K$ have squared sum at most $4T_K$, since only the selected component of the column is involved. Hence
$$
 D\ge \frac{(M-4T_K)_+}{10}. \tag{2}
$$
For incident action quoted upstream, the gate receives four fifths of it. Work in (1) is normalized to the action incident **on the gate**, as in the separate calibration, while $D$ uses the upstream action. In the unmodulated gray case $b=1/2$ the premise on $M$ fails and $D=0$.

At $K=8$, $\nu_1=8.25,\nu_2=8.75,\nu_h=40.25$ the independently fixed hypotheses $W(\nu_1)\le.015$ or $W(\nu_1)-W(\nu_2)\le.01$ each imply $T_K\le.02$ and $D\ge.082$. A work bound only at the high carrier can miss every harmonic between $K$ and the carrier. The distinction is physically important. A direct one-tone energy budget at the observed frequency does not generally replace a modulation constraint.

## Direct checks and failures

Run **python3 -B LocalExchange/workwindow.py** in the [replay environment](README.md#replay). Use the column
$$
 u=((1+r)/2,(1-r)/2,s/\sqrt2),\quad
 r=\tanh(\beta\cos mt),\qquad s=\operatorname{sech}(\beta\cos mt).
$$
It has unit length pointwise. A second implementation multiplies a real wave through four periods and weighs its output Fourier energies. Against (1) and the band sum, the resolved smooth controls agree within $10^{-9}$. The harmonic control $r=\cos mt,s=\sin mt$ gives $W=(m-\nu)_+/2$. At $m=1,\beta=7$, $M=.90824$, $W(8.25)=.01000$, $W(8.75)=.00801$, $D=.09033$. At $\beta=12$ the single work cap fails but the two-tone difference still passes. A finite grid applied to a sharp mask returns a finite work that grows with resolution. See the [mesh check](workwindow-mesh.csv).

* **Raw-field gate.** Apply the same unit column to $v$ directly. Total energy is identical before and after for each launch. At $m=32$ the residual has odd multiples of 32 only, all outside the collected band after translation and folding at 40.25. The drive can show zero net wave work and the receiver can see zero. The action-gate law has changed.
* **Hidden output.** Counting the signal arm alone gives an apparent energy decrease of 4.31 in the first example despite positive total work. A lossy or incomplete power audit cannot be silently identified with (1).
* **Different calibrations.** Change from a constant open gate at low frequency to rate 32 at the high probe. The calibration work vanishes and the port is dark. Frequency-dependent transfer or a controller that sees the choice of probe can do this.

## A finite decision

Use the single budget as the primary design with independent deterministic calibration bounds, including the normalization of action, collector edges and stability of the column. The slope comparison above is an alternative design. Average 2,000 independent phase-pair measurements of $D$, including all blanks, clipping the measured fraction to $[0,.1]$. The ideal paired fraction is in this range. If clipping, read noise, calibration and systematic effects together bias the mean by at most .002, reject the joint near-binary model below
$$
 .082-.002-.1\sqrt{\log(100)/(2\cdot2000)}=.07661\ \text{approximately}.
$$
One-sided Hoeffding gives size at most 1%. At a measured mean of .070 the miss probability bound is below $3\times10^{-8}$. The [samples](workwindow-trials.csv), seed 8404, use an endpoint-valued stress distribution, without assuming that analog readouts are binary in practice. If calibration limits are statistical, reserve part of the risk for them before use. No real device has been characterized here.

**Assessment.** A piece of the time geometry does useful work. The energy of the minimum extension gives an accessible shift cost. It is the choice of which field the gate multiplies, together with a common transfer across carriers, that makes this predictive. Both the cost and the receiver bound follow from ordinary Fourier optics in this model. An independent test of that choice would be more informative than assuming it to protect the bound.
