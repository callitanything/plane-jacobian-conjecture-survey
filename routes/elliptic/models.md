# Elliptic fibers on two affine planes

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

A genus-one intermediate fiber with the specified three pole orders admits a cubic model on a second plane. There are also plane polynomials without critical points whose general fiber has genus one. One can even arrange irreducibility of **every** fiber. Thus a proof by genus one has to use more information from the second polynomial than smoothness of the first. In particular, when a birational change removes critical points of one component, we still need control of the other component and of the Jacobian of the change.

## A construction from the literature

[Artal Bartolo, Cassou-Noguès and Luengo Velasco](#acl) give examples with smooth irreducible fibers of prescribed positive generic genus. Their §5 includes genus one. [Cassou-Noguès, §3](#rationalchange) places critical points on a prescribed line or curve and uses a rational transformation. [A later example, §4](#okareply) performs two changes. We check that example in detail because it also explains a trap for construction attempts.

Start with

$$
f(x,y)=y^2+(x^2+x-1/2)y+x/4.
$$

Each level $f=s$ is irreducible. The discriminant in $y$ is

$$
(x^2+x-1/2)^2-x+4s .
$$

If this were a square, the first three coefficients would force a square root $\pm(x^2+x-1/2)$, impossible by the linear term. A square in the rational function field would already be a polynomial square by integral closedness. The quartic has simple roots for general $s$, so the double cover gives genus one. Solving $f_y=0$ and substituting into $f_x=0$ gives $(x+1)^2(2x-1)=0$, with critical points $(-1,1/4)$ and $(1/2,-1/8)$.

**First change.** Put $b=-v/4+v^2w$ and take

$$
f_2(v,w)=f(1/v+b,b).
$$

On $v\ne0$ this is the pullback by an isomorphism onto $x\ne y$. It extends polynomially across $v=0$ with $f_2(0,w)=w-1/4$. The two critical points in these coordinates are

$$
(8/5,55/512),\qquad(-4/5,5/64).
$$

The first ordinate is printed as $55/112$ on p. 245. Substitution gives $(-1/8+(8/5)/4)/(8/5)^2=55/512$. The line in the paper uses the correct value.

**Second change.** Let $V=-5v/36+512w/45-1$. Both critical points lie on $V=0$. In fresh coordinates $x,y$ take

$$
\begin{aligned}
V&=1/x,\qquad w=-5x/144+x^2y,\\
v&=-36(V+1-512w/45)/5,\qquad f_4=f_2(v,w).
\end{aligned}
$$

The map from $x\ne0$ is an isomorphism onto $V\ne0$, so the critical points disappear there. [An exact expansion](../../tools/check_fibers.py) gives a polynomial $f_4$ of 82 terms. On $x=0$ it has a nonconstant cubic restriction and its two partial derivatives restrict to coprime polynomials in $y$. This checks the new line as well. At both changes, the restriction to the added line is nonconstant. Thus no fiber acquires that line as a component. Equivalently, at each step the irreducible open part stays dense in every fiber, and the general completed fiber still has genus one.

The cited construction gives a single component. By [Friedland, Corollary (5.2)](../polynomials/exactness.md#fri99) it cannot belong to a noninvertible Keller pair, since all the fibers are irreducible. An automorphism would give genus zero.

## Why a second plane appears in a proof

In [Adachi's elliptic surface model](../curves/boundary.md#adaelliptic), Definition 4.1 assumes a relatively minimal rational elliptic surface with a specified fiber of type $\mathrm{IV}^\ast$ and specified sections. In particular (Cf4) prescribes the divisor of a quotient of two-forms with a reduced irreducible critical curve. Proposition 5.2 produces the plane model and the cubic in (5.1). Lemma 5.4(a) identifies the polynomial critical equation of degree $4e+1$ in the notation of that paper.

Here we describe a different starting point for obtaining a cubic. The parameter corresponding to $e$ will be called $t$. The argument also explains why polynomiality on one plane can go together with a denominator on the other.

Take a complex Keller pair $z=P,q=Q$ and a field $\mathbb C(z,q)\subsetneq M\subseteq\mathbb C(x,y)$. As in [the restriction theorem](../curves/restriction.md#what-is-being-extended), $C'$ is the smooth projective model of a general $q$-fiber in $M$, $g'$ its genus and $D'$ the pole divisor of $z$ on it. Suppose

$$
\begin{aligned}
&t\in\mathbb Z_{>0},\qquad 3\nmid t,\qquad \gamma=\deg Q/\deg P=3/(4t),\\
&g'=1,\qquad D'=4t(p'_1+p'_2)+tp'_3
\end{aligned}
\qquad\text{(319)}
$$

with three distinct points. We need no assumption on the other genus, the entire boundary graph, or equality of $M$ with the source field.

**[Q0035](../../cases/Q0035.md), Theorem 134.** With $A_\rho$ the spaces of growth [(305)](../curves/restriction.md#what-is-being-extended), there are $X\in A_{1/(4t)},\ Y\in A_{2/(4t)}$ such that for complex constants with $a\lambda\ne0$,

$$
\begin{aligned}
M&=\mathbb C(q,X,Y),\qquad [M:\mathbb C(q,X)]=2,\\
Y^2&=aX^4+bX^3+cX^2+(d+\lambda q)X+\epsilon^2 .
\end{aligned}
\qquad\text{(320)}
$$

At $p'_3$ the values are $(0,\epsilon)$. The following give rational coordinates of $M$,

$$
\begin{aligned}
u&=X,\qquad v=(Y+\epsilon)/X,\\
\lambda q&=uv^2-2\epsilon v-au^3-bu^2-cu-d .
\end{aligned}
\qquad\text{(321)}
$$

In particular $M=\mathbb C(u,v)$. The two polynomial rings have different roles.

| Polynomiality statement | Plane |
| --- | --- |
| $X,Y$ are polynomial, of degrees at most $\deg Q/3,2\deg Q/3$ | Original $x,y$ |
| $z$ is polynomial of degree $4t$ | Model $u,v$ |
| $G=J_{u,v}(z,q)$ is an irreducible polynomial of degree $4t+1$ | Model $u,v$ |
| $1/G$ is polynomial and $J_{x,y}(u,v)=J(P,Q)/G$ | Original $x,y$ |

The function $v$ must have a pole on the original plane, as we will see at the end of the proof. For comparison with Adachi's (5.1), the leading cubic has three distinct linear factors. Carry their lines to the two axes and the diagonal. Translating the two variables removes the two pure quadratic terms, and scaling and translating the output gives the same cubic form. This agreement leaves the additional contact assumptions in (Cf5) to be checked in any application of that result.

## The quartic from two poles

Put $B=p' _ 1+p' _ 2$. The [restriction isomorphisms (317)](../curves/restriction.md#what-is-being-extended) for $\rho=i/(4t)$, $i=1,2$, identify the respective spaces with $\mathcal L _ {C'}(iB)$ of dimensions two and four. Pick a nonconstant $X$ in the first space and subtract its value at $p'_3$, a constant by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). It has simple poles at both $p'_1,p'_2$ since a genus-one curve has no function of degree one. Choose $Y_0$ in the second space outside the span of $1,X,X^2$. We can work over $\mathbb C(q)$. The poles are rational there by [the pole coordinates](../curves/differentials.md#why-a-single-parameter-works-at-a-pole), and independence on general fibers gives generic independence.

For $X^2,Y_0$ the pairs of coefficients of the double poles form an invertible matrix. A dependence would lower a combination to $\mathcal L_{C'}(B)$, which has basis $1,X$. The entries, and the leading terms of $X$, are constant by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). Multiplying by powers of $X$ shows that

$$
1,\ X,\ X^i,\ X^{i-2}Y_0\quad (2\le i\le4)
$$

form a basis of $\mathcal L_{C'}(4B)$ by comparing successive pole orders. Expand $Y_0^2$ in it. At orders $i=4,3,2$ the coefficients to subtract have $q$-degree at most $(4-i)/3$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) and the constant invertible leading matrices. Thus they are constant and subtraction preserves the growth bound $4/(4t)$. At order one the coefficient of $X$ is at most linear in $q$. The constant term is obtained by evaluation at $p'_3$, where $Y_0$ is constant.

Complete the square to obtain $Y$. If $a=0$, then $Y$ has at most simple poles at the two points, contradicting independence. Also $Y\notin\mathbb C(q,X)$, since absence of poles at finite $X$ would make it a polynomial of degree at most two in $X$. The map $X$ has degree two on the curve, so this proves generation. If $\lambda=0$, the plane would dominate a fixed genus-one curve, impossible by restricting to a general line and applying Riemann–Hurwitz. This proves (320) and substitution gives (321). The quartic has simple roots over the geometric generic point by genus one, so $dX/Y$ is regular without zeros.

## Regularity on the model plane

Use [Theorems 110 and 113](../curves/differentials.md#recovering-an-exact-degree-from-a-period) in the direction with $q$ fixed. The reverse degree ratio $4t/3$ has denominator three, so we can keep $z$. There is a polynomial $0\ne H\in M\cap\mathbb C[x,y]$ such that $H\thinspace dz$ is regular without zeros on the general curve. In the pole coordinates $s=z^{-1/a_j}$ formula [(260)](../curves/differentials.md#recovering-an-exact-degree-from-a-period) gives

$$
\begin{aligned}
H\thinspace dz&=h_j(s,q)\thinspace ds,\qquad h_1(0,q),h_2(0,q)\in\mathbb C^\times,\\
h_3(0,q)&=c_0(q-\alpha),\qquad c_0\ne0.
\end{aligned}
\qquad\text{(323)}
$$

The coefficients $h_j$ are holomorphic in the filled disks at each finite $q$. All their zero divisors are vertical, since the differential is nowhere zero for general $q$. Thus near $(0,\alpha)$, $h_3$ is $q-\alpha$ times a unit.

The differentials $dX/Y$ and $H\thinspace dz$ on the general curve are proportional. Comparing their leading coefficients at $p' _ 1$ shows that the factor $\kappa$ in $dX/Y=\kappa H\thinspace dz$ is constant. Using $q_v=2Y/\lambda$ gives the rational identities

$$
HG=2/(\kappa\lambda),\qquad
J_{x,y}(u,v)=J(P,Q)/G .
\qquad\text{(325)}
$$

At the first two poles $u$ is $s^{-1}$ times a unit for all finite $q$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). At the third, $u=0,Y=\epsilon$ on the section. For general $q$, $v$ has a simple pole there. If $\epsilon\ne0$ the zero of $X$ is simple. If $\epsilon=0$ then $X,Y$ vanish to orders two and one. We need control even at the exceptional value $\alpha$.

Put $w=1/v$. Differentiate (321) at fixed $q$ using the relation of differentials,

$$
\partial_s w=\tfrac{\kappa}{2} h_3(s,q)
\big(1-(3aX^2+2bX+c)w^2\big),\qquad w(0,q)=0.
$$

The right side is holomorphic in $s,q,w$ near each initial point. Local existence, uniqueness and holomorphic dependence on the parameter give a holomorphic solution which agrees with the original meromorphic function for general $q$. At $q=\alpha$ the solution vanishes identically. Dividing by $s(q-\alpha)$ and using the initial derivative gives

$$
w=s(q-\alpha)\cdot\text{unit}
\qquad\text{(326)}
$$

near the section, including $(0,\alpha)$.

If $z$ had a finite pole in the model plane, a sequence with bounded $u,v$ and diverging $z$ could be taken in the dense open set identified with an open of the affine normalization. Then $q$ stays bounded and has a convergent subsequence. By [(308)](../curves/restriction.md#recovering-growth-from-either-expansion) we approach a pole section. At the first two, $u$ diverges. At the third, (326) makes $v$ diverge. Thus $z$ is polynomial.

### The two degrees

Both $u,v$ have simple poles at $p' _ 1$, where $z$ has order $-4t$. Thus $\deg _ {u,v}z\ge4t$. If the degree were larger, on a general ray $u=r u_0,\ v=r v_0$ as $r\to+\infty$,

$$
|u|\asymp r,\qquad |q|\asymp r^3,\qquad |z|/r^{4t}\to\infty .
$$

This enters the second region of [(308)](../curves/restriction.md#recovering-growth-from-either-expansion). In the [rescaled disks](../curves/restriction.md#why-the-possible-defect-vanishes) we have $|\xi|\to0$ and $|X|=O(r)$ on $|\xi|=1$ by its growth bound. At either large pole, subtract $c_j/s$ with constant $c_j\ne0$. The remainder is regular and bounded by $O(r)$ on the circle and hence inside. But $1/|s|=|z|^{1/(4t)}$, forcing $|X|/r\to\infty$. At the third pole $X$ is regular with zero constant term, so Schwarz's lemma gives $|X|/r\to0$. Both contradict $X=u$. Consequently $z$ has degree $4t$. The determinant $G$ has degree at most $4t+1$ and has a pole of exactly that order at $p' _ 1$ by (323) and (325), proving equality.

### Irreducibility of the critical polynomial

Normalize $\mathbb P^1_z\times\mathbb A^1_q$ in $M$. Each component over $q=\beta$ covers the entire $z$-line by finiteness and meets at least one of the three pole sections. The local coordinates $(s,q)$ give a unique component through each such meeting.

Over finite $z$ the only possible pole divisor of $v$ is the component $T$ at $q=\alpha$ through $p'_3$. Indeed on the generic fiber the other zero of $X$, if $\epsilon\ne0$, has $Y=-\epsilon$ and there one may write

$$
v=(aX^3+bX^2+cX+d+\lambda q)/(Y-\epsilon).
$$

If $\epsilon=0$ there is only the zero at $p'_3$. This rules out horizontal poles over finite $z$. For vertical ones, $sv$ is regular near the first two sections since $sX$ is a unit and $s^2Y$ is regular. At the third use (326), giving just a simple pole along $T$.

Every prime of the original plane maps to a curve in the affine normalization, since a point image would also be contracted by $(P,Q)$. The normalization is smooth at the generic point of that image curve. The composite differential is invertible, so the map to the normalization preserves the orders along the corresponding divisors. At primes dominating $T$, $H$ has order one by (323). Away from these primes, $u,v$ are regular and $G,H$ are units by (325).

Let $G_1$ be a nonconstant polynomial factor of $G$ on the model plane. Write $j=\mathop{\mathrm{ord}}\nolimits _ T G_1$. Its pullback has order $j$ at each prime over $T$ and order zero at every other prime. Thus $G_1 H^{-j}$ is a unit on $\mathbb A^2 _ {x,y}$ and hence constant. Returning to the model via (325) gives $G_1$ proportional to $G^{-j}$. Divisibility and nonconstancy force $j=-1$. This proves irreducibility.

Moreover $H$ is nonconstant by (325), since $u,v$ are algebraically independent and $G$ is nonconstant. On any zero divisor of $H$ on the input plane, $G$ has a pole. Since $u$ is polynomial there and $G$ is polynomial in $u,v$, the function $v$ must have a pole along that divisor.

## What a construction must still avoid

The quartic alone is easy to realize. For $f(0)=1,\ \deg f=4$ take

$$
X=x,\qquad Y=1+xy,\qquad Q=((1+xy)^2-f(x))/x.
\qquad\text{(327)}
$$

The general double cover $Y^2=f(X)+qX$ has genus one since repeated roots require $f(X)-Xf'(X)=0$ and $q=-f'(X)$. But on $Y=0$ we have $Q_y=0$ and $Q_x=(f-xf')/x^2$. The numerator is quartic with constant term one, so a critical point is unavoidable in this construction.

For a general (320) put $f(X)=aX^4+bX^3+cX^2+dX+\epsilon^2$. Attaining $X\ne0,\ Y=0,\ f(X)-Xf'(X)=0$ on the original plane would give $dQ=0$ by differentiation. A critical point of $q$ on the **model** alone does not show that the original plane reaches those values. The two changes in the first example make this distinction concrete. The later exclusion of (319) in [Q0039](../../cases/Q0039.md) uses the polynomial Jacobian equation in the model.

## Sources

### ACL

E. Artal Bartolo, P. Cassou-Noguès and I. Luengo Velasco. [On polynomials whose fibers are irreducible with no critical points](https://doi.org/10.1007/BF01459795). Mathematische Annalen 299 (1994), 477–490. Introduction on pp. 477–478, the birational map and critical point test in §§1–2 on pp. 478–480, especially Theorem 1 and the definition of $Q_n$, §4, p. 483, Figure 2 and the count of punctures, and §5, p. 486. [Digitized issue, article scan](https://resolver.sub.uni-goettingen.de/purl?PID=PPN235181684_0299%7CLOG_0039).

### RationalChange

Pierrette Cassou-Noguès. [The effect of rational maps on polynomial maps](https://doi.org/10.4064/ap76-1-3). Annales Polonici Mathematici 76 (2001), 21–31. Briançon's example on p. 27 and §3, pp. 29–30.

### OkaReply

Pierrette Cassou-Noguès. [A note on a note by Mutsuo Oka](https://math.ac.vn/public/uploads/files/0702243.pdf). Acta Mathematica Vietnamica 32 (2007), 243–246. §4, pp. 245–246. The two substitutions and the line are used as printed, with products such as $-1/4v$ read as $-v/4$. The numerical discrepancy in the first critical point is discussed above.
