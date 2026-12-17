# From a cusp to a coefficient curve

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

For polynomial values prescribed along a line, a local extension with the Jacobian specified below exists exactly when certain integers from the common critical points divide its vanishing order. The calculation counts the normalized solutions and their branches. Even for an ordinary cusp, the deformation length, the number of solutions after base change and the number of branches are distinct. This local result does not construct a global Keller map.

## What does the integer count?

For the branch $x^q=y^p$ with $1<p<q$ coprime, [Fantechi, Göttsche and van Straten, Example 1](#fgvs) give the multiplicity at the origin of the locus of constant $\delta$ in a semi-universal deformation,

$$
\frac{1}{p+q}\binom{p+q}{p}
=\frac{(p+q-1)!}{p!\thinspace q!}.
$$

Here $\delta$ is the length of the quotient of the normalization by the local ring. One way to see the number is to deform the parametrization, removing translation and scale. The centered polynomials of degrees $p,q$ have coefficient weights $2,\ldots,p$ and $2,\ldots,q$. For monic $X,Y$ the equations from $X^q=Y^p$ can be taken from $qX'Y-pXY'=0$ by the logarithmic derivative at infinity. Their weights are $2,\ldots,p+q-1$. The only complex solution is the original monomial pair by coprimality and centering. The weighted complete intersection gives the ratio of the products of the weights. See [Gorsky, §3](#gorsky) for the scheme and its relations.

For $p=2$, $q=2m+1$, eliminating the second polynomial gives $\mathbb C[u]/(u^{m+1})$. In fact it must be the polynomial part of $(t^2+u)^{m+1/2}$, and the first omitted coefficient is a nonzero multiple of $u^{m+1}$. All later ones lie in the same ideal. For $q=3$ the scheme has **one point of length two**.

[Orevkov, Theorem 2](#orevkovgerms) studies a different object, a finite analytic cover of a ball in $\mathbb C^2$ branched over $u^{d_1}=v^{d_2}$ with coprime $d_i>1$. The source is a domain in the plane, the origin maps to the origin and the restriction on **each irreducible component** of the inverse image of the branch curve must be bijective. The two families in the theorem use a Belyi function on an exceptional curve of a resolution. Remark 4 singles out cases of uniqueness from the numerical data, including ramification order two. The equivalence relation is on coverings. The polynomial descriptions in the theorem do not turn an arbitrary germ into a polynomial map of the entire plane with constant nonzero Jacobian.

## A simultaneous extension problem

The calculation in Theorem 74 ([Q0019](../../cases/Q0019.md)) explains the reappearance of $m+1$ and the extra step needed for several critical points.

Let $p_0,q_0\in\mathbb C[Y]$ have degrees $B,D\ge2$, with $p_0$ monic and its second coefficient zero. Suppose $\gcd(p_0',q_0')$ has only simple roots $y_1,\ldots,y_r$, with $r\ge1$. Choose $\lambda$ so $P_0=p_0+\lambda q_0$ has nonzero second derivative at each root. For each $i$, expand $q_0$ in the coordinate $P_0=P_0(y_i)+z^2$. Write $2m_i+1$ for the least odd exponent present, or $m_i=\infty$ if there is none.

Fix $k\ge1$ and $c\ne0$. Ask for germs of holomorphic families of polynomials in $Y$ of the same degrees with $p$ still monic and centered, initial values $p_0,q_0$ and

$$
p_v q_Y-p_Y q_v=c v^{k-1}.
$$

Such pairs exist exactly when the $m_i$ are finite and every $\ell_i=m_i+1$ divides $k$. There are then $M=\prod_i\ell_i$ distinct normalized pairs for fixed $k,c$. Put $L_\ast=\mathop{\mathrm{lcm}}\nolimits _ i\ell_i$. There are $M/L _ \ast$ local irreducible branches with moving last coefficient in the space described below, before quotienting by rotations of $Y$. Each has index $L_\ast$ over that coefficient.

**Check on the ordinary cusp.** Take $p_0=Y^2$, $q_0=Y^3$. For $k=2d$ and $c=3d/2$ the two pairs are

$$
p=Y^2+a,\qquad q=Y^3+\tfrac32 aY,\qquad a=\pm v^d.
$$

Their Jacobian is $3aa'/2$. In the variable $U=p^{1/2}=Y+O(Y^{-1})$ one has $q=U^3-3a^2 U^{-1}/8+O(U^{-3})$. Thus there are **two solutions on a single branch**, with ramification index two over $-3a^2/8$. The length in the deformation problem, the number of solutions after base change, and the number of branches are respectively $2,2,1$. In particular this calculation supplies no extension with $k=1$.

## How to reconstruct the argument

**Use coefficients as coordinates.** Write $p=Y^B+\sum_{j=2}^B a_jY^{B-j}$ and $U=p^{1/B}=Y+O(Y^{-1})$. At fixed $U$ the derivative of $q$ with respect to $v$ must equal $-cv^{k-1}/p_Y$. Thus in $q=\sum_{j\le D}c_jU^j$ all $c_j$ with $j>1-B$ remain fixed. The nonnegative ones recover $q$ by taking the polynomial part in $Y$. Initially fix just these and define $\Phi(a)=(c_{-1},\ldots,c_{1-B})$, $G=c_{1-B}$. At fixed $Y$ the coefficient differential satisfies

$$
\Omega=p_Y\thinspace dq-q_Y\thinspace dp
=\sum_{s=1}^{B-1}[p_Y U^{-s}]_{\ge0}\thinspace dc_{-s}.
$$

The coefficient polynomials have distinct degrees $B-1-s$ and leading coefficient $B$. They give a basis, with the last coordinate vector $e$ going to the constant $B$. Thus the full equation is equivalent to

$$
\Phi(a)-\Phi(a^0)=e w,\qquad
w=G-G_0=-\frac{c}{Bk}v^k.
$$

**Separate the critical values.** The kernel at $a^0$ consists precisely of variations

$$
(\dot p,\dot q)=(p_0',q_0')\sum_i\frac{\alpha_i}{Y-y_i}.
$$

Indeed the common ratio has at most simple poles there and vanishes at infinity. Conversely the prescribed $\dot p$ determines this $\dot q$ by the polynomial part, since $\Omega/p_Y$ has only negative powers. Under the basis identification the image $I$ consists of polynomials vanishing at all $y_i$, by evaluation and dimension. Write $P=p+\lambda q$. Its nearby critical values change by amounts $h_i$ with $\dot h_i=P_0''(y_i)\alpha_i$ on the kernel. Choose a complement $V$ to $I$ containing $e$. Setting the $I$ component of $\Phi-\Phi(a^0)$ to zero cuts out a smooth germ with coordinates $h_i$. Write $F(h)\in V$ for the remaining component.

**Determine the first nonzero terms.** Near each root use $Y=\chi_i(a,z)$ with $P=P_0(y_i)+h_i+z^2$, and write $q=\sum b_{i,j}z^j$ there. Then

$$
2z\thinspace dq\big|_z-q_z\thinspace dh_i=(\partial_z\chi_i)\thinspace\Omega(a,\chi_i).
$$

At $z=0$ these equations give $T(h)\thinspace dF=-\mathop{\mathrm{diag}}\nolimits(b_{i,1})\thinspace dh$. The matrix $T(0)$ evaluates the polynomials for $V$ at the roots and multiplies by the corresponding nonzero $\partial_z\chi_i(a^0,0)$. Hence it is invertible and all entries of $T(0)e$ are nonzero. Comparing coefficients of $z^{2j}$ for $j\ge1$ gives

$$
db_{i,2j-1}=\tfrac{2j+1}{2} b_{i,2j+1}\thinspace dh_i
+\text{a holomorphic linear combination of the entries of }dF.
$$

Along a proposed solution $F=e w$ the constant term requires $n_i=\mathop{\mathrm{ord}}\nolimits _ v h_i$ finite and $\mathop{\mathrm{ord}}\nolimits  _  v b _ {i,1}=k-n _ i$. If there is no initial odd term, descending $k$ times gives order at least $k$, a contradiction. Otherwise descend from the first odd term. Modulo terms of order at least $k$ this gives leading term $C_i h_i^{m_i}$ if $m_i n_i<k$, and zero otherwise, with

$$
C_i=\frac{3\cdot5\cdots(2m_i+1)}{2^{m_i}m_i!}\thinspace b_{i,2m_i+1}(a^0)\ne0 .
$$

It follows that $m_i n_i=k-n_i$.

For the converse work on the whole smooth germ. Give $h_i$ and $dh_i$ weight $1/\ell_i$ and let $\nu$ be the least weight of $F$, possibly infinite. The same descent gives $b_{i,1}=C_i h_i^{m_i}$ up to terms of weight greater than $m_i/\ell_i$ and terms of weight at least $\nu$. This follows degree by degree by contracting with the weighted Euler field and dividing by the positive weight. If $\nu<1$, the right side of the constant term equation has weight strictly greater than $\nu$, whereas the left side has weight $\nu$. Thus $\nu\ge1$. Comparing weight one gives

$$
(T(0)F)_i=-C_i h_i^{\ell_i}/\ell_i+\text{terms of weight greater than one}.
$$

**Count the solutions.** Put $w=t^{L_\ast}$ and $h_i=t^{L_\ast/\ell_i}\xi_i$. Divide the equations by $t^{L_\ast}$. At zero each $\xi_i^{\ell_i}$ equals a prescribed nonzero constant, independently. The $M$ simple solutions lift holomorphically. For $H=\max_i |h_i|^{\ell_i}$ the remainders are uniformly $o(H)$ by convergence and the positive gap in weights. The maximal coordinate gives $H=O(|w|)$, so the scaled solutions stay bounded and no others approach the point. A choice of $t$ holomorphic in $v$ exists when $L_\ast\mid k$. The roots of unity acting on $t$ act freely on the leading vectors since $\gcd_i(L_\ast/\ell_i)=1$. Each orbit gives one branch and its size is its ramification index.

## What remains global

For fixed Laurent data the reconstruction in [Q0018](../../cases/Q0018.md) passes to a component of this curve, divides by its stabilizer under rotations and asks for a rational quotient, a rational pair of geometric degree greater than one and successful removal of all coefficient poles. There is a quick exclusion in [Q0019](../../cases/Q0019.md), Corollary 75. A nonidentity rotation fixing the initial pair would make zero a common critical point and force the rotation to have order two by the second derivative. Both polynomials would be even and the odd exponent there infinite. Thus distinct branches at this point stay distinct on the normalized quotient. On a general level $p=z_0$, every root is regular here and satisfies

$$
dq=B\thinspace dG/p_Y .
$$

The differential vanishes to order $L_\ast-1$ at every such root. To see the implication on the quotient choose a coordinate $s$ there with $ds$ nonzero and regular at the point. The quotient map is a local isomorphism here. Substitute $Y=-Z/(B G_s)$, where $G_s=dG/ds$. Under a rotation both $G_s$ and the multiplier of $Y$ in the argument of the rotated pair acquire the same factor. Thus the pair descends, and its Jacobian in $(s,Z)$ is $(-B G_s)(-1/(B G_s))=1$. The meromorphic scaling is invertible over the Laurent field even at a zero of $G_s$. It identifies all the roots over $z_0$ and preserves the second value $q$ on them. Hence no root works for the local repair in [Q0017](../../cases/Q0017.md). Two branches on one component give two points with no possible repair, which its criterion forbids.

Even a single branch is restrictive. Let $h$ be the order of the stabilizer of the **component**, $g=G^h$ on its quotient, and $o$ the point of the chosen branch. In the case $G_0\ne0$, [Q0020](../../cases/Q0020.md), Theorem 76 requires a successful quotient to be rational, with $g$ ramified away from its zeros and poles only at $o$, of index $L_\ast$ there. If $m=\deg g$, Riemann–Hurwitz gives the number $s$ of distinct zeros and poles from

$$
2m-2=2m-s+L_\ast-1,\qquad s=L_\ast+1.
$$

The local restrictions also give $m\le h L_\ast$, strictly for $h>1$. Now $g/g(o)$ is a rational Belyi function. [Pakovich and Zvonkin, §2.2](#pakzv) identify such functions up to changes of coordinate with embedded bicolored graphs up to orientation and color preserving equivalence. There are finitely many in bounded degree. The three partitions recording multiplicities, the *passport*, need not determine the graph. Take a white trivalent vertex next to black vertices of degrees one, two and three, completing their degrees with white leaves. Reflection preserves the partitions and reverses the cyclic order of three distinguishable neighbors. For $G_0=0$ the project test instead forces $h=1$, and the coefficients are polynomials in the uniformizer with bounded degrees.

This explains the finite list of covers in the reconstruction. Theorem 77 still has to recover the coefficients, test the Laurent identities and apply [Q0017](../../cases/Q0017.md). A bound on the number of covers with fixed data does not control which boundary pairs occur.

## Sources

### FGvS

B. Fantechi, L. Göttsche and D. van Straten. [Euler number of the compactified Jacobian and multiplicity of rational curves](https://arxiv.org/abs/alg-geom/9708012v1). arXiv v1, 14 August 1997. Introduction and §G, Example 1, pp. 1–2 and 13–14.

### Gorsky

E. Gorsky. [Arc spaces and DAHA representations](https://arxiv.org/abs/1110.1674v2). arXiv v2, 2 December 2011. §3, (3.1)–(3.3), Definition 3.2, Lemmas 3.3 and 3.6, Example 3.11, pp. 5–7. Use the indices in (3.1) for the second polynomial.

### OrevkovGerms

S. Yu. Orevkov. [On germs of mappings ℂ² → ℂ²](https://arxiv.org/abs/2512.07986v1). arXiv v1, 8 December 2025. §§1–2 and 4, (A1)–(A2), Theorems 1–2 and Remarks 3–4, pp. 1–2 and 4–6, and §5, p. 6, for the Jacobi formulas.

### PakZv

F. Pakovich and A. K. Zvonkin. [Minimum Degree of the Difference of Two Polynomials over Q, and Weighted Plane Trees](https://arxiv.org/abs/1306.4141v1). arXiv v1, 18 June 2013. §2.2, Definitions 2.5–2.10 and Propositions 2.6, 2.11 and 2.12, pp. 6–7.
