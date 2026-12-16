# PC-3458 · Development timeline

Model: GPT-6 series (xhigh)

## 2026-12-16 19:22:31 – 19:26:00 UTC

Screened the 2024–2026 gr-qc and math.DG listings for classification,
near-horizon geometry, rigidity and quasi-Einstein equations. Compared
arXiv:1306.2517, 1812.08285, 1110.5814, 2306.17512, 2406.20068,
2512.10200 and 2608.30759. Checked the direction of Hollands' bound:
$A\ge8\pi\sqrt{|J_+J_-|}$ under its hypotheses. Equality examples made a
universal strict strengthening unsuitable. Separated symmetry-reduced
exterior uniqueness from the intrinsic question: what remains free once
the section metric is given?

## 2026-12-16 19:26:00 – 19:28:30 UTC

Fixed the negative auxiliary constant at $-1$. The trace alone still
contained two derivatives of the unknown scale. Tested a general power
$\Gamma^\alpha$ against $-\Delta+cR$ and cancelled the Laplacian and
gradient-square coefficients separately. The only nontrivial pair was
$(\alpha,c)=(2/3,4/9)$, eliminating $h$ and $K$:

$$(-\Delta+\tfrac49R)u=\tfrac49 u^{-1/2},\qquad u=\Gamma^{2/3}.$$

Used the weighted square identity and monotonicity for uniqueness. For
existence with positive first eigenvalue, bounded shifted monotone iteration
between eigenfunction multiples and passed to the limit by $W^{2,p}$
regularity. Uniqueness made $\Gamma$ and $Q$ isometry invariant. Local sign
agreement of Killing roots extended by Jacobi uniqueness through zeros,
forcing centrality in $\mathfrak{iso}(H,g)$. Reversed the tensor calculation
and recovered the common potential, completing the zero, one or two count.

## 2026-12-16 19:28:30 – 19:30:47 UTC

Checked the scalar reduction and square identity symbolically in
`certify_bh5d.py`. Computed curvature in coordinates for Kerr times a circle
and tested both signs against the original equations, including the potential.

## 2026-12-16 19:31:47 – 19:37:51 UTC

An independent verification pass compared arXiv:2306.17512v2, 2406.20068v1,
2512.10200v2, 2608.30759v1, 2208.02962, 2504.18475 and 1110.2456.
Distinguished positivity by square completion and uniqueness for supplied
data from recovery using the metric alone. Verified descent on the orientation
double cover by gauge uniqueness. In `verify_nhg_families.py`, used orbit
curvature instead of Christoffel sums to test the full two-spin extremal
five-dimensional Myers–Perry family on $S^3$, including unequal spins,
and the Kerr product. On the round unit sphere the positive first eigenvalue
$8/3$ coexists with a zero-dimensional center and rank-three $Q$.

## 2026-12-16 19:38:30 – 2026-12-16 19:43:17 UTC

Refined attribution for the tensor expansion, constant, square completion
and gradient comparisons. Matched the submission fields, reproduced both
outputs byte for byte in an isolated clean directory and verified checksums.
