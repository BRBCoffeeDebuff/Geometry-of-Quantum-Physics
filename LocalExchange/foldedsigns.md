# 84E · Four sign changes reveal a quarter turn

[Index](README.md) · [Prior work and test design](foldedsigns-protocol.md) · [Program](foldedsigns.py) · [Data](foldedsigns-data.csv) · [Mesh](foldedsigns-mesh.csv) · [Trials](foldedsigns-trials.csv) · [Replay](README.md#replay)

**Send four tones into a moving gate and listen at just one frequency.** Change the signs of the tones at random on each launch. For each of two pairs, multiply the signs together and use that product to weight a calculation on the received wave. One pair shifts in from either side. In the other, one contribution crosses through zero frequency. The two resulting arrows point in the same direction for a switch on the ordinary field. For a switch on the action coordinate they differ by a quarter turn.

![Equal incident powers give different ratios under different filtering orders. Two signed complex averages separate raw, retarded and advanced coordinates.](foldedsigns.png)

The phase of the gate can change on every trial. The receiver can have a fixed phase error. The **input** phases still need to be known. An extra phase on one cable fools the comparison. This is a test of a controlled linear device. No clock has run backward.

## A simpler observation without a crossing

Use the [84D model](workwindow.md) at one readout frequency $y>0$ in clock-frequency units. Compare gates on coordinates obtained by a fractional integral of order $\alpha$. In terms of the real power-normalized field $v$, the Fourier response at signed frequency $x$ is obtained by dividing by
$$
 H(x)=|x|^\alpha\exp(i\lambda\alpha\pi\,\operatorname{sgn}(x)/2)
$$
before multiplying by the real periodic gate, then multiplying by $H(y)$ at the output. The Fourier synthesis convention is $e^{ixt}$. The reference frequency drops out of the ratios. The raw field has $\alpha=0$. The [retarded action coordinate](../ActionScale/credit-proof.md) uses $\alpha=1/2,\lambda=1$. Its time-reversed mathematical control uses $\lambda=-1$. We model steady tones away from zero.

Let the gate's coefficient at $+j$ be $C$, so its coefficient at $-j$ is $\bar C$. For $0<j<y$, feed the tones $y-j$ and $y+j$ separately at equal calibrated input powers. Take $2y$ nonintegral so the other sign of each real input cannot reach the same output by an integer shift. If the settings sample the same gate law and $C$ is active, the ratio of mean signal powers at $y$, low input to high, is
$$
 \left(\frac{y+j}{y-j}\right)^{2\alpha}.
$$
At $y=5.25,j=3$ this is 1 or $11/3$ for the two physical hypotheses. This already tests the coordinate magnitude without resolving both output sidebands. It cannot tell the two time orientations apart. Unknown input powers can exactly absorb the ratio.

## How to see phase with one receiver

Choose a second harmonic $k>y$ with coefficient $F$. Use four distinct positive input frequencies
$$
 (x_1,x_2,x_3,x_4)=(y+j,y-j,y+k,k-y).
$$
The real waves have positive amplitudes $h_i$ in the positive-frequency coefficients with known zero phase apart from independent random signs $s_i=\pm1$. The fourth contribution uses the **negative** Fourier coefficient at $-x_4=y-k$. This is the conjugate of the coefficient of a real wave, with no negative measured energy.

Let $a_i=h_i(y/x_i)^\alpha$. The complex received phasor at $y$ is
$$
 z=G(\bar C a_1s_1+C a_2s_2+\bar F a_3s_3+F e^{i\lambda\pi\alpha}a_4s_4)+n.
$$
Here $G$ is a fixed complex gain. Gate fluctuations and additive noise $n$ can be correlated with one another, with finite second moments, but must be independent of the fresh signs. Multiplicative readout drift needs its own check. Form **the complex square** $z^2$ from the in-phase and quadrature readings. Squaring the magnitude would erase the desired product.

Define $L=\mathbb E[s_1s_2 z^2]$ and $U=\mathbb E[s_3s_4 z^2]$. Terms containing any odd sign vanish. Thus
$$
 L=2G^2a_1a_2\mathbb E|C|^2,\qquad
 U=2G^2a_3a_4\mathbb E|F|^2 e^{i\lambda\pi\alpha}.
$$
The product $U\bar L$ lies on the positive real ray, positive imaginary ray or negative imaginary ray for raw, retarded or advanced control respectively, including zero. This is the quarter turn. It needs neither knowledge of the gate phases nor the magnitudes of the input gains. Even a common input delay cancels, since $x_1+x_2=x_3-x_4=2y$. Arbitrary phase dispersion does not.

**Worked example.** Use $k=8$ so the input frequencies are 8.25, 2.25, 13.25 and 2.75. Over four clock periods estimate the single Fourier coefficient at 5.25. The receiver still needs a stable clock and known relative phase between its two quadratures. Independently test the four input phases at the actual gate plane, check frequency leakage, response linearity, harmonics and synchronization, and interleave sign choices independently of the drive. Neither a simple intensity readout nor a click implements the complex square. An ordinary electrical signal processor or field receiver can do so.

## A bounded decision and its failures

Clip the measured phasor radially to $R=.60$ in the fixed calibration units. For 100,000 independent launches use the same record for both signed means. Assume an independently verified absolute complex bias of at most .001 per mean, including clipping and reference error. Each real coordinate of the signed squares lies in $[-R^2,R^2]$. Hoeffding and a union bound over the four coordinates give both complex errors within
$$
 \epsilon=2R^2\sqrt{\log(8/.01)/100000}+.001=.006887\ \text{approximately}
$$
at joint confidence at least 99%. The true product is within $\epsilon(|\hat L|+|\hat U|)+\epsilon^2$ of $\hat U\overline{\hat L}$. Reject a predicted ray only when its distance from the measured product exceeds this radius. These exclusions are simultaneous. A weak or missing harmonic gives an inconclusive test.

Run **python3 -B LocalExchange/foldedsigns.py**, seed 8405, in the [replay environment](README.md#replay). A gate of baseline .50 has cosines of amplitudes .22 and .24 with independently varying phases. The receiver gain is $.97e^{.39i}$ with additive phasor noise of magnitude .025 at random angle. The mesh test filters both Fourier signs of a real four-tone record, multiplies in time, and inverts the filter, compared with a separate coefficient calculation. All 16 sign combinations agree to $10^{-10}$ at 256 points, including a held-out receiver at 7.75 with harmonics 2 and 11. The 64-point result aliases and fails.

* The three primary simulated directions in radians are −.008, 1.555 and −1.568. Each disk excludes the other two hypotheses. The largest mean discrepancy is below six complex standard errors.
* Reducing input amplitudes to unequal positive gains leaves the expected direction intact but makes this simulated confidence disk inconclusive. Receiver phase scrambling or a missing harmonic does the same.
* Add a quarter turn to the signed coefficient at −2.75 on the raw device. It looks retarded, at 1.565 radians. In general the extra angle is $\phi_3-\phi_4-\phi_1-\phi_2$ for positive-frequency source phases. An advanced filter is only a mathematical control. Other causal filters can supply phase at a finite set of frequencies.

**Assessment.** The same quarter turn used in the geometry produces a clear instrument comparison, given a physical implementation of the chosen coordinate. It is conventional signal processing with a calibrated phase reference. It does not establish that nature uses the half integral. The failed cable control suggests testing whether reversing the measurement can eliminate that calibration.
