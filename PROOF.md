# Recovering vacuum near-horizon data from a fixed metric

**PC-3458 · Claim: partial result.** We determine all smooth vacuum data over
one prescribed compact degenerate horizon section, with zero cosmological
constant and no rotational symmetry hypothesis. We do not classify the
possible section metrics or decide which data extend to regular stationary
asymptotically flat exteriors. Transverse data, nondegenerate horizons and
balance between multiple components are separate questions.

## Fixed-metric theorem

Let $(H^n,g)$ be smooth, connected and closed, $n=D-2\ge3$.
Use $\Delta=\mathrm{div}\nabla$, scalar curvature $R$, averaged symmetrization,
and the equations for a real one-form $h$ and a function $F$:

$$\mathrm{Ric}=\tfrac12 h\otimes h-\nabla_{(a}h_{b)},\qquad
F=\tfrac12(|h|^2-\mathrm{div}\,h^\sharp).$$

For this **fixed** metric the number of smooth pairs $(h,F)$ is zero, one or
two, before dividing by isometries. A Ricci-flat metric gives exactly $(0,0)$.
For every other metric, failure of either test below gives zero pairs;
passing both gives exactly two.

1. Set $c=4/9$, $L=-\Delta+cR$. For a nontrivial solution the lowest ordinary
   eigenvalue of $L$ must be positive. If positive, solve the metric-only equation
   $$Lu=c u^{-1/2},\quad u>0,\qquad \Gamma=u^{3/2}.$$
   There is exactly one such $u$.
2. Form
   $$Q=2\Gamma^2\mathrm{Ric}-2\Gamma\nabla^2\Gamma+d\Gamma\otimes d\Gamma.$$
   The remaining necessary and sufficient test is that $Q=K^\flat\otimes K^\flat$
   for a nonzero global Killing field in the **center of the Killing algebra**.
   Pointwise rank one off a zero set alone is not this test.
3. The two forms and common potential are
   $$h_\pm=(\pm K^\flat-d\Gamma)/\Gamma,\qquad F=(|K|^2-\Gamma)/\Gamma^2.$$
   Thus a centerless Killing algebra obstructs every nontrivial solution.

The test is finite dimensional after the scalar solve: for a basis $Z_i$ of
the center, minimize $\int|Q-(\sum a_i Z_i)^\flat\otimes(\sum a_i Z_i)^\flat|^2$
over real constant coefficients. Its quartic part is strictly positive on the
coefficient unit sphere by linear independence, so a minimum exists. Zero
minimum gives equality everywhere by continuity; require a nonzero root.
An empty basis fails the test. This reduction presupposes the scalar solution
and the Killing algebra, not a finite algorithm for arbitrary input metrics.

## Contribution and prior results

The step here is to fix the scale by $A=-1$ and select the unique nontrivial
power and coupling that eliminate both $h$ and $K$ from the traced equation.
The resulting positive solution determines the normalized $\Gamma$ from $g$
alone, even for variable curvature. Its invariance forces the Killing square
root into the center of $\mathfrak{iso}(H,g)$ and gives the global count.

The following references use arXiv identifiers.

- Dunajski–Lucietti (2306.17512v2), Theorem 1.1, (5)–(6), Lemma 2.2,
  Theorem 2.3, Remark 2.6, Proposition 2.8 and (23), supply the substitution,
  expanded Ricci tensor, positive divergence-gauge function unique up to
  scale **given $(g,h)$**, Killing field, $K(\Gamma)=0$ and negative constant
  in the nonexact vacuum case. These are inputs, not the metric-only conclusion.
- Kamiński–Lewandowski (2406.20068v1), Theorem 2, Propositions 1–2 and
  (40)–(43), treat rigidity for general cosmological constant with a
  data-dependent operator; their (43) uses twice the constant here.
  Colling (2512.10200v2), Theorems 1–2 and (3.10), treats rigidity and
  enhancement under a null energy condition. Kamiński–Szereszewski
  (2608.30759v1), Theorem 1, Lemma 1 and Propositions 1–2, discuss null
  convergence, the divergence-free gauge and invariance. A symmetry preserving
  given data does not imply that every connected metric isometry preserves them.
