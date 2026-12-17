# When do equal pole orders give a ruled surface?

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

At infinity one can count components of a divisor on a resolved plane, or pass to a finite normalization and count poles on a curve. When the degree ratio is in lowest terms with both entries at least two, both lists of pole orders are uniform as specified below, and the central fiber is smooth, the weighted normalization is a smooth ruled surface with an ample section and a single ramification curve. The argument first bounds ramification using differentials and then counts divisors. Uniformity and smoothness are hypotheses of the ruling result.

## Which classification applies?

* For a normal projective surface $W$ with an ample globally generated line bundle $L$ of sectional genus zero, [Andreatta and Sommese, Theorem 0.6](#aszero) recall a classification. Here $2g(L)-2=(K_W+L)\cdot L$. The bundle is very ample and the surface has at worst rational singularities. The list includes a plane embedded by lines or conics, a quadric, a scroll over a rational curve and a cone over a rational normal curve of degree at least three. Thus **smoothness still needs proof**.
* If $W$ is already smooth with a smooth rational boundary curve $E$ and affine complement, [Dubouloz, Introduction](../finite-maps/lines.md#dubcomplete) recalls the possibilities for the open surface, including the complement of an ample section of a Hirzebruch surface. His Theorem 1 shows how much variation of the fibration is possible even on that one surface. Compare [what can be counted with a volume form](../finite-maps/lines.md#what-is-counted).
* [Borisov's framework](boundary.md#frameworks) uses ramification and an augmented canonical divisor on a resolution and its Stein factorization. The difference below is that we fix a **weighted** target and allow an intermediate function field. Counting the ramification curves at the same time as the exceptional curves of the resolution will eliminate singularities.

A calculation with differentials provides information about smoothness at infinity. Once the two lists of pole orders are uniform, an adjoint divisor determines the ruling and the number of ramification curves. The first part alone does not imply this uniformity.

## A point selected by the input plane

Take $z,q\in\mathbb C[x,y]$ with $J(z,q)=j\in\mathbb C^\times$ and

$$
\begin{aligned}
\mathbb C(z,q)&\subsetneq M\subseteq\mathbb C(x,y),&
N&=[M:\mathbb C(z,q)],\\
\deg z/\deg q&=D/h\notin\mathbb Z,& n&=\deg q/h .
\end{aligned}
$$

Here $D,h$ are positive integers. In this part the fraction need not be reduced. On the smooth projective curve of $M/\mathbb C(q)$ let $g$ be the genus and $a_1,\ldots,a_l$ the pole orders of $z$. Assume $a_i\mid D$ for every $i$. Put

$$
q=\varepsilon^{-h},\qquad v=\varepsilon^D z.
$$

Normalize $\mathbb P^1_v\times\mathbb A^1_\varepsilon$ in $M(\varepsilon)$ and take the fiber $C_0$ at $\varepsilon=0$. Let $\xi$ be a primitive $h$-th root of unity. The action fixing $M$ sends $(v,\varepsilon)$ to $(\xi^Dv,\xi\varepsilon)$. We use geometric integrality of the general curve and the [behavior of finite branch values](genus.md), which approach finitely many nonzero limits in this scaling.

The substitution $x=T^{-1},\thinspace y=\zeta T^{-1}$ with $\zeta$ transcendental selects a point $p$ of $C_0$, up to this cyclic action. Indeed the top homogeneous parts of $z,q$ have zero Jacobian, so their $h$-th and $D$-th powers respectively are proportional. The limit of $v$ is a nonzero constant. A finite map has only finitely many points over this value.

**What is automatic?** The fiber is connected of arithmetic genus $g$ by Stein factorization and flatness over the smooth parameter curve. At a pole of order $a_i$ use the [uniform parameter](differentials.md#why-a-single-parameter-works-at-a-pole) with $z=t^{-a_i}$. Then

$$
t=\varepsilon^{D/a_i}w,\qquad v=w^{-a_i}.
$$

This chart extends across zero by uniqueness of finite normalization. Each component maps onto the $v$-line completed at infinity, hence contains a pole. Each pole is fixed and the fiber has multiplicity one there. Thus each component is preserved. The Cartier fiber on a normal surface has no embedded points, so $C_0$ is reduced. Near $v=0$ the unbranched cover over the punctured parameter disc is a union of charts $\varepsilon=u^m$ with $v$ unchanged. Reducedness forces $m=1$. In particular $C_0$ is smooth over $0,\infty$. This leaves the chosen point $p$ untreated.

## From a differential to a ramification bound

Assume $p$ is smooth on $C_0$. Use local coordinates $\varepsilon,U$ centered there, and set

$$
F=\partial_U v,\qquad \mu=\mathop{\mathrm{ord}}\nolimits_U F(0,U).
$$

**[Q0056](../../cases/Q0056.md), Theorem 250.** If the whole $C_0$ is smooth and $G$ is the dimension of the $\xi$-eigenspace of its holomorphic differentials under pullback, then $\mu\ge(D+h)G$. For $G>0$ one can replace $G$ by $k+1$, where $k$ is the largest vanishing order at $p$ of a nonzero differential in that space.

**Proof.** Take the $g$-dimensional polynomial space of [Q0030, Theorem 110](differentials.md#a-polynomial-space-on-the-plane) with the coordinates in the order $q,z$. For $0\ne H$ in this space, let $b$ be the order of the relative differential $H\thinspace dz$ along the component through $p$. Write $\varepsilon^{-b}H\thinspace dz=f\thinspace dU$. The form has no horizontal poles by regularity on the general fiber. We removed the order along the unique vertical component through the smooth point $p$. Thus the form is regular near $p$, with $f(0,U)$ nonzero as a series. At a pole on that component, the coefficient of $w^{i-1}dw$ before dividing is $\varepsilon^{iD/a_j}a_{ji}(\varepsilon^{-h})$ with $\deg a_{ji}<iD/(ha_j)$ by [Theorem 110](differentials.md#a-polynomial-space-on-the-plane). Hence $b\ge1$.

Normalize the valuation on the general direction by $\nu(\varepsilon)=1$. Differentiate the Puiseux series in $\zeta$ keeping $\varepsilon$ fixed. Write $\alpha=\nu(U)$ and $\lambda=\nu(\partial_\zeta U)\ge\alpha>0$. The Jacobian and the relative form give

$$
\begin{aligned}
F\partial_\zeta U&=\varepsilon^D j/J(\zeta,q),&
\nu(F)+\lambda&=D+h-2/n,\\
H F&=\varepsilon^{D+b} f,&
b+\deg H/n+\nu(f)&=h-\lambda-2/n .
\end{aligned}
\qquad\text{(692)}
$$

Here $\nu(H)=-\deg H/n$ and $J(\zeta,q)=-(xq_x+yq_y)/x^2$. In particular $b<h$. For a smooth $C_0$ the leading differentials in the filtration by $b$ inject each graded piece into the eigenspace of eigenvalue $\xi^{-b}$. Their dimensions sum to $g$, so the injections are onto and there is no invariant part.

Take $b=h-1$ and $k=\mathop{\mathrm{ord}}\nolimits_U f(0,U)$. The following local argument also works without smoothness elsewhere. Put $a=k+1$ and $L=D+h$. Since $\nu(f)<1$, the terms involving $\varepsilon$ do not affect its leading term. Thus $\nu(f)=k\alpha$. A nonzero $H$ is nonconstant because $dz$ has poles, so

$$
a\alpha+(\lambda-\alpha)\le1-3/n .
$$

The reduced denominator $r$ of $\alpha$ is greater than $a$. With weights $1,\alpha$ on $\varepsilon,U$, the initial polynomial of $F$ after $U=\varepsilon^\alpha Z$ has degree at most $\mu$ and its exponents agree modulo $r$. Its nonzero roots have multiplicity at most $\lfloor\mu/r\rfloor$. Consequently

$$
\nu(F)\le \mu\alpha+\lfloor\mu/r\rfloor(\lambda-\alpha).
$$

To see this, the first nonconstant coefficient of $U$ occurs at order $\lambda$ and is transcendental over $\mathbb C$. If $\lambda=\alpha$, it cannot cancel the initial polynomial. Otherwise truncate before $\lambda$ and add $\varepsilon^\lambda Z_1$. For an initial root of multiplicity $m$, the coefficient of $Z_1^m$ receives a nonzero term from the initial polynomial at its original weight plus $m(\lambda-\alpha)$. Higher weights cannot cancel it. This is the [first contact estimate](../elliptic/contact.md#an-abstract-contact-bound) in this setting.

If $\mu\le aL-1$, then $\lfloor\mu/r\rfloor\le L-1$. Adding $\lambda$ to the estimate yields

$$
L-2/n\le L\bigl(a\alpha+\lambda-\alpha\bigr)\le L(1-3/n),
$$

which is impossible. This proves the stronger bound. Killing the first $G-1$ Taylor coefficients in a space of dimension $G>0$ gives $k\ge G-1$.

## A quadratic base change

**[Q0056](../../cases/Q0056.md), Theorem 251.** Suppose $h=2$ with $a_i\mid D$ **already at this stage**. If $p$ is smooth, then $C_0$ is smooth and $\mu\ge(D+2)g$. On the opposite curve, that of $M/\mathbb C(z)$, all poles of $q$ have order one or two. If $s$ of them are simple, then

$$
\sum_i(D-a_i)+(D+1)s\le2D.
\qquad\text{(687)}
$$

Indeed every nonzero $H$ has $b=1$ in (692). The leading differentials on the component through $p$ are therefore linearly independent for a basis of the polynomial space. The preceding local argument gives $\mu\ge(D+2)g$.

Let $g_0,N_0,l_0$ be the genus of the normalization of this component, the degree of $v$ on it and its number of poles. The involution covers $v\mapsto-v$, since $D$ is odd. Its fixed points include all poles. The two distinct points $p$ and its translate both contribute $\mu$ to ramification. Apply Riemann–Hurwitz to $v$ and to the involution in turn,

$$
2\mu\le N_0+l_0+2g_0-2\le2(D+2)g_0+2D .
$$

Thus $g\le g_0$. A connected reduced curve has arithmetic genus at least the sum of the genera of its normalized components. Here equality requires smoothness. In the irreducible case any singularity contributes a positive $\delta$. For $c>1$ components the singularities occur in pairs over nonzero finite $v$. Each pair joins the same components at both points since the involution preserves each component. Choosing just one point from each pair still connects them. Each point contributes at least its number of branches minus one to $\delta$. Thus $\sum\delta\ge2(c-1)$, and $\sum\delta-c+1>0$ would again give strict inequality.

The involution on $C_0$ has rational quotient since there are no invariant differentials. Its $2g+2$ fixed points lie over $0,\infty$. Above $0$, orbit sizes are the opposite pole orders. A half turn in $\varepsilon$ makes one turn in $q$ up to orientation. The unramified charts over $v=0$ identify this permutation with the involution. Moving $z$ from zero to a general fixed value at sufficiently large $|q|$ stays away from the limiting branch values in the scaled coordinate. Hence $l+s=2g+2$. Substitution in $2(D+2)g\le N+l+2g-2$ gives (687). In particular $s\le1$. Each proper divisor of the odd integer $D$ is at most $D/3$, leaving at most three deficient poles of $z$, at most one if $s=1$.

## The extra conditions for a ruling

**[Q0057](../../cases/Q0057.md), Theorem 257.** Now require all of the following.

1. $D,h\ge2$ are coprime.
2. Every pole of $z$ over $\mathbb C(q)$ has order $D$ and every pole of $q$ over $\mathbb C(z)$ has order $h$.
3. The central fiber $C_0$ is smooth.

Let $W$ be the normalization of $\mathbb P(1,D,h)$ in $M$ and $E$ the reduced preimage of the line at infinity. Then $W$ is a smooth $\mathbb P^1$-bundle over $\mathbb P^1$ and $E$ is an ample section. Write $L$ for a fiber class. There is a single irreducible ramification curve $B$ off $E$, written here with its closure. With $r,k,\beta$ positive integers,

$$
\begin{aligned}
A=E^2&=N/(Dh)\ge3,&
(z)_\infty&=DE,\quad(q)_\infty=hE,\\
\mathop{\mathrm{div}}\nolimits(dz\wedge dq)&=rB-(D+h+1)E,&
B&\sim kE+\beta L,\\
rk&=D+h-1,& r\beta&=A-2.
\end{aligned}
\qquad\text{(702)}
$$

The normalization of $B$ is rational with just one point over $E$. When $M=\mathbb C(x,y)$, the input plane is $W\setminus(E\cup B)$ and $\beta=1$.

### The boundary is smooth

In the chart with last weighted coordinate nonzero, take the quotient by the above cyclic action on the normalization over finite $v$. Its function field is $M$ and the quotient is normal and finite over the corresponding chart of the target. Along $C_0$ the covering surface is smooth. The action is free for $v\ne0$ by coprimality. At $v=0$ use the opposite pole order $h$. In the region $|q|>c(1+|z|)^{h/D}$ each pole has a chart $q=t^{-h}$, so the base change separates $h$ sheets $t=\xi^i\varepsilon$ permuted freely. Finite normalization extends the charts. For the missing endpoint exchange $z,q$, using $z=\delta^{-D}$ and $u=\delta^h q$ near $u=0$.

Every boundary component dominates the target boundary, so the smooth connected $C_0$ gives just one component. Its quotient is rational by the vanishing of the invariant differentials. Thus $E$ is smooth, rational and avoids the singularities of $W$. The displayed pole orders and the order of the two-form along $E$ follow from $z=v\varepsilon^{-D}$ and $q=\varepsilon^{-h}$. The closure of $q=0$ meets $E$ transversely at $N/D$ points, giving $hE^2=N/D$. The ample Cartier multiple $Dh$ of the target boundary pulls back to $DhE$, hence $E$ is ample.

### Counting exceptional and ramification curves together

On the minimal resolution $S\to W$ keep the name $E$ for the pullback. Write $K=K_S$ and $\rho=\rho(S)$. The surface is dominated by the plane. We use the standard rational surface identities $h^1(\mathcal O_S)=h^0(K)=0$ and $K^2=10-\rho$ as in [the adjoint calculation](degree.md#counting-independent-divisors). Let $a$ count exceptional curves and $b$ count ramification curves off $E$. We have $b\ge1$. On the general curve, the degree $N>1$ map to the $z$-line must have finite branching by Riemann–Hurwitz.

The classes of these curves together with $E$ are independent. At the generic point of every prime divisor of the input plane the map to $S$ is defined. The composite to the target has finite coordinates and invertible differential. No such prime can map into the selected curves, since their images are at infinity, are points or lie in the locus of ramification of the map from $S$. A rational function with divisor supported on these curves therefore pulls back to a unit on the plane and is constant. As $\mathop{\mathrm{Pic}}\nolimits^0(S)=0$, we get

$$
\rho\ge 1+a+b\ge2.
$$

The restriction to $E$ of the complete linear system $|E|$ is complete by $h^1(\mathcal O_S)=0$. The defining section of $E$ is nonzero off $E$, so there are no base points. The system descends to $W$. This is where the classification at the start applies. For $A=1$ the system gives a finite degree-one map to the plane, contradicting the rank bound.

For $A\ge2$ take $H=K+2E$. Adjunction gives $H^0(K+E)=0$, and $H^1(K+E)=0$ by duality and connectedness of $E$. Restriction and intersection give

$$
H^0(S,H)\simeq H^0(E,\mathcal O_E(A-2)),\qquad
H^2=2-\rho,\qquad H\cdot E=A-2 .
$$

In particular $H$ is effective. A curve $T$ with $H\cdot T<0$ would have $T^2<0$ and $K\cdot T<0$, hence be a $(-1)$-curve by adjunction. This requires $E\cdot T=0$, impossible on the minimal resolution because $E$ is ample downstairs. Thus $H$ is nef, so $\rho=2$, $a=0$ and $b=1$. This proves smoothness of $W$. Calling the unique curve $B$, we have

$$
H\sim rB-(D+h-1)E .
$$

If $A=2$, a representative of $H$ would be effective of intersection zero with an ample divisor and therefore zero. This contradicts independence of $B,E$.

Now $A\ge3$. The complete restriction of $H$ to $E$ and ampleness of $E$ leave no fixed curve, and $H^2=0$ leaves no isolated base point. The map has curve image and embeds $E$. After Stein factorization $E$ maps isomorphically to the base, and $H\sim(A-2)L$. Every fiber is reduced and irreducible because it meets the ample section with total intersection one. Since $K\cdot L=-2$, it has arithmetic genus zero and is a smooth projective line. The degree-one line bundle $\mathcal O(E)$ on the fibers exhibits the projective bundle by its rank-two direct image. Comparing coefficients in $\mathop{\mathrm{Pic}}\nolimits(W)=\mathbb ZE\oplus\mathbb ZL$ gives (702).

### The two boundary components of the input plane

The map of the input plane to $W\setminus E$ is regular. Each coordinate integral over $\mathbb C[z,q]$ lies in the normal ring $\mathbb C[x,y]$ since $M$ is a subfield of its fraction field. The Jacobian excludes $B$ from the image. Resolve the induced map from the projective plane by blowing up only the boundary. The resulting boundary is a tree of smooth rational curves.

The support of the pullback of $E$ is connected. Otherwise we could split a big and nef divisor into two disjoint nonzero effective divisors with nonnegative self-intersection, one positive, violating the Hodge index theorem. A component dominating $B$ lies in the tree outside this support and meets it just once, since $B$ meets $E$. Passing to the normalization of $B$ gives rationality and a unique point above $E$.

The intersection $p_\ast$ on $E$ is the image of the point $p$ selected by the general direction. In (692) we have $\nu(F)>0$ since $b\ge1$ and the genus is positive by [the genus bound](../elliptic/four.md#which-genus-one-exclusion). Near $p$ the two-form after cancellation of its pole along the boundary has coefficient a nonzero constant times $F$. Its remaining zero divisor is supported over $B$.

If $M=\mathbb C(x,y)$, the map to $W\setminus(E\cup B)$ is birational and étale, hence an open immersion. A missing curve would give another independent class by the argument above. The remaining finite set is empty as the two inverse coordinates extend by normality. Triviality of the Picard group of the plane implies that $E,B$ generate the full group, so $\beta=1$.

## Which equations still have to hold?

Give $E$ an affine coordinate $t$ off $p_\ast$ and trivialize the bundle off this fiber and $E$, with affine fiber coordinate $s$. The orders along $E$ give $\deg_s q=h$ and $\deg_s z=D$. Their leading coefficients $a(t),b(t)$ represent sections of degrees $hA,DA$. Neither section vanishes at $p_\ast$ since $v(p)$ is finite and nonzero. As $B$ misses $E$ on this chart, it has a monic equation $G(t,s)=0$ of $s$-degree $k$. The two-form and its leading coefficient now give

$$
\begin{aligned}
J_{t,s}(q,z)&=cG^r,&
D a'b-hab'&=c\in\mathbb C^\times,\\
\deg a&=hA,&\deg b&=DA .
\end{aligned}
\qquad\text{(709–710)}
$$

Both leading coefficients are squarefree and relatively prime. The rational function $a^D/b^h$ can branch only over zero, infinity and its value at $t=\infty$. This is a strong restriction on two polynomials. It still leaves [all the lower coefficients](lower.md) of the Jacobian equation.

Two further issues matter before one draws a conclusion from the leading terms.

* The intersection number $B\cdot L=k$ counts the whole fiber. This count alone does not determine the local intersection multiplicity at $p_\ast$. A model that puts all $k$ intersections there needs a separate justification.
* The identification of the input plane with the complement uses the full source function field. In a proper intermediate field we have obtained a morphism **from** the plane avoiding $E$ and $B$. Its degree could exceed one.

For $h=2$ and the full source field, the remaining conditions lead to [a rank calculation in one weighted degree](elimination.md). The reduction requires both sets of equal pole orders and smoothness of the central fiber.

## Sources

### ASZero

M. Andreatta and A. J. Sommese. [Classification of irreducible projective surfaces of smooth sectional genus ≤ 3](https://doi.org/10.7146/math.scand.a-12332). Mathematica Scandinavica 67 (1990), 197–214. [Theorem 0.6, p. 202](https://journals.msp.org/mscand/article/download/1351/1350#page=6), recalled there as a known result. The authors refer to [Na] and [Fu] in their bibliography for that classification.
