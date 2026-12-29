# 41D · What would a resolved counter see?

[Reader](resolved.md) · [Proof](resolved-proof.md) · [Predeclared comparison](resolved-protocol.md)

## Instrument and alternatives

Use a periodic chiral edge analogue with free fermions in two input channels filled through $j=-1$, level spacing $\hbar\Omega$, no thermal smearing. The ideal drive is $U=R\operatorname{diag}(z^d,z^{-d})$ with $R$ a constant special unitary whose first column is $(\cos\theta,e^{i\phi}\sin\theta)$. Transfer the difference of the two first density harmonics, divided by $\sqrt2$, by a lossless oscillator swap into a blank number meter. A resonant interaction $\hbar g(b^\dagger a+a^\dagger b)$ for $g t=\pi/2$ defines the ideal coupling. Report energy in units of $\hbar\Omega$ in that receiver, retaining every trigger. A general harmonic $h$ has unit $\hbar h\Omega$ and includes another $1/\sqrt h$ in the mode. The mixer is local in time. Resolving a frequency needs memory.

A separately prepared one-quantum state $b^\dagger|0\rangle$ gives one with certainty. A classical drive of the linear oscillator with Poisson photodetection gives $P_1=\mu e^{-\mu}$, at most $1/e$, and the same bound for mixtures. For a fixed-magnitude coherent drive with mean 1.5 this is about .335, **very close** to the two-step answer .333. Its probability of two is about .251, where this ideal drive gives zero. A classical intensity meter alone reports a continuous variable. No click conversion follows without a detector model. Ordinary fermion quantum mechanics gives exactly the curves here.

## Finite calculation

All levels below $-d$ are full in both channels. The $2d$ levels from $-d$ through $d-1$ each hold the first spinor of $R$. Repeated lowering cannot move a particle into the frozen sea. With grade $d^2$ above the filled reference, at most $\lfloor d^2/h\rfloor$ lowerings contribute. Each of the $(2d-h)_+$ allowed first moves has squared amplitude $\sin^2(2\theta)/(2h)$ into the vacant spinor. The resulting pairs are orthogonal, so their sum gives the exact mean. In particular the aligned drive is silent.

For a second calculation let $V$ hold the occupied spinors in the window, $L$ lower by $h$ with diagonal weights $(1,-1)/\sqrt{2h}$, and $M_j=\|b^j\Psi\|^2$. The exterior product overlap gives
$$
 [s^jt^j]\det(V^\dagger e^{sL^\dagger}e^{tL}V)=M_j/(j!)^2,
 \qquad \mathbb E\,x^N=\sum_j \frac{M_j}{j!}(x-1)^j .
$$
For $d=2$, $h=1$ and equal mixing, odd powers of the spinor sign matrix have zero expectation. Thus for levels indexed $i,j=0,\ldots,3$ the matrix inside the determinant has entries
$$
 {\bf1}_{i+j\ {\rm even}}\sum_{k=0}^{\min(i,j)}
 \frac{(s/\sqrt2)^{i-k}(t/\sqrt2)^{j-k}}{(i-k)!(j-k)!}.
$$
Expanding the two parity blocks gives $M_j/j!=(1,3/2,3/2,5/6,1/6)$, or probabilities $(1/3,1/3,0,1/6,1/6)$ starting at zero. For $d=1$ the grade is one so the mean $1/2$ already determines the entire law. No stochastic draws enter.

## Independent checks and retained failure

[Code](resolved.py) first applies actual signed fermion hops to bit strings. The [54 cases](resolved-data.csv) compare means, factorial moments and the law recovered separately from the determinant by Fourier coefficient extraction. They include three shifts, three harmonics and withheld phase and angle variants. Tiny signed roundoff near zero is retained. The original unit-radius extraction missed the $10^{-9}$ probability tolerance at shift three, with maximum error $2.75\,10^{-9}$. A larger radius 1.8 reduces cancellation under high-order factorial rescaling. The maximum discrepancy falls to $2.95\,10^{-12}$ or less. See [selected distributions](resolved-probs.csv), [angle scan](resolved-curve.csv) and [plot code](resolved_plot.py).

[Clock and filled-depth check](resolved-grid.csv) separately computes the crossing singular values from sampled multipliers at equal mixing. Undersampling can even fake a second independent transition at shift one. For depth eight and 64 clock samples all means agree within $10^{-9}$. For this trigonometric polynomial the crossing is fully covered at depth $2d-1$ and no alias enters if the sample count exceeds the largest queried index plus $2d+1$. No physical time-step approximation is needed.

## One primary test

Use the two-step, equal-mixing case above and a separately calibrated reference. For each trigger score one only for an exact resolved single, including blank, ambiguous and multiple records as zero. [Decision table](resolved-test.csv) separates the two-step law from the pure single alternative using 24 independent trials of the source under test. At least 17 singles rejects the former toward the latter, 16 or fewer rejects the latter toward the former. Hoeffding bounds each error by .00899 if each mean bias is independently bounded by .02. This is one binary comparison. It cannot exclude every possible drive. Other settings are diagnostics.

Verify temperature and occupation edges, drive phase and gain, harmonic selectivity and leakage with independent input sweeps. Calibrate swap loss, saturation and dark counts with zero through four quanta and check recovery by varying inter-trial time. A conservative sufficient contribution from independent thinning is $1.5(1-\eta)$ in the two-step case by a union bound. Even a 2% loss would exhaust the stated budget under that bound. Include calibration uncertainty in the error allocation before using the cut. Without those checks the experiment is unresolved. It would test the specified source and readout. The origin of quantum counting remains open.

Reproduce from the root with Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8, one OpenBLAS thread. No random seed is used.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/resolved.py
python3 -B OpticalStates/resolved_plot.py
~~~
