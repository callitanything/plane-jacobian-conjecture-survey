# Counting functions near a node

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Genus one](../../guides/genus-one.md) · [Sources](#sources)

For a complex plane Keller pair $(P,Q)$ take $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. If the smooth projective curve of $M/\mathbb C(Q)$ has genus one, the [pole count in Q0054](../../cases/Q0054.md) gives exactly four poles of $P$ on that curve. A local estimate and a global count use the **same order of contact**. A longer string of constant coefficients can improve cancellation at a node. It also limits the dimension of the space visible near the node. The plane provides many independent polynomials, and even the poles on the finite fibers contribute to the count.

## Three counts in the literature

* [Chau, Main Lemma (b) and Assertion 3](../arithmetic/arithmetic.md#chaudiagonal) counts all branches at infinity in inverse images of general lines. For a noninvertible Keller map this number exceeds two. A line with a fixed direction need not belong to that open set.
* [Bado, Lemma 5 and Theorem 1](#badolocal) takes a general level of a fixed first coordinate and the second coordinate on it. For a connected level of genus $g$, if $N$ is the generic map degree and there are $s$ poles, the ramification at the missing points **with finite value** sums to $2g-2+N+s$. The affine part contributes zero. This is the Riemann–Hurwitz equality in [the directional count](../curves/fibers.md#genus-bounds-and-their-scope), after identifying the finite contributions. That count also uses the branch curves in the target.
* The [volume of a valuation](#xuvolume) counts the lengths of quotients by valuation ideals. In dimension two the leading scale is $y^2/2$. For normalized valuations at a smooth surface point [Favre and Jonsson, Remark 3.33](#valtree) relate volume to reciprocal skewness. [Boucksom, Küronya, Maclean and Szemberg, Theorem 2.16](#bkms) compare global sections and such quotients by an injection in the proof of (i) implying (ii). We need an upper estimate at a **singular** point. We will allow a kernel of controlled dimension and obtain a strict inequality. There is no minimization of normalized volume here.

## A pole count for a fixed component

**[Q0054](../../cases/Q0054.md), Theorem 234.** Suppose $P,Q$ are a complex plane Keller pair with $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. If the smooth projective curve $C'$ of $M/\mathbb C(Q)$ has genus one, $P$ has exactly four poles on it.

We use [Theorem 226](nodes.md#the-surviving-orders) and equations [(617)](nodes.md#the-surviving-orders)–[(627)](nodes.md#measuring-cancellation-at-the-node). Write $q=Q$, and subtract a polynomial in $q$ from $P$ to get $z$ with the same pole divisor. Recall

$$
\begin{aligned}
\deg q&=2n,\quad\deg z=dn,\quad d\ge3\text{ odd},\quad J(z,q)=j,\\
(z)_\infty&=\sum_{i=1}^l d_i p_i,\quad d=(2f_i+1)d_i,\quad
N=\sum_i d_i,\quad 2\le l\le4,\\
G&=1/H,\quad K=d+1,\quad u=b/n=\deg H/n>0,\\
\delta&=1-u-2/n\ge0,\quad S=(N+l)/2,\quad R=(ld-N)/N>0 .
\end{aligned}
\qquad\text{(640)}
$$

Here $H\thinspace dz$ is regular and nowhere zero, $f_i\ge0$ are integers with at least one positive, and $S$ is integral. Call poles of order $d$ maximal. Each component $A,B$ of the central fiber carries one or two poles, of total orders $N_A,N_B$ and counts $l_A,l_B$ respectively. Use the [node approached by the generic direction at infinity](nodes.md#where-the-input-line-goes), with completed local ring $\mathcal O$ and order $\nu$ after substitution,

$$
\begin{aligned}
q&=\varepsilon^{-2},\quad v=\varepsilon^d z,\quad
\mathcal O=\mathbb C[[U,V,\varepsilon]]/(UV-\varepsilon^m),\quad m=2,3,\\
\nu&=\mathop{\mathrm{ord}}\nolimits_T/n,\qquad T^n=\varepsilon,\qquad
\alpha=\nu(U)>0,\quad\beta=\nu(V)>0,\\
\alpha+\beta&=m,\qquad \kappa=\alpha\beta/m .
\end{aligned}
\qquad\text{(641)}
$$

Write $r$ for the reduced denominator of $\alpha$ and $a,c$ for the local degrees of $v$ on the two branches. Then

$$
a\le(N_A+l_A)/2,\qquad c\le(N_B+l_B)/2,\qquad a+c\le S.
\qquad\text{(642)}
$$

## Tracking the first varying coefficient

Use $\varepsilon^\lambda=T^{n\lambda}$ for $n\lambda$ integral. The coefficients of the input series for $U$ belong to $\overline{\mathbb C(\zeta)}$, where $\zeta=y/x$. In [(624)–(626)](nodes.md#extending-the-differential) we have $\mathcal D U=U/h$ for a unit $h$, while $\mathcal D$ on the input is $\partial_\zeta$ at fixed $T$ times an element of order $-\delta$. Thus

$$
\nu(\partial_\zeta U)=\alpha+\delta .
\qquad\text{(643)}
$$

Only complex constants have zero derivative in this coefficient field. Indeed, if a nonconstant element had zero derivative, then $\zeta$, separably algebraic over the field it generates over $\mathbb C$, would also have zero derivative.

For $0\le t<\delta$ let $r(t)$ be the least common denominator of the exponents of $\varepsilon$ present in $U$ through $\alpha+t$. Set

$$
\gamma=\int_0^\delta \frac{dt}{r(t)},\qquad
\theta=\kappa+\gamma,\qquad 0\le\gamma\le\delta/r .
\qquad\text{(644)}
$$

The integral is a finite sum, zero for $\delta=0$.

**Lemma 235.** Take the least weight $L$ and root multiplicity $M_0$ of [(627)](nodes.md#measuring-cancellation-at-the-node). Then $p=r M_0$ satisfies

$$
\begin{aligned}
K+u&\le L+p\gamma,\qquad p\le L/\kappa\le a+c\le S,\\
L&\le\min(a\alpha,c\beta),\\
L\in\mathbb Z&\ \Longrightarrow\ p\le L/\kappa-r .
\end{aligned}
\qquad\text{(645)}
$$

For $I_y=\lbrace F\in\mathcal O:\nu(F)>y\rbrace$ one also has

$$
\dim_\mathbb C\mathcal O/I_y\le\frac{y^2}{2\theta}+O(y)
\qquad(y\to+\infty).
\qquad\text{(646)}
$$

Start with $U=\varepsilon^\alpha Z_0,\ V=\varepsilon^\beta/Z_0$ where $Z_0$ is now an **indeterminate**. The Laurent coefficient at any weight $y_0$ has exponents in

$$
-y_0/\beta\le i\le y_0/\alpha,\qquad i\alpha\equiv y_0\pmod{\mathbb Z}.
$$

The spacing is at least $r$, so there are at most $1+y_0/(\kappa r)$ exponents. At any nonzero argument the multiplicity is strictly less than the number of terms of a nonzero coefficient. Indeed for $k$ terms, the first $k$ iterates starting at order zero of $Z_0\partial_{Z_0}$ give a Vandermonde matrix up to nonzero column factors. In [(627)](nodes.md#measuring-cancellation-at-the-node) exponent zero is absent. At integral $L$ it would have been an allowed multiple of $r$, gaining the extra $r$ in the last line of (645).

List the nonzero terms of $U$ up to and including the first varying coefficient as $C_i\varepsilon^{\alpha+t_i}$, with $0=t_0<\cdots<t_k=\delta$. By (643) the $C_i$ are nonzero complex constants for $i<k$ and $C_k$ is transcendental over $\mathbb C$. Let $r_i$ be the least common denominator through this index and $\theta_i=\kappa+\int_0^{t_i}dt/r(t)$. Starting at $\theta_0=\kappa,\ r_0=r$, substitute successively

$$
Z_i=C_i+\varepsilon^{h_i}Z_{i+1},\quad
h_i=t_{i+1}-t_i,\quad
\theta_{i+1}=\theta_i+h_i/r_i .
\qquad\text{(647)}
$$

The initial Laurent polynomial expands at a nonzero point. Through each fixed weight only finitely many terms occur and stage $i$ has weights in $r_i^{-1}\mathbb Z$. If a nonzero element has least weight $y_i$ and its coefficient has multiplicity $M_i$ at $C_i$, then

$$
\begin{aligned}
y_i&\le y_{i+1}\le y_i+h_i M_i,\\
\deg_{Z_{i+1}}[\varepsilon^{y_{i+1}}]F
&\le (y_{i+1}-y_i)/h_i\le M_i .
\end{aligned}
\qquad\text{(648)}
$$

Indeed no other starting weight contributes to $Z_{i+1}^{M_i}$ at $y_i+h_iM_i$. At a common weight the exponent differences are multiples of $r_{i+1}/r_i$, the least positive integer multiplying $h_i$ into $r_i^{-1}\mathbb Z$. Hence $r_{i+1}M_{i+1}\le r_iM_i$. At the final stage the transcendental coefficient prevents further cancellation. For [(627)](nodes.md#measuring-cancellation-at-the-node) the initial weight is $L$ and the final order $\nu(h\varepsilon^K G)=K+u$. Summing (648) gives $K+u\le L+p\gamma$. The first interval of exponents and (642) give the other bounds in (645).

For arbitrary elements one has $M_i\le y_i/(r_i\theta_i)$. The initial case is the Vandermonde bound. At the next stage the leading polynomial has degree at most

$$
\min\left\lbrace\frac{y_{i+1}-y_i}{h_i},\frac{y_i}{r_i\theta_i}\right\rbrace
\le\frac{y_{i+1}}{r_i\theta_i+h_i}.
$$

Spacing therefore gives at most $1+y_{i+1}/(r_{i+1}\theta_{i+1})$ possible exponents, proving the multiplicity bound by induction. For a **fixed** $y_{i+1}$ their congruence class is determined by $y_{i+1},h_i,r_i$ alone and the degree bound is independent of the element. Consequently the space of possible initial coefficients at final weight $y_k$ has dimension at most $1+y_k/(r_k\theta)$. For $k=0$ use the initial Laurent bound directly. Successively take the kernels of these coefficient maps and sum over $y_k\in r_k^{-1}\mathbb Z\cap[0,y]$ to obtain (646).

## Extra functions from the finite fibers

**Lemma 236.** One has

$$
0\lt u\lt R,\qquad N\theta<2d,\qquad S\theta\lt K+2u-u^2/R .
\qquad\text{(649)}
$$

In particular the total loss in (645) satisfies

$$
(\kappa S-L)+(S-p)\gamma\lt u-u^2/R .
\qquad\text{(650)}
$$

Let $\mathcal A$ be the integral closure of $\mathbb C[z,q]$ in $M$. It lies in $\mathbb C[x,y]$. For any finite list of elements of $\mathcal A$, a common factor $\varepsilon^C$ with $C\ge0$ integral makes them regular at the node. Clear the denominators in their monic equations using $z=\varepsilon^{-d}v,\ q=\varepsilon^{-2}$ and use normality. Also $\varepsilon^K G$ is regular at the node by [(624)](nodes.md#extending-the-differential) and [(627)](nodes.md#measuring-cancellation-at-the-node).

### Vertical poles

On $\mathop{\mathrm{Spec}}\nolimits\mathcal A$ take the prime divisors $D$ over finite $q=\lambda$ where $G$ has pole order $h_D>0$, and let $n_D$ be their degree over $z$. Then

$$
B_\ast=\sum_D h_D n_D=\sum_i f_i d_i=(ld-N)/2 .
\qquad\text{(651)}
$$

Indeed extend to the finite normalization over $\mathbb P^1_z\times\mathbb A^1_q$. Each component of $q=\lambda$ maps finitely onto the $z$ sphere. At $z=\infty$ use the [smooth charts (256)](../curves/differentials.md#why-a-single-parameter-works-at-a-pole) with coordinates $s=z^{-1/d_i},q$. Exactly one component passes through the specialization of each $p_i$, contributing $d_i$ to its degree. Write $H=-s^{d_i+1}h_i(s,q)/d_i$. By [the finite-level comparison](../curves/differentials.md#recovering-an-exact-degree-from-a-period), $h_i(s,q)$ equals $h_i(0,q)$ times a holomorphic unit. The vertical pole order of $G$ is the vanishing order of $h_i(0,q)$ at $\lambda$. These orders sum to $f_i$ over finite levels by [(625)](nodes.md#extending-the-differential).

Choose $N$ elements $B_i\in\mathcal A$ independent over $\mathbb C[z,q]$. In addition choose $B_\ast$ elements $B'_i\in\mathcal A$ giving a $\mathbb C(z)$-basis of

$$
\bigoplus_D\mathcal O_D/\mathfrak m_D^{h_D},
$$

where $\mathcal O_D$ is the local ring at the generic point of $D$. Indeed inverting nonzero polynomials in $z$ gives a one-dimensional normal ring with distinct maximal ideals for those $D$ and residue degrees $n_D$. Use the Chinese remainder theorem and clear denominators in $z$.

### Counting the kernel as well as the image

Take $t$ a large integer, $0\le x_\ast\le1/K,\ k=\lfloor tx_\ast\rfloor$. Fix $C$ for the two lists above. Let $W_t$ be spanned over $\mathbb C$ by

$$
\begin{aligned}
B_i z^{a'}q^{c'}&\qquad da'+2c'\le t-C,\\
G^s B'_i z^{a'}&\qquad 1\le s\le k,\quad da'\le t-C-sK ,
\end{aligned}
\qquad\text{(652)}
$$

with $a',c'$ nonnegative integers. These functions are independent. If a relation involves a highest $s>0$, divide by $G^s$ and reduce at each $D$ modulo $\mathfrak m_D^{h_D}$. Lower powers disappear. The basis forces every polynomial coefficient in $z$ at this $s$ to vanish. The first row alone is independent by construction.

Set $A_0=N/(2d),\ B_0=B_\ast/d$. The first triangle has area $(t-C)^2/(4d)$. The second row contributes $(t-sK)/d+O(1)$ per $s$ and $B'_i$. Thus

$$
\dim W_t=\tfrac12 t^2(A_0+2B_0 x_\ast-B_0 Kx_\ast^2)+O(t).
$$

For $F\in W_t$, $\varepsilon^t F$ is regular at the node and $H^k F$ is polynomial on the plane. Fix small $\xi>0$ and let $y=t+ku-\xi t$. In the kernel of $F\mapsto\varepsilon^t F\bmod I_y$ every nonzero element satisfies

$$
t+ku-\deg(H^k F)/n=\nu(\varepsilon^t F)>t+ku-\xi t .
$$

Multiplication by $H^k$ embeds the kernel in the space of polynomials of total degree below $n\xi t$ in **two variables**, of dimension at most $n^2\xi^2 t^2/2+O(t)$. Use (646) for the image, multiply by $2/t^2$ and pass to the limit. This gives

$$
A_0+2B_0 x_\ast-B_0 Kx_\ast^2
\le (1+u x_\ast-\xi)^2/\theta+n^2\xi^2 .
$$

The right derivative at $\xi=0$ is negative, so taking a small positive $\xi$ gives the strict inequality

$$
\theta(A_0+2B_0x_\ast-B_0 Kx_\ast^2)<(1+u x_\ast)^2 .
\qquad\text{(653)}
$$

At $x_\ast=0$ this gives $N\theta<2d$, hence $K+u\le S\theta<2dS/N=K+R$. Now $R=B_0/A_0,\ S=K A_0+B_0$. Take $x_\ast=(1-u/R)/(K+u)\in(0,1/K)$. Direct substitution gives

$$
\frac{A_0+2B_0 x_\ast-B_0Kx_\ast^2}{(1+u x_\ast)^2}
=\frac{S}{K+2u-u^2/R}.
$$

This proves (649), and comparison with (645) proves (650).

## When the maximum is attained

**Lemma 237.** For $m=2$ or $l\le3$ we have

$$
\begin{aligned}
p&=S=a+c,\quad 2a=N_A+l_A,\quad 2c=N_B+l_B,\\
a\alpha&=c\beta=L\notin\mathbb Z,\qquad
\alpha=mc/S,\quad\beta=ma/S,\\
M_0&=\gcd(S,mc)=\gcd(S,ma).
\end{aligned}
\qquad\text{(654)}
$$

In general, $p<S$ implies

$$
K-\kappa S<\frac{R(S-2)^2}{4(S-1)}<\frac{ld-N}{8}.
\qquad\text{(655)}
$$

Indeed $S-p\ge1$ and both terms on the left of (650) are nonnegative. Thus $\gamma<u-u^2/R$. In (645) this gives

$$
K-\kappa S<(S-2)u-(S-1)u^2/R\le R(S-2)^2/(4(S-1)).
$$

Use $(S-2)^2/(S-1)\le S-2\le N/2$, strict in the first step if $S>2$ and strict in the second if $S=2$. This proves (655). For $m=2$ we have $\kappa\le1/2$ and

$$
8(K-\kappa S)-(ld-N)\ge(8-l)d+8-2l-N>0
$$

by $l\le4$ and $N<ld$. For $l\le3$ use $\kappa\le3/4$ and $N\le(l-1)d+d/3$ to give

$$
8(K-\kappa S)-(ld-N)\ge(8-l)d+8-3l-2N\ge d/3-1\ge0.
$$

Both contradict (655). Therefore $p=S$, saturating the chain of inequalities in (645) and (642). Then $L/\alpha=a,\ L/\beta=c$, and integral $L$ is impossible. Use $\alpha+\beta=m$ and $rM_0=S$ to get the last formulas of (654).

## Locating the maximal poles

**Lemma 238.** We have $r\ge2$. If $\alpha\le\beta$, component $A$ has a maximal pole. For $m=2$ and this ordering, $A$ has two maximal poles and $\alpha=1-1/r$.

Suppose first $r=1$. Then $L$ is integral, so (645) forces $p<S$ and Lemma 237 leaves only $m=3,\ l=4$. Interchange sides to have $\alpha=1,\ \beta=2,\ \kappa=2/3$. If $N\le2d$ then

$$
K-\tfrac23 S-\tfrac{ld-N}{8}=\frac{12d-8-5N}{24}\ge-1/12 .
$$

But for $l=4$ the middle expression in (655) equals $(ld-N)/8-RN/(4(N+2))$. Since $R\ge1,\ N\ge4$, this is impossible.

Now $N>2d$ requires at least two maximal poles. If two lie on one component, take a function $X\in\mathcal A$ with simple poles just at those points, by [(317)](../curves/restriction.md#what-is-being-extended) at $\rho=1/d$ and constancy of the polar coefficients in [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). As in [the construction of (632)](nodes.md#separating-the-two-directions), $\varepsilon X$ is regular at finite $v$ by [(305)](../curves/restriction.md#what-is-being-extended) and has no poles on the opposite component by the maximum principle in the pole discs. There it is constant, and this constant is zero since the involution preserves the component and changes the sign of $\varepsilon X$. Thus at the node $\varepsilon X$ belongs to $(U,\varepsilon)$ or $(V,\varepsilon)$. Either gives $\nu(\varepsilon X)\ge1$, forcing $\deg X\le0$ for a nonconstant polynomial.

So there is exactly one maximal pole per side, $N_A\le4d/3,\ N_B\ge d$. Now $L\le a,\ p\le L/\kappa-1$. Equations (642), (645), (649) give

$$
d+\tfrac13+u\le(\tfrac32 a-1)\theta
<\frac{d(3N_A/2+1)}{N_A+d}\lt d+\tfrac13 .
$$

For the first step use $K+u\le(3a/2-1)\theta+2/3$. The last difference has numerator $d^2-dN_A/2-2d/3+N_A/3>0$. This proves $r\ge2$.

Order the sides by $\alpha\le\beta$. Equations (644) and (645) yield

$$
K\lt L+M_0\le a\left(\alpha+\frac m{\beta r}\right)\le\tfrac52 a.
\qquad\text{(656)}
$$

If $A$ has no maximal pole, $a\le d/3+1$, so $K\ge3a-2$. As $K\ge4$ is even, $2\le a<4$, with $a=3$ impossible since $7\le K<15/2$. For $a=2$, $L\le3,\ M_0\le2$ force $M_0=2$. Equality in $M_0\le am/(\beta r)\le2$ requires $r=2,\ \alpha=\beta=m/2$ and $L=a\alpha=m$. This violates the last line of (645).

If $m=2$, write $\alpha=1-t,\ \beta=1+t$ with $t\ge1/r$. Then

$$
\alpha+2/(\beta r)\le1+t(1-t)/(1+t)\le5/4 .
$$

Unless $A$ has two maximal poles, $a\le2d/3+1\le3K/4$, contradicting (656). Also $a\le K$ requires $1-t+2/((1+t)r)>1$, so the integer $rt$ is strictly between zero and two.

## If one side has a single pole

**Lemma 239.** Suppose $l\le3$. Then $m=3,\ l=3$. One side has a single maximal pole. The other has one maximal pole and one smaller pole.

Use (654). Suppose $B$ carries only one pole and it is smaller. Here we allow either order of $\alpha,\beta$. Then $c\le(d/3+1)/2\le K/4,\ a\le K$ and

$$
M_0>K-\frac{mac}{a+c}\ge K-\frac{3Kc}{K+c}\ge8c/5 .
$$

Since $M_0\mid mc$, we must have $M_0=mc$. Then $4c\le K<L+M_0<2mc$ gives $m=3$. Thus $a=(3r-1)c\le K<6c$ and Lemma 238 gives $r=2,\ a=5c$. With fewer than two maximal poles on $A$ one gets $a\le(2K+1)/3\le4c$, impossible. With two, $a=K$ is even so $L=a\alpha=a/2$ is integral, against (654).

This rules out two poles since at least one is smaller. With three poles, let $B$ be the side with a single pole, so $c=K/2$. For $m=2$ Lemma 238 would require two maximal poles on the other side, leaving no smaller one. Hence $m=3$.

If $A$ had no maximal pole, then $a\le d/3+1\le K/2$ and $S=a+c\le(5K+4)/6\le K$. For $S=K$ we would have $a=c,\ \alpha=\beta$, hence a maximal pole on both sides by Lemma 238. For $S<K$ we have $\alpha\ne\beta$. If $r=2$ then $\lbrace\alpha,\beta\rbrace=\lbrace1/2,5/2\rbrace$, so $\theta\le5/12+1/2<1$, contradicting $K<S\theta$. For $r\ge3$ we have $\theta\le13/12$, whence $12(K-S)<S$ but $6(K-S)\ge K-4$. Then $2K-8<S\le K$ forces $K<8$ and there is no positive integer $K-S<S/12$.

## A quartic that reads the thickness

**Lemma 240.** Given a maximal pole on each component, select one on each. There exist $X,Y\in\mathcal A$ with respectively simple and double poles just at these two points, satisfying

$$
\begin{aligned}
Y^2&=C(X)+qB(X)+\rho^2 q^2,\quad \rho\ne0,\\
C&=X^4+\cdots,\qquad B=-2\rho X^2+\cdots,\\
DX&=\lambda Y,\qquad D=\frac{d}{H\thinspace dz},\qquad\lambda\in\mathbb C^\times,\\
W&=B/(2\rho),\qquad R_\pm=Y\pm(\rho q+W),\\
R_+ R_-&=C(X)-W(X)^2=F(X),\qquad\deg F=4-m .
\end{aligned}
\qquad\text{(657)}
$$

Here $B(X)$ denotes a polynomial. Apply [the proof of (632)](nodes.md#separating-the-two-directions) only through restriction to the central components. This uses one maximal pole per side and works before any use of $m=1$ or of further poles. In particular $X,Y$ generate the field over $\mathbb C(q)$, $x_0=\varepsilon X$ is a coordinate on each component, and $y_0=\varepsilon^2Y$ restricts to $x_0^2-\rho$ and $-x_0^2+\rho$. Agreement at two nodes gives $\rho\ne0,\ x_0^2=\rho$ there and yields the indicated highest terms.

We have $\deg F\le3$ and $F\ne0$ by genus one. Put $h=\deg F,\ U_\ast=\varepsilon^2 R_+,\ V_\ast=\varepsilon^2 R_-$. At the node

$$
U_\ast V_\ast=\varepsilon^{4-h}\big([X^h]F\cdot x_0^h+O(\varepsilon)\big)
$$

with the factor in parentheses a unit. Each new function vanishes on one branch and restricts to $\pm2(x_0^2-\rho)$ with a simple zero on the other. Absorb the unit and use $\varepsilon,U_\ast,V_\ast$ as generators. Modulo $\varepsilon$ these last two generate the maximal ideal, so the presentation with $U_\ast V_\ast=\varepsilon^{4-h}$ is surjective by completeness and an isomorphism since both rings are two-dimensional domains. The first Fitting ideal of continuous relative differentials is the ideal of the two branch variables. The length of its quotient is the exponent in the product equation. Thus $4-h=m$.

### Finishing the pole count

In the configuration of Lemma 239, $F$ is linear. At the remaining pole $p'$ we have $X(p')$ constant and $Y(p')$ affine-linear in $q$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). The difference of the squares of $Y(p')$ and $\rho q+W(X(p'))$ is constant, with the second expression of nonzero slope. Therefore one of $R_\pm$, say $R_0$, vanishes there and $X(p')$ is the unique root of $F$.

The quartic is generically squarefree, since removing a repeated factor would give genus zero. Thus the finite part of the general curve is smooth. A point there with $R_0=0$ must be $p'$, because both coordinates are determined. Since $z$ is finite on the affine input plane, all prime zeros of $R_0$ there are vertical. The same holds for $H$. As in [the proof of (629)](nodes.md#excluding-thickness-four), passing to the closure of the image in the normalization over $\mathbb P^1_z\times\mathbb A^1_q$ preserves each such order. At a selected pole put $s=z^{-1/d}$. Then $sX,H/s^{d+1}$ are units. So is one of $s^2 R_\pm$, and then the other factor divided by $s$ is a unit by linearity of $F$. No vertical zero reaches either selected pole.

At $p'$ put $s=z^{-1/d'}$ with $d'$ the pole order there and write $H\thinspace dz=h'(s,q)\thinspace ds$. At fixed $q$,

$$
D R_\pm=\lambda\big(F'(X)/2\ \pm W'(X)R_\pm\big).
\qquad\text{(658)}
$$

The identity $R_0(0,q)=0$ extends to every finite $q$. Since $F'$ is a nonzero constant and $h'(s,q)/h'(0,q)$ is a unit, integrating $\partial_s R_0=h'(s,q)D R_0$ gives $R_0=s h'(0,q)$ times a unit. Its vertical orders agree with those of $H$. Unique factorization on the plane identifies $R_0$ with a constant multiple of $H$, yet $R_0$ has a pole at one selected point where $H$ vanishes. This excludes $l\le3$ and proves Theorem 234.

## An independent family with a two-pole differential

**Proposition 241.** For integers $r_\ast\ge1,\ j_\ast\ge2$ and $p_\ast\in\mathbb C[y]$ set

$$
X=p_\ast(y)+y^{j_\ast}x,\qquad A_\ast(X)=(X^2-1)^{2r_\ast+1},
\qquad Q=A_\ast(X)y^2-X .
\qquad\text{(659)}
$$

If $p_\ast'(0)\ne0$, $Q$ has no critical point. The general curve has genus one and its invariant has a pole of order two at infinity. A mate would have two poles with orders in ratio $4r_\ast+1$. Even without the condition on $p_\ast'(0)$, there is no **rational** mate.

For $y\ne0$ use $X,y$ as coordinates. Vanishing of $2A_\ast y$ forces $X=\pm1$ and $A_\ast'=0$, so $Q_X=-1$. On $y=0$ the input derivative is $Q_y=-p_\ast'(0)$. Put $t=Q,\ Z=y(X^2-1)^{r_\ast+1}$. The general fiber is birational to

$$
Z^2=(X+t)(X^2-1),\qquad \mathfrak j=64(t^2+3)^3/(t^2-1)^2 .
\qquad\text{(660)}
$$

Recover $y,x$ rationally. The discriminant of the cubic is $4(t^2-1)^2$, and the formula follows by translating the cubic or using [the Legendre parameter](sections.md#silvleg). Since $J_{x,y}(X,y)=y^{j_\ast}$ and $J_{X,y}(X,Q)=2A_\ast y$, after replacing a rational mate $P$ by $P/J(P,Q)$ to normalize the determinant to one, we would have over $\mathbb C(t)$

$$
dP=\omega=\frac{dX}{2A_\ast(X)y^{j_\ast+1}} .
\qquad\text{(661)}
$$

Denote by $T_0,T_+,T_-,O$ the points above $-t,1,-1,\infty$. Now $dX/(2Z)$ is regular without zeros and

$$
\begin{aligned}
\omega&=\frac{dX}{2Z}(X^2-1)^{-r_\ast}y^{-j_\ast},\\
(y)&=T_0+(4r_\ast+1)O-(2r_\ast+1)(T_++T_-).
\end{aligned}
$$

Thus the pole orders of $\omega$ at $T_0,O$ are $j_\ast$ and $(4r_\ast+1)(j_\ast-1)+1$. Its only zeros are at $T_\pm$, each of order $(2r_\ast+1)(j_\ast-1)+1$. A primitive has pole orders one smaller and at most three branch values, $\infty,P(T_+),P(T_-)$. Fewer than three is impossible in genus one by Riemann–Hurwitz.

Specialize $t$ to a complex number transcendental over the finitely generated field over $\mathbb Q$ containing the coefficients of $p_\ast,P$. Smoothness, (661) and the divisor calculation persist. [Belyi, Theorem 4](#belyi80) would give a model over $\overline{\mathbb Q}$ and hence algebraic invariant, contrary to (660).

A direct check uses residues and periods. For $j_\ast=2k+1$ the form is $A_\ast^k dX/(2(X+t)^{k+1})$. Its residue at $T_0$ is $(A_\ast^k)^{(k)}(-t)/k!\ne0$, including the factor two from the cover. For $j_\ast=2k$ put $b_\ast=(2r_\ast+1)k-r_\ast$. Then $\omega=(X^2-1)^{b_\ast}dX/(2Z(X+t)^k)$. Take a real transcendental specialization $t>1$ as above. Up to orientation, the period out and back on the two sheets over $[-1,1]$ is

$$
-\mathrm i(-1)^{b_\ast}\int_{-1}^1
\frac{(1-X^2)^{b_\ast-1/2}}{(X+t)^{k+1/2}}\thinspace dX\ne0.
$$

The form is regular at both ends and the real integrand is positive inside. Theorem 234 alone concerns polynomial mates, so this separate test is essential for the rational question.

## Sources

### BadoLocal

Idriss Olivier Bado. [Local Valuative Constraints for Plane Keller Maps](https://www.researchgate.net/publication/406998387_Local_Valuative_Constraints_for_Plane_Keller_Maps). Author upload of 13 June 2026, [DOI](https://doi.org/10.13140/RG.2.2.31868.30089). §6, Lemma 5 and Theorem 1, pp. 7–8, connected case. See the two different types of points at infinity in the sum.

### ValTree

Charles Favre and Mattias Jonsson. [The valuative tree](https://arxiv.org/abs/math/0210265v2). Version 2 (2003), Remark 3.33, equation (3.3), PDF p. 64. The formula is for the local plane setting there.

### BKMS

Sébastien Boucksom, Alex Küronya, Catriona Maclean and Tomasz Szemberg. [Vanishing sequences and Okounkov bodies](https://arxiv.org/abs/1306.2181v2). Version 2 (2015), Theorem 2.16, p. 9, proof of the implication from linear growth to positive volume.

### XuVolume

Chenyang Xu and Ziquan Zhuang. [Uniqueness of the minimizer of the normalized volume function](https://arxiv.org/abs/2005.08303v1). Version 1 (2020), Definitions 2.4 and 2.5, p. 5. The latter incorporates log discrepancy. Inequality (646) only concerns ordinary colengths, with a strict threshold in $I_y$.

### Belyi80

G. V. Belyi. [On Galois extensions of a maximal cyclotomic field](https://doi.org/10.1070/IM1980v014n02ABEH001096). Mathematics of the USSR-Izvestiya 14 (1980), 247–256, [English translation](https://www.mathnet.ru/eng/im1682), §4, Theorem 4, p. 255. We use the implication from three branch values to a field of definition for the curve.
