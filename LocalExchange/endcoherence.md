# 76N · One middle reading tests the outer energy gap

[Index](README.md) · [Prior work and test design](endcoherence-protocol.md) · [Program](endcoherence.py) · [Data](endcoherence-data.csv) · [Controls](endcoherence-controls.csv) · [Gates](endcoherence-gates.csv) · [States](endcoherence-scan.csv) · [Trials](endcoherence-trials.csv) · [Validation](endcoherence-validation.csv) · [Replay](README.md#replay)

Use a memory with three equally spaced energies. Reflect its three amplitudes about their average and ask only whether it read middle. How often could this happen if the lowest and highest levels had no stable phase relation?

**At most five times in nine**, even allowing both adjacent pairs to have coherence. The limit is attainable. If the middle appears 80% of the time, the coherence between the two outer levels has to be at least 44% of its largest possible magnitude. These statements require a calibrated operation on the memory alone.

![A local reflection requires outer coherence above five ninths. A joint operation can give perfect middle readings at a single total energy.](endcoherence.png)

Here is the main trap. The memory and its supply can share just two energy units between them. The supply keeps exactly what the memory lacks. A joint operation can then put the memory in the middle **every time**, even though its own state has no coherence between any two energies. To interpret a trial we must know what the readout touches.

## The exact local bound

Use a fixed middle reference for every attempt in [76M](latemirror.md). Take a memory with three nondegenerate levels $0,\Delta,2\Delta$ and density matrix $\rho$ just before the readout. The energy spacing $\Delta>0$ is independently calibrated. Reflection followed by a middle reading measures the projector onto $w=(2,-1,2)/3$. Let $t=\langle w|\rho|w\rangle$ and use the normalized outer coherence $b=2|\rho_{02}|\le1$. This is a dimensionless measure of an off-diagonal entry. It is not a statement about classical energy spread. A classical three-mode wave with the same normalized matrix of mutual coherence obeys the same intensity bound.

At a cap $b\le B$ the largest possible $t$ is

$$
 t_{\max}(B)=
 \begin{cases}
 5(1+B)/9 &0\le B\le2/3,\\
 (\sqrt{8B}+\sqrt{1-B})^2/9 &2/3\le B\le8/9,\\
 1 &8/9\le B\le1.
 \end{cases}
$$

**Proof.** Change coordinates to the symmetric and antisymmetric outer vectors $u=(|0\rangle+|2\rangle)/\sqrt2$ and $v=(|0\rangle-|2\rangle)/\sqrt2$ and the middle $|1\rangle$. Denote their respective populations by $p,m,q$. Write $x=p-m=2\operatorname{Re}\rho_{02}$. Then $q=1+x-2p$ and $p\ge\max(0,x)$. Since $w=(\sqrt8\,u-|1\rangle)/3$, positivity gives
$$
 t\le(\sqrt{8p}+\sqrt q)^2/9.
$$
At fixed $x$ the maximum is at $q=p/2$, or $p=2(1+x)/5$, until $x>2/3$, when $p=x$ is the nearest allowed value. This follows by differentiating the sum of the two square roots, a concave function of $p$. The first part increases from $x=-1$. The second increases until $x=8/9$. Thus use $x=\min(B,8/9)$. Equality is attained by
$$
 \rho=|\xi\rangle\langle\xi|+m|v\rangle\langle v|,\qquad
 \xi=\sqrt p\,u-\sqrt q\,|1\rangle .
$$
The vector $\xi$ has squared norm $1-m$. This explicitly includes mixed states. In particular $x=0$ can be realized as the equal mixture of $(2,-1,0)/\sqrt5$ and $(0,-1,2)/\sqrt5$. The two adjacent packets have no outer coherence. Counting the number of occupied levels alone would miss the importance of their separation, as in the [multilevel comparison](endcoherence-protocol.md).

**What a rate implies.** For $t>5/9$ the calibrated phase forces even the signed $x$ to be positive, with
$$
 x\ge L(t)=
 \begin{cases}
 9t/5-1 &5/9<t\le25/27,\\
 (\sqrt{8t}-\sqrt{1-t})^2/9 &25/27\le t\le1.
 \end{cases}
$$
At and below $5/9$ no positive lower bound on magnitude follows. Mix the adjacent example with a state orthogonal to $w$ supported on two adjacent levels. A negative-phase superposition $v$ gives zero even at maximum magnitude. The population bound at $t=.8$ uses ideal proportions. Experimental lower limits must first account for uncertainty in $t$.

## Which energy can supply this coherence?

For a closed preparation with additive energy at the comparison times, define the gap component of the input state
$$
 \rho_{\rm in}^{[2\Delta]}=\sum_{E-E'=2\Delta}\Pi_E\rho_{\rm in}\Pi_{E'} .
$$
Include source, controllers, work and auxiliary systems. Use finite energy spaces and an energy-preserving unitary before the readout. Partial trace keeps only terms with the same residual energy on both sides. Hence the reduced gap component comes from precisely this total gap. Unitary conjugation preserves trace norm and partial trace contracts it by duality against bounded operators, including on non-Hermitian matrices. This is the [established symmetry-mode bound](endcoherence-protocol.md), giving
$$
 \|\rho_{\rm in}^{[2\Delta]}\|_1\ge|\rho_{02}|\ge L(t)/2
$$
when the last lower bound is positive. No population in a band narrower than $2\Delta$ can by itself supply this gap. A mixture of such narrow preparations, with different band centers, also has zero gap component. A broad incoherent mixture does no better. If the gap component is absent, even a population histogram with both extremes occupied cannot give a local middle rate above $5/9$. A completely stationary joint state actually limits it to $4/9$ because the local state is diagonal. Two initially independent systems with adjacent coherences can together supply a two-step difference. The statement concerns the entire input, never just the light source.

The final reflection does not commute with the memory energy. It requires a phase and energy reference. Its implementation must realize the calibrated local effect independently of the incoming preparation. This test gives no minimum cost for building that gate. Merely invoking energy conservation while using an uncharacterized drive could move the entire effect into the apparatus.

## An explicit joint imitation

Give the supply the same three levels and define $V|i\rangle=|i,2-i\rangle$. Prepare $Vw$. It has one total energy $2\Delta$. The memory alone is diagonal with populations $(4,1,4)/9$, giving $t=11/27$ under the local reflection $R$. The joint unitary
$$
 U=I+V(R-I)V^\dagger
$$
commutes with total energy and takes $Vw$ to $|1,1\rangle$. It gives $t=1$ with no two-step coherence in the total. The initial state, label read at the end and even the final mean total energy are identical in the two calculations. [The variance and the gate differ](endcoherence-gates.csv). This is a coherent operation within a degenerate energy sector. It defeats the local premise without violating the bound.

## Independent tests

Run **python3 endcoherence.py** with seed 76014. The [state construction](endcoherence-data.csv) agrees within $10^{-9}$ with minimizing
$$
 \lambda_{\max}(|w\rangle\langle w|-\lambda X)+\lambda B,\quad
 X=|u\rangle\langle u|-|v\rangle\langle v|,\qquad 0\le\lambda\le1 .
$$
Every trial multiplier gives an upper bound. Equality with the independent state supplies the certificate. An initial smooth scalar search missed tolerance at the crossing of eigenvalues, so the replay brackets the convex objective for 90 steps. A roundoff value of $-3.4\,10^{-34}$ for the dark output is checked against zero within $10^{-12}$ before clipping for binomial sampling. Ten thousand complex random states passed. [The scan](endcoherence-scan.csv) saves every tenth state. Three hundred joint states check gap contraction. [Controls](endcoherence-controls.csv) include coherent outer levels, the adjacent mixture, phase reversal, a diagonal state and shared energy.

**Primary test.** Use 300 independent preparations with one fixed middle output. Require calibration of the three energy levels and of the full local effect on superposition probes, including isolation from the old supply. Keep missed trials, false marks and misidentifications in a joint .01 absolute bias allowance, failing with probability at most .001. Reject the no-gap closed preparation with this apparatus at 197 or more middle readings. At $5/9+.01$ the binomial tail is .000799. Even at $.8-.01$ power exceeds .99999 under the specified noise assumptions. The [simulations](endcoherence-trials.csv) rejected 12 of 20,000 adverse null campaigns and all adverse alternatives. They also rejected the joint imitation in every campaign. That rejection would be misattributed if the gate were unknown.

**Independent validation.** On fresh preparations measure $u,v,|1\rangle$ directly and score $+1,-1,0$ for a mean of $x$. Use 5,000 new trials for each setting and $a=\sqrt{\log(1000)/10000}$. Compare $\hat t-a-.01$ with $5/9$ first. When larger, a signed upper limit $\hat x+2a+.02$ below $L(\hat t-a-.01)$ challenges the model. The [validation simulations](endcoherence-validation.csv) used 20,000 campaigns per case with no conflicts. These are diagnostic until independently budgeted. A combined claim adds the two sampling risks and any additional calibration risks to the primary ones.

**Assessment.** Symmetric and antisymmetric coordinates turn three output levels into a one-variable optimization. No local phase measurement establishes the origin of an action unit. The source and the readout must still be distinguished. Next, vary the phase of the memory and the supply separately to test how much of the joint imitation is observable.
