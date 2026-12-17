# Four poles and two polynomial factors

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Genus one](../../guides/genus-one.md) · [Sources](#sources)

A fixed component of a hypothetical counterexample would give a family of curves. The question here concerns even the curves obtained by passing to intermediate fields. We first distinguish several genus restrictions, then give the last argument of the project series. The [reading guide](../../guides/genus-one.md) traces its earlier dependencies. There is also [an application requiring only the earlier pole count](#an-application-with-three-sections).

## Which genus-one exclusion?

| Source | What is fixed or assumed? | What to use |
| --- | --- | --- |
| [Friedland, Theorem (2.11)](../polynomials/exactness.md#fri99) | A primitive polynomial and a second polynomial noninjective and unramified on the affine fibers outside finitely many levels | In genus zero or one some fiber is reducible. |
| [Némethi and Sigray, Corollary 3.2](#nemsig) | Polynomial $f\colon\mathbb C^n\to\mathbb C^{n-1}$ with a last polynomial component $g$ giving constant nonzero Jacobian, **every** fiber of $f$ connected | The general fiber cannot be birational to an elliptic curve. |
| [Chau, Theorem 3 and Lemmas 1–2](../curves/fibers.md#chaugenus) | All fibers irreducible and of the same genus | The component is a coordinate, even without a mate. |
| [A general section](../curves/fibers.md#sectiongenus) and [the full normalization](../curves/fibers.md#fullgenus) | The cited project notes distinguish intermediate fields from the upper endpoint and work with general sections or directions | See [the comparison of scopes](../curves/fibers.md#genus-bounds-and-their-scope). The proofs in those notes have not been checked here. |

The connectedness in the second row is stated at the start of §3 of the authors' version and governs the words “as above” in the corollary. There a nonzero holomorphic differential on the completed general fiber is divided by $dg$. The logarithmic derivative of the resulting unit removes the scalar choice, producing a monodromy invariant class. This use of monodromy depends on a hypothesis about the whole family.

**[Q0055](../../cases/Q0055.md), Theorem 242 (project argument).** For a complex plane Keller pair $P,Q$ with

$$
\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)
$$

the smooth projective curve $C'$ of $M/\mathbb C(Q)$ has genus at least two. This fixes $Q$ and includes $M=\mathbb C(x,y)$.

In particular, neither coordinate can have a genus-one general fiber. If the two extreme fields coincide, the input field is rational over $\mathbb C(Q)$ and the strict inclusion fails. If the extension is proper, take the upper endpoint and, for the other coordinate, exchange $P,Q$. Genus at least two remains compatible with these conclusions. The [proof guide](../../guides/genus-one.md) gives the dependencies for each possible pole configuration.

## What remains after the pole count

[Theorem 108](../curves/genus.md#statement-and-implications) excludes genus zero. Suppose the genus is one. We will first obtain input polynomials $R,S$, a quadratic $L_\ast$ and $c_0\in\mathbb C^\times$ with

$$
M=\mathbb C(R,S),\qquad c_0 Q=R-S+L_\ast(RS) .
\qquad\text{(662)}
$$

Use [the two nodes](nodes.md#the-surviving-orders) and [Theorem 234](valuation.md#a-pole-count-for-a-fixed-component). With $q=Q,\ z=P-F_0(Q)$ for a suitable polynomial $F_0$ we have

$$
\begin{aligned}
\deg q&=2n,\quad\deg z=dn,\quad J(z,q)=j,\quad D=d/(H\thinspace dz),\quad G=1/H,\\
(z)_\infty&=\sum_{i=1}^4 d_i p_i,\qquad N=\sum_i d_i,\qquad d_i=d/(2f_i+1).
\end{aligned}
\qquad\text{(663)}
$$

Here $d\ge3$ is odd, the $f_i$ are nonnegative integers with at least one positive, and $H\in M\cap\mathbb C[x,y]$ gives a nowhere vanishing regular differential $H\thinspace dz$. The central fiber after $q=\varepsilon^{-2},\ v=\varepsilon^d z$ has two rational components $A,B$, each with two poles. The poles and the two nodes are distinct. Order the sides of [the input node](valuation.md#a-pole-count-for-a-fixed-component) as follows, with $A$ given by $V=0$.

$$
\begin{aligned}
UV&=\varepsilon^m,\quad \nu(\varepsilon)=1,\quad
\alpha=\nu(U)\le\beta=\nu(V),\quad\alpha+\beta=m\in\lbrace2,3\rbrace,\\
r&=\mathop{\mathrm{den}}\nolimits(\alpha)\ge2,\quad 0\lt u=\deg H/n<1,\quad
\delta=1-u-2/n\ge0,\\
d+1+u&\le\frac{N+4}{2}\theta,\qquad
\theta\le\alpha\beta/m+\delta/r .
\end{aligned}
\qquad\text{(664)}
$$

Here $m$ is the pole order of $\mathfrak j$ at $q=\infty$, and $r$ is the reduced denominator. By [Lemma 238](valuation.md#locating-the-maximal-poles), $A$ has a pole of order $d$, called maximal. The last line comes from [(644)–(645)](valuation.md#tracking-the-first-varying-coefficient). For every nonzero input polynomial $Z$ we have $\nu(Z)=-\deg Z/n$.

### Two comparisons used repeatedly

If just two of the four branch values of a double cover coalesce, with their difference of order $w>0$ in $\varepsilon$ in a regular local coordinate, then

$$
m=w .
\qquad\text{(665)}
$$

Indeed, the other two have distinct limits away from the collision. Send the four points to $0,\lambda,1,\infty$ with $\lambda$ of order $w$. Over the algebraic closure the double cover is determined by the branch set, by removing square factors. The [Legendre formula (612)](sections.md#a-pole-of-the-modular-invariant) gives pole order $2w$ in $\varepsilon$ and hence $w$ in $1/q$.

For $Z\in M$ polynomial on the input plane with zeros on the general curve only among the $p_i$, all input zero divisors are vertical because $z$ is finite on that plane. As in [the vertical comparison](valuation.md#finishing-the-pole-count), their image closures in the normalization over $\mathbb P^1_z\times\mathbb A^1_q$ cover the $z$ sphere, reaching some $p_i$. The order of $q-\lambda_0$ is one on an input divisor above $\lambda_0$, so the order of each function in $M$ agrees with its order at the image divisor. Use $s=z^{-1/d_i},q$ as coordinates near a pole and write

$$
H\thinspace dz=h_i(s,q)\thinspace ds,\qquad H=-s^{d_i+1}h_i(s,q)/d_i,\qquad
\partial_s Z=h_i(s,q)D Z .
\qquad\text{(666)}
$$

By [(625)](nodes.md#extending-the-differential) and [Theorem 113](../curves/differentials.md#recovering-an-exact-degree-from-a-period), $h_i(s,q)$ is $h_i(0,q)$ times a holomorphic unit and $\deg_q h_i(0,q)=f_i$. If $Z$ is regular there with $Z(0,q)=0$ and $DZ$ a unit, integration gives $Z=s h_i(0,q)$ times a unit. Its vertical order is that of $H$.

## No component carries two maximal poles

**Lemma 243.** The maximal poles cannot include two on the same component. Consequently $m=3$.

Suppose two are on $A_\ast$, writing $B_\ast$ for the other component without imposing the order of (664). Select those two points. [The quartic construction through (550)](quartic.md#a-double-cover-with-bounded-coefficients) gives $X,Y$ in the integral closure of $\mathbb C[z,q]$ in $M$, with simple and double poles respectively at the selected points only. The signs of $Y/X^2$ there differ. As in [Lemma 240](valuation.md#a-quartic-that-reads-the-thickness) the ratio of $dX/Y$ to $H\thinspace dz$ is constant by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) and [(625)](nodes.md#extending-the-differential) at a selected pole. The construction up to this step does not depend on which components carry the two poles. We have

$$
\begin{aligned}
M&=\mathbb C(q,X,Y),\qquad DX=\lambda_\ast Y,\qquad\lambda_\ast\in\mathbb C^\times,\\
Y^2&=C(X)+q E(X)+\Delta q^2,\qquad C=X^4+\cdots,\qquad \deg E\le2 .
\end{aligned}
\qquad\text{(667)}
$$

On the central fiber $x_0=\varepsilon X,\ y_0=\varepsilon^2Y$ are regular away from the selected poles by [(305)](../curves/restriction.md#what-is-being-extended) and the maximum principle in the pole discs. On $A_\ast$ they keep the two simple and two double poles with signs $1,-1$ for $y_0/x_0^2$. On $B_\ast$ they are constant, with $x_0=0$ by the involution. At the remaining two poles the general values of $X,Y$ are $a_i,\rho_i q+b_i$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion).

On $A_\ast$ the limiting equation is

$$
y_0^2=x_0^4+e_2 x_0^2+\Delta,\qquad e_2=[X^2]E.
$$

A square on the right contradicts the two signs. Since $x_0$ has degree two, this equation gives the function field of $A_\ast$. If $\Delta\ne0$, the points above zero are smooth. Both nodes would have the same pair of values $(0,y_0| _ {B_\ast})$, impossible on the normalization. Hence $\Delta=0$ and nonsquareness forces $e_2\ne0$.

Two of the branch values in $x_0$ tend to $\pm\sqrt{-e_2}$. If $E$ had two distinct roots, the others would have $X$ near the two roots by $E(X)+\varepsilon^2 C(X)=0$, giving difference of order one in $x_0$. This contradicts (665). Thus $E=e_2(X-a)^2$. At each remaining pole, $C(a_i)+q E(a_i)$ is a square of degree at most one in $q$, hence constant and $a_i=a$. The points are distinct on the smooth affine part of the general quartic, so $Y=\pm b_\ast$ with $b_\ast^2=C(a)\ne0$.

The input zeros of $X-a$ and $H$ are vertical. At the selected poles $sX,h_i$ are units. At the other two, $DX=\lambda_\ast Y$ is a unit, so (666) identifies the vertical orders of $X-a$ and $H$. Unique factorization gives $X-a$ a constant multiple of $H$, impossible at a selected pole where $H$ vanishes. Finally $m=2$ would require precisely such a pair on one side by [Lemma 238](valuation.md#locating-the-maximal-poles).

## One maximal pole is insufficient

**Lemma 244.** Each of $A,B$ carries exactly one maximal pole.

Suppose only $A$ has one, at $p_0$. If $\alpha=\beta$ we can apply [Lemma 238](valuation.md#locating-the-maximal-poles) in both orders, so $\alpha<\beta$. Since the three other pole orders are at most $d/3$, we have $\lfloor(2/d)(z)_\infty\rfloor=2p_0$. [Lemma 220 through (599)](sections.md#a-cubic-with-three-sections-of-low-degree) gives

$$
\begin{aligned}
M&=\mathbb C(q,X,Y),\quad DX=Y,\quad (X)_\infty=2p_0,\quad (Y)_\infty=3p_0,\\
Y^2&=F(X,q)=X^3+\sum_{k=0}^2c_k(q)X^k,\qquad \deg c_k\le3-k .
\end{aligned}
\qquad\text{(668)}
$$

These functions lie in the integral closure and their values at the other three poles are affine-linear in $q$. The functions $x_0=\varepsilon^2 X,\ y_0=\varepsilon^3 Y$ are regular on the central fiber away from $p_0$. On $A$ they retain poles of orders two and three. Both are constant on $B$, where $y_0=0$ by the involution. Subtract a constant times $q$ from $X$ so $x_0=0$ on $B$. On $A$ the two nodes are then the two simple zeros of $x_0$. Parity at $p_0$ gives $y_0\notin\mathbb C(x_0)$ on $A$. Thus the limiting cubic generates the field of $A$. At $x_0=0$ a simple root would give just one smooth point, and a triple root would force $y_0^2=x_0^3$ with no simple zero of $x_0$. Hence the limiting root is double, giving

$$
F=X^3+(\rho q+a_0)X^2+(b_1q+b_0)X+c'_2q^2+c'_1 q+c'_0,\qquad \rho\ne0.
$$

Translate $X$ by a constant to make $b_1=0$, relabeling the other coefficients. One root has $x_0\to-\rho$, and the fourth branch point is infinity. The other two roots approach zero in $x_0$.

* If $c'_2\ne0$, put $X=\varepsilon^{-1}t$. Then $\varepsilon^4 F$ tends to $\rho t^2+c'_2$. The two simple roots give difference of order one in $x_0$.
* If $c'_2=0,\ c'_1\ne0$, then for bounded $X$ the limit of $\varepsilon^2 F$ is $\rho X^2+c'_1$. The difference has order two in $x_0$.

Both contradict (665) with $m=3$. Hence $c'_2=c'_1=0$. At each pole on $B$ the value of $X$ is constant since $x_0=0$. There the square of $Y$ has degree at most one, forcing $X=0$ and $Y$ constant. The two values are $\pm\sqrt{c'_0}\ne0$ by distinctness. At the other pole on $A$, $x_0$ has nonzero value, so $X(0,q)$ in the coordinates of (666) is affine-linear of nonzero slope.

On the input plane this implies

$$
X\mid H .
\qquad\text{(669)}
$$

The only zeros of $X$ on the general curve are the two poles on $B$, so its input zeros are vertical. At $p_0$, $s^2 X$ is a unit. At the poles on $B$, (666) gives equal vertical orders. At the other pole on $A$ the affine-linear value gives vertical order at most one. If that order were one at a level with $h_i(0,q)\ne0$, then $\partial_s X=h_i Y$ on that level would imply $Y=0$ along $X=0$ there. This contradicts $F(0,q)=c'_0\ne0$.

At the input node $x_0$ equals $U$ times a unit plus a multiple of $\varepsilon$, by the simple zero on $A$ and vanishing on $B$. The latter term has order one if its coefficient is a unit, and at least $1+\min(1,\alpha,\beta)>\alpha$ otherwise. Since $r\ge2$, $\alpha\ne1$, hence $\nu(x_0)\le\alpha$. Now (669) gives $u\ge\deg X/n\ge2-\alpha>1/2$. Because $\alpha<3/2$ we have $\alpha\le3/2-1/(2r)$. Using $\delta<\alpha-1$ in (664) yields

$$
\theta<\tfrac34+\frac1{2r}-\frac1{2r^2}\le\tfrac78 .
$$

But $N\le2d$, forcing $d+3/2<d+1+u<7(d+2)/8$, impossible for $d\ge3$.

## Factoring on the plane

Select the two maximal poles in [Lemma 240](valuation.md#a-quartic-that-reads-the-thickness). Write $R,S$ for $R_+,R_-$ in [(657)](valuation.md#a-quartic-that-reads-the-thickness). Since $m=3$, $RS=F(X)$ is linear in $X$, so $X$ is affine-linear in $RS$. Now $2\rho q=R-S-2W(X)$ with $W$ quadratic and $Y=(R+S)/2$. The two simple poles of $X$ give degree two and the signs of $Y/X^2$ at them differ. Thus $X,Y$ generate $M$ over $\mathbb C(q)$ and (662) follows. Exchange $R,S$ and update the coefficients if necessary so that $\varepsilon^2 R$ is nonzero on the generic point of $A$. Put $\lambda_0=L_\ast(0)/c_0$.

**Lemma 245.** For some $c\in\mathbb C^\times$,

$$
\begin{aligned}
J(R,S)&=cH,\quad R\mid H,\quad S\mid H,\quad H\mid RS,\\
T_0&=RS/H\in\mathbb C[x,y],\quad T_0\mid R,\quad T_0\mid S,\quad T_0\mid q-\lambda_0,\\
\deg R/n&=2-\alpha,\quad\deg S/n=2-\beta,\\
\deg T_0/n&=1-u>0,\qquad 2-\alpha\lt u .
\end{aligned}
\qquad\text{(670)}
$$

Up to a constant $T_0$ is the greatest common divisor of $R,S$ and is squarefree.

Write $DX=\lambda_\ast Y$. The relations $RS=F(X),\ 2Y=R+S$ and (662) give

$$
-(R+S)J(R,S)=c_0J(RS,q)=c_0 jH F'(X)\lambda_\ast(R+S)/2.
$$

This proves the Jacobian identity. At a pole of $X$ one factor has pole order two and the other a simple zero. At the two remaining poles $X$ equals the unique root of $F$ and $Y=\pm(\rho q+W(X))$, by the argument following [(657)](valuation.md#a-quartic-that-reads-the-thickness). The points are distinct, so both signs occur. One point has $R=0$ and one has $S=0$. These four poles of $z$ account for all zeros of $R,S$ on the general curve.

Use (666) to check prime factors. At the selected poles $sX,h_i$ are units. One factor times $s^2$ is a unit, and the other divided by $s$ is a unit, so there is no vertical order there. At the remaining pole with $S(0,q)=0$, [(658)](valuation.md#finishing-the-pole-count) makes $DS$ a unit. Thus $S$ has the vertical order of $H$, while $R(0,q)=c_0(q-\lambda_0)$.

* At $q=\lambda_0$ with positive order of $H$, $R$ has order one. Indeed $S/(q-\lambda_0)$ is regular and vanishes at $s=0$. In $R=c_0(q-\lambda_0)+S-(L_\ast(RS)-L_\ast(0))$, divide through by $q-\lambda_0$ and evaluate there to get $c_0$.
* Away from $\lambda_0$ the order of $R$ is zero. At $\lambda_0$ with order of $H$ zero, [(658)](valuation.md#finishing-the-pole-count) makes $DR$ a unit where $R(0,\lambda_0)=0$, so $\partial_s R$ is nonzero and $R$ again has vertical order zero.

The other pole interchanges the two factors with a sign change in $c_0$. This proves the divisibilities and the assertion about the greatest common divisor.

Near the node $\varepsilon^2 R,\varepsilon^2 S$ are $U,V$ times units. Indeed their product is $\varepsilon^3$ times a unit by [(657)](valuation.md#a-quartic-that-reads-the-thickness). The factor vanishing identically on $A$ has order three there and zero on $B$, just like $V$. It has no other prime zeros in this local ring. Normality makes the ratio a unit. This gives the asserted plane degrees, whose sum is $n$. Hence $\deg T_0/n=1-u$. Finally $H/R$ is a polynomial vanishing at the pole of $R$ on the general curve, so it is nonconstant, giving $2-\alpha<u$. Likewise $H/S$ is nonconstant.

## Using the common zero divisor

**Lemma 246.** At the two nonmaximal poles we have

$$
f_i\ge2.
\qquad\text{(671)}
$$

First we claim

$$
z\in\mathbb C[R,R^{-1},S,S^{-1}].
\qquad\text{(672)}
$$

On the torus where the two independent coordinates $R,S$ are invertible, a polar divisor on which $q$ varies would give a pole of $z$ on the general curve with both coordinates finite and nonzero. The list in Lemma 245 excludes this. Each $q=\lambda$ in the torus is irreducible and reduced. Indeed with $w=RS$ the equation becomes

$$
R^2+(L_\ast(w)-c_0\lambda)R-w=0.
$$

The discriminant $(L_\ast(w)-c_0\lambda)^2+4w$ cannot be a square. Its rational square root would be polynomial and its sum and difference with the quadratic would multiply to a linear polynomial, with at least one factor of degree at least two.

At the selected pole where $R$ has order $-2$ use (666). Even on $q=\lambda$ and for small $s\ne0$ both coordinates are finite and nonzero and $R$ varies. The image is dense in that irreducible curve. A reduced fraction for $z$ with a factor $q-\lambda$ in the denominator would have numerator nonzero at a general such point, yet $z=s^{-d}$ has no pole there. This proves (672).

Take any prime factor $D_0$ of the nonconstant polynomial $T_0$. Write $R=D_0^k R_1,\ S=D_0^l S_1$ with $k,l\ge1,\ D_0\nmid R_1S_1$. By (670),

$$
\begin{aligned}
\mathop{\mathrm{ord}}\nolimits_{D_0}J(R,S)&=k+l-1,\\
J(R,S)/D_0^{k+l-1}
&\equiv k R_1 J(D_0,S_1)-l S_1 J(D_0,R_1)\pmod{D_0}.
\end{aligned}
\qquad\text{(673)}
$$

So $S_1^k/R_1^l$ has nonzero derivative under the induced $J(D_0,-)$ on the divisor and is nonconstant there. In the expansion $z=\sum z_{ij}R^iS^j$ we obtain

$$
z_{ij}\ne0\quad\Longrightarrow\quad ki+lj\ge0 .
\qquad\text{(674)}
$$

Indeed for $g=\gcd(k,l)$ the ratios within a weight, relative to a chosen term and up to scalars, reduce to distinct powers of $S_1^{k/g}/R_1^{l/g}$. This is transcendental over $\mathbb C$ in the residue field. There is no cancellation at the least weight, and $z$ is polynomial on the input.

Take the small pole $p_i$ with $S(0,q)=0$. Here $R(0,q)=c_0(q-\lambda_0)$ varies, and $S$ has a simple zero in the general curve parameter $s$ with coefficient $c_1 h_i(0,q)$ for some $c_1\ne0$ by [(658)](valuation.md#finishing-the-pole-count) and (666). The least $S$ exponent in (672) is $-d_i$. Comparing $s^{d_i}z=1$ and using variation of $R(0,q)$ gives

$$
[S^{-d_i}]z=\big(c_1 h_i(0,\lambda_0+R/c_0)\big)^{d_i}.
\qquad\text{(675)}
$$

By (674) this has no constant term. Therefore $h_i(0,\lambda_0)=0$.

If $f_i=1$, $h_i(0,q)$ is proportional to $q-\lambda_0$. Every vertical zero of $S$ is then simple, lies above $\lambda_0$ and is also a zero of $R$. Indeed at this pole use the linear coefficient just obtained. At the other small pole use $S(0,q)=-c_0(q-\lambda_0)$ and the two cases of Lemma 245. Hence $S\mid T_0$ and $H/R=S/T_0$ is constant, contradicting (670). Exchanging factors and using nonconstancy of $H/S$ proves the other assertion.

## Contact and the first cancellation of the factors

**Lemma 247.** The factors in (662) with (664), (670) and (671) are incompatible with [the local estimates](valuation.md#tracking-the-first-varying-coefficient) and [the global count](valuation.md#extra-functions-from-the-finite-fibers).

Write $t_A,t_B\le d/5$ for the smaller orders and $a,c$ for the local degrees of $v$ on the branches as in [(642)](valuation.md#a-pole-count-for-a-fixed-component). Retain $\kappa,\gamma,L,p$ from [(644)–(645)](valuation.md#tracking-the-first-varying-coefficient) and rename the two numbers $S,R$ of [(640)](valuation.md#a-pole-count-for-a-fixed-component) as $S_0,R_0$, distinct from the polynomial factors. We have

$$
\begin{gathered}
\begin{aligned}
\kappa&=\alpha\beta/3,\quad\theta=\kappa+\gamma,\quad
S_0=(N+4)/2,\quad R_0=(4d-N)/N,\\
N&=2d+t_A+t_B>2d,\qquad K=d+1,\quad
1/2\le2-\alpha\lt u\lt R_0<1,\\
K+u&\le L+p\gamma,\quad 0\le p\le L/\kappa\le a+c\le S_0,\\
L&\le\min(a\alpha,c\beta),\qquad\gamma\le\delta/r,\\
(\kappa S_0-L)&+(S_0-p)\gamma\lt u-u^2/R_0 .
\end{aligned} \\
\text{(676)}
\end{gathered}
$$

If $r\ge3$, then $\alpha\le3/2-1/(2r)$ and $\delta<\alpha-1$. Using $\beta\ge3/2$ and $a\le3d/5+1$ gives

$$
\begin{aligned}
d+1+u&\le a\left(\alpha+\frac{3\delta}{\beta r}\right)
\lt a\left(\frac32+\frac1{2r}-\frac1{r^2}\right)\\
&\le\frac{25}{16}\left(\frac{3d}{5}+1\right)\lt d+\frac32 .
\end{aligned}
\qquad\text{(677)}
$$

Here $1/(2r)-1/r^2\le1/16$. This contradicts $u>1/2$. Thus $r=2$, and $1<\alpha\le3/2$ gives $\alpha=\beta=3/2$.

Now $L\in\tfrac12\mathbb Z,\ \kappa=3/4,\ S_0\in\mathbb Z$. The last right side of (676) is at most $R_0/4<1/4$. Thus the nonnegative quarter-integer $\kappa S_0-L$ vanishes. Both inequalities in [(642)](valuation.md#a-pole-count-for-a-fixed-component) must be equalities and $a=c=S_0/2$. Hence $t_A=t_B=t$ with $d=(2f+1)t,\ f\ge2$. Then

$$
\begin{aligned}
S_0&=d+t+2,\qquad R_0=(d-t)/(d+t),\\
K+u-\tfrac34 S_0&=\tfrac12(S_0-2)(R_0-1/2)+u-1/2>0 .
\end{aligned}
\qquad\text{(678)}
$$

In particular $\gamma>0$. If $L$ is integral then [(645)](valuation.md#tracking-the-first-varying-coefficient) gives $p\le S_0-2$, so (678) implies $2\gamma>R_0-1/2$. But (676) gives

$$
2\gamma\lt u-u^2/R_0\lt R_0-u\lt R_0-1/2.
$$

Thus $3S_0/4$ is nonintegral. Since $S_0=2((f+1)t+1)$ and $t$ is odd, $f$ is odd and $d\ge7t$.

### Changing the local parameter

Take $U=\varepsilon^2R,\ V=\varepsilon^3/U$ from the start of the contact argument. By Lemma 245 these are changes by units. At fixed $\varepsilon$, replacing $U$ by $gU$ with $g$ a unit multiplies $d\log U$ by

$$
1+\frac{(U\partial_U-V\partial_V)g}{g},
$$

a unit equal to one at the node. The restrictions still have simple zeros on the branches where they are nonzero. Thus [(624)](nodes.md#extending-the-differential) and [(627)](nodes.md#measuring-cancellation-at-the-node) have the same form and (676) applies to the contact data for **this** choice. The preceding deductions apply with these data throughout.

In the generic input direction put $Z=\varepsilon^{1/2}R=\varepsilon^{-3/2}U,\ C_\ast=\varepsilon RS$. By [(643)](valuation.md#tracking-the-first-varying-coefficient) and $\gamma>0$, $Z$ starts with a nonzero complex constant $z_0$. If the next nonzero term has exponent $\tau$, then $0<\tau\le\delta$ since the first varying coefficient occurs at $\delta$. Multiply (662) by $\varepsilon^2$. Since both scaled factors have order $3/2$ and $C_\ast$ is a unit,

$$
C_\ast=\rho_\ast+O(\varepsilon),\qquad \rho_\ast^2 [Z^2]L_\ast(Z)=c_0.
$$

Here $\rho_\ast\in\mathbb C^\times$. Put $\sigma=z_0^2/\rho_\ast$. By (670) and algebraic independence,

$$
\begin{aligned}
W&=(R-\sigma S)/T_0\in\mathbb C[x,y]\setminus\lbrace0\rbrace,\\
0&<\nu(Z-\sigma C_\ast/Z)\\
&=1/2-\deg T_0/n-\deg W/n\le u-1/2<1/2 .
\end{aligned}
\qquad\text{(679)}
$$

The zero of $Z-\sigma\rho_\ast/Z$ at $z_0$ is simple and $\nu(C_\ast-\rho_\ast)\ge1$. Thus the measured order is $\tau$ and $\tau\le u-1/2$.

If $u<3/4$, then $\tau<1/4$. In [(644)](valuation.md#tracking-the-first-varying-coefficient) we have $r(t_\ast)=2$ up to but excluding $\tau$. For $\tau\le t_\ast<\delta$, this denominator is even and multiplies $3/2+\tau$ to an integer. It cannot be two or four, so it is at least six. Even if the latter interval is empty we get

$$
\gamma\le\tau/2+(\delta-\tau)/6
\lt u/6=\tfrac18-\tfrac{3/4-u}{6}.
\qquad\text{(680)}
$$

For $u\ge3/4$ we have $\gamma\le\delta/2<1/8$. Both cases contradict

$$
K+u\le S_0(3/4+\gamma),\qquad
K+u-\tfrac78 S_0=(d-7t)/8+u-\tfrac34.
$$

Indeed $d\ge7t$ and $S_0\ge10>6$, so when $u<3/4$ the saving on the first right side is greater than $3/4-u$. This proves Lemma 247.

**End of Theorem 242.** Lemmas 243 and 244 force (662). Lemmas 245 and 246 give (670) and (671), contradicting Lemma 247. This closes the genus-one case.

## Building the two factors first

**Proposition 248.** Take an integer $k\ge1$, arbitrary nonzero complex polynomials $A_\ast,B_\ast$ and a polynomial $L_\ast$ of degree exactly two. Set

$$
\begin{aligned}
T&=xy-1,\qquad X=xT^k,\qquad R=T A_\ast(X),\\
S&=X B_\ast(R),\qquad Q=R-S+L_\ast(RS).
\end{aligned}
\qquad\text{(681)}
$$

Then $J(R,S)=-RS/T$. The general curve of $Q$ has genus one and there is no polynomial mate. For

$$
k=1,\qquad A_\ast(X)=X,\qquad B_\ast(R)=(R^3+1/2)^2,\qquad L_\ast(w)=w^2
\qquad\text{(682)}
$$

there is no critical point on the affine plane, yet even a rational mate fails.

Indeed $J(T,X)=-X$ and the next two changes multiply it by $A_\ast(X)B_\ast(R)$. The inverse is rational,

$$
X=S/B_\ast(R),\quad T=R/A_\ast(X),\quad x=X/T^k,\quad y=(1+T)/x.
$$

In particular $\mathbb C(x,y)=\mathbb C(R,S)$. The two forward steps forming $R$ and then $S$ preserve $dT/T\wedge dX/X=dR/R\wedge dS/S$. They belong to the group in [Blanc, §§1.1–1.2](#blanc13), whose generators are given in Theorem 1 there. The polynomial mate question imposes an extra condition on the input plane.

With $w=RS,\ q=Q$ one recovers $R,S$ from $w,R+S$ and

$$
(R+S)^2=(q-L_\ast(w))^2+4w .
$$

The quartic has a repeated root only if $(q-L_\ast)L_\ast'=2$ and $w(L_\ast')^2=-1$. This gives finitely many values of $q$. The general curve thus has genus one, excluding a polynomial mate by Theorem 242.

### A shorter exclusion for this family

In fact, a polynomial mate would make $\mathbb C(P,Q)\subsetneq\mathbb C(x,y)$ by genus one, so [rationality of the poles](../curves/genus.md#statement-and-implications) and [Theorem 234](valuation.md#a-pole-count-for-a-fixed-component) would already require four rational poles. At fixed $q$ a mate, scaled to $J(P,Q)=1$, must satisfy

$$
dP=\frac{1}{S A_\ast(S/B_\ast(R))}\frac{dS}{Q_R}
=-\frac{1}{S A_\ast(S/B_\ast(R))}\frac{dR}{Q_S}.
\qquad\text{(683)}
$$

Here $Q_R,Q_S$ are partials in $R,S$. The identity $RQ_R-SQ_S=R+S$ gives $dS/Q_R=dw/(R+S)$, regular and nowhere zero on the complete general curve. Away from the two poles of $w$, $R,S$ are finite. After clearing denominators a pole of (683) there requires $S=0$ or $S=bB_\ast(R)$ with $b\ne0,\ A_\ast(b)=0$. Vanishing of $B_\ast(R)$ alone adds no poles. The former case gives one point with $R=q-L_\ast(0)$. A $\mathbb C(q)$-rational point in the latter case gives a rational right inverse of

$$
R\longmapsto R-bB_\ast(R)+L_\ast(bR B_\ast(R)).
$$

This polynomial has degree $2+2\deg B_\ast>1$, impossible by multiplicativity of degree. Every pole of $P$ would be a pole of $dP$, leaving at most three rational ones.

### The example with no critical point

For (682) on $X\ne0$ we have $R\ne0,\ J(T,R)=-R$. When $B_\ast(R)\ne0$, $R,S$ are local coordinates. Simultaneous vanishing of $Q_R=1+2RS^2,\ Q_S=-1+2R^2 S$ forces $S=-R,\ R^3=-1/2$, contradicting $B_\ast(R)\ne0$. When $B_\ast(R)=0$, $S=0,\ dS=0$, hence $dQ=dR\ne0$. For $X=0$ use $Q_x=5/4$ on $x=0$ and $Q_y=-x^2/4\ne0$ on $T=0$.

But (683) becomes $dP=B_\ast(R)\thinspace dS/(S^2(1+2RS^2))$. At $S=0,\ R=q$ the expansion $R=q+S+O(S^2)$ gives nonzero residue $B_\ast'(q)$. A rational differential of the form $dP$ has zero residues.

## An application with three sections

**Corollary 249.** No complex plane Keller pair admits a completion satisfying $(A_e)$ of [Adachi, Definition 3.6](../curves/boundary.md#adaelliptic). Assuming his Proposition 3.7, there is consequently no Orevkov map with the data $\mathfrak S(e)$ of Definitions 2.10 and 3.1 for any positive integer $e$ prime to three.

The first statement includes the definition's allowance for $3\mid e$. By (A1) and (A2), $Q$ extends to a morphism on a smooth projective surface. The components of the fiber $D$ at infinity are smooth rational curves of self-intersection $-2$. Each pairs to zero with the canonical class by adjunction. Thus a general fiber $F$ has $F^2=K_X\cdot F=0$. It is smooth and irreducible by [geometric integrality on the plane](../curves/genus.md#statement-and-implications), since no boundary curve can be contained in a general fiber. A second application of adjunction gives genus one.

The three curves in (A3) each meet $D$ with intersection number one and hence are sections. The pole orders of $P$ there are $4e,4e,e$ by Definitions 3.5–3.6. By (A4) there is no pole along the remaining boundary curve. Hence $P$ on $F$ has degree $9e>1$ and exactly **three** poles. This contradicts [Theorem 234](valuation.md#a-pole-count-for-a-fixed-component) with $M=\mathbb C(x,y)$, before using the four-pole exclusion of this chapter.

For $3\nmid e$ the cited Proposition 3.7 passes from the specified Orevkov map to such a completion. We checked its statement and hypotheses. The full contraction argument is an external input. This addresses the map question for $e\equiv2\pmod3$ in [§7(a)](../curves/boundary.md#adaelliptic) as well as the class $e\equiv1\pmod3$ of his Theorem 1.1. It does not decide the existence of arbitrary abstract tuples satisfying $(\mathrm{Cf}_e)$. Compare [the algebraic approach via Corollary 144](weights.md#the-normal-forms) and [a different pencil in Theorems 1.2–1.3](../curves/boundary.md#adapencil).

## Sources

### NemSig

András Némethi and István Sigray. [On the monodromy representation of polynomial maps in n variables](https://doi.org/10.1556/SScMath.39.2002.3-4.7). Studia Scientiarum Mathematicarum Hungarica 39 (2002), [author's list, item 121](https://www.renyi.hu/~nemethi/pub.html). Checked the [authors' DVI](https://users.renyi.hu/~nemethi/sigray.dvi), end of §1 and §3, pp. 5–6, especially the standing assumption on p. 5 and Corollary 3.2 on p. 6. The published text has not been compared with this version.

### Blanc13

Jérémy Blanc. [Symplectic birational transformations of the plane](https://algebra.dmi.unibas.ch/blanc/articles/symplectic.pdf). Osaka Journal of Mathematics 50 (2013), 573–590. Definition in §1.1 and Theorem 1 in §1.2, pp. 573–574.
