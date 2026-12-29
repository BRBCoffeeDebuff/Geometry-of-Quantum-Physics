# 34Y · A classification from the sign of a lost interference term

[Read the experiment first](jumps.md) · [Sources and frozen comparison](jumps-protocol.md)

## A fixed time

Take all finite path sets of size $m\ge2$. At this time a Markov kernel on shares takes $p$ to $Y$. This specifies only one transition and assumes no time process. For every surjection $S$ on labels the law of $SY$ is the kernel at $Sp$ in the smaller space. Here $S$ sums coordinates in each fiber. Empty coordinates stay empty. Return the pure wave $\sqrt{Y_i}\exp(i\phi_i)$ on input $\sqrt{p_i}\exp(i\phi_i)$, with irrelevant phases at zeros. Suppose mixtures with the same input matrix have the same mean output matrix. No assumption of complete positivity is needed.

Ensemble equivalence extends the mean rule to an affine map on trace-one positive matrices. All poles are fixed, so all diagonal matrices are fixed. The rule commutes with diagonal phase changes since the shares have a law depending only on $p$. Averaging over phases therefore gives $\mathbb E Y=p$. Distinct ordered matrix entries $ij$ with $i\ne j$ carry distinct characters $\exp(i(\phi_i-\phi_j))$. Equivalently, integrate against the conjugate phase and keep just that Fourier component. Affinity on the trace-one space and real linearity on differences then give

$$
 \mathbb E\sqrt{Y_i Y_j}=c\sqrt{p_i p_j},\qquad i\ne j.
$$

Each coefficient is real nonnegative by the phase premise and at most one by Cauchy–Schwarz. Relabeling makes it common within a dimension. Restrict to two occupied paths and attach all the empty ones to either path. Grouping gives the same binary coefficient in every dimension. This argument applies to all pure input phases and all mixtures, a much stronger test than the plotted data alone.

## Equality has a sign

Take a group $G$ with mass $x$ strictly between zero and one, and a label $j$ outside it with $p_j>0$. Let $u_i=\sqrt{p_i/x}$ for $i\in G$, $B=\sum_{i\in G}Y_i$, and $v_i=\sqrt{Y_i/B}$ if $B>0$. The grouped law and the fine law give

$$
 \mathbb E\sqrt{B Y_j}=c\sqrt{x p_j}
 =\sum_{i\in G}u_i\,\mathbb E\sqrt{Y_iY_j}.
$$

Thus the following nonnegative variable has zero mean, with zero assigned at $B=0$,

$$
 D_{G,j}=\sqrt{B Y_j}\,(1-u\cdot v)
        =\tfrac12\sqrt{B Y_j}\,\lVert u-v\rVert^2 .
$$

For a finite set all such equalities hold on the same probability-one event. Suppose two distinct outputs are positive. Group one of them with any absent but initially positive label, leaving the other outside. The group direction would have changed. Hence all initially positive labels must remain positive. For three or more such labels any pair can be compared with a third outside and must have its initial ratio. Normalization gives $Y=p$. For two occupied labels split one into two positive parts first, apply the conclusion in dimension three and sum them back. This step really uses access to a finer experiment. For a single initially occupied label nothing can change.

A nonzero product moment now fixes the mass of the unchanged input. The means fix the remaining vertex weights. For every input, including vertices by coincidence of the terms, the law is

$$
 K(p,dy)=c\,\delta_p(dy)+(1-c)\sum_i p_i\,\delta_{e_i}(dy).
$$

Conversely this law meets the hypotheses and gives $\rho\mapsto c\rho+(1-c)\operatorname{diag}\rho$. No choice of the dimensionless $c$ is forced. Under a time-homogeneous Markov semigroup continuous at time zero, $c(s+t)=c(s)c(t)$ gives $c(t)=e^{-\lambda t}$ with $\lambda\ge0$ in inverse time. For right-continuous paths the joint laws at rational times then imply a single absorbing change, for a nonvertex start and $\lambda>0$. Its mean time is $1/\lambda$ and the label is independent of that time. Without a process hypothesis a marginal law alone does not specify the history.

## What the interference test identifies