- Colling–Dunajski (2504.18475), Theorem 1.1 and (2.6), use a field-dependent
  drift. Appendix B asks a fixed-metric question via a two-dimensional system
  for the field and its curl. He–Petersen–Wylie (1010.5488; 1110.2456) study
  the gradient/Hessian problem, including uniqueness up to scale of warping
  functions on compact bases. Here $h$ need not be a gradient. For constant
  scalar curvature, Cochran (2404.17090, Theorem 1.1) already gives Killing
  $h^\sharp$, so $h\otimes h=2\mathrm{Ric}$ in that sector.
- Kunduri–Lucietti (0806.2051, Appendix C; 1306.2517, Theorems 4.1, 4.4–4.5)
  give examples and classifications under additional hypotheses. The biaxial
  minimal-supergravity problem of Alaee–Khuri–Kunduri (1812.08285, Theorem 2.1)
  prescribes topology and charges rather than a smooth metric. For exterior
  classification see Hollands–Ishibashi (1206.1164). Hollands (1110.5814,
  Theorem 1, (1.11)–(1.12)) gives $A_{\rm area}\ge8\pi\sqrt{|J_+J_-|}$
  under the stated stability and torus hypotheses, using the collapsing
  circle vectors. The constant $A$ below is not an area.

## Proof

If $h=df$, put $w=e^{-f/2}$. Then $\mathrm{Ric}=2w^{-1}\nabla^2w$.
Taking divergence and using $\mathrm{div}\,\mathrm{Ric}=dR/2$ and
$\mathrm{div}\,\nabla^2w=d\Delta w+\mathrm{Ric}(\nabla w,\cdot)$ yields
$d(w\Delta w+|dw|^2)=0$. Thus $\Delta(w^2)$ is constant, hence zero by
integration, and $w$ is constant. Conversely if $\mathrm{Ric}=0$, the integrated
trace gives $\int|h|^2=0$. This settles the trivial branch.

**Spectral positivity is prior to the reduction.** For $h\not\equiv0$,
the trace and integration by parts give the square completion of
Bahuaud–Gunasekaran–Kunduri–Woolgar (arXiv:2208.02962, Appendix A, (A.1)),
written here with variable coupling:

$$\int_H(|dv|^2+cRv^2)=\int_H\left(|dv+cvh|^2+c(\tfrac12-c)|h|^2v^2\right).$$

For every $0<c<1/2$, including $4/9$, the second term integrates to a
strictly positive number on the positive first eigenfunction. Thus ordinary
spectral positivity needs no Dunajski–Lucietti input.

**Normalization.** In the nonexact case apply Dunajski–Lucietti as cited above, with $X=h^\sharp$ and
$\lambda=0$. There exist $\Gamma>0$ and a Killing field $K$ with
$K^\flat=\Gamma h+d\Gamma$, $K(\Gamma)=0$, and
$A=(\Delta\Gamma-|K|^2/\Gamma)/2$ a negative constant. Both $K$ and $\Gamma$
scale by the same positive factor, scaling $A$ by that factor. Fix $A=-1$.
Indeed $2A\operatorname{Vol}(H)=-\int_H |K|^2/\Gamma<0$ since a vanishing
field would make $h=-d\log\Gamma$. The unique scale factor is $-1/A$.

**Orientability.** For nonorientable $H$, apply the cited theorem on the
connected orientation double cover. Exactness upstairs would descend by
averaging a primitive over the deck group. The deck involution preserves the
lifted data and hence the positive gauge function normalized to integral one,
by uniqueness. The defining formula then makes $K$ invariant too. Both descend
and can be rescaled as above. This uses no descent assumption on general
Killing fields.

**Elimination.** Write $p=d\Gamma$, $k=\pm K^\flat$ and let $\odot$ denote
averaged tensor product. For $h=(k-p)/\Gamma$ the symmetric derivative is
$-\nabla^2\Gamma/\Gamma-p\odot(k-p)/\Gamma^2$ by Killing. Thus the mixed
terms cancel, giving the cited expansion and the normalized norm identity:

