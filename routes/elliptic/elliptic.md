# Recovering two polynomials from one cubic pencil

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

**Question.** Given a polynomial $H$ on the complex plane, when does it arise by substituting a determinant-one pair into a fixed cubic? The cubic below has a classical period equation. The reverse construction in [Q0086](../../cases/Q0086.md) uses that equation. The integer period lattice determines a morphism of curves, and a count at infinity determines whether the morphism yields polynomials.

Fix the following normalization, where $z=u-1/2$.

$$
\begin{aligned}
e(u,w)&=16\lbrace u(u-3/4)^2-w^2\rbrace\\
&=16z^3-3z+1/2-16w^2,\\
E_c&:\ e=c,\qquad O=[0:1:0],\qquad \omega=du/(32w).
\end{aligned}
\qquad\text{(1255)}
$$

Here $E_c$ includes $O$. For $c\ne0,1$ this is an elliptic curve, with $u,w$ having poles of orders two and three at $O$. The form $\omega$ is regular and nowhere zero. Use $dw/e_u$ where $w=0$ on the smooth curve. We have $de\wedge\omega=du\wedge dw$ on the smooth affine locus, interpreting $\omega$ as a relative form. The nodes above zero and one are $(3/4,0)$ and $(1/4,0)$ with Hessian determinants $-768$ and $768$.

## Where the period equation comes from