For two groups with the second a single path, apply the inverse splitter to the first. The restored amplitude is $u\cdot\sqrt{Y_G}$. The remaining energy of the first group exits through orthogonal ports. Direct expansion of the plus intensity with half the orthogonal energy gives $1/2+\sqrt{Y_j}\,u\cdot\sqrt{Y_G}$ at aligned phases. Under grouped-law consistency the unsplit score exceeds the split score by precisely $\mathbb E D_{G,j}$. In particular the frequency of runs with $\sqrt{B Y_j}\ge a$ and $\lVert u-v\rVert\ge b$ is at most $2\mathbb E D_{G,j}/(ab^2)$ for positive $a,b$. This constraint becomes weak near empty paths. If the grouped and each fine coherence differ from the common predictions by at most $\epsilon$, the numerator before doubling is at most $(1+\sum_{i\in G}u_i)\epsilon$.

With independent draws the empirical frequencies group correctly. For two draws, half of balanced trials have one hit in each arm. In those cases $\sqrt{B Y_j}=1/2$ and $u\cdot v=1/\sqrt2$ for an equal split. The other cases contribute zero to the deficit. The contrast is $(1-1/\sqrt2)/4$. This model breaks ensemble equivalence even in the binary case, where $\mathbb E\sqrt{Y_1Y_2}=x(1-x)$.

* **Remove positive phase alignment.** Give each occupied path an independent random sign after the two draws. This leaves all share laws unchanged and gives complete dephasing on average. At rate $\lambda$ repeat the resampling and sign resets with a Poisson clock, starting with no sign changes. The first mark removes ensemble coherence, and the average at time $t$ is the same dephasing as the single jump. After one event at most two types remain, and each subsequent event fixes a vertex with probability at least one half. Thus absorption occurs almost surely for $\lambda>0$. These rules define hidden paths. A readable record or a state update conditioned on such a record needs separate justification. A standard random phase kick alone can also dephase, with no change of shares at all.
* **Remove grouping.** Pick a symmetric noisy meter on $m$ labels with $P(r\mid i)=a\,1_{r=i}+(1-a)/m$ for $0<a<1$. The diagonal Kraus operator for report $r$ has entries $\sqrt{P(r\mid i)}$. Completeness, fixed poles and affine averages follow by summing over $r$. The conditional shares are proportional to $p_iP(r\mid i)$. For any positive split and a third occupied path some reports change the internal ratio while all paths survive. At $a=1/2$ with input $(1/4,1/4,1/2)$, the third path has posterior $4/5$ on its own report, whereas as one of two labels starting at half it reaches only $3/4$. Identifying it with a grouped experiment fails.
* **Remove the wave readout.** A population resampling kernel by itself can be grouped and have arbitrary intermediate stages. Its hidden variables need not be the amplitudes of a pure output wave.

## Checks

[Code](jumps.py) · [Figure](jumps_plot.py) · [Cases](jumps-data.csv) · [Split scan](jumps-curve.csv) · [Support search](jumps-search.csv) · [Witnesses](jumps-witness.csv) · [Test](jumps-test.csv)

The first solver sums multinomial probabilities and sends the real amplitudes through two orthogonal matrices. The other conditions on the number in the first arm and sums the squared angular defect with a binomial law inside it. They agree within $10^{-11}$ including 101 split settings for each displayed sample size. Zero draws denotes identity. The random-sign column enumerates all eight sign patterns, also for the identity control. Grid points are deterministic. The two-sample directional bound is $\exp[-n(\Delta/2-.003)^2]$ with $n$ per setting and $\Delta$ the two-draw deficit. Only this one difference is confirmatory.

An independent linear program on all triples of counts summing to $N=8,20,40,80$ imposes total probability one, exact means $(.25,.25,.5)$ and the three square-root pair moments for $c=.5$ within the listed tolerance. Add or omit the three grouped moments $\mathbb E\sqrt{Y_j(1-Y_j)}$. Maximize mass at total variation distance at least .2 from the initial shares and **each** vertex. At zero tolerance with all moments the maximum is zero to $10^{-8}$ on each grid. For $N=80$ without grouped tests it is one. With them at tolerance .001 the optimizer finds .43498. These are numerical optimizations for one input. The saved witnesses verify the failure of a strong inference from a few approximate moments. They do not construct globally consistent families of devices.