$$\mathrm{Ric}=\frac{\nabla^2\Gamma}{\Gamma}+
\frac{K^\flat\otimes K^\flat-d\Gamma\otimes d\Gamma}{2\Gamma^2},\qquad
|K|^2=\Gamma(\Delta\Gamma+2).$$

Tracing and eliminating the norm gives
$$R=\frac{3\Delta\Gamma}{2\Gamma}-\frac{|d\Gamma|^2}{2\Gamma^2}+\frac1\Gamma.$$
For $u=\Gamma^\alpha$, the chain rule gives

$$\frac{(-\Delta+cR)u}{u}=\left(\frac{3c}{2}-\alpha\right)\frac{\Delta\Gamma}{\Gamma}
-\left(\alpha(\alpha-1)+\frac c2\right)\frac{|d\Gamma|^2}{\Gamma^2}+\frac c\Gamma.$$

Cancellation requires $c=2\alpha/3$ and $\alpha(\alpha-2/3)=0$.
Discarding the tautology $(0,0)$ leaves only $(\alpha,c)=(2/3,4/9)$
within this power ansatz. Hence

$$\left(-\Delta+\tfrac49 R\right)u=\tfrac49 u^{-1/2}.$$

**Scalar solvability.** The standard ground-state transform now yields a
specific metric-determined weight.
In fact for every smooth real test function $v$, integration by parts against
$v^2/u$ yields the **sharp weighted spectral identity**

$$\int_H (|dv|^2+cRv^2)-c\int_H\frac{v^2}{\Gamma}
=\int_H u^2|d(v/u)|^2.$$

All measures are Riemannian. Equality in the resulting inequality holds exactly
for multiples of $u$ by connectedness. Hence the weighted first eigenvalue with
weight $1/\Gamma$ is exactly $4/9$, and the ordinary first eigenvalue is at
least $c/\max\Gamma>0$. This is not a bound independent of normalization.

For uniqueness let $u_1,u_2$ be positive solutions. Pairing their difference
with its image under $L$ gives at most zero since $s^{-1/2}$ decreases, whereas
positive first eigenvalue gives strict positivity unless they coincide.
For existence when $\lambda_1>0$, take the positive smooth first eigenfunction
$\phi$ (compact connected scalar elliptic ground-state theorem). Small and large
positive multiples $a\phi,b\phi$ are sub- and supersolutions because
$\lambda_1(t\phi)^{3/2}$ lies uniformly below or above $c$, respectively.
For clarity, choose $B$ so $cR+B>0$ and $s\mapsto cs^{-1/2}+Bs$ increases on
$[a\min\phi,b\max\phi]$. Starting at $a\phi$, iterate
$(L+B)u_{j+1}=cu_j^{-1/2}+Bu_j$. The positive zeroth-order term gives
invertibility and comparison, hence monotone increase bounded by $b\phi$.
Uniform boundedness of the iterates and right sides gives elliptic $W^{2,p}$ bounds
for any finite $p>n$; compactness in $C^1$ and monotonicity give a limit solving
the equation weakly, smooth by elliptic bootstrapping since it stays positive.

**Global sign and centrality.** Pullback by any isometry preserves the scalar
equation. Consequently $\Gamma$ and $Q$ are invariant under every isometry. Two Killing
square roots agree up to sign on a neighborhood of any point with $Q\ne0$:
pointwise the sign is discrete and locally continuous there. Their signed
difference vanishes globally, since a Killing field with zero value and first
derivative at a point vanishes along all issuing geodesics by Jacobi uniqueness,
and the compact connected manifold is complete. The identity component of the
isometry group therefore fixes $K$ by continuity. Differentiating yields
$[Y,K]=0$ for every Killing field $Y$. No connectivity of the complement of
the zero set is needed. Disconnected isometries may exchange signs.

Conversely a Killing square root gives the tensor equation above; expanding
$h_\pm$ recovers the original Ricci equation for either sign. Its flow preserves
$\Gamma$ by uniqueness of the scalar solve. Tracing the tensor equation and
using the scalar equation gives $|K|^2=\Gamma(\Delta\Gamma+2)$, since the
chain rule recovers the same scalar curvature expression in reverse.
In particular $K\equiv0$ would give $\Delta\Gamma=-2$, impossible on $H$.
Using $K(\Gamma)=0$ and $\mathrm{div}\,K=0$ now gives

