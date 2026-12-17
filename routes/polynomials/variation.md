# Fractional powers, flows and interpolation on a line

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

On a line, a Keller pair restricts to two polynomials with no common critical point. Translating the line and varying its direction constrain the same resultant. Under monic and centered normalizations, [finitely many derivatives](#when-does-a-local-solution-become-polynomial) test polynomial extension. Varying the direction then gives a [strict inequality](#varying-direction-and-a-limitation-of-finite-tests) for a normalized hypothetical counterexample.

## The dispersionless string equation

In [Belavin, Dubrovin and Mukhametzhanov, §3.1](#bdm) the Douglas equation starts with a commutator of operators. In the dispersionless limit the symbols satisfy a Poisson bracket equation. Use $y$ for the symbol variable and write the monic polynomial as $Q(y)=y^m+u_1(x)y^{m-2}+\cdots+u_{m-1}(x)$. In the convention of (3.5),

$$
P_x Q_y-P_y Q_x=1.
$$

Their (3.7) forms $P$ by taking the nonnegative powers of $y$ in a specified sum of fractional powers of $Q$. The integrated equations (3.8)–(3.10) make an action built from residues of fractional powers stationary in the coefficients. One time is $x$ and others enter as constants of integration. Extracting a residue and projecting to the polynomial part are two different operations.

* [Belavin and Belavin, §§3–4](#bbflow) describe the algebra $\mathbb C[y]/(Q_y)$ and flat coordinates. Their (3.11) uses the $y$ derivative of $(Q^{\alpha/m})_+$, divided by $\alpha$. Their (4.7)–(4.8) give the stationary equations. In [the first paper, Appendix A.3](#bdm), Lemma A.4 uses an implicit function hypothesis. Appendix A.4 differentiates the stationary equations to obtain the bracket equation. Track the order of the two entries and the definition of the bracket in each display.
* [Martínez Alonso and Mañas, §3.1](#dkp) set $L^m$ equal to a monic centered polynomial in the dispersionless KP hierarchy. At the zeros of its derivative they impose equations on a weighted sum of derivatives of $(L^j)_+$. The functions of the times are given implicitly. Already (39) has the form $3ut+x=F(u)$.
* [Dubrovin and Zhang, (3.42)](#dzflow) recall a genus-one expression involving $\tfrac1{24}\log\det M$ with $M^\alpha_\beta=c^\alpha_{\beta\gamma}(t)t_X^\gamma$. This matrix multiplies by the velocity in a tangent algebra. The genus refers here to the expansion of the free energy. It has a different meaning from the [genus of a fiber](../curves/fibers.md).

The following calculation uses the polynomial and matrix operations directly. The variables corresponding to $Q,P$ above are now called $p,q$, in that order. The project requires coefficients polynomial in the translation parameter on its whole affine line.

## Extension and a determinant

Let $p,q$ be monic of degrees $m,n\ge3$ in $Y$, with $p$ centered and $\Delta=\mathop{\mathrm{Res}}\nolimits_Y(p',q')\ne0$. In [Q0025](../../cases/Q0025.md) write $W=p^{1/m}=Y+O(Y^{-1})$ and $pq=\sum_j C_j W^j$. Set $G=C_1$, $T=C_2$. Solve for tangent vectors $D_1,D_2$ by

$$
\begin{aligned}
(D_i p)q'-(D_i q)p'&=-mY^{i-1},\\
\deg D_i p&\le m-2,\qquad \deg D_i q\le n-2.
\end{aligned}
$$

Coprimality gives zero kernel, and the two sides have the same dimension. At fixed $W$ the derivative of $q$ is $mY^{i-1}/p'$. The lack of a constant term in $Y=W+O(W^{-1})$ gives $D_i C_j=\delta_{ij}$ for $j\ge1$. In particular $D_1$ translates $G$ and $D_2$ translates $T$.

In $\mathbb C[Y]/(p')$, multiplication by $D_1p$ followed by multiplication by $q'$ is $-m$ times the identity. The determinant of multiplication by $q'$ is the product over the roots of $p'$ counted with multiplicity, even for a nonreduced algebra. If $M$ multiplies by $D_1p$, then

$$
\det M=\frac{(-m)^{m-1}m^{n-1}}{\Delta}.
$$

In [Q0027](../../cases/Q0027.md), Proposition 100, the same multiplication occurs along a polynomial extension $p=P(X,Y)$ with $P_X=D_1p$. Use the basis $V_j=\partial_Y(P^{j/m})_+$ for $1\le j<m$. These polynomials have leading terms $jY^{j-1}$. The operation in the test for a mate becomes

$$
b_0=e_1,\qquad b_{i+1}=\frac{d}{dX}(M^{-1}b_i).
$$

The criterion $b_{m-1}=0$ for a critical-point-free $P$ fixes just the first polynomial and seeks a mate with Jacobian one. Constancy of the determinant for the **prescribed pair** in [Q0025](../../cases/Q0025.md) has a different purpose. Neither matrix is the [trace pairing over both target variables](../finite-maps/trace.md).

### When does a local solution become polynomial?

Fix $C_j$ for $j\ge2$. Taking the polynomial part in $Y$ of $\sum_{j=m}^{m+n}C_j p^{(j-m)/m}$ recovers $q$ once $p$ is given. Locally $\Delta\ne0$ makes $C_{m-1},\ldots,C_1$ coordinates in these coefficients, by the same kernel argument. [Q0025](../../cases/Q0025.md), Lemma 90 gives the following test for extension with the specified monic and centered normalizations and $J_{X,Y}(P,Q)=-m$.

$$
D_1^j\Delta=0\quad(1\le j\le K),\qquad
K=\left\lfloor\frac{(m-1)(n-1)}{m!}\prod_{j=1}^{m-2}(n+j)\right\rfloor.
$$

Give the coefficient of $Y^{m-i}$ in $p$ weight $i$. The equations for $C_{m-j}$ have weight at most $n+j$ for $1\le j\le m-2$, and $\Delta$ has weight at most $(m-1)(n-1)$. If $\Delta$ first varies in order $k$, nearby general values yield $k$ regular solutions. The weighted intersection bound in [Q0016](../../cases/Q0016.md) gives $k\le K$. Thus the test forces $\Delta$ constant on this component.

At **every** point with $G$ finite on the smooth projective model, a local parameter $s$ gives $J_{s,Y}=-m\thinspace dG/ds$ of nonnegative order. The [valuation identity (184)](resultants.md#where-the-degree-is-lost) applies. The resultant is a unit, hence all coefficients are regular. They define a smooth affine point with coordinate $G$ by the local argument. The map by $G$ is therefore unramified off infinity. For its degree $d$ and genus $g$ we have $2d+2g-2\le d-1$, so $d=1$. Every coefficient is polynomial in $G$ and $X=G-G(0)$ gives the extension. Conversely a polynomial extension with these normalizations has nowhere vanishing, hence constant, resultant. This global part is essential even if a differential system has a unique local solution.

## Varying direction and a limitation of finite tests

Now use the [rectangular normalization](newton.md) of a selected hypothetical counterexample. Write the corner terms as $x^Ay^B,x^Cy^D$ with coefficient one and $A/B=C/D=a/b>1$ in lowest terms and $B,D\ge2$. Put $m=A+B$, $n=C+D$. For a line through a fixed point in direction $(s^b,s^{-a})$, $s\ne0$, the restrictions are monic. Center the first by translation. The directional calculation in [Q0025](../../cases/Q0025.md), Lemma 91 gives

$$
\begin{aligned}
\pi&=AD-\deg_x\mathop{\mathrm{Res}}\nolimits_y(P_y,Q_y),\\
T(s)&=\kappa s^{b-a},\qquad
\Delta(s)=\Delta(1)s^{a-(a+b)\pi},\\
I&=T\thinspace D_2\Delta/\Delta=\frac{(a+b)\pi-a}{a-b}>4 .
\end{aligned}
$$

The logarithmic derivative ratio works because the coefficient velocity is $G'D_1+T'D_2$ and $D_1\Delta=0$. Lemma 91 gives $\pi\ge a/b$ with strict inequality at $a/b=2$. This yields the last strict bound since $u^2/(u-1)\ge4$ for $u>1$ with equality only at $2$. [Q0026](../../cases/Q0026.md), Theorem 95 improves the threshold to $13/2$ with a choice of minimal counterexample.

Conversely, for an extension from the translation test, suppose the top of the first polynomial were a power of a single linear form. Monicity and centering force it to be $Y^m$ and the recovered second top form to be $Y^n$. On all lines $(X,Y)=(sY,Y)$ the restrictions are then monic and their derivative resultant is nonzero for every $s$, hence constant. After centering the first, comparison in the Jacobian equation gives $T'(s)=1$. At zero, $D_1\Delta=0$ now forces $D_2\Delta=0$. In particular $I\ne0$ would rule out this case. Two distinct linear factors give two points at infinity on the first zero fiber, which a coordinate cannot have. The passage to the total degrees $m,n$ uses the first separation estimate in [Q0022](../../cases/Q0022.md).

### How interpolation can imitate an extension

For rational functions $f,g$ with $\deg f>1$, take a regular fiber consisting of $z_i(t)$. A zero-dimensional cycle has integer weights $n_i$ summing to zero. Its integral is $\sum_i n_i g(z_i(t))$. [Álvarez, Bravo and Mardešić, Theorem 2.1](#abm) identify vanishing on **all** differences of two sheets with $g=g_0\circ f$ for a rational $g_0$. The common value is invariant under monodromy. Proposition 5.5 treats one nontrivial cycle under the stronger hypothesis of one Morse point at each critical value. A transposition changing its weights produces a simple difference by subtraction.

The first theorem gives a coefficient test in [Q0026](../../cases/Q0026.md), Lemma 96. Let $p$ have $m-1$ distinct critical points $\rho_i$ with distinct nonzero critical values. Let $h>1$ divide $m$, $r=m/h$, $W=p^{1/m}$. Given $L_0\ge0$, put

$$
M_0=\binom mr h\big((m-1)(L_0+1)+1\big).
$$

A linear combination $q$ of $(W^{rj}) _ +$, $0\le j\le M_0$, can prescribe all $C_l$ for $1\le l<m$ together with all $q^{(k)}(\rho_i)$ for $0\le k\le2L_0$. The argument starts by writing a hypothetical linear relation among these functionals by residues. For example $C_l$ is the coefficient of $Y^{-1}$ in $q(W^{m-l})'/(m-l)$. In the term for $C_l$, the polynomial part of $(W^{m-l})'$ does not contribute to the residue with polynomial $q$. When pairing the negative part with $(W^{rj}) _ +$ one may restore $W^{rj}$, since a product of two strictly negative parts has zero residue. The residue against the full derivative is zero by exactness, leaving the negative of the polynomial part of the derivative as the test function. Evaluation of derivatives at $\rho_i$ uses $k!/(Y-\rho_i)^{k+1}$. Thus a nonzero relation yields a nonzero rational $R$ of polynomial part of degree at most $m-2$, with poles of order at most $2L_0+1$ only at the $\rho_i$, such that $[Y^{-1}]R W^{rj}=0$ throughout the specified range. The polynomial parts of the derivative tests have distinct degrees and the remaining principal parts are independent.

Set $t=W^r$. For an $r$-element subset $S$ of the roots of $p(Y)=t^h$ let $B_S=\sum_{i\in S}R(Y_i)dY_i/dt$. The subset $S_0$ formed from the inverse expansion $Y(\zeta W)$ for $\zeta^r=1$ has a Laurent expansion in integer powers of $t$. Summing the rotated series gives $[t^{-j-1}]B_{S_0}=[Y^{-1}]R W^{rj}$. Let $B_+$ be its polynomial part, so $B_{S_0}-B_+=O(t^{-M_0-2})$. Put $\delta=\prod_i(t^h-p(\rho_i))$ and $D=\binom mr$. The product over all $S$ of $\delta^{L_0+1}(B_S-B_+)$ is symmetric and has no finite pole. Indeed the local square root at each critical point bounds the pole order of $R(Y_i)dY_i/dt$ by $L_0+1$. At infinity each $B_S=O(t^{h-1})$. The order of growth of the product is at most

$$
D(L_0+1)h(m-1)+(D-1)(h-1)-M_0-2<0 .
$$

Thus the product vanishes identically and some $B_S=B_+$. The finite simple branch points of $p$ give transpositions generating the symmetric group. They may be reached by loops of winding zero around zero and hence lift under the power substitution. All $B_S$ therefore equal $B_+$. Comparing subsets differing in one root and using $dY_i/dt=ht^{h-1}/p'(Y_i)$ shows that $R/p'$ takes equal values on every pair of sheets. Theorem 2.1 gives $R/p'=g_0(p)$. Each finite fiber contains a noncritical point since $m\ge3$, and the only possible finite poles of $R/p'$ are critical points. Thus $g_0$ is polynomial. Vanishing at infinity forces zero, contradicting the proposed relation.

The resulting example in Theorem 97 fixes suitable $m$, takes $p=Y^m+Y$ and increases $n$ linearly with a requested order $M$. For $C_1=X$, $C_2=\tau$, fixed higher coefficients and $I>13/2$ it gives

$$
\frac{\Delta(X,\tau)}{\Delta(0,1)}
=\tau^I+O\big((X,\tau-1)^{M+1}\big),\qquad
D_1^{M+1}\Delta\ne0
$$

at $(0,1)$. The error denotes a power of the maximal ideal. Even mixed derivatives through that order can be misleading. The length $K$ above depends on **both** degrees. The example gives a lower bound for tests based on these derivatives when only $m$ is fixed.

## What the first correction means

For the rectangular pair the construction in [Q0026](../../cases/Q0026.md) gives the unique polynomial one-form $U_P\thinspace dx+W_P\thinspace dy$ of degree at most $m-3$ with

$$
P_xW_P-P_yU_P=\det\mathop{\mathrm{Hess}}\nolimits P.
$$

Existence without the degree bound would follow from $(P_x,P_y)=(1)$. A related membership issue for the Hessian of a **homogeneous projective hypersurface** is discussed by [Busé, Dimca, Schenck and Sticlaru, p. 2](#bdss). That setting alone gives no affine degree bound of this form. The project uses partial fractions along lines and compatibility in all directions.

Put $\mathcal DP=\partial_x W_P-\partial_y U_P$ and define $\mathcal DQ$ likewise. With $\Lambda=\partial_x\otimes\partial_y-\partial_y\otimes\partial_x$ and products of the two factors understood after differentiating, [Q0026](../../cases/Q0026.md) [(204)](../../cases/Q0026.md) says

$$
J(\mathcal DP,Q)+J(P,\mathcal DQ)=-\Lambda^3(P,Q).
$$

In the convention of [Umirbaev, Lemma 6](#umirmoyal), inserting a formal parameter $z$ by derivative order yields the Moyal product from $\exp(z\Lambda/2)$. Its commutator divided by $z$ starts with $J+z^2\Lambda^3/24$. Adding $z^2\mathcal DP/24$ and $z^2\mathcal DQ/24$ cancels that correction. This leaves orders four and higher in the divided commutator unresolved. The approximations in [Kanel-Belov et al., Main Theorems 2 and 3](#kbapprox) start with a symplectomorphism. In the plane problem invertibility is still to be established. See also the [role of dimension in Weyl algebra reductions](../operators/operators.md).

## Sources

### BDM

Alexander Belavin, Boris Dubrovin and Baur Mukhametzhanov. [Minimal Liouville Gravity correlation numbers from Douglas string equation](https://arxiv.org/abs/1310.5659v3). 2014 revision. §3.1, (3.1)–(3.10), pp. 11–12. Appendix A.3, (A.32)–(A.34), Lemma A.4, pp. 48–49, and A.4, (A.40)–(A.49), pp. 51–55.

### BBFlow

A. A. Belavin and V. A. Belavin. [Frobenius manifolds, Integrable Hierarchies and Minimal Liouville Gravity](https://arxiv.org/abs/1406.6661v2). 2014 revision. §3, (3.1)–(3.11), pp. 4–5, §§4.1–4.2, (4.3)–(4.8), pp. 5–6.

### DKP

Luis Martínez Alonso and Manuel Mañas. [Additional symmetries and solutions of the dispersionless KP hierarchy](https://arxiv.org/abs/nlin/0302009v1). 2003 preprint. (34) and §3.1, (37)–(39), pp. 12–14.

### DZFlow

Boris Dubrovin and Youjin Zhang. [Frobenius Manifolds And Virasoro Constraints](https://arxiv.org/abs/math/9808048v2). 1999 revision. §3, (3.42) and the definition of the matrix on pp. 19–20. Only the multiplication formula is compared here.

### ABM

A. Álvarez, J. L. Bravo and P. Mardešić. [Vanishing Abelian integrals on zero-dimensional cycles](https://arxiv.org/abs/1101.1777v2). 2011 revision. Definition of the integral in §1, §2, Theorem 2.1 on pp. 3–4, §5, proof and Proposition 5.5, pp. 11–13. The arXiv record gives the first two authors as Amelia Álvarez Sánchez and José Luis Bravo Trinidad.

### BDSS

Laurent Busé, Alexandru Dimca, Hal Schenck and Gabriel Sticlaru. [The Hessian polynomial and the Jacobian ideal of a reduced hypersurface in ℙⁿ](https://arxiv.org/abs/1910.09195v4). 2021 revision. §1, p. 2, discussion before Question 1.3. The attribution there to Spodzieja was not checked against the earlier paper.

### UmirMoyal

Ualbai Umirbaev. [Universal enveloping algebras and universal derivations of Poisson algebras](https://arxiv.org/abs/1102.0366v1). 2011 preprint. §3, Lemma 6, p. 8, including the factor $2^{-|\alpha|}$.

### KBApprox

Alexei Kanel-Belov, Sergey Grigoriev, Andrey Elishev, Jie-Tai Yu and Wenchao Zhang. [Lifting of Polynomial Symplectomorphisms and Deformation Quantization](https://arxiv.org/abs/1707.06450v4). 2018 revision. §1, p. 3, Main Theorems 2–3, statements about formal approximation.
