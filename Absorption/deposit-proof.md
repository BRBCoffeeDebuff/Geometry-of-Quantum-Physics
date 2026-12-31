# 30A · Feasible records of an absorbing instrument

[Read the example first](deposit.md) · [Prior work](deposit-protocol.md)

## Account for all energy

The inputs are $(|0\rangle\pm|1\rangle)/\sqrt2$ with equal priors. These kets denote one excitation at energies $E,E+\Delta$, both positive with $\Delta>0$. They do not include the vacuum. A finite reference has level set $A\subset[0,W]$ with probabilities $p_y$ extended by zero. Take a pure, calibrated coherent preparation independent of the sign. Degeneracies are allowed. A mixed preparation can be purified with an idle degenerate register for upper bounds. The attainable boundary given just populations optimizes coherence too. It need not hold with equality for a given mixed state.

Use a total-energy preserving unitary, then a stationary pointer measurement. On acceptance the signal is empty, one of two distinguishable meters has gained exactly $Q>0$, the other is unchanged, and the reference is the only remaining energy store. All other memory has zero energy difference. The readout must not recombine different total energies. On a blank we allow the incident signal to remain. The direct sum of the two input and two output families suffices. Complementary sectors can be left unchanged. Exact lines and sharp selection are idealizations.

## Three probabilities

Write $d=Q-E$. In total energy $E+x$ the possible input reference levels are $x,x-\Delta$, and the accepted output requires $x-d\in A$. Sum only over eligible sectors. Let $a_x,b_x$ equal the two input populations times the respective acceptance probabilities on those basis columns. Thus $0\le a_x\le p_x$ and $0\le b_x\le p_{x-\Delta}$. Averaging both signs cancels cross terms in total acceptance. With $C,B$ correct and wrong per launch, put $t=C+B$. Then

$$
t=\tfrac12\sum_x(a_x+b_x),\qquad |C-B|\le\sum_x\sqrt{a_xb_x}.
$$

Indeed, write the two accepted vectors including clock amplitudes as $u_x,v_x$. For inputs of either sign they combine as $(u_x\pm v_x)/\sqrt2$. The sign-averaged advantage is the sum of real parts of $\langle u_x|(P_+-P_-)|v_x\rangle$. The pointer difference has norm at most one. Blanks have probability $1-t$.

Conversely rotate each low input towards the symmetric combination of the two report states at the required remaining energy, each high input towards the antisymmetric one. Use squared sines $a_x/p_x,b_x/p_{x-\Delta}$ for occupied columns, skipping absent ones. Match the phases of the incoming reference. The output directions are orthogonal and rotations use disjoint planes. Complete by the identity. This attains the upper boundary

$$
C=\tfrac14\sum_x(\sqrt{a_x}+\sqrt{b_x})^2,\qquad
B=\tfrac14\sum_x(\sqrt{a_x}-\sqrt{b_x})^2 .
$$

Changing the relative phase continuously reaches the entire interval of advantages. This proves necessity and sufficiency **for sign-averaged rates**, without measuring input energy first. An initial energy measurement would remove interference.

For a specified feasible $t$, let $m_x,M_x$ be the smaller and larger capacities. At $t\le\sum m_x$ balance both accepted masses and obtain $C=t$. Above that, fill the smaller to $m_x$ and the larger to $\min(M_x,\gamma m_x)$ with common $\gamma\ge1$ set by total mass $2t$. Fill isolated one-sided capacities last. To see optimality, at fixed sum $s$ the best product root is $s/2$ through $2m_x$, then $\sqrt{m_x(s-m_x)}$. The latter marginal derivative decreases from $1/2$ to its value at saturation. Equal derivatives on unsaturated sectors give the stated ratio. This also covers ties and vanishing masses by continuity or direct substitution.

## No wrong reports

Zero wrong forces equal accepted masses in every sector. The maximum with this preparation is therefore

$$
P_0=\sum_{x:\ x-d\in A}\min(p_x,p_{x-\Delta}).
$$

Connect levels a gap apart only for eligible edges. Components are paths. For a path of $l$ edges, bound each edge by the endpoint farther from a largest population on the path. The sum is at most the path mass minus that maximum, hence at most $l/(l+1)$ times the path mass. Uniform amplitudes on a longest path of $L$ edges attain $L/(L+1)$. Isolated levels give zero.

