# 69Q · What two turns around the sky mean

[Index](README.md) · [Prior work and test design](skyturn-protocol.md) · [Program](skyturn.py) · [Data](skyturn-data.csv) · [Latitudes](skyturn-latitude.csv) · [Flux](skyturn-flux.csv) · [Impulse](skyturn-scale.csv) · [Trials](skyturn-trials.csv) · [Replay](README.md#replay)

**The wave remembers an area.** Draw an arrow on a globe and slide it without twisting it. Start at the north pole, walk to the equator, walk a quarter of the way around it and go back up a different meridian. The arrow comes back turned by a right angle. For the globe use all the directions in which a beam could travel. The arrow now lies in the plane transverse to the beam.

With circular polarization that quarter-turn becomes a quarter-cycle phase shift. Compare with a second arm that accumulated the same ordinary propagation phase. The interference fringe moves. Double the wave amplitude and the fringe shifts by exactly the same amount. An ideal absorber takes up **four times** the angular momentum.

![Sweeping the bounding circle from pole to pole gives two turns in opposite senses. Absorbed angular momentum varies continuously with amplitude](skyturn.png)

This is [established optical geometry](skyturn-protocol.md). We keep the picture and retire the proposed deduction of an indivisible amount from the two turns.

## Why an area becomes phase

At direction $\mathbf n$ choose a right-handed orthonormal frame $(e_\theta,e_\phi,\mathbf n)$. With time dependence $e^{-i\omega t}$, take circular unit vector
$$
u_h=(e_\theta+i h e_\phi)/\sqrt2,\qquad h=\pm1.
$$
Then $i\mathbf n\times u_h=h u_h$ and a real active turn by angle $\beta$ about the beam sends $u_h$ to $e^{-ih\beta}u_h$. This identity holds for a circular state. Turning a linearly polarized beam generally changes polarization. The quarter-cycle operation on the quadratures of any wave remains a separate notion.

Assume ideal parallel transport without helicity mixing. For $e^{i\gamma}u_h$ to have zero longitudinal derivative **along its own complex line**, require $d\gamma=i u_h^\dagger du_h$. Away from the poles,
$$
A=i u_h^\dagger du_h=h\cos\theta\,d\phi,\qquad
F=dA=-h\sin\theta\,d\theta\wedge d\phi .
$$
A change of local frame $u_h\to e^{if}u_h$ shifts A by $-df$. The phase around a loop is $-h$ times its oriented solid angle modulo $2\pi$. Around the octant it is $-h\pi/2$. On the whole sphere $\int F/(2\pi)=-2h$. One can see the integer directly. Use frames $e^{ih\phi}u_h$ at the north and $e^{-ih\phi}u_h$ at the south. Their relative phase makes two turns on the overlap. No single continuous choice of phase works everywhere. The full sphere gives a final phase factor of one. One measures the integer by following the phase continuously or combining small loops.

The usual one-photon calculation uses the same rotation of helicity polarization. This direction sphere differs from the sphere of polarization states at fixed direction. Substituting the familiar half-solid-angle formula for the latter would halve the predicted phase here.

## Why this does not calibrate action

For an ideal paraxial monochromatic mode without orbital angular momentum, the spin along the beam divided by energy is $h/\omega$. For example the spin numerator in complex field units is proportional to $\operatorname{Im}(\mathbf E^*\times\mathbf E)\cdot\mathbf n$, equal to $h|a|^2$ for $\mathbf E=a u_h$. Energy is proportional to $|a|^2$ in the same normalization, with the extra inverse frequency in spin. For pulse energy U in the narrowband limit, full absorption transfers $hU/\omega$ and complete handedness reversal at unchanged energy transfers $2hU/\omega$ to the optic. These are angular impulses. Optical torque uses power in place of U.

Changing a changes neither A nor F. The classical scale $U/\omega$ ranges continuously. Quantum theory supplies $U=\hbar\omega$ for one excitation above vacuum and hence spin $h\hbar$. Taking this value as an input or normalizing a mechanical curvature in units of a postulated action would import the desired scale. A classical wave and a one-quantum excitation can agree on every direction-loop phase while differing in their mechanical and counting statistics.

## Checks

* [Octant](skyturn-data.csv). Rotate a three-vector by the minimal spatial rotation on each arc. Independently multiply normalized overlaps $\langle u_{\rm next}|u_{\rm current}\rangle$ in randomly phased local frames. Different gauges cancel, including at the pole. Reversing either orientation changes the sign. The wrong sign gives a complex amplitude error of 2.
* [Latitude](skyturn-latitude.csv) polygons of 8 to 512 sides converge to the smooth-loop phases. Maximum complex error at 512 sides is below .000030. [Plaquette sums](skyturn-flux.csv) give the integer to $10^{-9}$, while direct midpoint integration has bias .0008035 or less at 32 polar steps. [Mechanical scaling](skyturn-scale.csv) uses six amplitudes. Seed 69017.
* For one [proposed phase check](skyturn-trials.csv), set an equal-arm analyzer dark for the positive-helicity octant phase. Zero additional phase gives half the intensity there. Ordinary single-excitation detection gives the same probability. Use 160 fresh trials, reject zero phase at 30 or fewer dark-port or missing reports. Calibrate the relative dynamical phase, helicity purity, visibility, losses and analyzer separately. At .02 absolute bias the null risk is $1.20\times10^{-14}$ or less. For .03 alternative failure plus adverse bias the miss risk is $9.10\times10^{-11}$ or less. Exact binomial tails, 50,000 simulated batches per case, five standard errors for the mean. Reversal checks are controls. Uncontrolled path phase can imitate the effect.

**Decision.** Topology fixes a dimensionless twist of the polarization line. The next useful question is what this forces in a receiver that must work for *every* direction. A coherent response to just one fixed output would have to assign an amplitude to the polarization line everywhere.
