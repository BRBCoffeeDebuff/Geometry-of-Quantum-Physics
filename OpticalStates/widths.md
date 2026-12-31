# 41X · How many ways must the chamber ring?

[One resonator](polescan.md) gave us a two-dimensional picture of a pulse. Can we keep just a few rows? Each row shows how much is inside at one deadline as we change the pitch. Different rows let the chamber ring for different lengths of time.

**Two rows per independent shape suffice in exact arithmetic.** If each candidate source uses at most $r$ independent shapes, use $2r$ equally spaced decay rates. There is no need to know the shapes. With even one fewer row, however we choose it and the others, two perfectly distinguishable sources can give identical readings. Even the entire bare time histogram need not help.

![Three scans of two sources coincide at every pitch. A fourth produces less separation than the systematic error.](widths.png)

## The smallest mixed example

A source can alternate between two independent shapes. Another source can alternate between two others. The [recipe](widths-proof.md) arranges that the two sets are orthogonal. A receiver built to test membership in the first set would distinguish the sources perfectly. The chamber at decay rates .2, .4 and .6 cannot tell them apart, however precisely we tune the pitch.

At rate .8 and pitch 1.5 the exact probabilities finally separate. They predict **3.08 versus 2.70 stored excitations per thousand launches** on average. Our planned accuracy was one per thousand on each probability. This comparison fails that practical test. More launches cannot remove the calibration ambiguity.

A row here contains a continuum of ideal pitch readings. The theorem gives the minimum number of decay settings for this design problem. It gives no finite number of trials that could recreate the rows. It also assumes that both sources obey the bound on independent shapes.

[Proof](widths-proof.md) · [Test and rejected comparison](widths-check.md) · [Prior work](widths-protocol.md) · [Index](README.md)
