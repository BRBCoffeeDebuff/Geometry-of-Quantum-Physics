# 44P · A direct coding argument and a converse for separate binary analyzers

[Reader version](sendbits.md) · [Precedents](sendbits-protocol.md) · [Checks](sendbits-check.md)

## Resources and conclusion

Take $n$ preparations $x_i$ on a circle or two-sphere and $n$ later directions $y_i$ there. The target is a product of independent bits with respective yes probabilities $(1+\gamma x_i\cdot y_i)/2$, $0\le\gamma\le1$ fixed. A sender who knows all $x_i$ sends one discrete, prefix-free word $L$ before learning any of the questions. The codebook may depend on independent shared randomness $R$. The receiver uses $L,R$, the whole list of questions and any private randomness. Allow measurable kernels on standard Borel spaces. Exclude side channels, feedback and entangled measurements.

Let $C$ be the [44N minimum](contrastcost-proof.md) in **bits** for one uniform preparation. For exact simulation of every list the infimum expected length per system tends to $C$. The conclusion holds for the average over independent uniform inputs and also for the supremum over lists of the expected length over the randomness. It even holds if exact simulation is relaxed to vanishing average absolute error of the individual conditional yes probabilities under independent uniform inputs and questions. This condition follows, for instance, from vanishing mean total variation of the full output law. It would not follow from matching just the unconditional count.

At $\gamma=1$ this gives $(\ln(2\pi)-1)/\ln 2$ on the circle and $2-1/(2\ln 2)$ on the sphere. The upper bound for the latter was already known. The matching converse here depends on [44L](bias-proof.md). No claim about finite one-shot optimal coding or collective quantum observables is intended.

## Lower bound

Use independent uniform $X_i,Y_i$ and put $M=(L,R)$. For each shared codebook the conditional entropy in bits is at most the conditional expected length by Kraft's inequality. Independence and the chain rule give

$$
 E\,\ell(L)\ge H(L\mid R)\ge I(X^n;L,R)
 =\sum_i I(X_i;M,X_{<i})\ge\sum_i I(X_i;M).
$$

Each term is a permissible single-record model. Average over other preparations in its encoding kernel and over the other independent questions in its response. The latter average is legitimate even for a joint decoder because those questions are independent of the record and preparations. Exact marginal answers therefore cost at least $C$ each.

For the approximate statement fix any bounded kernel in 44L or 44N, with single-system ideal score $S$ and integral $Z$ of the exponential potential. For coordinate $i$ let $e_i$ denote mean absolute error in the marginal probability given all preparations and questions. Averaging can only decrease this error. Hence

$$
 E\,\ell(L)/n \ge [S-\ln Z-\|K\|_\infty\,n^{-1}\textstyle\sum_i e_i]/\ln 2 .
$$

Take the lower limit in $n$ before optimizing the bounded kernel or sending its degree to infinity. This gives the same $C$. There is no exchange with a singular kernel. At zero visibility the lower bound is zero and local independent fair draws suffice.

## Attainment with a finite expected search

Use the classical conditional density $f_i(v_i\cdot x_i)$ from 44N, with identical profile in each coordinate. Put $P=\sigma^{\otimes n}$, $f(v)=\prod_i f_i(v_i\cdot x_i)$, and $F=\sup f$. Then $\int f\,dP=1$ and $\int f\log_2 f\,dP=nC$ for every fixed preparation list by rotation invariance.

Use the [Poisson functional representation](sendbits-protocol.md). Share rate-one arrivals $T_j$ and independent marks $V_j\sim P$. Choose the index $J$ minimizing $T_j/f(V_j)$, taking division by zero as infinity. The transformed positive-density points $(T_j/f(V_j),V_j)$ have Poisson intensity $ds\, f(v)dP(v)$ by change of variables. The minimum $s$ is an exponential variable of mean one, independent of the winning mark $v$ whose law is $f\,dP$. Ties have probability zero. The receiver recovers the mark at the transmitted index and tests $v_i\cdot y_i>0$ for each question. The mark law is a product, proving the **joint** prediction for any list of settings.

Conditional on $s,v$, all other original points satisfy $T>s f(w)$ at their mark $w$ and form a Poisson process on this remaining region. This follows by independent increments in the transformed time, retaining the independent zero-density points. The original rank $J$ counts the winner and the other points before $s f(v)$. Thus

$$
 J-1\mid s,v\ \sim\ {\rm Poisson}\!\left(s\int(f(v)-f(w))_+\,dP(w)\right).
$$

In particular $E[J\mid v]\le1+f(v)$. Jensen's inequality twice gives

$$
 E\log_2 J\le E\log_2(1+f(v))
 = nC+ E\log_2(1+1/f(v)) \le nC+1 ,
$$

since the expectation of $1/f(v)$ under the winning law equals $P\{f>0\}\le1$. A self-delimiting Elias delta word uses $k+2\lfloor\log_2 k\rfloor$ bits for $k=1+\lfloor\log_2 J\rfloor$. Encode the binary length $k$ with its length in unary followed by its trailing digits, then send the trailing $k-1$ digits of $J$. A final Jensen bound yields

$$
 E\,\ell\le nC+2+2\log_2(nC+2).
$$

This holds uniformly over inputs. Sending an index uses ideal shared randomness and arithmetic. No time coordinate of the point process is a physical propagation time.

## Work and the order of limits

Once the next original time exceeds $F$ times the best current ratio, every later point must lose. The search evaluates precisely the marks with $T\le Fs$. Indeed the winning point occurs by then and no earlier stop can exclude it. Conditional on $s,v$, the number evaluated is one plus a Poisson count with mean $s\int(F-f(w))dP(w)=s(F-1)$. The unconditional number is geometric on $1,2,\dots$ with mean $F$ and variance $F(F-1)$, excluding one look ahead at an arrival time. There is almost sure termination and no deterministic cap when $F>1$. Ideal full-sphere search has $F=4^n$, while the ideal circle has $F=\pi^n$. These costs apply to this implementation. The asymptotic bit rate permits unbounded work and unbounded individual word lengths.
