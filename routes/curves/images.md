# Degrees of images of lines

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Evidence](../../guides/README.md#how-to-weigh-the-evidence) · [Sources](#sources)

Take a general line in the source plane of a polynomial map, compute the equation of its image and pull that equation back. The result is a curve containing the line together with every other curve that the map sends into the same image. Its degree, the **line degree**, is at least the number of sheets of the map. This chapter explains where the excess comes from. For a composite of two maps it splits exactly into a contribution over finitely many curves of the target and a contribution at infinity, and the first is positive exactly when the outer map is not proper. A final section asks a related question about one image curve: how large must the coefficients of a differential equation satisfied by its tangent lines be?

Work over $\mathbb C$. All maps are dominant polynomial maps of the affine plane, with no Jacobian condition unless one is stated. The chapter concerns the image $K(\ell)$ of a line $\ell$ of the **source**. [The inverse image of a general line](generic.md) treats the inverse image of a line of the **target**, and [Excess over a branch](excess.md) counts lost sheets over nonproper values. These are different objects.

## The line degree

For a dominant map $K$ let $n_K$ be its **geometric degree**, the degree of the extension of function fields, and $\deg K$ the larger degree of its two components. Let $\ell$ be a general line and $G$ a reduced irreducible equation of the closure of $K(\ell)$. Put

$$
L_K=\deg G(K).
$$

The curve $G(K)=0$ is the total transform $K^{-1}(\overline{K(\ell)})$. It contains $\ell$ and the other inverse images of the image curve. By [Theorem 812 in Q0119](../../cases/Q0119.md#certificates-and-the-cost-of-independent-outputs) the number $L_K$ does not depend on the general line and

$$
\dim\lbrace b\in\mathbb C[U,V]:\ \deg b(K)\le n\rbrace=\frac{n^2}{2L_K}+O(n+1).
$$

So $L_K$ also measures how many output polynomials have small degree after pullback. Since $\deg G\le\deg K$ by Bézout's theorem, $L_K\le(\deg K)^2$. Theorem 812 also gives $L_K\ge n_K$, and $L_K\gt n_K$ when $K$ is not finite. Its proof restricts to the line: polynomials vanishing on the image curve are multiples of $G$, which bounds the dimension from above, and products from a fixed finite space bound it from below. It uses that the components of $K$ are polynomials. For a rational map such as $(x^2/2,\ y/x)$ the argument does not apply.

The leading coefficient $1/(2L_K)$ is the growth per $n^2$. With the convention of [Chang and Jow, Theorem 1.5, p. 4](#changjow), growth in dimension two is measured per $n^2/2!$, giving $1/L_K$. They relate such volumes to moving intersection numbers. Compare the self-intersection formula of [Kaveh and Khovanskii, Theorem 4.9(1), p. 970](#kavehkh). We have not deduced the displayed asymptotic from either result or found a standard name for $L_K$.

## Four maps by hand

Write the general line as $y=\alpha x+\gamma$ with $\alpha\gamma\ne0$, and use coordinates $U,V$ on the target.

**Four sheets, no excess.** For $E=(x^2,y^2)$ the line maps to $U=x^2$, $V=\alpha^2x^2+2\alpha\gamma x+\gamma^2$. Thus $V-\alpha^2U-\gamma^2=2\alpha\gamma x$, and squaring gives

$$
G=(V-\alpha^2U-\gamma^2)^2-4\alpha^2\gamma^2U .
$$

Pulled back,

$$
G(E)=(y-\alpha x-\gamma)(y+\alpha x+\gamma)(y-\alpha x+\gamma)(y+\alpha x-\gamma).
$$

The total transform consists of the four images of $\ell$ under the sign changes of $x$ and $y$. Here $L_E=n_E=4$.

**One sheet, one contracted line.** For $E=(x,xy)$ the image is $V=U(\alpha U+\gamma)$, so $G=V-\alpha U^2-\gamma U$ and

$$
G(E)=x\thinspace(y-\alpha x-\gamma).
$$

The map is birational, $n_E=1$, but $L_E=2$. The extra component is the line $x=0$, contracted to the origin, which lies on the image curve.

**Two sheets, a high-degree second component.** For $j\ge1$ let $E=(x^2,\ y+x^{2j+1})$. It is finite, since $x^2=U$ and $y=V-x^{2j+1}$ are integral over $\mathbb C[U,V]$, and $n_E=2$. The two sheets are exchanged by the automorphism $\tau(x,y)=(-x,\ y+2x^{2j+1})$, which satisfies $E\circ\tau=E$. On the line $V-\gamma=x(U^j+\alpha)$, so

$$
\begin{aligned}
G&=(V-\gamma)^2-U(U^j+\alpha)^2,\\
G(E)&=(y-\alpha x-\gamma)(y+\alpha x+2x^{2j+1}-\gamma).
\end{aligned}
$$

The second factor defines $\tau(\ell)$, a curve of degree $2j+1$. Thus $L_E=2j+2$ and the excess over $n_E$ is $2j$, although the map is finite.

**A ramified example.** For $E=(x,\ xy^2+y)$, a quasi-finite map that is not proper, $n_E=2$ and

$$
G(E)=(y-\alpha x-\gamma)\bigl(x(y+\alpha x+\gamma)+1\bigr),
$$

so $L_E=3$. The second component is a conic with asymptote $x=0$. Its points escape to infinity as their images approach the line $U=0$.

In each case the components of $G(E)=0$ other than $\ell$ are visible, and the question is how their degrees are governed by the map.

## Inverse branches and their pole orders

Let $K$ and $E$ be dominant, $D=E\circ K$, with coordinates $x,y$ on the intermediate plane and $U,V$ on the final plane. Measure degrees from the initial plane,

$$
\delta(u)=\deg u(K),\qquad \Delta(b)=\deg b(D).
$$

Two kinds of valuations of $\mathbb C(U,V)$ are used: the order $v$ along an irreducible affine curve $b_v=0$ of the final plane, and $v_\infty=-\Delta$, extended to quotients. Fix an extension of each to an algebraic closure. The $n_E$ embeddings $\sigma$ of $\mathbb C(x,y)$ into that closure over $\mathbb C(U,V)$ are the **inverse branches** of $E$. For a nonconstant $u\in\mathbb C[x,y]$ write $p_{v,\sigma}(u)=-v(\sigma u)$ for the pole order of $u$ along the branch $\sigma$, and

$$
c_{v,\sigma}=\sup_{u\notin\mathbb C}\frac{p_{v,\sigma}(u)}{\delta(u)} .
$$

At $v_\infty$ every branch supremum satisfies $c_{v_\infty,\sigma}\ge1$, as one sees from a nonconstant output polynomial. Let $I$ be the set of affine pairs $(v,\sigma)$ at which $x$ or $y$ has a pole, and $J$ the set of all pairs at $v_\infty$.

In the examples $K$ is the identity, so $\delta=\deg$, $L_K=1$, and the branches are the solutions of $E(x,y)=(U,V)$.

* For $(x^2,y^2)$ the conjugates of $u$ are $u(\pm x,\pm y)$. All have the degree of $u$, so every ratio at infinity is $1$. No coordinate has an affine pole.
* For $(x,xy)$ the single branch is $y=V/U$. A monomial $x^iy^j$ has pole order $j-i\le i+j$ along $U=0$, with equality for $y$. So $c=1$ there and $c=1$ at infinity.
* For $(x^2,\ y+x^{2j+1})$ one extension of $v_\infty$ is $-\deg$ and the other is $-\deg\circ\tau$. The suprema are $1$ and $\sup\deg(u\circ\tau)/\deg u=2j+1$, attained by $u=y$.

## The line degree of a composite

**Weighted relations (project argument, checked).** Let $u$ be nonconstant with $\delta(u)=a$, let $H_u=\sum_{j=0}^s b_jT^j$ be its primitive irreducible equation over $\mathbb C[U,V]$, $q=n_E/s$ and $M(u)=\max_j(\Delta(b_j)+ja)$. Then

$$
n_E+\frac{q\Delta(b_s)}{a}\ \le\ \frac{qM(u)}{a}\ \le\ \frac{L_D}{L_K},
$$

with equality on the right for $u=G$, the equation of the image of a general line under $K$.

*Decisive step.* Give $T$ the weight $a$. The evaluation $T\mapsto u$ has kernel $(H_u)$ by Gauss's lemma, so the dimension of the image through weight $m$ is computed from the dimension formula for $D$. These images, multiplied by $q$ field-independent elements, fit inside the polynomials of $\delta$-degree at most $m+c$. Summing the inequality over $m\le N$ before comparing leading terms with the formula for $K$ avoids differencing the error terms. For $u=G$ the constant coefficient $b_0$ vanishes on $D(\ell)$, hence is a multiple of its equation, which forces $q=1$ and $M(G)=L_D$.

**The splitting (project argument, checked).** The set $I$ is finite, one polynomial $G$ attains every supremum $c_{v,\sigma}$ with $(v,\sigma)\in I\cup J$ simultaneously, and

$$
\frac{L_D}{L_K}-n_E
=\sum_{(v,\sigma)\in I}\Delta(b_v)\thinspace c_{v,\sigma}
+\sum_{(v,\sigma)\in J}\bigl(c_{v,\sigma}-1\bigr).
$$

The sums do not depend on the chosen extensions. The first is the **finite contribution** and the second the **contribution at infinity**. The first also equals $\Delta(b)/L_K$ for the leading coefficient $b$ of the equation of $G$ over $\mathbb C[U,V]$.

*Decisive step.* Over the algebraic closure $H_u^q$ is $b_s^q$ times the product of the factors $T-\sigma u$. Comparing the smallest and the weighted largest coefficient orders on both sides gives

$$
q\thinspace v(b_s)=\sum_\sigma p_{v,\sigma}(u)^+\quad(v\ \text{affine}),\qquad
qM(u)=q\Delta(b_s)+\sum_\sigma\max\bigl(a,\ p_{v_\infty,\sigma}(u)\bigr),
$$

with $z^+=\max(0,z)$. After dividing by $a$ the bound on the sum uses the ratios truncated below at zero over affine curves and at one at infinity. It is sharp for $G$. For any $u$ with $\delta(u)=a$ choose a general constant $\lambda$ and use $G^a+\lambda u^{L_K}$. Avoid leading cancellation after $K$ and at the finitely many pairs. The new degree is $aL_K$ and each new ratio is the larger of the two original ratios. At each affine pair first use a coordinate with a pole, and at infinity a nonconstant output polynomial. Sharpness then forces the ratios for $G$ to be positive at the affine pairs and at least one at infinity. Now any strict improvement would strictly increase the truncated sum, which is impossible.

*Checks.* With $K$ the identity the left side is $L_E-n_E$.

| Map | $L_E-n_E$ | Finite contribution | Contribution at infinity |
| --- | --- | --- | --- |
| $(x^2,y^2)$ | $0$ | $0$ | $0+0+0+0$ |
| $(x,xy)$ | $1$ | $\Delta(U)\cdot1=1$ | $0$ |
| $(x^2,\ y+x^{2j+1})$ | $2j$ | $0$ | $0+2j$ |
| $(x,\ xy^2+y)$ | $1$ | $\Delta(U)\cdot1=1$ | $0$ |

In the last row $y$ satisfies $UT^2+T-V=0$. Over $U=0$ one root stays bounded and the other behaves like $-1/U$, so the only affine pair has ratio $1$. These rows also illustrate the hypotheses. The second map has Jacobian $x$ and is ramified along the very line it contracts. The third is finite. The fourth is ramified and contracts nothing. Only the second and fourth are not proper.

**Where it stops.** The proof uses no Jacobian condition. It uses that the image of a line is a curve in a plane, hence a hypersurface, the two-dimensional dimension formula above and separability in characteristic zero. Its analogue for maps of three-space is not covered.

**Properness ([Jelonek 1993, Proposition 11, pp. 262–263](boundary.md#jelonek)).** The nonproperness set of a dominant map is the union of the zero sets of the leading coefficients of the minimal equations of a set of generators. In valuative form, [Favre and Jonsson 2011, Proposition 2.1, p. 218](../analysis/escape.md#favredyn), show that a map is proper exactly when no divisor at infinity is sent to the finite plane. A direct consequence of the leading coefficient identity above is that $I$ is empty exactly when the leading coefficients for $x$ and $y$ are constant, that is, when $E$ is finite, equivalently proper. Hence the finite contribution is positive exactly when $E$ is not proper, and then

$$
L_D\gt n_E\thinspace L_K .
$$

The third example shows that a finite map can still have $L_E\gt n_E$, through the contribution at infinity alone. For a finite $E$ the equality $L_D=n_E L_K$ holds exactly when every branch supremum at infinity is one. This tests $L_E=n_E$ when $K$ is the identity.

**Two line images suffice (project argument, checked).** The equations $G_1,G_2$ of the images of two general lines define a finite map of geometric degree $L_K$. For every real valuation $w$ of $\mathbb C(x,y)$, trivial on constants and negative on $x$ or $y$,

$$
\sup_{u\notin\mathbb C}\frac{-w(u)}{\delta(u)}=\frac{\max\bigl(-w(G_1),\ -w(G_2)\bigr)}{L_K}.
$$

*Decisive step.* Put $Q=(G_1,G_2)$. Restrict $G_1(K)$ to the second line. Its direction avoids the zeros of the leading form, so the restriction has degree $L_K$. The general line maps birationally to its image. Indeed the variety of distinct pairs with the same image has dimension at most two, and each pair determines a line, so a general line has at most finitely many such pairs. Thus for general $c$ the fiber of $Q$ over $(c,0)$ contains $L_K$ transverse points. They persist in nearby fibers. Also the leading forms of $G_i(K)$ of degree $L_K$ are nonproportional by the direction test, hence algebraically independent. Now

$$
L_K\le n_Q\le L_{Q\circ K}/L_K\le L_K,
\qquad \deg b(Q\circ K)=L_K\deg b .
$$

The weighted bound forces the leading coefficient of the **primitive irreducible** equation of each $u$ to be constant. Make it monic. Its coefficients satisfy $L_K\deg b_j\le(s-j)\delta(u)$, and applying this to $x,y$ gives finiteness. For $m=\max(-w(G_1),-w(G_2))$, integrality implies $m>0$ since an input has a pole. A pole order of $u$ exceeding $m\delta(u)/L_K$ would make its highest power dominate all other terms in the equation. One of the two $G_i$ attains the bound.

**Several steps (project argument, checked).** Let $D_0$ be the identity and $D_i=E_i\circ D_{i-1}$ for arbitrary dominant maps $E_i$. Write $d_i,n_i,L_i$ for the degree, geometric degree and line degree of $D_i$, and $B_E$ for the degree of the leading coefficient in the minimal equation of a general linear form over the target of $E$. By Jelonek's criterion, $B_E\gt0$ exactly when $E$ is not proper. Dropping the contributions at infinity and bounding each finite one from below gives

$$
\sum_{i=1}^m\frac{n_{i-1}B_{E_i}}{d_{i-1}d_i}\ \le\ 1-\frac{n_m}{L_m}\ \le\ 1-\frac{n_m}{d_m^2}.
$$

Indeed choose a general linear form $\eta$ on the intermediate plane. It is primitive and avoids cancellation at every affine pole, so $B_{E_i}=\sum_I(\deg b_v)\thinspace p_{v,\sigma}(\eta)^+$. Here $\delta(\eta)\le d_{i-1}$ and the two-line formula for $D_i$ with $w=-\deg$ gives $\Delta(b_v)\ge L_i\deg b_v/d_i$. In the splitting multiply by $n_{i-1}/L_i$ and sum. The left side telescopes from $n_0/L_0=1$.

The first inequality is an equality for every choice of steps $(x,\ xy^{r_i}+y)$ with $r_i\ge2$. For one step with $r_1=2$ both sides equal $1/3$, by the fourth example. These maps have nonconstant Jacobian, so equality shows only that nonproperness and quasi-finiteness by themselves give no larger uniform bound.

## A skewness at infinity

The ratio $L_E/(\deg E)^2$ has a meaning in the tree of valuations at infinity of [Valuations at infinity and degree growth](growth.md#the-tree-of-valuations-at-infinity). Put $\rho_E(P)=\deg P(E)/\deg E$.

**Proposition (project argument, checked).** The infimum of $\rho_E(P)/\deg P$ over nonconstant polynomials $P$ equals $L_E/(\deg E)^2$. A line image equation attains it. The proof applies the previous section with $w=-\deg$, using $\deg G=\deg E$, since the general line maps birationally onto its image.

**Identification (project argument, checked).** The valuation $E_\bullet(-\deg)$ of [Favre and Jonsson 2011, §2.1, p. 218](../analysis/escape.md#favredyn), equals $-\rho_E$. By their Proposition 2.2, p. 219, it lies in the subtree $\mathcal V_1$. On that subtree [Favre and Jonsson 2007, Theorem A.7(ii), p. 342](growth.md#eigenval), give the skewness as $\alpha(\nu)=-\sup_P\nu(P)/\deg P$. Hence

$$
\alpha\bigl(E_\bullet(-\deg)\bigr)=\frac{L_E}{(\deg E)^2}.
$$

For the Hénon map $h=(y,\ y^2-x)$ the line degree is $1$, as for every automorphism, and $\deg h=2$. The formula gives $1/4$, the value computed by hand in [the chapter on growth](growth.md#a-hénon-map-computed-by-hand). For $(x,xy)$ it gives $1/2$, attained by both $U$ and $G$. The cited attainment statement concerns quasimonomial valuations. The image of the root is divisorial by the paragraph after [Proposition 2.1, p. 218](../analysis/escape.md#favredyn). In fact the pencil of $G_1$ dominates this valuation. Its valuation $w$ has $w(G_1)=0$ and $w(G_2)=-L_E/\deg E$ by the intersection count above and [Eigenvaluations, Lemma A.5, p. 342](growth.md#eigenval). Thus the two-line formula gives $-w(P)\le\deg P(E)/\deg E$. The branch suprema in the splitting instead maximize pole order per degree one branch at a time.

## Keller maps: double points of a line image

For a **birational** polynomial parametrization $\varphi$ of a plane curve put $a(\varphi)=2\dim_{\mathbb C}\bigl(\mathbb C[t]/\mathbb C[\varphi]\bigr)$, the degree of the conductor. This is twice the sum of the local delta invariants. It can include singularities on a single branch, as for $(t^2,t^3)$. For $(t^2,t^4)$ the map has degree two onto its image and the displayed quotient has infinite dimension.

**Proposition (project argument, checked).** Let $F$ be a complex plane Keller map and $\ell$ a general line. Then

$$
a(F\circ\ell)=L_F-1-\epsilon_F,\qquad
\epsilon_F=\begin{cases}
1,&L_F\ \text{even},\\
0,&L_F\ \text{odd}.
\end{cases}
$$

*Decisive step.* [Theorem 818 in Q0119](../../cases/Q0119.md#parallel-lines) counts ordered distinct pairs with equal image by their intercepts. For a general direction $a$ and equal intercepts $s=t$, avoid $2s=c_a$ in the even case. No point of the compactified fiber is then at infinity and its length is $L_F-1-\epsilon_F$. A Keller map is a local analytic isomorphism. All the branches of the line image are therefore smooth. Its local normalization defect is the sum of the intersection multiplicities of unordered pairs of branches. The ordered collision scheme counts each twice, including tangencies and intersections of more than two branches.

For an automorphism $L_F=1$ and $a=0$. If every plane Keller map is invertible, the case $L_F\gt1$ never occurs. Both hypotheses are needed. For $(x^2,y^2)$, which has critical points, $L=4$, but the image conic is parametrized injectively by $t\mapsto(t^2,(\alpha t+\gamma)^2)$ with $\mathbb C[t^2,\ 2\alpha\gamma t+\alpha^2t^2]=\mathbb C[t]$, so $a=0$ instead of $2$. In characteristic $p\ge3$ the map $(x-x^p,\ y)$ has Jacobian one and $L=p$, since $G(E)$ is the product of the $p$ translates $w-c$, $c\in\mathbb F_p$, of $w=x-(y-\gamma)/\alpha$. Its line image is a graph over $V$, hence smooth, so $a=0$ instead of $p-1$.

## Differential equations for the tangents of an image curve

Instead of the equation of an image curve one can ask for an equation relating each point of the curve to its slope. Write the curve in coordinates $z,q$ and $S=-dz/dq$. A **tangent equation** is a nonzero polynomial $B(z,q,S)$ that vanishes along the curve. Its bidegree is $(h,b)$ for total degree $h$ in $z,q$ and degree $b$ in $S$. For $b=1$, $B=B_0+B_1S$ describes a polynomial vector field of degree $h$ for which the curve is invariant.

**A curve of high degree with a linear equation.** On $z=q^a$, $a\ge2$, one has $S=-aq^{a-1}$ and

$$
qS+az=0 .
$$

The quasi-homogeneous curve is invariant under the linear vector field $az\thinspace\partial_z+q\thinspace\partial_q$. The degree of a curve is therefore not bounded by the degree of a tangent equation without further hypotheses.

**The setting.** Fix $n\ge2$. Start from a nonconstant polynomial curve $\gamma(\theta)$ and apply, $n-1$ times, two shears followed by a map of Jacobian one:

$$
\begin{aligned}
(X_1,Y_1)&=\gamma(\theta),\qquad
R_i=Y_i+V_i(X_i),\qquad Z_i=X_i+U_i(R_i),\\
(X_{i+1},Y_{i+1})&=F_{i+1}(Z_i,R_i)\quad(1\le i\lt n),\qquad
z=X_n+H(Y_n),\quad q=Y_n .
\end{aligned}
$$

Assume that for every shear polynomial $V_i,U_i$ the coefficients of degrees $0,1,2,3$ are algebraically independent over all other data, that all $X_i,R_i$ with $i\lt n$ and $q$ are nonconstant, and that $\deg H\le L$. Let $d_0$ bound the degree of the equation of $\gamma$ after the first shear and the degrees of the polynomial transitions between successive pairs $(X_i,R_i)$ and to $(z-H(q),q)$. Let $M$ be the degree of the image curve.

**Theorem (project argument, checked).** If a tangent equation of bidegree at most $(h,b)$ with $b\ge1$ exists, then

$$
M\le b\bigl((8d_0+4)h+L\bigr).
$$

The coefficients of $B$ may depend on all parameters. The statement concerns one curve for each choice of the generic coefficients and assumes nothing about the invertibility of Keller maps.

*Decisive step.* Suppose the bound fails. Replace $B$ by an irreducible factor vanishing on the lifted curve. It depends on $S$ since $h<M$. Also $B_S$ cannot vanish along the lift. Otherwise the nonzero resultant of $B,B_S$ in $S$ would vanish on the image curve, although its degree is at most $(2b-1)h<M$.

Fix a shear keeping $x$ unchanged and let $\partial_j$ vary its coefficient of degree $j$ alone, fixing $\theta$. The derivations extend to the coefficient field in characteristic zero. Write $B_j$ for the coefficient derivative at fixed $z,q,S$, put $\mathcal D=(q')^{-1}d/d\theta$ and $A_j=\partial_jz+S\partial_jq$. The determinant of the variation with the parameter tangent is unchanged by later maps, so $A_j=x^j A_0$ and $A_0=\pm\mathcal D x$. Differentiating the tangent equation, using $S=-\mathcal D z$, gives

$$
\begin{aligned}
B_j&=-B_z A_j+B_S\mathcal D A_j=x^jB_0+jx^{j-1}W,\\
W&=B_S A_0\mathcal D x\ne0.
\end{aligned}
$$

In particular $B_0B_2-B_1^2=-W^2$, so we can recover $x$ by

$$
x=\frac{B_0B_3-B_1B_2}{2\bigl(B_0B_2-B_1^2\bigr)} .
$$

The denominators are nonzero on the lift, hence also as functions on the irreducible surface $B=0$. The fractions recover every $X_i,R_i$ for $i\lt n$. Substitution into the first curve equation and each transition, clearing denominators, gives equations of bidegree at most $((4d_0+2)h+L,(4d_0+2)b)$. Indeed each fraction costs at most $(2h,2b)$, with two input denominators to power $d_0$ and at most one output denominator. A nonzero resultant with $B$ would have degree at most $b((8d_0+4)h+L)<M$ yet vanish on the plane curve. Thus all these equations hold on the surface. The algebraically dependent first pair would generate a field containing the independent functions $z-H(q)$ and $q$, a contradiction. If $h=L=0$, a constant slope already makes the recovered $x$ constant.

**The geometric meaning of the hypotheses.** Independence of four coefficients at a single shear supplies four derivations that move the curve in a known direction while every other map stays fixed. The Jacobian condition preserves the determinant of two velocities. Nonconstant coordinates keep the velocity of the curve nonzero. The quasi-homogeneous example shows that the conclusion fails without such hypotheses. The proof does not cover curves in which the same shear occurs at several stages, and it does not show that four coefficients are necessary.

**Two families where the order is right (project argument, checked).** For $n\ge2$ take every $F_i$ the identity, $H=0$, and $V_i,U_i$ monic of degrees $v,u\ge4$ with independent coefficients of degrees $0$ to $3$. Put $d=uv$ and start from the line $(\theta,0)$ or the cusp $(\theta^2,\theta^3)$. Then $M=a\thinspace d^{n-1}$ with $a=1$ or $2$. Let $h_b$ be the least $h$ for a tangent equation of degree between $1$ and $b$ in $S$. For $1\le b\le\sqrt M$,

$$
\frac{M/b-1}{8d+4}\ \le\ h_b\ \le\ \left\lceil\frac{2M}{b+1}\right\rceil+b-2 .
$$

The first transformed equation has degree $v$ or $2v$. Each pair of shears multiplies the leading parameter degree by $d$, and the parametrization stays birational. This gives $M$ and allows $d_0=d$ and $L=1$ in the lower bound. For the upper bound put $k=\lceil2M/(b+1)\rceil$, $h=k+b-2$. The map $B\mapsto(q')^b B(z,q,-z'/q')$ has domain dimension $(b+1)(h+1)(h+2)/2$ and target dimension at most $Mh+(M-1)b+1$. Using $2M\le k(b+1)$, their difference is at least

$$
\frac{b+1}{2}\bigl(k+b(b-1)\bigr)+b-1>0.
$$

Thus there is a nonzero kernel element. It must depend on $S$ since $h<M$ by $b^2\le M$ (for $b=1$ we have $h=M-1$). Both families use only automorphisms. The first image is a smooth affine line up to an automorphism.

**Comparison with the Poincaré problem.** For $b=1$ the theorem bounds the degree of an invariant curve in terms of the degree of a polynomial vector field. Its extra hypothesis is the construction by independent shears. The example $z=q^a$ shows why a bound without further hypotheses is impossible. We make no claim of priority for either the recovery argument or the bounds.

## Which statements could be empty?

| Statement | Scope | If every plane Keller map is invertible |
| --- | --- | --- |
| Line degree, dimension formula, $L_K\gt n_K$ for nonfinite maps | Every dominant map | Unaffected |
| Weighted bound, splitting, properness criterion, several steps | Every composite of dominant maps | Unaffected |
| Skewness of $E_\bullet(-\deg)$ | Every dominant map | Unaffected |
| Double points of a line image | Keller maps, characteristic zero | Only $L_F=1$, $a=0$ remains |
| Tangent equations | One curve per choice of generic shears | Unaffected; the examples use automorphisms |

## Sources

### KavehKh

Kiumars Kaveh and A. G. Khovanskii. [Newton–Okounkov bodies, semigroups of integral points, graded algebras and intersection theory](https://doi.org/10.4007/annals.2012.176.2.5). Annals of Mathematics 176 (2012), 925–978. Theorem 4.9(1), p. 970, in the finite mapping degree case expresses the self-intersection index of a space of rational functions as $n!$ times the degree of its Kodaira map times the volume of the Newton–Okounkov body, divided by an index. Otherwise the self-intersection index and volume both vanish.

### ChangJow

Chih-Wei Chang and Shin-Yao Jow. [Asymptotic constructions and invariants of graded linear series](https://arxiv.org/abs/1903.05967v1). Preprint, v1 (2019), Theorem 1.5, p. 4, on moving intersection numbers and the volume of a graded linear series on a complete variety, with the factorial normalization in part (1).
