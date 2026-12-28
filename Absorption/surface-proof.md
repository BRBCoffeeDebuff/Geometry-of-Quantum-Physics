# 30V · A causal map and two indistinguishable Gaussian descriptions

[Reader guide](surface.md) · [Literature and design](surface-protocol.md) · [Implementation](surface.py)

## Two real components per equal-frequency mode

Calibrate coordinates $u=(Q,P)$ so the classical energy of a real wave pair is $\omega A_0\|u\|^2/2$, with known angular frequency $\omega$ and an independent action standard $A_0$. In quantum language compare candidate commutators $[Q,P]=ia$ in these dimensionless coordinates. Thus the assumed physical action step would be $a A_0$. Independent field calibration is essential. Quoting all readings in vacuum units would already hide the scale. Read one component of each outgoing mode per preparation using local reference waves with known relative phases. Measure all projections by changing their angles over fresh, identically prepared pulses. Assume the ideal linear quadrature law. Do not count reference photons or infer a simultaneous single-copy Q and P measurement.

A first boundary has the displaced signal u and a spare incident mode v. Write $t=\sqrt\eta$, $r=\sqrt{1-\eta}$, $R_\phi$ a positive rotation with generator $J(Q,P)=(-P,Q)$. The through field b, early output e and late output y obey

$$
b=tu+rv,\qquad e=-ru+tv,\qquad y=R_\phi b+c .
$$

The operator on the two inputs with c removed is orthogonal and symplectic. It preserves the sum of their squared lengths and the canonical commutators. This checks the relative minus sign. The reference beams, subsequently absorbed waves and work of any applied displacements are external. A delay carries b to the second screen. A change of c after that delay cannot affect e. Two linearly independent changes of the mean u determine the matrix $tR_\phi$ by differences, hence the turn relative to the reference modulo a cycle if $t>0$. There is no information here about an absolute angle, a uniquely unwrapped travel time or a minimum in time space. At zero transmission the observed late mode comes solely from the other input. At full transmission its variance cannot diagnose that input without reading e.

## A doubled calculation

Stack $x=(b,e,y)$ and $g=(tu+rv,-ru+tv,c)$. Let L have identity diagonal blocks and block $-R_\phi$ at position (3,1), all others zero. Set

$$
\mathcal S(x,\lambda)=\lambda^T(Lx-g).
$$

Here $\lambda$ is an independent response variable. Stationarity in both arguments gives $Lx=g$ and $L^T\lambda=0$. The unique solution is $x=L^{-1}g,\lambda=0$. The physical equations are triangular in time. The transpose acts in the opposite order on an auxiliary variable. For two paths $x_\pm=x\pm\lambda/2$ the same expression can be written using their mean and difference. Its Hessian has eigenvalues of both signs because L is invertible. It is a constraint representation, without a new quantum path integral, a microscopic action or an assertion of a second physical clock. The time ordering has been supplied in L.

For classical Gaussian g with covariance B the covariance of x is $L^{-1}B L^{-T}$. An equivalent Fourier calculation averages $\exp[i\lambda^T(Lx-g)]$, contributing the independent factor $\exp[-\lambda^T B\lambda/2]$. This separates retarded propagation and noise as in the [prior work](surface-protocol.md). Singular B can be handled as a degenerate Gaussian. No equilibrium relation was assumed.

## Which scales fit the measurements?

Let $S,V$ be positive definite centered covariances of the independent Gaussian inputs u,v. Means are calibrated separately. The passive map $M:(u,v)\mapsto(e,y-c)$ sends the input covariance to $M(S\oplus V)M^T$. All outgoing quadrature pairs have ordinary bivariate normal laws. Scanning both angles gives the full output covariance, including cross correlations, so M recovers both input matrices by transposition. The symmetrically ordered characteristic function has this same transformation in quantum theory. For a joint frequency vector its two two-component blocks simply specify which local projections to measure. In particular no noncommuting products have been inferred from one shot.

For one mode the [uncertainty matrix](surface-protocol.md) is $V-iaJ/2$. Positivity is equivalent to $\det V\ge a^2/4$ at fixed positive variances. This condition is sufficient for a Gaussian state. Write $V=\nu B B^T$ with $\nu=\sqrt{\det V}$, $B=V^{1/2}/\sqrt{\nu}$ of determinant one and hence symplectic. Transform a thermal state of mean number $\nu/a-1/2$ by B. Apply the same argument to S. The **exact positive candidate set** from both records and known passive mixing is therefore

$$
0<a\le 2\min(\sqrt{\det S},\sqrt{\det V}).
$$

Retaining only y gives channel matrix $tR_\phi$ and added covariance $Y=(1-\eta)R_\phi V R_\phi^T$. The one-mode channel condition becomes $\sqrt{\det Y}\ge a(1-\eta)/2$, giving the same port ceiling when added noise can be isolated and $\eta<1$. This follows directly from the Hermitian matrix condition in Caruso et al. Eq. (2.7). Equality is allowed.

At $S=.8I,V=.5I$, both $a=1$ and $.5$ fit and 1.2 fails. The signal occupations are .3 and 1.1, the port occupations zero and .5. These hypotheses include identical displaced output means **for every applied displacement**. Their Gaussian characteristic functions are identical for every angle and real argument, giving zero distinction by any statistic of these readings. Classical Gaussian amplitudes give that same probability law. Conversely a pure Gaussian port known independently would impose equality and give $a=2\sqrt{\det V}$. A thermal relation with a separately known temperature is also extra physics. Neither establishes why individual transfers should be quantized. An ordinary homodyne apparatus calibrated by a trusted photon counter or shot noise can implicitly import this information.

## What an instrument could reject

For $t=.8,r=.6$ measure e along unit vector n, y along $R_\phi n$ and subtract the known contribution of c. The two recorded numbers reconstruct

$$
t\,n^Te+r(R_\phi n)^T(y-c)=n^Tv .
$$

This cancellation is on commuting readings from different modes. The beam splitter, reference phase, relative gain, unused port, detector floor and additional losses all need separate calibration. There is no record of every excitation in the reference or dump. Read all gates. For centered independent Gaussian observations, variance .50 versus .85 with adverse variance error .02, reject the low-noise model for mean square above .66 over 512 trials. The null and alternative tails use $\chi^2_{512}$ with worst variances .52 and .83. [Size](surface-test.csv) below .000033 and power above .99977 hold with known zero mean and the specified noise model. A drift, excess classical field or pickup can cause the same rejection. The inference concerns the changed port, never the two mathematically identical descriptions.

[Reproduction](README.md#replay) uses surface.py and surface_plot.py. Independent direct evolution integrates the two coupled modes and then a rotation. The [matrix and doubled checks](surface-data.csv) including .37 transmission and negative angle agree within $3\times10^{-12}$, step cap .1 to .02 changes results by less than $2\times10^{-12}$. [Thermal check](surface-fock.csv) sums the number probabilities against $\exp(-z/2)L_n(z)$ for $z=a\|k\|^2/2$. Raising cutoff 48 to 100 changes results below $10^{-13}$, final discrepancies below $10^{-15}$. [Direct Gaussian sampling](surface-sample.csv) uses 65,536 independent pairs per setting with seed 3002201. All fifteen variance checks fall inside simultaneous 99% chi-square limits. The broken sign gives .77648 instead of .50. These checks test the implementation, with no independent outcome data.
