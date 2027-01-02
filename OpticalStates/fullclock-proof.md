# A four-photon ambiguity with complete timing and two polarizations

[Reader](fullclock.md) · [Screen and assumptions](fullclock-protocol.md) · [Checks](fullclock-check.md)

Use [48Q's one-tick collector](parityfour-proof.md), with three input and four output slots. Both polarizations see identical passive transfer. Resolve the exact times and counts at **one** exit, with no sensitivity to polarization. Allow any phase on every delayed link. Take the other inputs in vacuum. We construct two diagonal mixtures of number states with identical one-exit records for every setting, through four incident photons. The ambiguity in the incoming number first becomes possible at four under access to all phases. We do not claim a maximum size here.

## Replace the two colors of time by four independent counting variables

Let $z_j$ mark a photon counted at output time $j$, $x_j=(z_j-1)/4$. Write

$$A=1+x_1+x_2,\quad B=1+x_2+x_3,\quad C=1+x_3+x_4,\qquad X=x_2,\quad Y=x_3.$$

The one-particle generating matrix has diagonal $A,B,C$ and adjacent entries $X,Y$ times unit phases with opposite signs in the exponents for the two orientations. Every permutation contributing to an input number pattern crosses each cut as often in each direction. The phases cancel even before averaging. The other exit reverses link signs and gives the same marginals. Independent polarization patterns multiply their generating polynomials, since the transformation acts separately on both and their observed counts add.

Write $[ijk]$ for the polynomial of one polarization with occupations $i,j,k$. A product of two brackets uses **different** polarizations. For example,

$$[110]=AB+X^2,\qquad [100][010]=AB.$$

The first exchange term can thus be isolated as a signed difference. All negative coefficients below will be moved to the second physical source. We never need a state with a negative mixture probability.

## Build a zero out of measurable polynomials

Because $B-1=X+Y$, the [same identity](parityfour-proof.md) now uses a pulse in the middle time alone,

$$0=(B-1)^4-2(B-1)^2(X^2+Y^2)+X^4+Y^4-2X^2Y^2.$$

Express each term as a signed list of allowed preparations. $B^j$ means $j$ photons in time 2. For $0\le j\le2$,

$$X^2 B^j=[110] B^j-[100] B^{j+1}.$$

Here the powers of $B$ in each product use the other polarization. Reversing time gives the $Y$ version. Double exchanges give

$$X^4=[220]-2[210][010]+[200][020],$$

since $[220]=A^2B^2+4ABX^2+X^4$ and $[210]=A^2B+2AX^2$. Use the reflected pattern for $Y^4$. Finally,

$$-2X^2Y^2=-2[110][011]+[120][001]+[100][021].$$

Expanding cancels $AB^2C$, $BCX^2$ and $ABY^2$. These identities follow directly from the symmetric permutation sum and use no entangled label preparation. The result is a polynomial identity for **four independent variables**. It matches every event, including simultaneous arrivals, the earliest-bin flag and the empty record. Time-dependent independent loss common to the polarizations replaces $z_j$ by $1-\eta_j+\eta_j z_j$ and preserves equality. Every further processing based only on these counts preserves equality too.

## Two physical sources

Group the positive and negative coefficients separately, each totaling 30. The [explicit patterns](fullclock-input.csv) have incident number probabilities at 0 through 4 given by

$$p_A=(1,0,10,8,11)/30,\qquad p_B=(0,4,4,12,10)/30.$$

The difference in their incident generating functions is $(1-z)^4/30$. Thus the first three factorial moments agree while the fourth differs. The equalities require neither phase knowledge at preparation nor postselection. Because both exits measured on a single pulse count its whole input, independently detecting each quantum with efficiency $\eta$ changes this difference to $\eta^4(1-z)^4/30$. In particular the difference B minus A for a single registered count is $4\eta^4/30$.

## Which premise mattered?

Through three, [48P](paritytime-proof.md) and [48Q](parityfour-proof.md) already recover incoming number weights from the odd and even totals with four masks for arbitrary labels. With a single internal state, independent masks dephase each time occupation and a triangular inverse works for any known finite cap. Two polarizations leave multiple input configurations in one time occupation. Time dephasing does not remove the distinction between them. The all-early coefficients still give the same diagonal factor for each possible hidden configuration, but contributions at later times can depend on hidden exchange. The diagonal alone no longer allows elimination. The explicit example refutes the extension.

This refutes sufficiency of photon counts at individual times. It does not refute reconstruction from the full complex field state of a port. A choice to mix different output times coherently before measuring would be a new measurement.
