# 64X · How much timing is left after an energy reading?

[Index](README.md) · [Prior work and test design](guessdate-protocol.md) · [Program](guessdate.py) · [Data](guessdate-data.csv) · [Mesh](guessdate-mesh.csv) · [Two actions](guessdate-lines.csv) · [Trials](guessdate-trials.csv) · [Replay](README.md#replay)

A clock that works for every possible delay is a demanding idealization. Try a game instead. Choose one of eight times to launch a wave. Give the receiver the energy reading and every other signal its own measurement provides. Ask for one guess of which date was used.

A wave with a flat spectrum on the right interval can answer perfectly. But if the same instrument must report which of 64 narrow energy bins the wave belongs to, even its best possible time guess succeeds **at most 17.10%** of the time in the example below. Blind guessing gives 12.5%. The receiver is allowed to know the eight dates in advance.

![The probability of a correct guess falls as the energy bins get narrower. The right panel shows one decoder's near-uniform responses.](guessdate.png)

## A finite inequality

Keep [64W's](paymentclock.md) positive quadratic joint readout with diagonal label law $K_\omega(dE)$. Drop the real-valued clock and every covariance requirement on the timing output. A normalized pulse $\psi$ has angular frequency density $|\psi|^2$. The $n$ equally likely inputs are $e^{i\omega t_j}\psi(\omega)$. The same device must report a label $E$ and guess $j$. Extra information encoded by the source, such as a herald giving the launch date, is excluded.

Form the ordinary calibration law $|\psi(\omega)|^2d\omega\,K_\omega(dE)$. This uses the known spectrum and pure-frequency response. It assigns no true path or prior frequency to a coherent pulse. From each label give a list of at most $k\le n$ candidate angular frequencies. Write
$$
 \sigma_k^2=\mathbb E\min_{1\le i\le k}|\omega-c_i(E)|^2,\qquad
 \tau^2=n^{-1}\sum_j(t_j-\bar t)^2 .
$$
Lists are measurable, selected independently of the unknown date. The product $\tau\sigma_k$ is dimensionless. Then
$$
 \boxed{P_{\rm guess}\ \le\
 \sin^2\!\left(\min\left\{\frac{\pi}{2},\arcsin\sqrt{k/n}+\tau\sigma_k\right\}\right).} \tag{1}
$$
If an exact reading $E=\omega J$ has only $k$ possible **positive** action values, list $E/J_i$. This gives the [known dimension ceiling](guessdate-protocol.md) $k/n$, even on an infinite-dimensional light field. One fixed value permits only a blind guess. A zero payment is different because it can hide an entire frequency continuum. A missed reading needs its own conditional law. For exact lists of varying length the sharper ceiling is $\mathbb E\min(k(E)/n,1)$.

## Why frequencies left after a reading count as dimensions

Here is a direct reduction that also handles a continuum of label values. Let $\nu$ be the calibration marginal of $E$, $\mu_E$ the conditional frequency probability and $v_j^E(\omega)=e^{i\omega(t_j-\bar t)}$ in $L^2(\mu_E)$. The inner products $G_{ij}(E)=\langle v_i^E,v_j^E\rangle$ are exactly the densities relative to $\nu$ of the matrix elements of the label observable between the actual input states. This follows by integrating the phases against the diagonal kernel.

For guess $l$ the corresponding joint matrix measure is positive and bounded above by the label matrix measure. Take its entrywise derivative relative to $\nu$. Outside a common null set, the resulting $G^l(E)$ are positive and sum to $G(E)$, as seen by testing rational complex vectors. Thus
$$
 \langle\textstyle\sum c_j v_j^E,F_l(E)\sum c_j v_j^E\rangle=c^\dagger G^l(E)c
$$
defines a measurement on the span of the $v_j^E$. The form vanishes on the kernel and is bounded by the squared norm. Extend to its orthogonal complement by a uniform random guess. These operations can be made measurable using the finite Gram matrix pseudoinverse on each rank set. This is only a way to bound what the joint readout can do. It does not require that a physical energy measurement happen first.

Replace $\omega$ by the nearest listed $c=c(E,\omega)$, breaking ties by the first index. All resulting $u_j^E=e^{ic(t_j-\bar t)}$ lie in the same at most $k$ dimensional space for fixed $E$, spanned by the list cell indicators. Since $|u_j^E\rangle\langle u_j^E|$ is bounded by the projection onto that space, summing the traces against $F_j(E)$ gives success at most $k/n$. Average over $E$.

To return to the real states interpolate the exponent with $c+s(\omega-c)$ for $0\le s\le1$. Stack the normalized vectors over the joint classical weights $d\nu(E)/n$ and the date index. This is a unit vector curve of speed $\tau\sigma_k$ in a direct sum of square-integrable spaces. Apply the fixed success effect with blocks $F_j(E)$. For any positive contraction $F$, the isometry $x\mapsto(\sqrt F x,\sqrt{I-F}x)$ makes success the squared length of a projection. Two unit vectors with success $p,p'$ have real inner product at most $\sqrt{pp'}+\sqrt{(1-p)(1-p')}$. Their angular separation is at least $|\arcsin\sqrt p-\arcsin\sqrt{p'}|$. Integrating path length now proves (1). [Geometric probability bounds](guessdate-protocol.md) supply the underlying idea.

## Worked example and a trap

Use one excitation flat on $[1,2]$, $t_j=2\pi j$ in inverse frequency units. Orthogonality follows by integrating a whole number of cycles. A standard matched-mode analyzer with no energy report can read the date exactly. A classical full-field matched receiver can also identify these modes. Reading two intensities on split copies of a bright field does not simulate a normalized joint one-event measurement.

With $B$ equal frequency bins, a calibrated action scale converts them to energy bins. The $k$ equally spaced sub-bin centers have $\sigma_k=1/(\sqrt{12}Bk)$. For $n=8$, $\tau=2\pi\sqrt{63/12}$. At $B=64$, $k=1$ gives .170989. At $B=4$ one center gives .97123, while three give .71296. The list length is a calculation choice. No extra signal is supplied to the apparatus.

For the conventional comparator split into bins without further loss and coherently analyze the field within each bin. After removing a known bin-center phase the conditional Gram matrix has entries $\operatorname{sinc}(\pi(i-j)/B)$ with $\operatorname{sinc}x=\sin x/x$. A [square-root measurement](guessdate-protocol.md) gives $n^{-1}\sum_j|(\sqrt G)_{jj}|^2=.141968$ at 64 bins. It is a feasible decoder. We have not proved it optimal. An alternative drawing a label uniformly and the date from an ideal analyzer independently is perfect on these inputs. It lacks a common joint quadratic extension with the required bin effects on other states. **Calibrating labels on the eight test pulses alone fails** because they all have the same bin histogram.

For a discrete control take frequencies 1 and 1.5 and equally likely action values 1 and 1.5. A reading of 1.5 can arise in two ways and keeps a two-dimensional clock. The other labels give one dimension. For eight dates with spacing $2\pi$ the sharper average bound is $1.5/8=.1875$ and is attained. Unequal action weights reduce actual success [in the control](guessdate-lines.csv). These line states belong to a discrete model. They are not normalized continuum spectral delta functions.

## Instrument and verification

Use a common frame and choose a fresh secret launch index. Calibrate spectral density, the bin effects and coherence leakage on separate preparations including superpositions, delay stability, optical phase, extra excitations, loss, dark reports and recovery. Require the same spectral response whatever the guessed date. An energy label from a filter bank tests the label rule only. An actual payment needs an energy ledger. Record all launches and count ambiguous reports as failures. Apply the .01 combined allowance only if these calibrations establish it.

The registered rule rejects for a success fraction above .220989 on 20,000 independent launches. The worst one-sided sampling error under the stated bound is $e^{-64}$ plus calibration risk. The independent ideal alternative passes every date to the decoder, so even the worst allowed .01 reduction leaves a mean .99 with negligible miss probability. Simulations gave .1388, 1 and .12395 for the square-root, independent and blind decoders respectively. No experimental result is claimed.

Run **python3 -B guessdate.py**, seed 64024. Midpoint frequency propagation and the polar factor of the actual mode matrix check the analytic Gram result within $10^{-5}$ at 1,024 cells for the tested sizes. The [mesh](guessdate-mesh.csv) is independent of the simulated draws. The list bounds are simultaneous mathematical consequences and do not require selecting the best statistical test after the fact.

The remaining difficulty is calibration. Our proof used a diagonal energy observable on every input. Can a finite set of preparations replace that premise?
