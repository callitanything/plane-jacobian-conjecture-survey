# Two nodes and the order of the modular invariant

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Genus one](../../guides/genus-one.md) · [Sources](#sources)

Take a complex plane Keller pair $(P,Q)$ and a field $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. If the curve of $M/\mathbb C(Q)$ has genus one, its modular invariant has a pole of order two or three at infinity. The proof compares the degeneration of a rational elliptic surface with the direction of the input plane. For a rational elliptic surface the fiber diagram at infinity can leave very little room for sections. [Schütt and Shioda, §§4, 6 and 8](../curves/differentials.md#ellipticsurfaces) supply the classification and the lattice count. For a surface dominated by a Keller plane there is another source of restrictions. The generic point of the line at infinity of that plane must approach the central fiber at a rate compatible with differentiation. This chapter compares the two restrictions.

## The surviving orders

**[Q0053](../../cases/Q0053.md), Theorem 226.** Take a complex plane Keller pair $P,Q$ and a field $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. If the smooth projective curve $C'$ of $M/\mathbb C(Q)$ has genus one, its modular invariant $\mathfrak j$ has a pole of order **two or three** at $Q=\infty$.

As for [Theorem 223](sections.md#a-pole-of-the-modular-invariant), keep $q=Q$ and subtract a polynomial in $q$ from $P$ to obtain $z$. The [rotation has order two](rotation.md#two-assertions-about-the-same-cubic) and there are [two outer components](sections.md#the-last-connected-case). By [the pole and angle restrictions](../curves/differentials.md#how-many-poles-and-which-angles), including [(255)](../curves/differentials.md#what-changes-in-genus-one),

$$
\begin{aligned}
J(z,q)&=j,\quad \deg q=2n,\quad \deg z=dn,\quad d\ge3\text{ odd},\\
(z)_\infty&=\sum_{i=1}^l d_i p_i,\qquad
N=[M:\mathbb C(z,q)]=\sum_i d_i,\qquad 2\le l\le4,\\
d_i&=d/(2f_i+1),\qquad f_i\in\mathbb Z_{\ge0},\qquad \max_i f_i>0 .
\end{aligned}
\qquad\text{(617)}
$$

Call a pole of order $d$ maximal. Take [the polynomial](../curves/differentials.md#a-polynomial-space-on-the-plane) $H\in M$ with $q$ first. Since it vanishes at the poles of $z$, it is nonconstant. Write

$$
\begin{gathered}
H\thinspace dz\text{ nowhere zero and regular on } C',\quad
G=1/H,\quad b=\deg H>0,\quad K=d+1 . \\
\text{(618)}
\end{gathered}
$$

## Passing to the central fiber

Introduce

$$
q=\varepsilon^{-2},\qquad v=\varepsilon^d z .
\qquad\text{(619)}
$$

Normalize $\mathbb P^1_v\times\mathbb A^1_\varepsilon$ in $M(\varepsilon)$ and work near $\varepsilon=0$. Denote the resulting finite cover by $\mathcal C$. The extension of $M$ is quadratic since $\mathbb C(q)$ is algebraically closed in $M$. The involution $\iota$ taking $\varepsilon$ to $-\varepsilon$ covers $v\mapsto-v$.

**Lemma 227.** The central fiber $\mathcal C_0$ is reduced and consists of two smooth rational components $A,B$ meeting at two ordinary nodes. The involution preserves each component and exchanges the nodes. The $p_i$ specialize to distinct smooth points, one or two on each component. The completed local rings of the surface at the two nodes have the form

$$
\mathbb C[[\varepsilon,U,V]]/(UV-\varepsilon^m)
\qquad\text{(620)}
$$

with the same integer $m>0$. Use $V=0$ for $A$ and $U=0$ for $B$. We call $m$ the thickness of the node.

Let $\Lambda\subset\mathbb C^\times$ be the sign-invariant set of [limiting branch values](../curves/genus.md#first-locate-the-branch-values). Over a small disc away from $\Lambda$ and infinity the cover is unramified for all sufficiently small nonzero $\varepsilon$. The scaling in (619) removes the rotation of the branch values. At fixed $v$ a turn of $\varepsilon$ makes two negative turns of $q$, with $z$ rotating through $d/2$ times that angle. Thus the permutation is the inverse square of the lifted rotation, hence trivial. Over the product of the disc and a punctured parameter disc the cover splits. Filling in gives the finite normalization there. At infinity only the monodromy around $v=\infty$ remains. At each pole the [coordinate at infinity](../curves/genus.md#cutting-a-fiber-and-lifting-the-rotation) gives the smooth chart

$$
v=\xi^{-d_i},\qquad z^{-1/d_i}=\varepsilon^{2f_i+1}\xi .
$$

Thus over the complement of $\Lambda$ the central cover extends the two outer components over punctured discs. Their closures are all the components since a finite map contracts no curve. The surface is normal, hence Cohen–Macaulay, so the Cartier fiber has no embedded points. It is generically reduced and therefore reduced. Each component has a pole and the involution fixes each pole, preserving both components.

The family is projective and flat, by torsion freeness over the local discrete valuation rings of the base. Geometric integrality of the generic fiber and normality of the base give connectedness by Stein factorization. Arithmetic genus is one. Intersections lie over $\Lambda$, hence occur in pairs. By the normalization exact sequence the sum of the genera of the normalizations and all delta invariants is two. There are exactly two intersections of delta invariant one, no other singularities and two rational normalizations. At each intersection the condition that two branch values of a regular function agree already has codimension one in the normalization. Hence this is an ordinary node. On each component a nonidentity Möbius involution has two fixed points, bounding the number of poles.

Apply [the completed local description of a split node](#splitnode) to the flat family of finite type over a smooth base. In $UV=h(\varepsilon)$ the parameter $h$ is nonzero by generic smoothness. Absorb a unit and use the exchange of the nodes to get (620).

## From the diagram to the lattice

**Lemma 228.** The order of the pole of $\mathfrak j$ equals $m$ and $1\le m\le4$. For $m=4$ the group of $\mathbb C(q)$-points of $C'$, with one pole as origin, has order two.

Resolving each node inserts a chain of $m-1$ smooth rational curves, giving a cycle with $2m$ vertices of multiplicity one. For $m=1$ the two components meet twice. For $m\ge2$ blow up the origin. The $U$ chart has $\varepsilon=Ue,\ V=U^{m-1}e^m$ and the fiber is the coordinate axes. The $V$ chart is symmetric. In the $\varepsilon$ chart $U'V'=\varepsilon^{m-2}$. The first blowup inserts one curve for $m=2$ and two for $m>2$, giving the assertion by induction.

The lifted involution exchanges the inserted chains. Its four fixed points on $A,B$ have tangent action $(-1,-1)$, one sign from the base and one from the rational component. Antisymmetrizing gives coordinates with that action. On the quotient the base parameter is $1/q=\varepsilon^2$ and the cycle folds to a chain of $m+1$ components of multiplicity two, since the quotient map is unramified at their generic points. At each fixed point the quotient with second coordinate $r$ has

$$
(s,t,w)=(\varepsilon^2,\varepsilon r,r^2),\qquad sw=t^2 .
$$

A blowup adds one component of multiplicity one at each such point, two at each end of the chain. In the $w$ chart use $s=w(t/w)^2$. All intersections are transverse. Intersection with the full fiber gives self-intersection $-2$ for each component. The quotient resolution has function field $M$ and is relatively minimal. [Uniqueness for positive genus](#minmodel) identifies it with the minimal regular model here.

Use [Schütt and Shioda](../curves/differentials.md#ellipticsurfaces). Figure 4 identifies type $I_m^\ast$. In the short minimal Weierstrass equation, Table 1 gives orders $2,m+6$ for $a_4,\Delta$. Thus $\mathop{\mathrm{ord}}\nolimits_\infty\mathfrak j=3\cdot2-(m+6)=-m$ by §2.6. The surface is dominated by a plane, hence rational by [Castelnuovo's criterion in characteristic zero](#rationality5). Take the relatively minimal elliptic surface over $\mathbb P^1_q$ with one [rational pole](../curves/genus.md#statement-and-implications) as zero section. Its Néron–Severi lattice has rank ten and determinant $-1$ by §8.8. The zero section, general fiber and the $m+4$ components at infinity away from the zero section give independent classes by Proposition 6.6. Hence $m+6\le10$.

Equality leaves no other reducible fiber. The zero section meets a multiplicity-one component. The remaining eight give the negative Cartan matrix of $D_8$ of determinant four. Their classes are orthogonal to the zero section and general fiber, which give a block of determinant $-1$. This sublattice therefore has index two. Theorem 6.3 identifies the quotient with the group of rational points.

## Where the input line goes

Write $N_A,N_B$ for the degrees of $v$ and $l_A,l_B$ for the numbers of poles on the components. At one node let $a,c$ be the orders of $v-v(\text{node})$ on the respective branches. They are the same at the other node by the involution. On $A$ the total ramification at finite values is $N_A+l_A-2$, of which the nodes use $2(a-1)$, and similarly on $B$. Thus

$$
N_A+N_B=N,\qquad l_A+l_B=l,\qquad
2a\le N_A+l_A,\quad 2c\le N_B+l_B .
\qquad\text{(621)}
$$

**Lemma 229.** The generic direction at infinity of the input plane specializes via (619) to one node. The two square root choices exchange the nodes. With $\varepsilon=T^n$ put

$$
\begin{aligned}
\alpha&=\mathop{\mathrm{ord}}\nolimits_T(U)/n,\qquad
\beta=\mathop{\mathrm{ord}}\nolimits_T(V)/n,\\
\alpha,\beta&>0,\quad\alpha+\beta=m,\qquad \Delta_0=n-b-2\ge0 .
\end{aligned}
\qquad\text{(622)}
$$

For $r$ the reduced denominator of $\alpha$, a least weight $L$ and a root multiplicity $M_0\ge0$ defined below satisfy

$$
\begin{aligned}
K+b/n&\le L+M_0\Delta_0/n,\quad L\le\min(a\alpha,c\beta),\\
M_0&\le\left\lfloor\frac{L/\alpha+L/\beta}{r}\right\rfloor .
\end{aligned}
\qquad\text{(623)}
$$

### Extending the differential

With the base fixed set

$$
\eta=\varepsilon^{-1}H\thinspace dz,\qquad
\mathcal D R=\frac{dR}{\eta}=\frac{\varepsilon J(R,q)}{jH},
\qquad \mathcal Dv=\varepsilon^K G .
\qquad\text{(624)}
$$

At smooth points of the central fiber $\eta$ extends as a regular relative differential without zeros. At (620) it has the form $h\thinspace dU/U=-h\thinspace dV/V$ for a unit $h$. To see this, there are no zeros or poles on the generic curve. At a pole on each component write $s=z^{-1/d_i}=\varepsilon^{2f_i+1}\xi$ and $H\thinspace dz=h_i(s,q)\thinspace ds$. By [Theorem 113](../curves/differentials.md#recovering-an-exact-degree-from-a-period),

$$
\eta=\varepsilon^{2f_i} h_i(\varepsilon^{2f_i+1}\xi,\varepsilon^{-2})\thinspace d\xi,
\qquad \deg_q h_i(0,q)=f_i .
\qquad\text{(625)}
$$

At $\xi=0$ this coefficient has order zero in $\varepsilon$. Locally its divisor could only be supported on the special fiber, so its order on that component is zero too. At a node use continuous relative differentials. Completing the finite presentation gives generators $dU,dV$ with relation $V\thinspace dU+U\thinspace dV=0$. Off the closed point $dU/U=-dV/V$ generates. Height-one primes of the completion contract to points of height at most one by flatness. Thus both the ratio and its inverse are regular in codimension one, hence regular by normality of (620).

Use $x=T_0^{-1},\ y=\zeta T_0^{-1}$ with $\zeta$ transcendental and coefficients in $\overline{\mathbb C(\zeta)}$. A nonzero rational function of the input has order equal to minus its degree. Choose a parameter $T$ with $\varepsilon=T^n$. Then $v$ is a unit and properness gives a center on the finite normalization. Differentiating the coefficients in $\zeta$ at fixed $T$ yields

$$
\mathcal D=\frac{\varepsilon J(\zeta,q)}{jH}\partial_\zeta,
\qquad \mathop{\mathrm{ord}}\nolimits_T(\mathcal D R)\ge\mathop{\mathrm{ord}}\nolimits_T R-\Delta_0 .
\qquad\text{(626)}
$$

Indeed $q,\zeta$ are algebraically independent, and adjoining the input functions and $\varepsilon$ gives a finite separable extension of $\mathbb C(q,\zeta)$. The derivation at fixed $q$ is determined by its value on $\zeta$. Now $J(y/x,q)=-(xq_x+yq_y)/x^2$ has degree $2n-2$, and coefficient differentiation does not lower order. This gives continuity in the valuation. At a closed center the identity extends to the completed local ring after substitution, since high powers of its maximal ideal map to series of arbitrarily high order.

### Excluding smooth centers

The order of $\mathcal D v$ is $Kn+b>0$. A smooth center would have to be a finite ramification point on a component, therefore a closed point. For ramification index $p$, the nonvanishing of $\eta$ makes $\mathcal D$ a unit times differentiation in a local fiber coordinate. Then $\mathcal D^p v$ is a unit, so $Kn+b\le(p-1)\Delta_0$. The limiting value of $v$ is finite and nonzero, giving a second point of equal ramification by the involution. As in (621), $2(p-1)\le N_A+l_A-2\le2d$ or the corresponding bound on $B$. This is impossible since $K=d+1,\ \Delta_0<n$.

### Measuring cancellation at the node

Equation (620) gives the assertions about $\alpha,\beta$. Use $\mathcal D U=U/h$ in (626) to get $\Delta_0\ge0$. The operator $h\mathcal D$ acts by $U\mapsto U,\ V\mapsto-V$. Remove mixed powers by $UV=\varepsilon^m$. The terms in $\varepsilon$ alone disappear, giving

$$
h\mathcal Dv=\sum_{i\ge1}A_i(\varepsilon)U^i+
\sum_{j'\ge1}B_{j'}(\varepsilon)V^{j'} .
\qquad\text{(627)}
$$

The first indices with nonzero constant coefficients are $a,c$. Substitute $U=\varepsilon^\alpha Z,\ V=\varepsilon^\beta/Z$ and let $L$ be the least exponent of $\varepsilon$ with Laurent coefficient $F(Z)\ne0$. Each exponent has only finitely many contributions, and the two sums use disjoint signs of the $Z$ exponent. Thus $L\le\min(a\alpha,c\beta)$. The exponents $i$ in $F$ satisfy

$$
-L/\beta\le i\le L/\alpha,\qquad i\alpha\equiv L\pmod{\mathbb Z}.
$$

At the input the leading constant $Z_0$ of $Z$ is nonzero. Its multiplicity $M_0$ in $F$ satisfies the last bound in (623) by the spacing $r$ of exponents. Apply $(h\mathcal D)^{M_0}$ to (627). At the least weight the coefficient is $(Z\partial_Z)^{M_0}F$. Hence the order after substitution is exactly $nL$. Applying (626) repeatedly gives $nL\ge Kn+b-M_0\Delta_0$, as claimed.

## Excluding thickness four

**Lemma 230.** We cannot have $m=4$.

By Lemma 228 there would be just two poles. If neither were maximal then $N_A,N_B\le d/3$ and $l_A=l_B=1$. Maximizing $\min(a\alpha,c\beta)$ where $a\alpha=c\beta$ and using $M_0\le a+c$ gives

$$
K+b/n\le\frac{4ac}{a+c}+a+c\le2(a+c)\le 2d/3+2\le d+1,
$$

contrary to $b>0$. By (617) exactly one pole is maximal. Name it $p_0$ and the other $p_1$. We have $\lfloor(2/d)(z)_\infty\rfloor=2p_0$. Thus [the cubic construction of Lemma 220](sections.md#a-cubic-with-three-sections-of-low-degree) works through [(599)](sections.md#a-cubic-with-three-sections-of-low-degree), using only the estimates at $p_0$ and the one short pole present here. Connectedness is unnecessary for that construction.

With $p_0$ as origin, $p_1$ is of order two. The involution of $X$ is inversion, since each fiber divisor is equivalent to $2p_0$. Hence $Y(p_1)=0$. Subtract the affine-linear value $X(p_1)$ from $X$, obtaining polynomials on the plane with

$$
Y^2=X(X^2+A(q)X+B(q)),\qquad
\deg A\le1,\quad\deg B\le2,\quad X(p_1)=0 .
\qquad\text{(628)}
$$

Here $A(q),B(q)$ denote coefficients. Translating to a short Weierstrass equation gives

$$
\mathfrak j=256\frac{(A^2-3B)^3}{B^2(A^2-4B)}.
$$

For $\deg B=2$ the denominator has degree at least four and the numerator at most six. For $\deg B=1$ the denominator has degree four if $\deg A=1$, and the numerator has degree three otherwise. Neither gives a pole of order four. Thus $B$ is a nonzero constant.

On the input plane we now obtain the impossible identity

$$
X=\text{nonzero constant}\cdot H^2 .
\qquad\text{(629)}
$$

Indeed on the general curve $X$ vanishes only at $p_1$ and $H$ vanishes only at poles of $z$. Every prime zero of either polynomial on the plane is therefore vertical, in some $q=\lambda$. Pass to the closure of its image in the finite normalization of $\mathbb P^1_z\times\mathbb A^1_q$ in $M$. The constant Jacobian ensures that $z$ varies on it, so the closure covers the sphere. The order of $q-\lambda$ is one on the plane and hence also at the image divisor. Thus all orders of functions in $M$ are preserved. Above $z=\infty$ the image meets one of the two [pole charts (256)](../curves/differentials.md#why-a-single-parameter-works-at-a-pole). At $p_0$, with $s=z^{-1/d}$, both $s^2 X$ and $H/s^{d+1}$ are units. No vertical zero can go there.

At $p_1$ use $s=z^{-1/d_1}$ and $H\thinspace dz=h_1(s,q)\thinspace ds$. By [the finite-level comparison](../curves/differentials.md#recovering-an-exact-degree-from-a-period) the coefficient is $h_1(0,q)$ times a holomorphic unit. By [the coefficient expansions](../curves/restriction.md#recovering-growth-from-either-expansion) the identities $X(0,q)=Y(0,q)=0$ hold also over the special levels. Differentiate (628) using $DX=Y$ to get

$$
\partial_s Y=\tfrac12(3X^2+2A X+B)h_1(s,q).
$$

Since $B$ is constant nonzero, integration gives $Y=s h_1(0,q)$ times a holomorphic unit. Thus $X$ has twice the vertical order of $h_1(0,q)$ by (628) and $H=-s^{d_1+1}h_1/d_1$ has exactly that order. Comparing all prime factors on the plane gives (629). On the general curve at $p_0$ the left side has a pole and the right side vanishes.

## What thickness one would force

**Lemma 231.** Suppose $m=1$. Then $d=3t$. Each component has a maximal pole and one other pole of order $d$ or $t$, and

$$
\begin{aligned}
\alpha&=\beta=1/2,\qquad D_0=2t+1=\min(a,c)=2L=M_0,\\
n&=2k,\qquad k\ge(D_0+1)b+2D_0 .
\end{aligned}
\qquad\text{(630)}
$$

As $0<\alpha<1$, the denominator $r$ is at least two. We have $L\le\alpha\beta(a+c)$ and $M_0\le(a+c)/r$. For $r=3$ use $\alpha\beta=2/9$ and for $r\ge4$ use $\alpha\beta\le1/4$. At least one pole has order at most $d/3$, so in both cases (621)–(623) give

$$
d+1<(\alpha\beta+1/r)(a+c)
\le(5/9)(5d/3+2)\lt d+1 .
$$

Hence $r=2$, both orders are $1/2$ and $n=2k$. Then

$$
d+1\lt L+M_0\le3L\le\tfrac32\min(a,c).
$$

By (621), a side with just one pole would give an upper bound $(d+1)/2$ for its branch order. A side with no maximal pole would give $d/3+1$. Both are impossible. A pole of order at most $d/5$ would give $d\ge5$ and $\min(a,c)\le3d/5+1$, again impossible. Thus the smaller order is $t=d/3$ and occurs, giving $\min(a,c)\le2t+1$. The integers $M_0\le2L\le2t+1$ must both reach $2t+1$ by the strict inequality. Substitution into (623) gives the bound on $k$.

### Separating the two directions

**Lemma 232.** There are $R_A,R_B\in M$ with $HR_A,HR_B$ polynomial on the plane and

$$
\begin{aligned}
\varepsilon R_A&=\lambda_A U+O((U,V)^2),\\
\varepsilon R_B&=\lambda_B V+O((U,V)^2),\qquad\lambda_A\lambda_B\ne0 .
\end{aligned}
\qquad\text{(631)}
$$

Choose a maximal pole on each side, $p_A,p_B$, and denote the others by $p' _ A,p' _ B$. Use [the quartic construction through (550)](quartic.md#a-double-cover-with-bounded-coefficients). Only the later argument about the two signs there uses connectedness. Equations [(306), (317)](../curves/restriction.md#what-is-being-extended) and [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) lift the two pole spaces for $p_A+p_B$ and twice that divisor into $A _ {1/d},A _ {2/d}$. Extra polar terms at the other poles have constant coefficients, so vanishing on one general curve suffices. We get simple and double poles for $X,Y$ at the selected points only, with respective signs $+1,-1$ for $Y/X^2$ and

$$
\begin{aligned}
Y^2=F(X,q)&=X^4+c_3 X^3+c_2 X^2+c_1 X+c_0\\
&\quad+q(b_2 X^2+b_1 X+b_0)+\delta q^2 .
\end{aligned}
\qquad\text{(632)}
$$

The differential $dX/Y$ is regular and nowhere zero on the general curve. At $p_A$ the leading coefficients of $X,Y$ and $h_i(0,q)$ in (625) are constants, so $dX/(H\thinspace dz)=\kappa Y$ with $\kappa\in\mathbb C^\times$.

Take $x_0=\varepsilon X,\ y_0=\varepsilon^2Y$. These are bounded at finite $v$ by [(305)](../curves/restriction.md#what-is-being-extended), hence regular by normality. At the chosen poles multiply by $\xi,\xi^2$ respectively and use the maximum principle from a boundary circle. At the other poles use it directly. The leading coefficients persist, so on each component $x_0$ is a degree-one coordinate and $y_0$ a quadratic polynomial. The limiting equation $y_0^2=x_0^4+b_2 x_0^2+\delta$ and the two signs force

$$
A\colon\ y_0=x_0^2-\rho,\qquad B\colon\ y_0=-x_0^2+\rho.
$$

At both nodes the two polynomials agree. Injectivity on each component gives $\rho\ne0$ and $x_0\ne0$ at either node.

By [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) the values $X_i=X(p'_i)$ are constant and $Y_i=Y(p'_i)$ affine-linear in $q$ for $i=A,B$. Hence $x_0=0$ at both remaining specializations, giving $Y_A=-\rho q+\text{constant}$ and $Y_B=\rho q+\text{constant}$. Put

$$
R_A=\frac{Y+Y_A}{X-X_A}+X,\qquad
R_B=\frac{Y+Y_B}{X-X_B}-X.
\qquad\text{(633)}
$$

On the general curve a quotient $R=(Y+Y_i)/(X-X_i)$ can have poles only at $p_A,p_B,p'_i$. As in [the vertical argument for (607)](sections.md#the-lower-bound-from-three-quotients),

$$
J(R,q)=\tfrac12 jH\kappa
\left(\partial_X\frac{F(X,q)-F(X_i,q)}{X-X_i}-R^2\right).
$$

The first term inside is polynomial also for a quartic. Thus $H$ clears all vertical denominators. At the node $x_0$ is a unit, so $\varepsilon R_A,\varepsilon R_B$ are regular. The first restricts to zero on $B$ and to $2(x_0^2-\rho)/x_0$ on $A$. The second restricts to zero on $A$ and to $-2(x_0^2-\rho)/x_0$ on $B$. The nonzero restrictions have simple zeros at the nodes. Since $\varepsilon=UV$, this proves (631).

### A second cancellation test

Set $\tau=T^k,\ \varepsilon=\tau^2,\ U=\tau Z,\ V=\tau/Z$. Since $M_0=D_0>0$, the root $Z_0$ from (627) is a nonzero complex constant. Take

$$
\begin{aligned}
W&=R_A-\sigma R_B,\qquad \sigma=\lambda_A Z_0^2/\lambda_B,\\
\tau W&=\lambda_A Z-\sigma\lambda_B/Z+O(\tau).
\end{aligned}
\qquad\text{(634)}
$$

The constant term in $\tau$ has a simple zero at $Z_0$. We may use $\tau,\tau W$ as formal coordinates in place of $\tau,Z-Z_0$. Since $\mathcal D=h^{-1} Z\partial_Z$ at fixed $\tau$, $\mathcal D(\tau W)$ is a unit. Equations (624) and (631) yield

$$
\deg J(W,q)=3k+b,\qquad -b\le w=\deg W\lt k .
\qquad\text{(635)}
$$

Indeed $HW$ is a nonzero polynomial and $\tau W$ specializes to zero. If $w=0$ with constant input leading term, subtract it from both $W$ and $R_A$ and recalculate $w$. Since $\varepsilon=UV$, this leaves the linear terms of (631) unchanged. Equations (634) and (635) still hold.

By (627) and (630), $\mathcal D v$ is divisible by $\tau^{D_0}$ with quotient vanishing to order $D_0$ at $Z_0$ on $\tau=0$. Since $2K-D_0=2D_0-1$, (624) in the new coordinates gives

$$
G=\tau^{-(2D_0-1)}
\sum_{i,l\ge0}g_{il}(\tau W)^i\tau^l,\qquad
\min\lbrace i:g_{i0}\ne0\rbrace=D_0 .
\qquad\text{(636)}
$$

Expand before substituting the input. The greatest degree before cancellation is

$$
\begin{aligned}
E&=(2D_0-1)k-\min_{g_{il}\ne0}\lbrace i(k-w)+lk\rbrace\\
&\ge(D_0-1)k+D_0 w .
\end{aligned}
$$

The leading part is a nonzero polynomial of degree at most $D_0$ in $T^w W$. If $w\ne0$, then $0<|w|<k$ by (630) and (635). Exponent differences are multiples of the reduced denominator of $w/k$, so a nonzero root has multiplicity at most $(D_0-1)/2$. If $w=0$ the input leading term varies, hence there is no cancellation.

Call the multiplicity $p$, allowing zero. By (635), $\partial_W=J(-,q)/J(W,q)$ raises input degree by at most $k-b-2$ since $\deg q=4k$. Differentiating (636) $p$ times gives exactly $E-pw$ after substitution. Indeed differentiate with $T$ fixed and $T^w W$ free, then substitute. The contribution at each degree is finite and differentiation is continuous as in (626). Hence

$$
\begin{aligned}
-b&\ge (D_0-1)k+D_0 w-p(k+w-b-2)\\
&\ge\tfrac12(D_0-1)k+\tfrac12(D_0+1)w>0 .
\end{aligned}
\qquad\text{(637)}
$$

Here $D_0\ge3,\ w\ge-b$ and $k\ge(D_0+1)b+2D_0$. This contradiction excludes thickness one and proves Theorem 226.

## A construction attaining order three

**Proposition 233.** For $\beta\in\mathbb C^\times,\ p,\phi\in\mathbb C[x]$ with $\phi\ne0$, put

$$
V=p(x)+\phi(x)y,\quad q=x^2V^2+2\beta V-x,\quad Y=\beta+x^2 V .
\qquad\text{(638)}
$$

The general curve of $q$ has genus one and its invariant has a pole of order three at infinity. For $p=0,\ \phi=(x^3-2\beta^2)^2$ there are no affine critical points. Yet for **every** choice of $p,\phi$ even a rational mate $P$ with $J(P,q)=1$ is impossible.

Indeed the field over $K_0=\mathbb C(q)$ is generated by $x,Y$ with $Y^2=F=x^3+qx^2+\beta^2$. Recover $V,y$ rationally. The cubic discriminant is $-\beta^2(4q^3+27\beta^2)\ne0$, and $\mathfrak j=-256q^6/[\beta^2(4q^3+27\beta^2)]$. In the variables $x,V$ the partials are $2xV^2-1,2Y$, forcing $x^3=2\beta^2$ at a critical point. The indicated substitution is locally invertible away from those lines. On them it gives $V=0,\ q_x=-1$.

A mate would give $dP=dx/(2\phi Y)$ over $K_0$. Writing $P=A(x)+YB(x)$ with $A,B\in K_0(x)$ yields

$$
A'=0,\qquad 2F B'+F'B=1/\phi .
\qquad\text{(639)}
$$

At a finite pole of $B$ of order $k>0$ over $\overline K_0$, the left side of the second equation has order of pole $k+1$ where $F\ne0$, and $k$ at a simple root of $F$ since $1-2k\ne0$. Thus the reduced denominator of $B$ has degree at most $\deg\phi$. For $u$ the numerator degree minus the denominator degree, the leading coefficient at infinity has factor $2u+3\ne0$. Consequently $u=-\deg\phi-2$, impossible.

Compare the general integration criterion of [Chen, Kauers and Koutschan, Theorem 13](../polynomials/primitives.md#ckk). The last argument works uniformly in $\phi$ for squarefree $F$ of any odd degree $s\ge3$ because $2u+s\ne0$ and $u=-\deg\phi-(s-1)$. It loses this justification in even degree when $2u+s=0$.

## Sources

### SplitNode

The Stacks project authors. [Lemma 53.20.11](https://stacks.math.columbia.edu/tag/0CBX), Tag 0CBX, consulted 16 December 2026. The split node is on the fiber. The conclusion is a presentation of the completed local ring of the total space over the completed base.

### MinModel

The Stacks project authors. [Lemma 55.10.1](https://stacks.math.columbia.edu/tag/0C6B), Tag 0C6B, consulted 16 December 2026. Uniqueness of the minimal model for a smooth projective curve of positive genus with no extra constant functions.

### Rationality5

Mircea Mustaţă. [Lecture 5. Rationality and unirationality for surfaces](https://websites.umich.edu/mmustata/lecture5_rationality.pdf#page=3). [Math 732, Rationality of algebraic varieties](https://websites.umich.edu/mmustata/lectures_rationality.html), University of Michigan, winter 2017. Theorem 2.1 and Corollary 2.2, p. 3. We use the implication from unirationality in characteristic zero.