Allow arbitrary spectra in the interval. The upper ends of eligible edges must lie in $I=[\Delta,W]\cap[d,d+W]$. If empty, $L=0$. Otherwise $L=1+\lfloor |I|/\Delta\rfloor$, where $|I|$ is length, including zero for a singleton. Take successive upper ends starting at the left endpoint and supply any required output levels $x-d$ initially vacant if absent. For **every** $Q\in[E,E+\Delta]$ this gives $L=\lfloor W/\Delta\rfloor$. The spectrum may change with Q. A fixed finite meter and reference do not offer a continuum.

## Allowing wrong reports

Accept every eligible column. Set $M_{yi}=1$ if $i=y+d$ or $i=y+d-\Delta$ for levels $i,y\in A$, zero otherwise. Optimizing over the reference gives $C_*=\|M\|_2^2/4$ by the previous formula and the nonnegative maximizing input (taking entrywise absolute values cannot decrease the norm).

On the full ladder $A=\Delta\{0,\ldots,N\}$ require integral $r=d/\Delta$ or there is no acceptance. The eligible total indices are

$$
K=[0,N+1]\cap[r,N+r]\cap\mathbb Z.
$$

If empty both scores vanish. Otherwise $n=|K|$ and one outer single-input sector remains, so $L=n-1$. Discard zero rows and columns. Up to reversal, M is a square bidiagonal with diagonal and subdiagonal ones. The Gram matrix has off-diagonals one, diagonal two except for a final one. Its positive eigenvector has entries $\sin(2\pi j/(2n+1))$ for $1\le j\le n$, by the sine recurrence with $v_0=0,v_{n+1}=-v_n$. It is maximal by positivity (or the full sine spectrum). Reverse the entries for $r\ge1$. In increasing order the active input levels have indices $\max(0,r-1)$ through $\min(N,N+r)$. Thus

$$
P_{0,*}=1-1/n,\qquad C_*=\cos^2(\pi/(2n+1)).
$$

With integral r and $W\le N\Delta$, unrestricted real levels still decompose into residue classes modulo the gap. Within each class the matrix embeds by padding zeros into the full ladder matrix. Orthogonal blocks cannot increase its norm. This justifies the experimental three-gap ceiling even with arbitrary holes, degeneracies and unknown populations. For $r=3,N=4$, use the reversed three-entry normalized sine vector on indices 2,3,4. Raising E and Q equally preserves all comparisons.

## Clock restoration

For the displayed rotations the mean change in reference energy is $\sum_x[-d a_x+(\Delta-d)b_x]/2$, since the blank component of each column retains its initial energy split. With no wrong labels this becomes $(E+\Delta/2-Q)t$. These are ensemble balances for this completion. They do not assign a pre-existing color to a successful event.

Suppose instead that on success the original pure clock must return exactly, even allowing report-dependent operations included in the closed instrument. Work in an interaction picture with known free phases removed. A pure marginal factors, so for both signs the entire accepted vector lies in the subspace with this same clock. By linearity the same holds for either frequency column. With $S=\operatorname{supp}p$, a nonzero accepted column at energy $E_j$ requires

$$
Q+S\ \subseteq\ E_j+S .
$$

Compare smallest and largest elements. Necessarily $Q=E_j$. At most one column survives and $C=B$. Accepting just the low column at $Q=E$ indeed gives $C=B=1/4$ and unit conditional clock fidelity. This obstruction concerns exact pure restoration, a bounded spectrum and no other energy exchange. It does not exclude an approximate clock or a powered reset.

## Independent checks

[Direct unitary evolution](deposit.py) generated [216 ladder runs](deposit-data.csv), [24 controls](deposit-control.csv) and [144 random sector unitaries](deposit-check.csv). The latter infer the absorption of each frequency from the columns and then optimize at those same masses. The largest energy residual was below $1.1\,10^{-14}$ in gap units. Unitarity errors were below $1.4\,10^{-15}$. Phase reversal interchanges the correct and wrong rates. Randomizing the clock removes the advantage. Empty interleaved levels change which gains are allowed.

[Separate conic calculation](deposit_cone.py) optimizes positive report matrices $X,Y$ in each sector under $X+Y\preceq\mathrm{diag}(p_x,p_{x-\Delta})$. These are the effects sandwiched by the amplitude diagonal. Real parts suffice since the two sign vectors are real. It imposes zero action on the wrong sign in the error-free case. It also tests fixed random populations at .37, .79 and .96 of capacity. [All 280 results](deposit-cone.tsv) agree within $9.84\,10^{-9}$. The solver marked 110 as optimal with reduced accuracy. The proof carries the bound. [Environment, tolerances and seeds](README.md).
