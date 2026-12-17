# Three sections of a cubic and the modulus at infinity

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Genus one](../../guides/genus-one.md) · [Sources](#sources)

For a complex plane Keller pair with $\deg Q/\deg P=e/d<1$ in lowest terms and $e\ge2$, take $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. If the [outer part](discs.md#the-comparison-to-be-proved) is connected, the smooth projective curve of $M/\mathbb C(Q)$ has genus at least two. Three small poles leave three affine-linear sections on a cubic. They offer two ways to attack the problem. A construction can try to miss all three. In the other direction, three rational functions with different poles can cancel **two** leading terms on the input plane. It is the second observation that prevents a Keller mate.

## Comparison with the literature

[Adachi, Propositions 5.2(a) and 6.6](../curves/boundary.md#adaelliptic) contracts three arms with their sections to points on a line and compares homogeneous terms on the resulting plane, under the hypotheses of his Definition 4.1. Proposition 6.6 also assumes $y_0=c_1=0$. Below, (608) measures the degrees of three quotients back on the original plane. The section values need only have small degree in the base variable. Compare [Cassou-Noguès, §3](models.md#rationalchange) for the removal of critical points and [Friedland, Corollary (5.2)](../polynomials/exactness.md#fri99) for the extra force of irreducibility of **all** fibers. Neither Theorem 219 nor Theorem 223 requires that irreducibility.

## The last connected case

Work over $\mathbb C$. On the input plane let

$$
\begin{aligned}
z&=P,\qquad q=Q,\qquad J(z,q)=j\in\mathbb C^\times,\\
\mathbb C(z,q)&\subsetneq M\subseteq\mathbb C(x,y),\\
\gamma&=\deg q/\deg z=e/d,\qquad 2\le e\lt d,\qquad \gcd(e,d)=1.
\end{aligned}
\qquad\text{(596)}
$$

Use the smooth projective curve $C'$ of $M/\mathbb C(q)$ and its genus $g'$. For large positive $q$, [the outer part](discs.md#the-comparison-to-be-proved) lies above the complement of small open discs about the limiting finite branch values of $v=z/q^{d/e}$.

**[Q0052](../../cases/Q0052.md), Theorem 219.** If the outer part is connected, $g'\ge2$.

By [Theorem 108](../curves/genus.md#statement-and-implications) only $g'=1$ needs attention. [Theorem 196](rotation.md#two-assertions-about-the-same-cubic) gives $e=h=2$. Renumbering the four distinct poles in [Theorem 209](charts.md#the-remaining-divisor-and-the-separate-descent-statement) gives

$$
\begin{aligned}
d&=3t,\qquad t\text{ positive and odd},\qquad \deg q=2n,\quad\deg z=dn,\\
(z)_\infty&=d p_0+t(p_1+p_2+p_3).
\end{aligned}
\qquad\text{(597)}
$$

Use [Theorem 110](../curves/differentials.md#a-polynomial-space-on-the-plane) with $q$ first. There is $H\in M\cap\mathbb C[x,y]$ such that $H\thinspace dz$ is holomorphic and nowhere zero on $C'$. Set $b=\deg H,\ G=1/H$. At fixed $q$,

$$
D R=\frac{dR}{H\thinspace dz}=\frac{J(R,q)}{jH},\qquad Dz=G.
\qquad\text{(598)}
$$

The two derivations agree on $z,q$ and hence on a finite separable extension. For rational functions on the plane take the difference of total degrees.

## A cubic with three sections of low degree

**Lemma 220.** There exist $X,Y\in M\cap\mathbb C[x,y]$ such that

$$
\begin{aligned}
M&=\mathbb C(q,X,Y),\qquad DX=Y,\\
Y^2&=F(X,q)=X^3+\sum_{k=0}^2 c_k(q)X^k,\qquad \deg c_k\le3-k,\\
(X)_\infty&=2p_0,\qquad (Y)_\infty=3p_0,\qquad
\deg X\le2n,\quad\deg Y\le3n,\\
X_i&=X(p_i)=\mu_i q+\alpha_i,\quad
Y_i=Y(p_i)=\nu_i q+\beta_i\qquad(1\le i\le3).
\end{aligned}
\qquad\text{(599)}
$$

Here $c_k\in\mathbb C[q]$ and the last line uses complex constants.

Indeed $\lfloor\gamma(z) _ \infty\rfloor=2p_0$. Riemann–Roch and [restriction (306)](../curves/restriction.md#what-is-being-extended) give $X\in A _ {2/d}$ with that exact pole on one general fiber. Its leading coefficient is constant by [the growth bound (310)](../curves/restriction.md#recovering-growth-from-either-expansion). This works throughout the general family. Use $Y=DX$ to secure the unique triple pole. Simply allowing growth $3/d$ would also allow simple poles at the three other points.

The degree-two map $X$ has a deck involution acting by $-1$ on the tangent line at $p_0$, hence also on $H\thinspace dz$ and on $Y$. The odd pole order shows that $Y$ generates the quadratic extension, and $Y^2$ is a cubic polynomial in $X$ over $\mathbb C(q)$.

At $p_0$ set $\xi=z^{-1/d}$. The coefficients of $\xi^l$ in $\xi^2X$ and $H\thinspace dz/d\xi$ are polynomials of degree at most $l/2$ in $q$, with nonzero constants at $l=0$. Use [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) and [the strict bound (253)](../curves/differentials.md#a-polynomial-space-on-the-plane), which gives degree less than $(l+1)/2$ in the latter case. Products, inversion of units with constant leading term and $\xi\partial_\xi$ preserve these bounds. They hold for $\xi^3Y$ as well. Thus the coefficient of $X^3$ in $Y^2$ is a nonzero constant. Scale both functions by this constant. Removing the terms at $\xi^{-2k}$ for $k=2,1,0$ in turn gives the bounds $(6-2k)/2$ on the coefficients, since after multiplication by $\xi^6$ each removed term still satisfies the coefficient bounds. In particular $Y$ is integral over $A$, the integral closure of $\mathbb C[z,q]$ in $M$, and the cubic gives $Y\in A_{3/d}$ by [(305)](../curves/restriction.md#what-is-being-extended). This proves the plane degree bounds. Apply [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) at the small poles for the last line. A repeated root of the general cubic would give a rational curve.

## A smooth limit and poles in the family

Put $q=\tau^2,\ \varepsilon=1/\tau,\ u=X/\tau^2,\ y_1=Y/\tau^3,\ v=z/\tau^d$. Write $F_3$ for the cubic homogeneous part.

**Lemma 221.** The $\mu_i$ are distinct. On the smooth projective cubic with affine equation

$$
E_0\colon\quad y_1^2=F_3(u,1)=\prod_{i=1}^3(u-\mu_i)
\qquad\text{(600)}
$$

write $O$ for the point at infinity and $B_i=(\mu_i,0)$. The limiting rational function $v_0$ has

$$
(v_0)_\infty=dO+t(B_1+B_2+B_3),\qquad
v_0(u,-y_1)=-v_0(u,y_1).
\qquad\text{(601)}
$$

Moreover $|v|\to\infty$ whenever $\varepsilon\to0$ and $(u,y_1)\to B_i$, even for complex parameters.

First take positive real $\tau\to\infty$ and identify outer interiors over $v$ as in [the cubic model](single.md#a-cubic-equation-and-a-nonzero-coefficient). At bounded $v$ we have uniform bounds on $u,y_1$ by [(305)](../curves/restriction.md#what-is-being-extended). At a pole of order $a=d$ or $t$, take $\eta=\tau^{d/a}z^{-1/a}$ so $v=\eta^{-a}$. Apply the maximum principle to $u,y_1$ at the small poles and to $\eta^2 u,\eta^3 y_1$ at the large one. Extract limits $u_0,y_0$ locally uniformly with those factors included. The double pole at $p_0$ persists by its constant coefficient. **Connectedness** ensures $u_0$ is nonconstant near every small pole, where the limiting values are $(\mu_i,0)$.

In particular $F_3(\mu_i,1)=0$. If two such values agreed, take a root of the scaled cubic tending to their common value. The maps $u$ would attain that root in two disjoint small discs by Rouché's theorem on circles where $u_0-\mu_i$ stays away from zero. A branch value of this smooth double cover has just one preimage. This proves (600). Also $u_0-\mu_i$ has order at least two by the equation on $E_0$ and at most two by the same circle comparison and $\deg_{C'} X=2$. The limiting map is a local isomorphism there and likewise at the double pole.

To recover $v$ put $\Pi=\prod_i(X-X_i)$ and $Z=\Pi^t z$. Its growth is at most $6t/d+1=3$, so $Z\in A_3$. On $C'$ its only pole has order $3d$ at $p_0$. The $X^k,YX^k$ with respective pole orders $2k,3+2k\le3d$ form a basis of $\mathcal L(3d p_0)$ by distinct orders and Riemann–Roch. Comparing principal parts and the constant term at $\xi=0$ as in Lemma 220 gives polynomial coefficients of degree at most $(3d-l)/2$ for a basis element of order $l$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). Thus

$$
\begin{aligned}
y_1^2&=F_\varepsilon(u)=\varepsilon^6 F(u/\varepsilon^2,1/\varepsilon^2),\\
v&=\frac{Z_\varepsilon(u,y_1)}
{\prod_{i=1}^3(u-\mu_i-\alpha_i\varepsilon^2)^t},\qquad
Z_\varepsilon=\varepsilon^{3d}Z
\end{aligned}
\qquad\text{(602)}
$$

has polynomial $F_\varepsilon,Z_\varepsilon$ including at $\varepsilon=0$. Specialize there. Oddness of $3d$ leaves only monomials $y_1u^k$ in the numerator. There are no possible poles outside the four named points. On punctured neighborhoods the local isomorphisms just obtained pull this quotient back to $\eta^{-a}$, proving (601).

One more step is needed for a varying point. Near $(0,B_i)$ use coordinates $(\varepsilon,y_1)$ and set $b_i=\nu_i\varepsilon+\beta_i\varepsilon^3$. The denominator is a unit times $(y_1-b_i)^t(y_1+b_i)^t$ by the simple root in (600). On general fibers only the first section can have a pole of order $t$. Thus $(y_1+b_i)^t$ divides the numerator, also when $b_i\equiv0$ since the denominator then has order $2t$. Vanishing of the first $t$ expansion coefficients extends through $\varepsilon=0$. Hence $(y_1-b_i)^t v$ is holomorphic and by (601) a unit at the center. This proves the assertion about moving points.

## The lower bound from three quotients

**Lemma 222.** For some $r\notin\lbrace\mu_1,\mu_2,\mu_3\rbrace$ we have

$$
W=X-rq,\qquad w=\deg W=n+s,\qquad b+2\le s\lt n,
\qquad\text{(603)}
$$

and $2s+b\ge n$.

Set $K=d+1,\ \mu=d+2$. From $DX=Y$ we have at fixed $\varepsilon$

$$
G=\tau^K g_\varepsilon,\qquad g_\varepsilon=y_1\frac{dv}{du}.
\qquad\text{(604)}
$$

The function $g_0=dv_0/(du/y_1)$ is nonzero and invariant under the involution by (601). Since $du/y_1$ is a nowhere zero regular differential, the total pole order is $d+1+3(t+1)=2\mu$. All four fixed points are poles. Zeros occur in pairs, so each has multiplicity at most $\mu$.

Go to infinity along a general input line. Then $u=X/q$ has a finite limit and a continuous square root choice gives a limit of $y_1$. Boundedness of $v$ and Lemma 221 exclude all $\mu_i$ as limits of $u$. Hence $\deg Y=3n$ and the limit of $y_1$ is nonzero. The denominator in (602) stays away from zero, so (604) specializes. Since $\deg G=-b$, this point is a zero of $g_0$. The limit of $u$ depends rationally on the direction but has only finitely many possible values. Call its constant value $r$. Thus $w<2n$, and

$$
J(W,q)=jHY,\qquad 3n+b\le w+2n-2
\qquad\text{(605)}
$$

proves (603).

**Removing vertical poles.** Put

$$
R_i=\frac{Y+Y_i}{X-X_i},\qquad
B_i^\ast(X,q)=\frac{F(X,q)-F(X_i,q)}{X-X_i}.
$$

On the general curve $R_i$ has just two simple poles, at $p_0,p_i$. Use $R_i=B_i^\ast/(Y-Y_i)$ at the opposite point when $Y_i\ne0$. If $Y_i=0$ the orders of numerator and denominator at $p_i$ are one and two. We claim

$$
HR_i\in\mathbb C[x,y].
\qquad\text{(606)}
$$

By (598) and $DY=F_X/2$,

$$
J(R_i,q)=\tfrac12 jH\big(\partial_X B_i^\ast-R_i^2\big).
\qquad\text{(607)}
$$

On a general input fiber, the map from its completion to $C'$ takes no affine point to those two poles, since $z$ has a pole at each. A prime $T$ along which $R_i$ has a pole of order $k>0$ therefore divides some $q-\alpha$. This divisor is reduced since $J(z,q)$ is constant and nonzero. Then $T\mid J(T,q)$, so $J(-,q)$ cannot increase the pole order. The order on the right in (607) is exactly $\mathop{\mathrm{ord}}\nolimits_T H-2k$, proving $\mathop{\mathrm{ord}}\nolimits_T H\ge k$. This proves (606) even at special levels where the sections meet.

**Using all three.** Write $d_i=r-\mu_i$ and choose a nonzero vector $(c_i)$ with $\sum_i c_i/d_i=\sum_i c_i/d_i^2=0$. Put $C=\sum_i c_i\nu_i/d_i$. For $A_i=(W-\alpha_i)/(d_iq)$, of degree $s-n<0$, use the exact identity

$$
R_i=\left(\frac{Y}{d_i q}+\frac{\nu_i}{d_i}+\frac{\beta_i}{d_i q}\right)
\left(1-A_i+\frac{A_i^2}{1+A_i}\right).
$$

The combination removes $Y/q$ and $YW/q^2$. The degrees of $Y/q^2,A_i,(Y/q)A_i^2$ are $-n,s-n,2s-n$. Thus $\deg(\sum_i c_i R_i-C)\le2s-n$. There is still a pole at any $p_i$ with $c_i\ne0$. Multiplication by $H$ gives a nonzero polynomial by (606), proving

$$
2s+b\ge n .
\qquad\text{(608)}
$$

## The incompatible upper bound from the plane

Choose one zero of $g_0$ over $u=r$. On its branch $y_1\ne0$, so (602) yields a convergent expansion

$$
g_\varepsilon=\sum_{i,l\ge0}a_{il}(u-r)^i\varepsilon^l .
\qquad\text{(609)}
$$

Let $m_0$ be the least $i$ with $a_{i0}\ne0$. Then $1\le m_0\le\mu$. Set

$$
\begin{aligned}
L&=\min_{a_{il}\ne0}\lbrace i(n-s)+ln\rbrace,\qquad E=Kn-L,\\
A(V)&=\sum_{i(n-s)+ln=L}a_{il}V^i .
\end{aligned}
\qquad\text{(610)}
$$

As $L\le m_0(n-s)$, $\deg A\le m_0$. The index $i$ determines $l$ on this line, so $A\ne0$. The differences of exponents are multiples of the reduced denominator $h_0\ge2$ of $s/n$. After removing a power of $V$, this is a polynomial in $V^{h_0}$. The multiplicity of a nonzero root is at most $\lfloor m_0/2\rfloor$.

Apply the method of [the rational degree estimate (504)](single.md#counting-the-roots-available-for-cancellation) to this series. On a general line near infinity choose a local parameter $T$ with $q=T^{-2n},\ \tau=T^{-n}$, choosing the sign to match the branch. Put $V=T^{n+s} W$. Then $V\to V_0\ne0,\ u-r=T^{n-s}V,\ \varepsilon=T^n$. Write $m$ for the vanishing order of $A$ at $V_0$, possibly zero. Choose the direction general enough to measure degrees for all $\partial_W^k G$ with $0\le k\le\lfloor\mu/2\rfloor$ at once. At fixed $q$, (605) gives

$$
\partial_W R=\frac{J(R,q)}{J(W,q)},\qquad
\deg\partial_W R\le\deg R+2n-2-(3n+b).
$$

In (604) the coefficient of $T^{-E}$ is $A(V)$. Now $\partial_W=T^{n+s}\partial_V$ at fixed $q$. The series converges for small $T$ and $V$ near $V_0$ with finitely many terms at each power of $T$. Since $A^{(m)}(V_0)\ne0$, the degree after $m$ derivatives is exactly $E-m(n+s)$. Consequently

$$
\begin{aligned}
-b=\deg G&\ge E-m(s-b-2)\\
&\ge(d+1)n-\mu(n-s)-m(s-b-2)\\
&=-n+(\mu-m)s+mb+2m .
\end{aligned}
\qquad\text{(611)}
$$

But $\mu=d+2\ge5$ and $m\le\lfloor\mu/2\rfloor$, so $\mu-m\ge3$. By (603) we have $s>0$. Hence $n\ge3s+b>2s+b$, contradicting (608). This proves Theorem 219. Both the Jacobian estimate and the polynomial obtained in (606) use the input plane.

## A pole of the modular invariant

**Theorem 223.** Let $P,Q$ be any complex plane Keller pair with $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. If $M/\mathbb C(Q)$ has genus one, its invariant $\mathfrak j(Q)$ has a pole at infinity.

Keep $q=Q$ fixed. [Normalize the degree](../curves/genus.md#statement-and-implications) by subtracting a polynomial in $q$ from $P$ to give $z$ with $\deg z/\deg q$ nonintegral. A ratio below one is impossible by [Corollary 111](../curves/differentials.md#what-changes-in-genus-one). This gives (596), so the outer part is disconnected.

[Proposition 112](../curves/differentials.md#how-many-poles-and-which-angles) gives two outer pieces joined by two inner annuli. A boundary circle of either annulus is nonseparating because the other connection survives cutting there. In the corresponding disc of radius $R$ and center $\lambda$ all branch values lie within radius $\rho(q)\to0$ by [the branch value estimate](../curves/genus.md#first-locate-the-branch-values). Above $\rho(q)<|v-\lambda|<R$ the component at the chosen circle is an unramified cover of degree $l\le[M:\mathbb C(z,q)]$. Taking logarithms on the universal cover and quotienting by translation by $2\pi i l$ gives $v-\lambda=\xi^l$. Each circle of constant $|\xi|$ here is noncontractible in the complete curve.

We may take a rational pole of $z$ as origin, so $\mathfrak j\in\mathbb C(q)$. On each general complex fiber [the Legendre form and its invariant](#silvleg) are

$$
y_2^2=u_2(u_2-1)(u_2-\lambda_2),\qquad
\mathfrak j=256\thinspace\frac{(\lambda_2^2-\lambda_2+1)^3}{\lambda_2^2(\lambda_2-1)^2}.
\qquad\text{(612)}
$$

Bounded $\mathfrak j$ at infinity would confine $\lambda_2$ to a compact subset away from $0,1,\infty$. Restrict a fixed smooth Hermitian metric of the projective plane to these smooth cubics. Their areas are uniformly bounded, and noncontractible loops have length bounded below by a common $\delta>0$. Indeed the pairs of parameters and points form a compact set, covered by finitely many smaller graph charts in the parameter and a local curve coordinate. These have bounded areas on the fibers. If lengths went to zero, pass to a convergent subsequence of parameters and one point on each loop. The whole loop would eventually lie in one graph disc on its fiber.

Write the metric on the annulus as $f(\xi)|d\xi|$. Every circle has length at least $\delta$. By Cauchy–Schwarz the area is at least

$$
\int_{\rho(q)^{1/l}}^{R^{1/l}}\int_0^{2\pi} f^2 r\thinspace d\theta\thinspace dr
\ \ge\ \frac{\delta^2}{2\pi l}\log\frac{R}{\rho(q)} .
\qquad\text{(613)}
$$

This is the extremal length estimate used in [McMullen's proof of Lemma 2.17](discs.md#mcmproper). The right side diverges, a contradiction. The result is a necessary condition. It leaves open a degeneration with two outer components.

## Avoiding three sections without a mate

Drop (596). For distinct complex $\mu_i$ and arbitrary constants $\alpha_i,\beta$, consider

$$
L_i=X-\mu_i q-\alpha_i,\qquad Y^2=L_1L_2L_3+\beta^2 .
\qquad\text{(614)}
$$

**Corollary 224.** Suppose $X,Y\in\mathbb C(x,y),\ q\in\mathbb C[x,y]$ satisfy (614) with $X,q$ algebraically independent. There is no polynomial $P\in\mathbb C(q,X,Y)$ with $J(P,q)=1$. If the general input fiber of $q$ is geometrically integral of genus one, there is no such polynomial on the input plane at all.

Indeed, scaling as before gives the simple limiting roots in (600). The general cubic is smooth and the ratio of root differences in its Legendre parameter stays away from $0,1,\infty$. Therefore its invariant is bounded by (612). For $P$ in the indicated field the extension of $\mathbb C(P,q)$ must be proper by genus, contradicting Theorem 223. For genus one on the input, the map from its complete general fiber to the cubic is finite unramified by Riemann–Hurwitz. Pull back the metrics used after (612). Area changes by the fixed covering degree and the length bound survives by injectivity on fundamental groups. The argument for (613) now contradicts the existence of any mate, taking $M=\mathbb C(x,y)$.

**Proposition 225.** For every choice with $\beta\ne0$, there are polynomial $X,q,Y$ satisfying (614) and generating the full rational function field. The general fiber misses the two sections $L_1=0,Y=\beta$ and $L_2=0,Y=\beta$, and the section $L_3=0,Y=-\beta$. Moreover $q$ has no critical point and its geometrically integral general fiber has genus one.

Write $U=L_1,\ V=L_2,\ L_3=aU+bV+c$ with $a+b=1,\ ab\ne0$. Recover

$$
q=\frac{U-V+\alpha_1-\alpha_2}{\mu_2-\mu_1},\qquad X=U+\mu_1 q+\alpha_1.
$$

Set $T=(Y-\beta)/L_3$. Then

$$
(U-bT^2)(V-aT^2)=F_\ast(T),\qquad F_\ast(T)=T(abT^3+cT+2\beta).
$$

Simply taking $T=st$, $U-bT^2=s$ and $V-aT^2=t(abT^3+cT+2\beta)$ would make $q$ vary on the first forbidden section at $s=0$. Make both $U,V$ vanish on both axes instead. Here $s,t$ are parameters unrelated to (597) and (603).

$$
\begin{aligned}
T&=s^2t^3,\qquad R=st,\qquad U=bT^2+R,\\
V&=aT^2+st^2(abT^3+cT+2\beta),\qquad
Y=\beta+T(aU+bV+c).
\end{aligned}
\qquad\text{(615)}
$$

Then $UV=T^2L_3+2\beta T$, giving (614). For $T\ne0$, either $U=0$ or $V=0$ forces $Y=-\beta$, and $L_3=0$ forces $Y=\beta$. On $T=0$, $q$ is constant. This gives the avoidance. Also $T,R$ can be recovered and $t=T/R^2,\ s=R/t$.

Denote $q$ in these variables by $q_0(s,t)$. On $s=0$, $(\mu_2-\mu_1)\partial_s q_0=t-2\beta t^2$. On $t=0$, $(\mu_2-\mu_1)\partial_t q_0=s$. Off the axes we have coordinates $T,R$ with

$$
(\mu_2-\mu_1)q_0=R-F_\ast(T)/R+(b-a)T^2+\alpha_1-\alpha_2.
$$

At a critical point $R^2=-F_\ast(T)$ and $F_\ast'(T)=2(b-a)TR$, so $F_\ast'(T)^2+4(b-a)^2T^2F_\ast(T)=0$. Its constant term is $4\beta^2\ne0$. Thus the critical set is finite.

Let $I$ be the set of first coordinates of critical points. For each $r\in I$ choose a regular point $(r,t_r)$ and $\lambda_r$ with $(\partial_s q_0+\lambda_r\partial_t q_0)(r,t_r)\ne0$. Interpolate $p(r)=t_r,\ p'(r)=\lambda_r$ by a polynomial and set

$$
s=x,\qquad t=p(x)+y\prod_{r\in I}(x-r)^2 .
\qquad\text{(616)}
$$

This is birational, locally invertible off $x\in I$, and on those lines $\partial_x q\ne0$. Avoidance is preserved. The three polynomials still generate the field, so $X,q$ are algebraically independent and the smooth general cubic gives the projective model. This construction allows other missing points too. Corollary 224 applies, while for a general map to (614) with higher input genus and $P$ outside the cubic field it gives no conclusion.

## Sources

### SilvLeg

Joseph H. Silverman. [The Arithmetic of Elliptic Curves](https://doi.org/10.1007/978-0-387-09494-6). Second edition, Springer, 2009. Chapter III, §1, Proposition 1.7(a),(b), p. 49. We apply the formula over $\mathbb C$ fiber by fiber.
