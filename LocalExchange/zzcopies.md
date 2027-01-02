# 88C · The price of a nearly tied answer

[Index](README.md) · [Prior work and test design](zzcopies-protocol.md) · [Program](zzcopies.py) · [Data](zzcopies-data.csv) · [Refinement](zzcopies-trials.csv) · [Replay](README.md#replay)

**Four times as many photons eventually buy about half as many mistakes.** A fixed pair of different signals can be distinguished exponentially well. When any launch is possible, more photons clear up the easy cases, leaving a narrowing band of nearly tied settings. The width of that band falls like one over the square root of the number of copies. Even a receiver that can measure all the photons together faces this limit.

Take the 70/30 setting at duration 4. Draw one hidden launch, reproduce it 63 times and give all the photons to the receiver. Its calculated best error is **4.41%**. Telling the receiver how close the launch is to the tie, and on the unpaired interval which side it is on, reduces this to 4.26%. A simple separate array and majority vote give 8.08%. With just two equally likely possibilities at .55 and .85, the optimum is .12%.

![A separated pair becomes easy while a whole interval of possible launches keeps producing errors](zzcopies.png)

## The experiment and its scale

The two gains are $(p,1-p)$, $0<p<1$. Hold the first share $x$ fixed and unknown within a block. Give the receiver $n$ independent copies of the pure one-photon column $v(x)$ at the turn, with known offsets stripped, $0<T\le4$. Choose label 1 below $p$, 2 above it. Across blocks $x$ is uniform on the entire unit interval. The loss is one for a wrong answer and zero otherwise. No abstention, side information or access to the programmed unitary. The tie has zero mass.

Write $a=v(p)$ and

$$
 \lambda=\|(I-aa^\dagger)v'(p)\|,\qquad
 b=(I-aa^\dagger)v'(p)/\lambda,\qquad
 k=P_2'(p),
$$

using the [88B](zerotrace.md) probabilities. The first quantity is the speed of the ray with respect to the **share**, independent of the phase convention. The score derivative difference at the tie is $1/[4p(1-p)]$, so 88B gives $k>0$. For any effect with probability $1/2$ at the tie, subtract $I/2$ from the effect in differentiating, then use its norm bound $1/2$ to obtain $k\le\lambda$. Smoothness follows from the bounded smooth generator for fixed positive gains.

Let $R_n$ be the minimum average error for any joint measurement. Then

$$
 \frac{J}{\lambda}\ \le\ \liminf\sqrt n R_n
 \ \le\ \limsup\sqrt n R_n\ \le\
 \frac{1}{\sqrt{2\pi}\lambda},\qquad
 J=\int_0^\infty(1-\sqrt{1-e^{-4u^2}})\,du .
$$

The array alone gives limit $1/(\sqrt{2\pi}k)$. For the primary case $\lambda=.918273$, $k=.615390$, yielding bounds .34224 and .43445, and .64828 for the array. These constants concern the large-block limit. They are not fixed-size bounds.

## Proof

**Extra information gives a lower bound.** Put $h=\min(p,1-p)$. For the two choices $p\pm d$, $0<d<h$, reveal $d$ but hide the side. Outside this region reveal the answer. The [known-pair formula](onecopy.md) gives exactly

$$
 L_n=\int_0^h\left(1-\sqrt{1-|\langle v(p-d),v(p+d)\rangle|^{2n}}\right)\,dd\le R_n .
$$

The factor of two from the paired intervals cancels the half in binary error. Squared overlap equals $1-4\lambda^2 d^2+O(d^4)$ by Taylor expansion of the ray projector, with odd powers absent by exchange symmetry. At every positive $d$ the states are distinct rays by 88B. Compactness and the expansion bound the integrand by $\exp(-cnd^2)$ for some $c>0$. Substitute $u=\lambda\sqrt n d$ and use dominated convergence.

**Counting gives an upper bound.** For a receiver with label-2 probability $1/2+k(x-p)+O((x-p)^2)$ and correct ordering globally, majority error at $x=p+u/\sqrt n$ tends to $\Phi(-2k|u|)$ by the binomial central limit theorem. Strict separation away from the tie and positive derivative give a uniform linear margin, so Hoeffding supplies an integrable Gaussian bound after rescaling. Integrate over both signs to get $1/(\sqrt{2\pi}k)$. For even $n$ use the preceding odd size or randomize tied counts.

**Use the tangent for a better coefficient.** Measure along $(a+b)/\sqrt2$ for label 2 and $(a-b)/\sqrt2$ for label 1, with an unbiased guess on the complement. This gives slope $\lambda$ and the right sign on a sufficiently small interval. Outside that interval it has no automatic guarantee. Use $\lceil\sqrt n\rceil$ preliminary array photons. When the sample fraction differs from half by more than $n^{-1/8}$, decide its sign. Otherwise use the remaining photons with the tangent and majority. The probability of a wrong pilot decision is at most $\exp(-2 n^{1/4})$. Outside a fixed small interval, failing to decide early is exponentially unlikely in $\sqrt n$. At each fixed rescaled $u$ the pilot defers with probability tending to one. Inside the interval the same integrated bound applies. This proves the upper limit, without assuming global tangent monotonicity. The table shows the tangent **alone**, which had the correct sign on the sampled nodes.

## Numerical decision and controls

[Standard quantum scoring](zzcopies-protocol.md) gives the exact expression
$R_n=(1-\|D_n\|_1)/2$, where $D_n$ is the integral of $(v v^\dagger)^{\otimes n}$ below $p$ minus the integral above. For positive quadrature weights $w_j$, form the Gram matrix
$G_{ij}=\sqrt{w_i w_j}(v_i^\dagger v_j)^n$. The nonzero signed eigenvalues are those of $\sqrt G\,S\sqrt G$ with $S$ the diagonal signs of the integration nodes, by polar decomposition of the weighted column matrix. This avoids an exponentially large array. The exact joint values in the figure are numerical evaluations of this formula, with no claim that passive optics attains it.

Run **python3 -B LocalExchange/zzcopies.py**. Orders 96 and 192 on each side changed tabulated risks by under $3.3\times10^{-11}$. Independent column checks were within $6\times10^{-11}$, step refinement within $9\times10^{-10}$ and the differentiated equation within $3.2\times10^{-10}$ of centered differences. All three largest-size array checks agreed with their limiting coefficients to .03% or better. Zero displayed errors at very large sizes for separated pairs reflect numerical underflow. No Monte Carlo sampling. Full tensors reproduce the small joint results. **Failed control:** averaging the state separately for each photon conditional on the same side gives 14.49% error for three primary photons. Repeating the same launch gives 17.12%. The order of averaging and repetition changes the experiment.

For a first physical check use the fixed array with 63 heralded gates per block. The ideal predicted error .08078 compares with .34184 on one gate. Uniform efficiency $\eta$ and independent guesses for missed gates replace $P_2$ by $1/2+\eta(P_2-1/2)$ in the binomial integral. Calibrate efficiency, phase, temporal modes and side-channel isolation. Include all gates and apply [the separate source and recovery checks](onecopy.md). For 8,000 independent blocks at one predeclared size the two-sided 95% Hoeffding margin is .01519. Reject the calibrated model for discrepancy exceeding that plus the propagated systematic allowance. A wrong launch accidentally redrawn inside a block is a major confounder.

Ordinary quantum mechanics gives these results with a fixed photon source and measurement rule. A classical noiseless real-valued array can read the sign exactly. Giving it the same independent counting noise yields the same majority calculation. Neither account here explains an indivisible transfer or the existence of identical copies. The remaining mathematical question is whether the leading joint error constant can be pinned down by the local ray speed alone.