$$|h_\pm|^2=\frac{|K|^2+|d\Gamma|^2}{\Gamma^2},\qquad
\mathrm{div}\,h_\pm^\sharp=-\frac{\Delta\Gamma}{\Gamma}+\frac{|d\Gamma|^2}{\Gamma^2}.$$

Thus $F=(|K|^2+\Gamma\Delta\Gamma)/(2\Gamma^2)=(|K|^2-\Gamma)/\Gamma^2$. The forms
are distinct. This proves necessity, sufficiency and the exact count.

## Sharpness and verification

Take $H=S^2\times T^{n-2}$ with a flat product torus and
$$g=\frac{1+x^2}{1-x^2}dx^2+\frac{4(1-x^2)}{1+x^2}d\varphi^2+g_T,
\quad \Gamma=1+x^2,\quad K=\partial_\varphi.$$
Here $x=\cos\theta$, $\varphi$ has period $2\pi$. The two spherical coefficients
in the basis $d\theta,\sin\theta\,d\varphi$ are $1+x^2$ and $4/(1+x^2)$;
their difference is a smooth multiple of $\sin^2\theta$, proving smoothness
at both axes by comparison with the round metric and $dx^2$. The rotational
field and $d\Gamma$ extend smoothly. This is the Kerr section of 2306.17512
eq. (2) at unit scale with the auxiliary pair doubled, times flat directions.
Writing $P=(1-x^2)/(1+x^2)$, the spherical Gaussian curvature is $-P''/2$,
the Hessian entries of $\Gamma$ are $2+xP'/P,4xPP'$ and the mixed entry is zero.
Substitution gives $Q=16P^2d\varphi^2$ and $(2xP)'=4P/\Gamma-2$.
All additional components vanish by the flat product. Both branches occur in
every stated dimension, but reflection of $\varphi$ exchanges them. This is
**not** two inequivalent exteriors or a claim of asymptotically flat realization.

`certify_bh5d.py` computes Christoffel symbols directly. Independently, `verify_nhg_families.py` uses flat torus orbits $Udx^2+G_{ij}d\phi^i d\phi^j$, $S=G^{-1}G'/2$, $d=U'/(2U)$. Gauss–Codazzi gives $R_{xx}=-(\mathrm{tr}S)'+d\,\mathrm{tr}S-\mathrm{tr}(S^2)$ and $2U\,\mathrm{Ric}_{orb}=-G''+(d-\mathrm{tr}S)G'+2G'S$; mixed terms vanish. The one-form check uses a coordinate Lie derivative and volume divergence. All residuals are symbolic, not samples.

**Myers–Perry:** Kunduri–Lucietti 0806.2051, Appendix C (207)–(211), zero cosmological coupling. Take $x=\sin^2\theta$, $a=1,b=t^2,t>0$ by scale and angle reflections, $r_+=t$, $W=(1+b)(1-x+bx)$, $z=(x,b(1-x))^T$. Then

$$U=W/[4x(1-x)],\quad G=(1+b)\operatorname{diag}(z)+(1+b)^2zz^T/W,\quad \Gamma=W/4,\quad K=(t\partial_\phi+t^{-1}\partial_\psi)/2.$$

The last two use rescaling by $(1+b)^2/4$ of (211). Both spins are nonzero. This includes unequal spins with nonconstant Γ and an off-diagonal orbit metric, not a product. The determinant is $b(1+b)^4/4$; the script checks both polar slopes and vanishing mixing. Coefficients are analytic in squared polar radius after removing the radial coordinate pole, with different primitive $2\pi$ circles collapsing at opposite ends: smooth $S^3$. Simultaneous angle reversal exchanges branches.

**Round unit S³:** $R=6$, constants minimize the ordinary Rayleigh quotient because $-\Delta\ge0$, giving $8/3$. The script computes rank six for the stacked commutators of the six rotation generators in $\mathfrak{so}(4)$. Thus zero center, despite positive spectrum. Independently $\Gamma=1/6$ gives $Q=g/9$ of rank three. Flat tori realize the one-pair case.

