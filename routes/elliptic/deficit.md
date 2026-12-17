# Cyclic and alternating covers with the same deficit

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

Two constructions meet the [hypotheses for attaching a line](cylinder.md#adding-a-line-to-the-cylinder). Both give polynomials $H=e(P,Q)$ with rational $P,Q$, determinant one and boundary count $N-1$. In the first a new root in the extension already obstructs a polynomial Keller realization. In the second, the field extension has no proper intermediate field when $6\mid m$. The same [branch-curve argument](../curves/stabilizers.md) excludes both.

## A cyclic cover of any eligible coordinate

**Proposition 471.** Take polynomial coordinates $(R,T)$ of the affine target with $J(R,T)=1$. Suppose $R$ has a pole of order $k>1$ along the whole section $O$, meaning that multiplication by the $k$-th power of a local equation leaves a unit. Suppose $e|_{R=0}$ is nonconstant with zero and one regular values. Put

$$
R=x^{-k},\qquad T=v .
\qquad\text{(1293)}
$$

Normalize $\mathcal E$ in this cyclic extension of degree $k$. Over the affine chart one gets the plane with coordinates $1/x,v$. On $x\ne0$ the volume coefficient in [Lemma 470](cylinder.md#adding-a-line-to-the-cylinder) is $-k x^{-k-1}$. The extra line $1/x=0$ maps isomorphically to $R=0$, finite over $c$, so it stays closed and disjoint from $O$. The regular values ensure transversality there and exclude the nodes. At $O$ take a local $k$-th root of a unit in $x^k=1/R$. Each sheet is unramified with $x$ a simple zero. The sheets along the section split globally because the complex affine line has no nontrivial connected finite étale cover. This proves all requirements.

For any polynomial $f$ of degree $d\ge2$, take $R=w+f(u)-\alpha$ and $T=-u$ with general $\alpha$. The pole order is $2d$ and the restriction of $e$ has degree $2d$. On the normalizations of the two nodal curves the function $w+f(u)$ is nonconstant. Avoid its critical values and the images of the nodes.

## Separating two differences of powers

For $m\ge1$, [Zannier, Theorem 1 and §5](../foundations/existence.md#dz), gives polynomials $f_0,g_0$ of degrees $2m,3m$ with $\deg L=m+1$ for $L=f_0^3-g_0^2$. Indeed the multiplicities are $3^{2m}$ and $2^{3m}$. As in [Pakovich and Zvonkin, (6.11)–(6.12)](../foundations/existence.md#dztrees),

$$
g_0(3f_0'g_0-2f_0g_0')=L'f_0-3f_0'L .
$$

The right side has degree exactly $3m$ since $m+1\ne6m$. Thus the expression in parentheses is a nonzero constant. Rescale $g_0$ by a scalar, then rescale the argument of both polynomials by the same factor to obtain, for any chosen $\beta\in\mathbb C^\ast\setminus\lbrace1\rbrace$,

$$
\begin{aligned}
\deg f&=2m,\qquad \deg g=3m,\qquad 3f'g-2fg'=1,\\
A&=\mathop{\mathrm{lc}}\nolimits f,\quad B=\mathop{\mathrm{lc}}\nolimits g,\quad B^2/A^3=\beta .
\end{aligned}
\qquad\text{(1294)}
$$

Here $\mathop{\mathrm{lc}}\nolimits$ denotes leading coefficient. In this construction $\deg(\beta f^3-g^2)=m+1$, whereas $\Delta=f^3-g^2$ has **full degree** $6m$.

[Pinchuk, Theorem 4.1](#pinquasi), with exponents two and three already gives the constant-Jacobian identity for $x^{-2}f(x^6y),x^{-3}g(x^6y)$. This is the equivalence of (1) and (3). The degree comparison in (2) uses leading-term cancellation, as in the monic setup at the start of §4. It cannot be applied to $\Delta$ for $\beta\ne1$. The translation used below is polynomial in the cylinder coordinate $v$, while in $y$ its amount has negative powers of $x$.

## A cover which can be primitive

**Theorem 472.** For any pair (1294), set $N=6m$. Every root $v_0$ of $\Delta$ is simple. The following formulas give the conclusion of [Lemma 470](cylinder.md), with $N$ unramified sections over $O$.

$$
\begin{aligned}
v&=v_0+\frac{3 f(v_0)}{16\Delta'(v_0)}x^4+x^6y,\\
P&=\tfrac12+x^{-2}f(v),\qquad Q=x^{-3}g(v),\\
H&=\tfrac12+16x^{-6}\Delta(v)-3x^{-2}f(v),\\
H(0,y)&=\tfrac12+16\Delta'(v_0)y .
\end{aligned}
\qquad\text{(1295)}
$$

When $6\mid m$, the normal closure has permutation group $A_N$ in its natural action. In this case the extension of degree $N$ has no proper intermediate field.

**Degree.** Equation (1294) gives coprime squarefree $f,g$. On the cylinder with coordinates $x,v$ set $z=x^{-2}f(v)$, $w=x^{-3}g(v)$. Differentiation gives $J_{x,v}(z,w)=x^{-6}$ and

$$
\frac{w^2}{z^3}=\rho(v)=\frac{g(v)^2}{f(v)^3},\qquad
x=\frac{z g(v)}{w f(v)},\qquad \rho'=-g/f^4 .
\qquad\text{(1296)}
$$

Adjoining $w/z$ as a free variable to $\mathbb C(v)/\mathbb C(\rho)$ gives exactly the field extension, of degree $6m$. Indeed $w/z$ and $\rho$ recover $z,w$. We have $\rho(\infty)=\beta$, so the points above one are finite and simple.

**Affine normalization.** The homogeneous polynomials

$$
z=a^{2m}f(b/a),\qquad w=a^{3m}g(b/a)
\qquad\text{(1297)}
$$

have no common zero off the origin. They give a finite morphism since the quotient by both is finite-dimensional, and lifting a homogeneous basis generates the whole ring as a module by induction on degree. The scalar quotient $\mathbb A^2_{a,b}/\mu_m$ is normal and finite over the target. For $a\ne0$ its coordinates are $x=a^{-m}$ and $v=b/a$, giving precisely the cylinder. The reduced image of $a=0$ in this quotient is a line with coordinate $s=b^m$, on which

$$
z=As^2,\qquad w=Bs^3,\qquad
e=\tfrac12-3As^2+16A^3(1-\beta)s^6 .
\qquad\text{(1298)}
$$

The line is finite over $c$, hence closed in the total normalization and disjoint from the part above $O$. At $s=0$ the value is $1/2$. At nonzero critical points $(e-1/2)^2=1/(4(1-\beta))$. Thus zero and one are regular values, and the surface is smooth there since the scalar action is free away from the origin. The line avoids preimages of both nodes.

**At infinity.** The function $w^2/z^3$ extends with value one on all of $O$. Invert $\rho$ locally near each root of $\Delta$. This gives $N$ disjoint sheets of the normalization with $z/w$ and hence $x$ vanishing simply on each. The root labels distinguish the sections globally. In $x^6(H-1/2)=16\Delta(v)-3x^4 f(v)$ compare coefficients below degree six in $x$. This gives precisely the terms before $x^6y$ in (1295). [Lemma 470](cylinder.md#adding-a-line-to-the-cylinder) applies.

**Group.** At zero and infinity the cycle types of $\rho$ are $2^{3m}$ and $3^{2m}$. In $t=1/v$ we have $d\rho/dt\sim (B/A^4)t^{5m-2}$. Thus above $\beta$ a single $(5m-1)$-cycle occurs, fixing $m+1$ points. The derivative in (1296) leaves no further branching. For $6\mid m$, the numbers $m+1$ and $N$ are coprime. A proper block with a fixed and a moving point would be invariant under the cycle, containing its entire support, larger than $N/2$. Hence any proper block size divides both $m+1$ and $N$. This proves primitivity. The long cycle has at least three fixed points. By [Jones, Corollary 1.3](#jonescycle), the group contains $A_N$ and all the generators are even. Adjoining a transcendental element preserves the group. Intermediate fields correspond to blocks. Compare [Pakovich and Zvonkin, Example 2.13 and Theorem 6.7](#pzdessins), for the dessin construction and group classification.

**Check on the hypothesis.** At $m=1$, $f=v^2+1$, $g=-v^3/3-v/2$ give $3f'g-2fg'=1$ and $\beta=1/9$. Here $\rho$ is even. With $h=w/z$, the subfield $\mathbb C(v^2,h)$ has index two upstairs and degree three over the base. Primitivity cannot be asserted for the whole family.

## Why further composition cannot remove the problem

**Corollary 473.** Neither family yields a polynomial Keller pair by dominant rational precomposition. Nor can a birational source change over $\mathbb C((t))$ and polynomial target automorphism there specialize to a noninvertible Keller pair.

In the affine normalization, branching is confined to $R=0$ in (1293) and to $w^2=\beta z^3$ in (1297). The curves are preserved respectively by translations in $T$ and by weighted dilations. Any dominant precomposition would keep the original extension as a nontrivial intermediate extension, contradicting [Theorem 462](../curves/stabilizers.md). The specialization is excluded by [Theorem 468](../curves/specialization.md#one-moving-curve-suffices).

The cyclic case also violates descent of roots. When the group is $A_N$ as above, a new root of a target function would yield a cyclic intermediate extension, impossible by primitivity and the non-Galois nature of the extension. Thus the curve obstruction still works after the elementary root obstruction disappears.

## Sources

### PinQuasi

S. I. Pinchuk. [Quasi-polynomial mappings with constant Jacobian](https://doi.org/10.1070/IM9017). Izvestiya Mathematics 85 (2021), 506–517. [Original text](https://www.mathnet.ru/rus/im9017), §4, opening assumption on leading coefficients, (4.3) and Theorem 4.1, parts (1)–(3). The theorem starts on p. 516 in the English translation.

### JonesCycle

Gareth A. Jones. [Primitive permutation groups containing a cycle](https://arxiv.org/abs/1209.5169v1). Version 1 (2012), Corollary 1.3, p. 2.

### PZDessins

F. Pakovich and A. K. Zvonkin. [Minimum degree of the difference of two polynomials over ℚ, and weighted plane trees](https://doi.org/10.1007/s00029-014-0151-0). Selecta Mathematica, New Series 20 (2014), 1003–1065, Example 2.13, p. 1010, Proposition 4.2, (12), p. 1017, and Theorem 6.7, p. 1052. See also the [preprint](../curves/germs.md#pakzv) for the earlier terminology.
