# Contact with a critical curve and repeated changes of plane

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

A contact bound along the rational curve $G(u,v)=0$ permits repeated changes of plane. With the [common pole expansion](#iterating-the-change) and the input assumptions below, the two-variable field $\mathbb C(u,v)$ has generators in $\mathbb C[x,y]$ with nonzero constant Jacobian. Starting from a hypothetical Keller pair one can put the critical polynomial of a model into a restricted form. In reverse one can arrange the disappearance of critical points and solve the Jacobian equation through **any prescribed finite order** at five points. The latter construction changes the polynomial as the order increases. Its exact global equation is addressed in [Q0039](../../cases/Q0039.md).

## Which changes of plane are covered by existing results?

* For a plane branch the contacts of the conjugate Puiseux roots determine its characteristic exponents. See [García Barroso and Gwoździewicz, §2](#branchchar) for the root-of-unity action and [García Barroso, Gwoździewicz and Lenarcik, §4](#discnondeg) for the gcd sequence. [Kuo and Parusiński](../polynomials/resultants.md#kuopar) study roots of the Jacobian determinant of two germs. Here we keep the projection fixed and compare a branch on one plane with the order of a determinant on a second plane.
* For an open embedding of the complement of a geometrically irreducible plane curve into the plane, [Blanc, Furter and Hemmig, Theorem 1](#bfh) show that the omitted curve is geometrically irreducible. If the embedding fails to extend to an automorphism, both curves are open subsets of the affine line with equal numbers of missing points. Proposition 3.4 extends the map into a Hirzebruch surface when the first curve is inequivalent to a line.
* For a birational **morphism** of smooth surfaces, [Cassou-Noguès and Daigle, 2.3](#bircomp) describe an open immersion into a sequence of point blowups of the target. For birational morphisms of the plane, [Shpilrain and Yu, Theorem 1.1](#birmorph) give an algorithm to decide decomposability into simple affine contractions, subject to the field and effective arithmetic assumptions there.
* [Adachi, Lemma 5.6 and Proposition 5.7](../curves/boundary.md#adaelliptic) give one coordinate change of the form below and the graph equation (5.4), starting with the elliptic surface conditions (Cf1)–(Cf6). The [two-plane model](models.md#why-a-second-plane-appears-in-a-proof) only gives a rational map from the original plane to the model. It need not be birational and does not come with the prescribed singularity type in (Cf5). An iteration is needed to handle the potential splitting of the numerical data.

## An abstract contact bound

The contact estimate holds independently of the elliptic application. Use complex coefficients. Let the irreducible curve $G(u,v)=0$ admit the birational parametrization

$$
\begin{aligned}
u&=U(S),\qquad v=N(S)/D(S),\qquad \gcd(N,D)=1,\\
\deg U&=m=3t+1,\qquad \deg D=t\ge1,\qquad K=m+t .
\end{aligned}
\qquad\text{(332)}
$$

All three functions $U,N,D$ are polynomials and $U$ vanishes at each zero of $D$. On the input plane suppose that algebraically independent rational functions $u,v$ satisfy

$$
u,\ H=1/G(u,v),\ Hv\in\mathbb C[x,y],\qquad J_{x,y}(u,v)=jH,\quad j\ne0
\qquad\text{(333)}
$$

with $j$ constant. For a rational function on this plane let its degree be the degree of the numerator minus that of the denominator. Put $k=\deg u,\ h=\deg H$, both positive by independence.

**[Q0036](../../cases/Q0036.md), Theorem 136.** There is a polynomial $p$ such that $\xi=v-p(u)$ has a zero of order $\delta$ at $S=\infty$ on the normalized curve. Moreover

$$
\begin{aligned}
1\le\delta&\le t,\quad b_0=\gcd(m,\delta)=3(t-\delta)+1,\\
\delta&=A b_0,\quad m=(3A+1)b_0,\qquad A\in\mathbb Z_{>0},\\
\deg_{x,y}\xi&=-k\delta/m,\qquad h\ge k\delta/m .
\end{aligned}
\qquad\text{(334)}
$$

Subtract successive multiples of powers of $U$ while the pole order is a multiple of $m$, including the constant term if the limit is finite. The remaining function is nonzero since it has finite poles. At infinity let $\tau=U^{-1/m}$ and $\xi/U=c_\ast\tau^\ell+\cdots$, $c_\ast\ne0$. At this point $\delta=\ell-m$ might be negative. But $m\nmid\ell$ and $\ell\le K$, since a positive zero order cannot exceed the finite pole sum $t$.

Up to a nonzero scalar, $G$ is the resultant in $S$ of $U(S)-u$ and $D(S)v-N(S)$. The leading coefficient of the first is constant, and the second is never identically zero as a polynomial in $v$ at a root of the first. Thus there are no vertical factors. Birationality separates the $m$ values for general $u$. The leading coefficient in $v$ is proportional to $u^t$ by the condition at the roots of $D$. Writing $y_i$ for the Puiseux expansions of $\xi/U$ in $\sigma=1/u$, we get

$$
G=C_\ast u^K\prod_{i=1}^m(\xi/u-y_i(\sigma)),\qquad C_\ast\ne0 .
\qquad\text{(335)}
$$

At a general input direction use $x=1/w,\ y=\zeta/w$. Take $T$ equal to $w$ times a local unit so that $\sigma=T^k$. Write $y_\ast=\xi/u$. The equality

$$
jH\thinspace dx\wedge dy=u\thinspace du\wedge dy_\ast,\qquad u=T^{-k}
$$

forces the first Laurent coefficient of $y_\ast$ varying with $\zeta$ to occur at exponent $J_0=2k-2-h$, since the left side has order $-h-3$. All coefficients in $y_i(T^k)$ are constant. Thus the individual and total orders satisfy

$$
c_i=\mathop{\mathrm{ord}}\nolimits_T(y_\ast-y_i(T^k))\le 2k-2-h,\qquad
\sum_i c_i=Kk+h .
\qquad\text{(337)}
$$

Some $c_i>k\ell/m$ since $\ell\le K$ and $h>0$. At most $b_0=\gcd(m,\ell)$ roots agree to that precision, by the action $\tau\mapsto\omega\tau$ for $\omega^m=1$. Therefore

$$
K+h/k\le(m-b_0)\ell/m+b_0(2-2/k-h/k).
\qquad\text{(338)}
$$

If $\ell<m$, then $\ell\le m-b_0$ and $b_0\le m/2$, giving $K<m+b_0^2/m\le5m/4\le K$. Thus $\delta>0$. Agreement with at least one leading term gives the degree of $\xi$ in (334), and polynomiality of $H\xi$ gives the lower bound for $h$.

Set $s=t-\delta$. Since $b_0$ divides $m-3\delta$, write $\delta=A b_0$, $3s+1=B_0 b_0$ for positive integers $A,B_0$. Substitute $h/k\ge\delta/m$ in (338) and use $-2b_0/k<0$ to obtain

$$
\begin{aligned}
s&\lt b_0-(2b_0+1)\delta/m,\\
b_0\lbrace3A(B_0-1)+B_0(B_0-3)\rbrace&\lt B_0 .
\end{aligned}
\qquad\text{(339)}
$$

This excludes $B_0\ge3$. For $B_0=2$ it forces $A=b_0=1$, impossible since $3s+1\ne2$. Hence $B_0=1$.

## How the hypotheses arise

Return to [(319)](models.md#why-a-second-plane-appears-in-a-proof)–[(326)](models.md#regularity-on-the-model-plane), rescaling $H$ to equal $1/G$. In particular

$$
\lambda q=uv^2-2\epsilon v-au^3-bu^2-cu-d,\qquad a\lambda\ne0 .
$$

**Lemma 135.** The critical curve of this model satisfies (332)–(333), with $v/u\to r$ at $S=\infty$ and $r^2\ne a$. Moreover, on both the curve at its finite poles of $v$ and the input at its affine pole divisors of $v$,

$$
u=2\epsilon/v+(d+\lambda\alpha)/v^2+O(v^{-3}).
\qquad\text{(330)}
$$

Here $\alpha$ is from [(323)](models.md#regularity-on-the-model-plane). In particular the polynomial $p$ in the contact bound has degree at most one.

**The normalization and the unique pole of $q$.** A general cubic $q=\text{constant}$ is smooth since its smooth model has genus one. On it $G$ has poles of orders $K,K,t+1$ by [(323)](models.md#regularity-on-the-model-plane) and [(325)](models.md#regularity-on-the-model-plane). Thus there are finite zeros, and the irreducible curve $G=0$ dominates the $q$-line. Resolve the maps from the input projective plane to the model plane and the output plane simultaneously. A curve $E$ mapping dominantly onto $G=0$ exists by surjectivity and lies over the input line at infinity since $HG=1$ and $H$ is regular on the affine input.

The support of the pullback of the output line at infinity is connected by nefness, positive square and the Hodge index theorem. It lies over input infinity and excludes $E$ as a component, since $z,q$ are polynomials in $u,v$. The total boundary over the input line is a tree of rational curves, so $E$ meets this connected support in at most one point. Thus the normalization of $G=0$ is rational, and the nonconstant function $q$ on its completion has a single pole.

**Which point of the model line at infinity?** The leading part of $G$ is nonzero at the two directions $v/u=\pm\sqrt a$ by the pole orders $K$. At $O=[0:1:0]$ put $w=1/v,\ R=u/v-2\epsilon w^2$. Then

$$
R=(d+\lambda q+cu+bu^2+au^3)w^3 .
$$

On the cubic for general fixed $q$, $u=O(w)$ near $O$. From [(323)](models.md#regularity-on-the-model-plane), [(325)](models.md#regularity-on-the-model-plane) and the linear term of [(326)](models.md#regularity-on-the-model-plane) we get

$$
G=C(q-\alpha)^t w^{-t-1}(1+O(w)),\qquad C\in\mathbb C^\times .
\qquad\text{(331)}
$$

Indeed $G$ starts with a constant times $s^{-t-1}/(q-\alpha)$ in $s=z^{-1/t}$ and $w$ starts with a constant times $(q-\alpha)s$.

The lowest weight part of the polynomial $w^K G$ in $R,w$ with weights $3,1$ is proportional to $(R-(d+\lambda\alpha)w^3)^t$. To see this, substitute $R=w^3D_0$. Varying the limit $D_0=d+\lambda q$ in (331) determines the first weight part, of weight $K-t-1=3t$. Thus the intersection with $w=0$ has multiplicity $t$. On each branch of $G=0$ there, $R/w^3\to d+\lambda\alpha$. Otherwise an order of $R$ smaller than three times that of $w$ would leave $R^t$ as the sole leading term, and at larger or equal order one can divide by $w^{3t}$ and take limits. It follows that $u\to0$ and $q\to\alpha$.

All other points at infinity have $u$ unbounded and nonzero leading cubic in the given direction, hence give poles of $q$. There is just one such branch. Its order of pole for $u$ is $K-t=m$. Taking $S=\infty$ there gives (332), the claimed $r$, and total finite pole order $t$ for $v$.

**The error term.** To get (330) we need $q-\alpha=O(w)$ on the branches at $O$. If $w/(q-\alpha)\to0$, invert [(326)](models.md#regularity-on-the-model-plane) in the variables $w/(q-\alpha),q$ near $(0,\alpha)$ to obtain $s\to0$. This gives the same $u$ by uniqueness of the small solution of

$$
u=2\epsilon w+(d+\lambda q+cu+bu^2+au^3)w^2.
$$

But at these nearby points [(323)](models.md#regularity-on-the-model-plane) and [(325)](models.md#regularity-on-the-model-plane) give $G\ne0$, a contradiction. The order comparison on each branch proves the error bound. On the affine input the only pole divisors of $v$ lie over the component $T$ of [the irreducibility proof](models.md#irreducibility-of-the-critical-polynomial). There $v$ has a simple pole, $q=\alpha$ along the divisor and $H$ vanishes simply. Thus the expansion also holds there and $Hv$ is polynomial.

## Iterating the change

**[Q0037](../../cases/Q0037.md), Theorem 138.** Assume (332)–(333) and, with the same constants at every finite pole of $v$ on the normalized curve and every affine pole divisor on the input,

$$
u=c/v+d/v^2+O(v^{-3}).
\qquad\text{(341)}
$$

The error has order at least three times the pole order. Then $\mathbb C(u,v)$ has polynomial generators $X,Y$ in the input ring satisfying $J_{x,y}(X,Y)\in\mathbb C^\times$.

Take $\xi,\delta$ from (334). Put $c_0=c,\ d_0=d-cp(0)$. The corresponding expansion in $1/\xi$ has coefficients $c_0,d_0$. Set

$$
\begin{aligned}
B&=\xi^3u-c_0\xi^2-d_0\xi,\qquad Z=1/\xi,\\
u&=c_0Z+d_0Z^2+BZ^3,\\
t'&=t-\delta,\qquad G'=ZG,\qquad H'=\xi H .
\end{aligned}
\qquad\text{(342)}
$$

The two charts with $\xi\ne0$ and $Z\ne0$ are isomorphic. The expansion makes $B$ polynomial on the input and on the finite parameter line of the curve. Its degree on that line is $m-3\delta=3t'+1$, and the finite pole sum of $Z$ there is $t'$. At every finite pole of $Z$ on the curve or input we have

$$
B=-d_0/Z-c_0/Z^2+O(Z^{-3})
\qquad\text{(343)}
$$

since $u$ is regular there. Moreover $H',H'Z$ are polynomial on the input, and the Jacobian of the change $(u,v)\mapsto(B,Z)$ is $-\xi$. Thus $J_{x,y}(B,Z)=-jH'$.

### Checking the equation at the missing line

Set $N_0=N-p(U)D$. Then $\deg N_0=t'$ and $(D,N_0)=1$. The resultant in (335) gives

$$
G=C Z^{-m}\mathop{\mathrm{Res}}\nolimits_S(U(S)-u,D(S)-ZN_0(S))
\qquad\text{(344)}
$$

for a nonzero constant $C$. Substitute the expression for $u$ in (342). As $Z\to0$ the second polynomial has constant leading coefficient and all $t$ roots tend to roots of $D$, counted with multiplicity. At those moving roots,

$$
U(S)-u=Z^3(\mathcal B(S)-B),\qquad
\mathcal B=(N_0/D)^3U-c_0(N_0/D)^2-d_0(N_0/D).
$$

Here $\mathcal B$ is the polynomial on the parameter line just obtained. For general $B$ the factor in parentheses has nonzero limit at every root. Thus the resultant has order $3t$ and $G$ has a simple pole in $Z$. Consequently $G'$ is polynomial and has no factor $Z$. On $Z\ne0$ it is irreducible up to units and noninvertible by the chart isomorphism. Hence it is irreducible everywhere. Its curve is birationally parametrized by $(\mathcal B,D/N_0)$.

If $t'>0$, (343), the determinant and $G'H'=1$ give (332)–(333), (341) again with strictly smaller $t$. This is the point of admitting more than one change. In the special case $\delta=t$ already at the first step, $B$ is linear on the parameter line and $Z=\psi(B)$ there, of degree $t$. Returning to the original chart gives the equation of [Q0036](../../cases/Q0036.md), Corollary 137,

$$
G=C_1(\xi\psi(B)-1),\qquad C_1\ne0 .
\qquad\text{(340)}
$$

The localized graph equation has no extra factor at $\xi=0$.

### At the last step

When $t'=0$ write $G'=C_2(Z-\psi(B))$, with $C_2\ne0$. Put $X=H'$ and $J_{x,y}(B,Z)=j'H'$. Then

$$
Z=1/(C_2X)+\psi(B),\qquad J_{x,y}(X,B)=j'C_2X^3.
\qquad\text{(345)}
$$

At each prime dividing $X$ the expansion (343) gives $B=O(X)$. Expanding $1/Z$ to order two gives

$$
\begin{aligned}
B&=e_1X+e_2X^2+X^3Y,\\
e_1&=-d_0 C_2,\qquad e_2=(d_0\psi(0)-c_0)C_2^2 .
\end{aligned}
\qquad\text{(346)}
$$

The quotient $Y$ is polynomial because the divisibility holds with the full multiplicities of all the primes of $X$. Hence $J_{x,y}(X,Y)=j'C_2$ and $\mathbb C(X,Y)=\mathbb C(B,Z)=\mathbb C(u,v)$.

### Factoring the original map

Under [(319)](models.md#why-a-second-plane-appears-in-a-proof), Lemma 135 gives (341), and the generated field is $M$. [Wang, Theorems 38 and 41(i)](#wangflat) give

$$
\mathbb C[x,y]\cap\mathbb C(X,Y)=\mathbb C[X,Y].
$$

Both rings are polynomial rings over the field and the constant Jacobian gives the required separability. Thus $(P,Q)=(P_\ast,Q_\ast)\circ(X,Y)$ with the outer pair polynomial and again Keller by the chain rule. [Q0037](../../cases/Q0037.md), Corollary 139 gives, with $m=3t+1$ for the first step,

$$
\begin{aligned}
[M:\mathbb C(P,Q)]&=9t,\qquad (\deg P_\ast,\deg Q_\ast)=(16tm,12m),\\
(\deg P,\deg Q)&=(4t,3)\thinspace m(3\deg X+\deg Y).
\end{aligned}
\qquad\text{(347)}
$$

The field degree is the sum of the three pole orders. In each step the input degree of $u$ changes from $k$ to $k(m-3\delta)/m$ for $B$, by (334) and (342). The factors telescope to $1/m$. The final $B$ has input degree $3\deg X+\deg Y$ by (346). Initially $v=ru+c_1+\xi$ with $\deg\xi<0$ and $r^2\ne a$. Thus $\deg Q=3k$ and $\deg P=4tk$ by the ratio in [(319)](models.md#why-a-second-plane-appears-in-a-proof). In particular the homogeneous part of $z$ of degree $4t$ in the model is nonzero at $(1,r)$.

Now measure degrees using $X,Y$ as independent variables. By Wang's result every intermediate $u$ is polynomial in them. The final $B$ has degree four. In a backward step the pole order of $Z$ at $S=\infty$ on the curve is $\delta$, that of $B$ is $3t'+1$. At the last step $Z$ has leading part from $\psi(B)$ by (345). At every earlier step the next subtraction polynomial in $B$ has degree $\delta/(3t'+1)$ because the difference vanishes at infinity on the curve. The remainder in the plane is the reciprocal of the next $Z$, of negative degree by backward induction. Thus $\deg Z=\delta\deg B/(3t'+1)$ and $\deg u=3\deg Z+\deg B$. This recovers initial degree $4m$ for $u$, proving (347).

If the original counterexample were minimal in field degree, the factorization would therefore force the full field. In that case $(X,Y)$ is an automorphism by [Wang, Corollary 42](#wangflat). This consequence assumes the pole configuration. [Q0039, Theorem 150](weights.md#what-follows-from-each-theorem) excludes it.

## Running two changes backwards

[Q0037](../../cases/Q0037.md), Theorem 140 is a test on the construction side. Work independently of [(319)](models.md#why-a-second-plane-appears-in-a-proof). Take $C\ne0,\ r^2\notin\lbrace1,3\rbrace$ and polynomials $p,\psi$ of positive degrees $A,s$. Start with $x,y$ in the last line and solve upwards,

$$
\begin{aligned}
q&=uv^2-Cv-u^3,\quad \xi=v-ru,\quad U=\xi^3u-C\xi^2,\quad Z=1/\xi,\\
w&=Z-p(U),\quad B=w^3U+Cw,\quad T=1/w,\\
B&=Cx-C\psi(0)x^2+x^3y,\qquad T=1/x+\psi(B).
\end{aligned}
\qquad\text{(348)}
$$

Write $Q=q(u,v)$ on the input plane. On the intermediate plane put

$$
\begin{aligned}
u&=CZ+UZ^3,\\
q_1&=UZ+2r u^2/Z-Cr u+(r^2-1)u^3,\\
G_1&=1-w\psi(B),\qquad G_0=\xi G_1 .
\end{aligned}
\qquad\text{(349)}
$$

Here $q_1$ is polynomial even at $Z=0$. The global problem becomes

$$
J_{x,y}(P,Q)=-1\quad\Longleftrightarrow\quad J_{U,Z}(F,q_1)=G_1
\qquad\text{(350)}
$$

where the equivalence means existence of a polynomial solution on the respective plane.

### Cancellation and the two chart boundaries

Set $L=1+x\psi(B)$. Then

$$
\begin{aligned}
T&=L/x,\qquad U=L^2V,\qquad V=(BL-Cx)/x^3,\\
Z&=H/L,\quad H=x+Lp(U),\quad u=H(C+VH^2)/L .
\end{aligned}
\qquad\text{(351)}
$$

Since $BL=Cx+O(x^3)$, $V$ is polynomial. Modulo $L$ we have $H=x$, an invertible element, and $V=-C/x^2$. Thus $C+VH^2$ is divisible by $L$, making $u$, $UZ=LVH$ and $u^2/Z=H(C+VH^2)^2/L$ polynomial. So $Q$ is polynomial. Taking determinants gives

$$
\begin{aligned}
J_{x,y}(U,Z)&=-L,\qquad J_{x,y}(u,v)=H,\\
G_1&=1/L,\qquad G_0=1/H .
\end{aligned}
\qquad\text{(352)}
$$

On $w\ne0$ the equation $G_1=0$ is the graph $T=\psi(B)$ with $T\ne0$, and $G_1=1$ at $w=0$. This proves irreducibility. In $u,v$ set $E=1-\xi p(U)$. Then

$$
B=E^3u+C(E-E^3)/\xi,\qquad G_0=\xi-E\psi(B)
$$

are polynomial, and at $\xi=0$ we have $B=u+2Cp(0)$. Thus $G_0$ has no factor $\xi$ and inherits irreducibility from the open chart. The degrees of $U,E,B$ are $4,4A+1,4(3A+1)$, giving $\deg G_0=4t+1$ for $t=A+(3A+1)s$.

To prove (350), note that if $g$ is polynomial and $J(f,g)$ is polynomial, a rational $f$ cannot have a pole on a curve where $g$ varies. At a general point a local equation for the curve and $g$ are coordinates, and differentiation in the first coordinate would increase the pole order.

Given $P$, express it rationally in $U,Z$ via $x=w/G_1,\ y=(B-Cx+C\psi(0)x^2)/x^3$. At $w=0$ we have $B=Cw+Uw^3,\ x=w+\psi(0)w^2+O(w^3)$, so $y$ is regular. The only possible pole is $G_1=0$, where $U=B\psi(B)^3-C\psi(B)^2$ and $Z=p(U)+1/\psi(B)$. As $B\to\infty$ we have $u\sim UZ^3$ and $q_1\sim(r^2-1)u^3$. Thus $q_1$ varies. By (352) the rational function solves the right equation in (350), hence is polynomial.

Conversely, pull $F$ back by (351). The only possible pole is $L=0$. Near it $x\ne0$ and we may use $B,T$ as coordinates, since $x=1/(T-\psi(B))$. There

$$
\begin{aligned}
U&=BT^3-CT^2,\qquad Z=1/T+p(U),\\
\xi&=T/(1+Tp(U)),\qquad u=B-2Cp(0)+O(T).
\end{aligned}
\qquad\text{(353)}
$$

On $L=0$, equivalently $T=0$ in this chart, $Q=(r^2-1)u^3-Cru$ varies, so the same argument proves polynomiality of $P$.

### Five points and a moving order of approximation

Away from $Z=0$ the critical points of $q_1$ correspond to $2uv=C,\ v^2=3u^2$. All four lie off $\xi=0$ since $r^2\ne3$. The Hessian determinant $-12u^2-4v^2$ is nonzero there. Near $Z=0$ use $q_1=(U+rC^2)Z+O(Z^3)$ to get one more nondegenerate critical point. In particular the general cubic $q=\text{constant}$ is smooth, including at its three distinct points at infinity. As (348) is birational, the general completed fiber of $Q$ has genus one. Components of the complements of the two isomorphic opens do not supply components of a general fiber. A mate in (350) would therefore produce a noninvertible Keller pair.

For $n\ge0,\ A\ge1,\ s\ge5(2n+1)$ we can choose $p,\psi$ to make $Q$ have **no finite critical points** and to solve the right equation of (350) simultaneously modulo the powers of exponent $2n+2$ of the five maximal ideals. Here is the interpolation.

Choose $p(U)=U^A+\eta$ with general $\eta$. At the five points $(U_i,Z_i)$ we can arrange $w_i\ne0$ and distinct $B_i=U_iw_i^3+Cw_i$. Compare the cubic coefficients in $\eta$ for distinct $U_i$, the quadratic ones for equal nonzero $U_i$, and the constant differences otherwise. In either null direction of the quadratic part of $q_1$ at each point require also

$$
dB=w^3dU+(3Uw^2+C)(dZ-p'(U)dU)\ne0.
$$

This excludes only finitely many parameters. The cubic coefficient is nonzero for $dU\ne0$ and the second term is nonzero for general $\eta$ when $dU=0$.

Take local holomorphic coordinates $a,b$ with $q_1=q_1(U_i,Z_i)+ab$ by the Morse lemma and let $D_i=J_{a,b}(U,Z)$, a unit. Then

$$
(a\partial_a-b\partial_b)F=D_i(1-w\psi(B)).
\qquad\text{(354)}
$$

The diagonal coefficients of $a^j b^j$, $0\le j\le n$, on the right must vanish and these conditions suffice to solve through degree $2n+1$. Write $B=B_i+\ell_1a+\ell_2b+\cdots$. Our choice gives $\ell_1\ell_2\ne0$. The multiplier of the Taylor coefficient of $\psi$ of order $2j$ at $B_i$ is

$$
-D_i(0,0)w_i\binom{2j}{j}(\ell_1\ell_2)^j\ne0 .
$$

Thus the even coefficients are determined successively, with the odd ones free. Interpolation through order $2n$ at five distinct values needs degree less than $5(2n+1)$. A multiple of $\prod_i(B-B_i)^{2n+1}$ gives the desired degree $s$. Returning the local solutions to $U,Z$ and using the Chinese remainder theorem gives a single polynomial approximation. With $s\ge5(2n+1)+2$ we can impose two further coefficients at one point to **fail** the next diagonal condition there, precluding a solution modulo the power of exponent $2n+3$.

Already $j=0$ gives $G_1=0$ at all five points. On the input $L\ne0$, (352) gives a local isomorphism avoiding $G_1=0$. At $L=0$ use (353) to see that $u,\xi$ are local coordinates and $\xi=0$ misses all four critical points of $q$. Thus $Q$ has no finite critical points.

**Scope.** Corollary 141 allows $q=uv^2-Cv-u^3-b_2u^2-b_1u$ and $\xi=v-ru-c_1$ if $C\ne0,\ r^2\ne1$ and the quartic $12u^4+8b_2u^3+4b_1u^2-C^2$ has four simple roots with $C/(2u)-ru-c_1\ne0$. These conditions preserve the four nondegenerate points, and the leading expansion at $Z=0$ still gives one more. The shifted polynomial $q_1-Cc_1$ has a factor $Z$ and the quotient restricts there to $U+\text{constant}$. The line $Z=0$ and every irreducible component of the quotient meet $G_1\ne0$ since $G_1$ is irreducible and $q_1$ varies on $G_1=0$. Under the isomorphism with $L\ne0$ these give a reducible fiber of $Q$, unlike [the two changes for a single component](models.md#a-construction-from-the-literature). The fixed-component all-fibers hypothesis of [Friedland](../polynomials/exactness.md#fri99) is unavailable.

There can be more than two components. For $C=1,\ r=c_1=b_2=0,\ b_1=-1$ the quartic is $(2u^2-1)(6u^2+1)$ and $\xi=1/(2u)$ at its roots. Here $q=(v-u)(uv+u^2-1)$, so with $u=Z+UZ^3$ we get

$$
q_1=Z(1-uZ)\bigl(U+(1+UZ^2)^2\bigr).
$$

Neither parenthesis vanishes identically at $Z=0$. Where $1-uZ=0$ the last one restricts to $(2-Z^2)/Z^4$, so the two have no common component. This gives at least three components in the corresponding fiber of $Q$.

## Sources

### BranchChar

Evelia R. García Barroso and Janusz Gwoździewicz. [Characterization of jacobian Newton polygons of plane branches and new criteria of irreducibility](https://arxiv.org/abs/0805.4257v2). Preprint, v2 (2009), §2, pp. 2–3. Date from the arXiv version record.

### DiscNondeg

Evelia R. García Barroso, Janusz Gwoździewicz and Andrzej Lenarcik. [Non-degeneracy of the discriminant](https://arxiv.org/abs/1211.2462v2). Preprint, v2 (2013), §4, pp. 12–13, including the definition of characteristic exponents and the indices before Corollary 4.2.

### BFH

Jérémy Blanc, Jean-Philippe Furter and Mattias Hemmig. [Exceptional isomorphisms between complements of affine plane curves](https://arxiv.org/abs/1609.06682v4). Preprint, v4 (2019), Theorem 1, p. 2 and Proposition 3.4, p. 16.

### BirComp

Pierrette Cassou-Noguès and Daniel Daigle. [Compositions of birational endomorphisms of the affine plane](https://arxiv.org/abs/1307.3977v2). Preprint, v2 (2013), 2.3 and diagram (2), p. 7.

### BirMorph

Vladimir Shpilrain and Jie-Tai Yu. [Birational morphisms of the plane](https://arxiv.org/abs/math/0309125v1). Preprint, v1 (2003), abstract, Theorem 1.1 and the ensuing computational assumption, p. 1.

### WangFlat

Stuart Sui-Sheng Wang. [A Jacobian criterion for separability](https://doi.org/10.1016/0021-8693%2880%2990233-1). Journal of Algebra 65 (1980), 453–494. Theorem 38(1), (3)–(5), pp. 477–478, Theorem 41(i) and Corollary 42, pp. 479–481.
