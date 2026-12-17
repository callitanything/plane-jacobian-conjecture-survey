# Independent formal primitives at finite exceptional values

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

For complex polynomials $P,H$ with $\deg P\ge2$ and finitely many affine critical points of $P$, polynomial solvability of $J(P,R)=H$ is equivalent to independent formal solvability at finitely many affine critical points and selected points at infinity. No matching of local constants is required, even for a disconnected special fiber. The differences between principal parts at infinity also give a second test for the denominator measured by [one relative integral](paths.md#algebraicity-and-finite-poles).

There are three useful precedents. [Neumann and Norbury, Theorem 1.4](#nnvan), decompose the homology of a general fiber into kernels associated to exceptional values. [Siersma and Tibăr](#stmon) explain localization at affine points and at infinity for isolated singularities. [Bonnet, Theorem 1.2 and the description following it](exactness.md#bonnetcurve), relates the kernel of the period map on a **fixed** reduced affine curve to formal local classes. For the module in a family, compare [Dimca and Saito, Theorems 0.3 and 0.5](exactness.md#dsgm). The test below uses local equations in the parameter as well as the curve coordinates.

## The rings to test

Let $P,H\in\mathbb C[x,y]$, $d=\deg P\ge2$, $D=J(P,-)$ and $C_t=\lbrace P=t\rbrace$. Assume that $P$ has only finitely many affine critical points. In [general coordinates](paths.md#choosing-the-endpoints) take $P$ monic of degree $d$ in $y$, using a diagonal change of determinant one to normalize the leading coefficient. Write

$$
\Delta(x,t)=\mathop{\mathrm{disc}}\nolimits_y(P(x,y)-t)
=\sum_{j=0}^l\Delta_j(t)x^j,\qquad \Delta_l\ne0 .
$$

Take $\Sigma$ to consist of the affine critical values, the zeros of $\Delta_l$ and the parameters where $\Delta$ has a multiple root in $x$. This is a finite set. Away from it the finite branch values move without collision and without escaping to infinity. Local isotopies of the line carrying these values identify the covers off the branch points. Filling in the simple ramification gives a topologically locally trivial family.

At $a\in\Sigma$ put $T=t-a$. At each affine critical point $(x_0,y_0)$ above $a$ ask for

$$
DR=H,\qquad R\in\mathbb C[\negthinspace[x-x_0,y-y_0]\negthinspace] .
\qquad\text{(1154)}
$$

At infinity put $z=1/x$, $w=y/x$, and

$$
G=z^d(P(1/z,w/z)-a-T),\qquad U=z^{d-3} H(1/z,w/z).
\qquad\text{(1152)}
$$

Every point at infinity occurs in this chart. At a root $b$ of $P_d(1,w)$, form the monic factor $G_b$ consisting of the roots near $b$. Its coefficients are holomorphic by the contour formulas for power sums. Write

$$
\mathop{\mathrm{disc}}\nolimits_w G_b=z^{m_b}u_b(z,T),\qquad u_b(0,T)\not\equiv0.
\qquad\text{(1153)}
$$

Different factors have unit resultants, and the discriminant of $G$ is $z^{d(d-1)}\Delta(1/z,a+T)$. Thus it is enough to select the points with $u_b(0,0)=0$. These are precisely the groups of sheets with moving branch values tending to $z=0$. There can only be such points if $\Delta_l(a)=0$.

At each selected point ask for

$$
\begin{aligned}
\mathcal A_{a,b}&=\big(\mathbb C[\negthinspace[z,w-b,T]\negthinspace]/(G)\big)[1/z],\\
V_G R&=U,\qquad V_G=G_w\partial_z-G_z\partial_w,\quad R\in\mathcal A_{a,b}.
\end{aligned}
\qquad\text{(1155)}
$$

Complete **before** inverting $z$. A solution has a finite bound on the order of the pole in $z$. Negative powers of $T$ have not been allowed.

**[Q0081](../../cases/Q0081.md), Theorem 413.** The independent conditions (1154) and (1155) are necessary and sufficient for a polynomial solution of $DQ=H$. To characterize rational solvability instead, allow $1/T$ at the selected points at infinity, keeping the affine test unchanged. Given a rational solution, let $k_{a,b}$ be the least nonnegative integer $k$ for which (1155) is solvable with right side $T^k U$ in $\mathcal A_{a,b}$. Then

$$
\lbrace A\in\mathbb C[t]:A(P)H\in D\mathbb C[x,y]\rbrace
=\left(\prod_{a\in\Sigma}(t-a)^{\max_b k_{a,b}}\right),
\qquad\text{(1156)}
$$

with empty maximum zero. The test involves finitely many **points**. Formal solvability at one point is still a condition on infinitely many coefficients.

## Which cycles matter?

Take a small closed disc $B_a$ at each exceptional value, put $Y_a=P^{-1}(B_a)$ and take $t$ on its boundary. Transport back to a common general fiber along a tree of paths. Then

$$
W_a=\ker(H_1(C_t,\mathbb Z)\to H_1(Y_a,\mathbb Z)),\qquad
H_1(C_\ast,\mathbb Z)=\bigoplus_{a\in\Sigma} W_a .
\qquad\text{(1157)}
$$

This is the homological statement in [Neumann and Norbury](#nnvan). It need not identify each kernel with the image of one minus monodromy. For a direct argument, retract the plane of values to the discs and tree and lift outside the discs by local triviality. Apply Mayer–Vietoris to the inverse images of the tree and discs with collars. Since the source plane is contractible, the sum of the first homologies of the attaching fibers maps isomorphically to the sum of those of $C_\ast$ and the $Y_a$. Take the kernel of projection onto the terms for $Y_a$.

**Lemma 414.** Each $W_a$ is contained in the sum of the images of first homology from the small neighborhoods of the affine critical points and from the selected outer pieces $0<|z|\le\delta$, $w$ near $b$, of the nearby curve.

Indeed split the $x$-line into small closed discs around the roots of $\Delta(x,a)$, a neighborhood of infinity and the remaining compact region. Fix the radii first and then shrink $B_a$. Above the compact region and the collars the map $(x,P)$ is a finite unramified cover of a product, so relative homology for the pair $(Y_a,C_t)$ there vanishes. The relative second homology splits by Mayer–Vietoris over the remaining pieces. Separate the sheets near each root at the center of a finite disc and near each $b$ at infinity. A finite piece free of critical points gives a proper submersion, also on its boundary. An unselected piece at infinity gives an unramified cover of a punctured disc times $B_a$. Both contribute zero. Take the boundary map from relative second homology, whose image is $W_a$.

## Why a formal solution kills an analytic period

**Lemma 415.** On each of the pieces in Lemma 414 a formal solution as specified, without $1/T$, kills all periods for small nonzero $T$. At infinity an integral between two sections on $|z|=\delta$ in the same connected piece is bounded as $T\to0$. Here the sections have constant $z$ and extend across $T=0$.

For the affine case take $z=x-x_0,w=y-y_0,b=0$, $G=P-a-T$ in the translated coordinates and $U=-H$. In both charts $V_G$ preserves $G,T$, and along a fiber

$$
\omega_H=-H\thinspace dx/P_y=U\thinspace dz/G_w,\qquad dR=(V_G R)\thinspace dz/G_w .
\qquad\text{(1159)}
$$

Use the full $G$ in the derivative even when working on one factor.

**Truncation.** Fix $m\ge0$ clearing both $z$-poles of $R,U$, with $m=0$ in the affine chart. The local ring before localization is free over $\mathbb C[\negthinspace[z,T]\negthinspace]$ by Weierstrass division, with basis the powers of $w-b$ below the degree of the local monic factor. Truncate the coefficients of $z^m R$ through order $N$ in $(z,T)$, then divide by $z^m$ to obtain $R_N$. Differentiation lowers this order by at most one after allowing one extra power of $z$ for the denominator. Thus on $G=0$

$$
|U-V_G R_N|\le C_N |z|^{-m-1}(|z|+|T|)^N .
\qquad\text{(1160)}
$$

Indeed the analytic remainder of $z^{m+1}(U-V_G R_N)$ upon division by the factor has vanishing terms below order $N$. All these remainders are defined on a common small polydisc by monic polynomial division. No convergence of $R$ is needed.

**Small loops.** After $T=\sigma^e$ the nearby branch values in the $z$-disc are holomorphic functions $\beta_i(\sigma)$ vanishing at zero. This follows by killing the finite permutation on the punctured disc and using boundedness. Include $0$ itself and discard duplicates. Cover a full turn by finitely many narrow sectors. On each, rotate the $z$-plane to give the leading terms of all pairwise differences nonzero real parts along the central ray. On a smaller sector one obtains

$$
|\beta_i|\le C|\sigma|,\qquad
|\mathop{\mathrm{Re}}\nolimits(\beta_i-\beta_j)|\ge c|\sigma|^L\quad(i\ne j)
$$

with $L\ge1$. From height $2(C+1)|\sigma|$ run horizontally and then vertically to circles of radius $c'|\sigma|^L$ about the values, taking $c'$ small. The corresponding meridians generate the fundamental group of the punctured disc with these values removed. They have length $O(|\sigma|)$, and on them

$$
c'|\sigma|^L\le |z|\le C'|\sigma|,\qquad
|G_w|^{-1}=O(|\sigma|^{-A})
\qquad\text{(1162)}
$$

for some $A$. To see the latter inequality use the discriminant. Up to a unit it is a product of the nearby factors with multiplicities. All roots of the monic polynomial stay bounded and the product of the values of $G_w$ on them gives the discriminant up to sign.

Perturb loops away from the preimages of the marked values. A finite set of generators for the homology of each piece may now be lifted from finite words in the meridians. Fix the words once per sector and transport continuously. Closed lifts stay closed by the covering description. Subtract $dR_N$, which has zero integral. For every $N$ the period is

$$
O_N\big(|\sigma|^{N+1-(m+1)L-A}\big).
\qquad\text{(1163)}
$$

The period vector $p(\sigma)$ is multivalued holomorphic. Near any nonzero parameter, one can fix the projected paths avoiding the moving branch values and lift holomorphically. If $M$ is the monodromy, choose a complex matrix $B$ with $\exp(2\pi i B)=M$. Then $\exp(-B\log\sigma)p(\sigma)$ is single-valued and holomorphic. The matrix factor grows at most as a fixed negative power on one turn. The sector bounds make the product vanish to every order at zero. Removable singularities and the identity theorem give zero. For comparison with the treatment of cycles and half-cycles for a boundary singularity see [Kourliouros, §§1–2](#kourboundary).

**Paths from the outer circle.** Join each section to the base point by a boundary arc and the radial segment on the positive imaginary axis of the rotated chart. Join the lifts by a fixed word as above, possible on the sector since they lie on one component. On the radial segment the distance to every $\beta_i$ is at least $|z|/2$, and $|T|\le|z|$. The discriminant now bounds $|G_w|^{-1}$ by a fixed negative power of $|z|$. Choose one sufficiently large $N$ in (1160) to bound the integral of $\omega_H-dR_N$ uniformly. The small paths have the bound (1163) for the error integral, and the outer arcs and endpoint values of $R_N$ are bounded. Vanishing of periods makes the answer independent of the path.

## Why constants need not be matched

Analytically continue the vanishing periods to the common fiber. By (1157) all general periods vanish. The [interpolation in (1144)](paths.md#algebraicity-and-finite-poles) gives a rational primitive $R$. On each connected component $i$ of $C_a$ it has a [principal part](primitives.md#which-poles-can-be-subtracted) $B_i(T)$ in negative integral powers with constant coefficients. A disconnected fiber can only occur over $\Sigma$.

Inside a large fixed cylinder $|x|\le1/\delta$, take disjoint neighborhoods of the pieces of the different components of $C_a$. Finiteness over the $x$-line keeps the nearby compact pieces in this union. Label a boundary point by the component containing its limit. An inner path cannot change labels. An unselected outer piece cannot change them either, by the product covering at $T=0$. A selected connected outer piece may join different labels, but then Lemma 415 bounds the difference of $R$ at those two sections. Their principal parts coincide. Since the nearby fiber is connected, all labels have equal principal parts. Subtract their common part at each finite pole to obtain a polynomial primitive. A polynomial primitive itself satisfies all local tests directly.

Given a rational solution, subtract its local principal part to get (1154) at each affine critical point. At infinity its denominator in $P$ becomes invertible after allowing $1/T$. Conversely finitely many local denominators in $T$ can be cleared by a common $A(P)$ and the polynomial criterion applied to $A(P)H$. This proves the rational assertion. Locally $A(a+T)$ for $A\ne0$ is a power of $T$ times a unit killed by $V_G$, giving (1156). The zero multiplier is automatic.

## The exact contribution of one point

**Proposition 416.** Given a global rational solution, let $E$ run through connected components of the selected outer piece at $(a,b)$ on a nearby general fiber. Let $I(E)$ collect the labels on its outer circle. Use pole order zero for a regular difference. Then

$$
k_{a,b}=\max_E\max_{i,j\in I(E)}\mathop{\mathrm{pole}}\nolimits_0(B_i-B_j).
\qquad\text{(1164)}
$$

The minimum also has a convergent solution in the localized analytic ring. This assertion assumes a rational primitive.

The path bound for $T^k\omega_H$ proves necessity. For sufficiency factor $G_b$ analytically by $E$. In the product $0<|z|<2\delta$ with a small $T$-disc delete the discriminant. The fundamental group of a slice at small $T\ne0$ surjects on that of this complement. Indeed away from $T=0$ it is a bundle after shrinking, and the base loop lifts at a constant $|z|=\delta$ where it contracts through $T=0$. Loops in the total complement can be perturbed off $T=0$. Thus the orbits of roots in the total complement are the orbits in the slice, indexed by $E$ because removing finitely many points from a smooth connected curve leaves it connected.

The product over each orbit has bounded holomorphic coefficients and extends across the deleted set and $z=0$. Two different factors cannot share a root at $z\ne0$, since that would imply $G_T=0$ whereas $G_T=-z^d$. Their resultant is a power of $z$ times a unit. After inverting $z$, monic division and the Chinese remainder theorem give a product of the analytic factor rings.

In the factor for $E$, the specialization at $T=0$ is reduced after inverting $z$, by the discriminant. Every branch there can be followed out to $|z|=\delta$ and so comes from a label in $I(E)$. Any irreducible factor of $P-a$ with another label is a unit modulo $T$ and also a unit in this ring, since it divides $T$. For $k$ equal to the right side of (1164) choose $i_0\in I(E)$ and use

$$
T^k(R-B_{i_0}(T)).
$$

Write the denominator as $T^n b(P)$ with $b(a)\ne0$. In the polynomial numerator every factor of $P-a$ with label in $I(E)$ divides to order at least $n$ because the principal parts agree after multiplication. All remaining factors are units here. Thus this is a solution in the factor ring. The equation holds after inverting $T$, hence already before doing so by freeness over the coefficient ring. Combine the factors.

For fixed $a$ take all selected $b$ together. Join two labels if they occur on the same $E$ at any of these points. The graph is connected by the preceding argument. Once a rational primitive is available, any collection of points accounting for a spanning tree detects the full pole bound by summing differences along tree paths.

**A simple pole despite zero periods.** Take $P=u+u^2v$, $H=1$. For $D=J(P,-)$, the function $R=1/u$ satisfies $DR=1$ and $PR=1+uv$ is polynomial. With $T=P$ the principal parts at the two components $u=0$ and $1+uv=0$ are $1/T$ and zero. To see the connecting sheets use $x=u+v$, $y=-u$. Then $P=y^3+xy^2-y$, and

$$
\Delta(x,T)=4Tx^3+x^2+18Tx+4-27T^2.
$$

Two simple finite branch values persist at $T=0$. The third has $z=1/x=-4T+O(T^2)$. In $G=w^3+w^2-z^2w-z^3T$, the two branches at $b=0$ for $T=0$ are $w=0$ and $w=z^2+O(z^4)$. The moving simple branch point joins these sheets, since the third root near $-1$ stays separate. Thus the local exponent is one. The [global period test](paths.md#algebraicity-and-finite-poles) alone would only recover rationality.

For a critical-point-free $P$ with all fibers irreducible and $H=1$, the [normalized graph criterion](normalized.md) specifies where holomorphic solutions suffice.

## Sources

### NNVan

Walter D. Neumann and Paul Norbury. [Vanishing cycles and monodromy of complex polynomials](https://www.math.columbia.edu/department/neumann/preprints/monodromy3.pdf). Author manuscript for the [2000 paper](https://doi.org/10.1215/S0012-7094-00-10134-2), Definition 1.1 and Theorem 1.4, pp. 1–2. The manuscript omits the proof of this homology statement. Compare the proof of Theorem 1.2 in §2, pp. 4–5, and §3, (6), pp. 7–8.

### STMon

Dirk Siersma and Mihai Tibăr. [Singularities at Infinity and their Vanishing Cycles, II. Monodromy](https://ems.press/content/serial-article-files/40763?nt=1). Publications of the Research Institute for Mathematical Sciences (2000), p. 660 and pp. 673–674, Proposition 5.3 and discussion. The proposition concerns zeta functions. We use the localization argument above independently of any concentration degree.

### KourBoundary

Konstantinos Kourliouros. [Gauss-Manin Connections for Boundary Singularities and Isochore Deformations](https://arxiv.org/abs/1503.08021v1). Version 1 (2015), §§1–2, pp. 5 and 14–15, on relative cycles and Gelfand–Leray forms.
