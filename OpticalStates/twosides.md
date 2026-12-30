# 43X · What lives on either side of a sphere of states?

[Guide](README.md) · [Literature and design](twosides-protocol.md) · [Calculation](twosides-proof.md) · [Checks](twosides-check.md)

Imagine a hollow globe. At each point write down three numbers describing the outgoing polarization for that input. Find two smooth fields, one inside and one outside, whose **difference across the surface** gives those three numbers. Make the sum of their squared slopes as small as possible. The outer field must fade away far from the globe.

That minimum equals what we found by scanning the phase controls in [every input basis](raycost.md). It also equals a weighted average of how different two outputs look, with close input pairs receiving more weight. The surface operator was already known in electrostatics. The connection here is to a specific optical comparison.

## One calculation you can do by hand

For the unchanged globe, an interior field rising in proportion to radius costs one if it reaches full strength at the surface. A field fading outside as the inverse square of radius costs two at full strength. Let the inside carry a fraction $a$ and the outside carry the opposite of the remaining fraction. The total is

$$
 a^2+2(1-a)^2=3(a-2/3)^2+2/3.
$$

At the least cost the interior reaches $2/3$ and the exterior starts at $-1/3$. The jump is one. Both slopes agree there.

![An interior and exterior field sharing a unit jump, and the cost lost by removing short chords](twosides.png)

This is a useful kind of mathematical holography. Knowing the boundary determines a whole family of harmonic fields. They live in a space of **settings**. No light is required to travel through that globe. The profiles do not establish a physical exterior, a new clock or any connection to gravity.

## The experimental catch

The large weight on close pairs causes a problem. Rare differences have an enormous influence. Even an ideal independent binary comparison gives infinite variance for the naive full average. Discard all input chords shorter than the radius and the comparison becomes well behaved. But for the two example devices, the contrast falls to 1.19 percentage points. Compare 47,000 fresh pairs in that test with 49 at the single specially chosen pair in [43W](raycost-check.md), at the same fractional error allowance. These test different consequences. Neither proves global optimality.

There is another problem of principle. We are using a conventional comparison between two output states. Could we work directly with a table of yes and no frequencies instead?