[Movasati, §3.8, (3.27)–(3.29)](#movperiod), treats exactly this family after the change

$$
X=4z,\qquad Y=16w,\qquad \psi=2-4c .
$$

Then $Y^2=4X^3-12X+4\psi$, $\omega=\frac18 dX/Y$. His first equation in (3.29) is

$$
(\psi^2-4)I_{\psi\psi}+2\psi I_\psi+\tfrac5{36}I=0.
$$

Thus with $A(c)=c(1-c)$ the periods solve

$$
A I''+A'I'-\tfrac5{36}I=0 .
\qquad\text{(1263)}
$$

The issue is to force **all** periods on the unknown curve into this two-dimensional solution space and normalize their integral coefficients. Compare [Friedland, (3.9), Proposition (3.10) and (5.12)–(5.15)](../polynomials/exactness.md#fri99) on systems for the period matrix of a plane polynomial. The [isochronous center approach](../analysis/analytic.md#a-vanishing-cycle-with-a-specified-center) concerns constant periods. A nonzero constant cannot solve (1263).

## The hypotheses at finite points and at infinity

Write $\Omega=dx\wedge dy$. Fix an integer $N\ge1$ and impose all three conditions below on $H\in\mathbb C[x,y]$.

1. Its affine critical points are nondegenerate, exactly $N$ above zero with Hessian determinant $-768$, a positive finite number above one, and none elsewhere.
2. There is a normal surface $Y$ containing the plane as a dense open, proper over $\mathbb A^1_c$ by an extension of $H$. The reduced boundary is finite over the base. Above zero and one the surface and the map are smooth along the boundary. Near each of these values the boundary is a disjoint union of holomorphic sections.
3. The smooth projective model $C$ of $H=c$ over $K=\mathbb C(c)$ is geometrically integral. Its time form and rational points at infinity are

$$
\eta=\frac{dy}{H_x}=-\frac{dx}{H_y},\qquad
S=\lbrace s\in C(K):s\text{ lies outside the affine fiber}\rbrace.
\qquad\text{(1256)}
$$

Require $\eta$ regular on $C$ and

$$
\sum_{s\in S}(1+\mathop{\mathrm{ord}}\nolimits_s\eta)\ge N.
\qquad\text{(1257)}
$$

Only boundary components of degree **one** over the base count. For a point defined only over an extension, [(1269)](recovery.md) alone does not determine its image.

## Two equivalent tests

**Theorem 452.** The following three existence statements are equivalent for each $N$.

* A polynomial pair $(P,Q)$ with $J(P,Q)=1$ has geometric degree $N$.
* Some $H$ satisfies the three hypotheses and the linear test below.
* Some $H$ satisfies the three hypotheses and the local test below.

From **each qualifying $H$** one recovers a unique pair satisfying

$$
H=e(P,Q),\qquad J(P,Q)=1.
\qquad\text{(1258)}
$$

Its degree is $N$ and (1257) is an equality. In the converse direction first apply a general determinant-one affine change of the target to the pair. The resulting $H$ meets both tests and has exactly $N$ nodes also over one. Degree means $[\mathbb C(x,y):\mathbb C(P,Q)]$. Thus an example with $N>1$ would disprove JC(2). The existence of such an example is open here.

**Linear test.** Put $D=J(H,-)$ and choose a polynomial vector field $X$ as in the first equation. Define $f$ by the second. Test for a rational solution $B$ to the third.

$$
\begin{aligned}
X(H)&=A(H),\qquad f=\mathop{\mathrm{div}}\nolimits X-A'(H),\\
X(f)+f^2-\tfrac5{36} A(H)&=D B.
\end{aligned}
\qquad\text{(1259)}
$$

The vector field $X$ always exists under the hypotheses. Solvability is independent of its choice and is equivalent to polynomial solvability.

**Local test.** Require all three of the following.

* At each node over zero, use holomorphic coordinates $H=rs$, $\Omega=b(r,s)\thinspace dr\wedge ds$, and denote the coefficients of $b$ by $b_{ij}$. Require

$$
b_{11}=\tfrac5{36}b_{00}.
\qquad\text{(1260)}
$$

* At each boundary point of $Y$ require a holomorphic germ $R$ there satisfying, on the overlap with the plane,

$$
dH\wedge dR=\Omega .
\qquad\text{(1261)}
$$

The germs are independent. Where $Y$ and the map are smooth this follows by integration in a transverse coordinate. Indeed the orders of $\Omega$ on horizontal divisors are the corresponding orders of $\eta$ and all vertical divisors have general point in the plane. Thus there are only finitely many boundary points requiring a separate test.

* On a smooth projective model resolving $H$ over $\mathbb P^1$, with simple normal crossings support above infinity, require for every irreducible component $M$ there

$$
\mathop{\mathrm{ord}}\nolimits_M\Omega+\mathop{\mathrm{ord}}\nolimits_M(1/H)\ge0 .
\qquad\text{(1262)}
$$

This says $\Omega/H$ is regular near that fiber. The local test is a criterion involving analytic germs. The finite jet at the nodes does not by itself make the entire test a finite calculation.

## The linear equation gives all periods

**Lemma 453.** The critical scheme is reduced and finite by nondegeneracy, hence $A(H)\in(H_x,H_y)$, giving $X$. The partial derivatives are coprime, so every other choice has the form $X+hD$ with $h$ polynomial. Since $\iota_D\Omega=-dH$ one has $[X,D]=-fD$. The new $f$ is $f+Dh$ and the left side of the last equation in (1259) changes by $D(Xh+fh+hDh)$.

Move an integral cycle in the compact general fiber into the affine part, avoiding poles of $B$. Taking Lie derivatives of $dH\wedge\eta=\Omega$ gives $\mathcal L_X\eta=f\eta$ on the fiber. Transport locally by $X$, whose action on the base is $A\thinspace d/dc$. For the period $I=\int_\gamma\eta$ we obtain

$$
(A\thinspace d/dc)^2 I=\int_\gamma(Xf+f^2)\eta
=\tfrac5{36} A I+\int_\gamma dB .
$$

The last integral is zero. Division by $A$ gives (1263).

For the fixed cubic, a direct identity also gives a polynomial solution. Set

$$
\begin{aligned}
X_e(z)&=16zw^2/3-16z^4/3+5z^2/3-1/12,\\
X_e(w)&=8w^3-8wz^3+5wz/2 .
\end{aligned}
$$

Substitution yields

$$
\begin{aligned}
X_e(e)&=A(e),\quad f_e=(e-1/2+2z)/6,\\
X_e(f_e)+f_e^2-\tfrac5{36}A(e)
&=z^2/3-1/48=J_{u,w}(e,w/144).
\end{aligned}
\qquad\text{(1264)}
$$

Under (1258) the inverse differential of the pair has polynomial entries. Lift $X_e$ by this differential. The area form is preserved, so the divergence pulls back and $B=Q/144$ works for this choice. The change formula gives a polynomial solution for any other choice.

## Only fourth order at a node

**Lemma 454.** A solution of (1263) regular at zero is determined by its value there. Indeed its Taylor coefficients satisfy $(j+1)^2 a_{j+1}=(j(j+1)+5/36)a_j$.

At a node with $H-i=rs$, integrating $\eta=-b\thinspace dr/r$ on the annulus gives the vanishing period

$$
I(c)=\pm 2\pi\sqrt{-1}\sum_{j\ge0} b_{jj}(c-i)^j,
\qquad b_{00}^2=-1/\det\mathop{\mathrm{Hess}}\nolimits(H).
\qquad\text{(1265)}
$$

The Hessian formula is the change of variables from $rs$. At zero, (1260) is exactly $I'(0)=5I(0)/36$. To compute it, normalize the quadratic term and remove terms of degrees three and four by coordinate changes of degrees two and three. At each stage $r\Delta s+s\Delta r$ can realize the desired homogeneous polynomial. Subsequent changes leave $b$ through degree two unchanged. Formal coordinates suffice for this calculation. Up to exchanging the branches a product-preserving change has the form $(rU,s/U)$ for a unit $U$. It preserves the relative residue since $d\log U$ is relatively exact, as are off-diagonal monomials times $dr/r$. An exchange changes both signs. This proves invariance of the ratio in (1260).

## Completing the equivalence

The [local test](wronskian.md) also gives (1263) using the intersection matrix of two groups of vanishing cycles. Starting from either test, [reconstruction](recovery.md) uses integral monodromy to recover a map of degree $N$ and (1257) to rule out horizontal poles. That chapter also verifies the hypotheses for a general target change. Thus the construction takes a rational solution of (1259) to a polynomial pair, from which (1264) gives a polynomial solution of (1259).

## Testing the boundary count

There are [polynomials with both tests](cylinder.md) and sum exactly $N-1$. A rational affine point takes the missing place over $O$. The [cyclic and alternating examples](deficit.md) do not give counterexamples. Testing [polynomial descent to a second plane](downstairs.md) instead gives another equivalence.

## Sources

### MovPeriod

Hossein Movasati. [A Differential Introduction to Modular Forms and Elliptic Curves](https://w3.impa.br/~hossein/myarticles/ModularFormsEllipticCurves-antigo.pdf#page=74). Author manuscript dated 4 October 2023, §3.8, p. 66, (3.27)–(3.29). Use the equation for $dx/y$, the first in (3.29).
