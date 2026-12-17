# Rational pullbacks and unramified boundary curves

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

A fixed complex plane Keller map $F$ admits a nonpolynomial rational substitution $\psi$ with $F\circ\psi$ polynomial Keller if and only if its finite normalization has an unramified boundary curve. If such a curve occurs for some map, then for each positive integer $n$ there is a polynomially indecomposable Keller map whose rational symmetry group is cyclic of order at least two and divisible by $n$. The existence of an unramified boundary component remains open.

## Which part of the data at infinity?

Let $F=(P,Q)$ be a plane Keller map over $\mathbb C$, let $X,Y$ be polynomial coordinates on its source and set $K=\mathbb C(P,Q)$, $L=\mathbb C(X,Y)$, $N(F)=[L:K]$. Use the [finite normalization](covers.md) in $L$ to write

$$
\mathbb A^2\hookrightarrow Z_F\xrightarrow{\ \pi_F\ }\mathbb A^2.
\qquad\text{(1080)}
$$

An irreducible curve $D$ in the complement of the open plane has valuation $\nu_D$ and ramification index $e_D$ over its image. An **unramified boundary curve** has $e_D=1$, equivalently $\pi_F$ is étale at its generic point. The condition that every boundary curve ramify includes the case of empty boundary.

* [Borisov, Theorem 3.1](covers.md#borstein), finds ramification over the affine target of a hypothetical counterexample. This leaves open the behavior of other components.
* [Chau, §2, Lemma 1](../curves/boundary.md#chau04), obtains a polynomial map by substitution along a dicritical series. The images of the added parameter lines describe the nonproper values. Several valuations can have the same center on the target.
* In the notation of [Peretz, Theorems 2.3 and 2.5 and Proposition 2.6](../polynomials/resultants.md#peretzphantom), the substitution has terms $s^{-\alpha}$ and $s^\beta t+s^{-\alpha}\phi(s)$ up to a linear change. Even for a polynomial composite its determinant is a nonzero constant times $s^{\beta-\alpha-1}$. In particular $\beta=\alpha+1$ matters. The multiplicity in the pullback of an equation of the image curve and the degree of the map **along** the parameter line play different roles.

## The criterion for one fixed map

**[Q0076](../../cases/Q0076.md), Theorem 373.** The following are equivalent.

1. There is an unramified boundary curve.
2. A nonpolynomial rational map $\psi:\mathbb A^2\dashrightarrow\mathbb A^2$ makes $F\circ\psi$ polynomial Keller.
3. For every positive $n$ there is such a $\psi$ inducing a cyclic field extension of degree divisible by $n$.

Every polar curve of any $\psi$ in 2 dominates an unramified boundary curve. In 3 one can prescribe this curve and use a single polar line. In particular [the extension condition (1058)](../polynomials/arcs.md#three-equivalent-existence-questions) implies 1 for the map to which the substitution is applied. The construction below generally gives several Laurent terms.

**From the substitution to a curve.** Write $H=F\circ\psi$. It is dominant, so $\psi$ induces an inclusion of fields. The functions on $Z_F$ are integral over $\mathbb C[P,Q]$. Their images in the rational function field of the new plane are integral over its polynomial ring, and belong to it by normality. This extends $\psi$ to a morphism to $Z_F$. A polar curve $C$ cannot contract since $H$ is quasi-finite. Its generic point cannot map into the open plane since both coordinates would be regular there. Its image therefore dominates a boundary curve $D$. Multiplying ramification indices gives

$$
1=e_C(H)=e(C/D)e_D.
\qquad\text{(1081)}
$$

Factoriality supplies a polar curve whenever a coordinate is nonpolynomial. The same argument works on a smooth irreducible surface with a rational map to the plane which fails to extend and whose composite is everywhere étale. Normality suffices for detecting a pole there.

### The first moving coefficient

**Lemma 374.** Fix any $D$, put $e=e_D$ and assume $\nu_D(X)=-p<0$. At least one input coordinate has a pole, since a valuation centered in the open plane cannot also have its center outside it in a separated variety. For any $a\in\mathbb C$ there is a finite Laurent polynomial $B$ with

$$
\begin{aligned}
X&=a+u^{-p},& Y&=B(u)+u^{p+e}v,\\
B(u)&=\sum_{j\lt p+e}b_j u^j,& b_p&=0,\\
H&=F(X,Y)\in\mathbb C[u,v]^2,&
J_{u,v}(H)&=-pJ_{X,Y}(F)u^{e-1}.
\end{aligned}
\qquad\text{(1082)}
$$

The order along $u=0$ restricts to $\nu_D$ on $L$. If $e=1$ then $p\ge2$.

Near a general smooth complex point of $D$, absorb a local $p$-th root of a unit into a transverse coordinate $u$ so that $X-a=u^{-p}$. One of $P,Q$ is nonconstant along $D$ by finiteness and gives a second local coordinate $w$ after excluding the zeros of its tangential derivative. On the target use this same function and a local equation of the smooth image branch. The latter pulls back to $u^e$ times a unit, so $dP\wedge dQ$ vanishes to order exactly $e-1$. Since

$$
dX\wedge dY=-p u^{-p-1}Y_w\thinspace du\wedge dw,
$$

we get $\mathop{\mathrm{ord}}\nolimits_uY_w=p+e$. In a small neighborhood avoiding the other poles the Laurent expansion of $Y$ has finite principal part. Its coefficients below $p+e$ are constant. At $p+e$ the coefficient has nonzero derivative at a general point. Thus $v=(Y-B)/u^{p+e}$ is a new second coordinate.

This computes the order of every rational function in $X,Y$. Substitution into either output gives a Laurent polynomial in $u$ with polynomial coefficients in $v$. Its negative coefficients vanish on an open set, hence identically. The determinant follows by differentiation. The closed polynomial form $P\thinspace dQ-J_{X,Y}(F)X\thinspace dY$ is exact on the input plane. After substitution its residue at $u=0$ with $v$ fixed is zero. Since $H$ is polynomial, this gives $p b_p=0$. If $e=p=1$, $B$ would be a polynomial in $u^{-1}$. Then $H(u,0)$ would be polynomial in both $u$ and $u^{-1}$ separately and therefore constant, contradicting quasi-finiteness.

**From a curve to the substitution.** Take $e=1$. The new field is $L(u)$ with $u^p=(X-a)^{-1}$. The valuation at $X=a$ gives degree $p$, and the roots of unity give cyclicity. The only polar line is $u=0$ and it dominates the prescribed curve. Replacing $(X,Y)$ by $(X^k+Y,X)$ for a sufficiently large multiple $k$ of $n$ changes the pole order to $kp$. This proves 3. The boundary is nonempty, so $N(F)>1$ by the [birational criterion](../foundations/scope.md). For any substitution in 2 the new field degree is at least $N(F)$, and here it equals $pN(F)$.

## Rational symmetry and composition

A rational symmetry is a birational map $\sigma$ with $F\circ\sigma=F$. Its group identifies via inverse pullback with $\mathop{\mathrm{Aut}}\nolimits_K L$. This group is finite. We do not assume that the extension is Galois.

**Lemma 375.** A nonidentity rational symmetry must have a pole. Otherwise its finite order makes its inverse polynomial. A suitable power has prime order $\ell$ and has a fixed point by [Serre, Theorem 1.2](#serrefixed). But $F$ is locally invertible near a fixed point. The power would coincide with the identity on an open set.

Serre's proof explains why no linearization of the symmetry is required. Without a fixed point the coordinate differences generate 1 by the Nullstellensatz. Reduce this certificate, the coefficients of the action and $1/\ell$ over a common finitely generated $\mathbb Z$-algebra modulo a maximal ideal. The residue field is finite of characteristic different from $\ell$. Its affine plane would split into orbits of length $\ell$, contradicting its cardinality. The stronger hypothesis that $L/K$ is Galois already forces $F$ to be an automorphism by [Campbell](covers.md#campbell).

**Corollary 376.** A map with a nontrivial rational symmetry has an unramified boundary curve. The maps without such a curve are closed under composition. Indeed, suppose both $F$ and $G$ have only ramified boundary and $F\circ G\circ\psi$ is polynomial Keller. Then $G\circ\psi$ is polynomial by Theorem 373 for $F$ and Keller by the chain rule. Applying the criterion to $G$ now makes $\psi$ polynomial. Conversely an unramified curve for the inner map suffices for one for the composite, by using the same substitution.

Starting with an unramified curve, (1082) gives a **new** map with symmetries

$$
(u,v)\longmapsto
\left(\zeta u,\zeta^{-1}\big(v+u^{-p-1}(B(u)-B(\zeta u))\big)\right),
\qquad\zeta^p=1.
\qquad\text{(1083)}
$$

These are all the symmetries fixing $L$. To see when they are the entire group over $K$ requires control of the other embeddings.

## Why the full wreath product appears

Fix $X$ and let $M/K$ be the normal closure of $L/K$ with group $G$. Write $\Omega$ for the $K$-embeddings of $L$ into $M$. For any $d\ge2$ consider

$$
L_d=L(u),\qquad u^d=(X-a)^{-1}.
$$

For $j\mid d$ write $L_j=L(u^{d/j})$. Throughout this section a single finite exceptional set of values of $a$ works for every $d$.

**Lemma 377.** For general $a$, for every $\sigma\in\Omega$ there is a normalized discrete valuation of $M$ with

$$
w_\sigma(\sigma X-a)=1,\qquad w_\sigma(\tau X-a)=0\quad(\tau\ne\sigma).
\qquad\text{(1084)}
$$

By [Makar-Limanov, lemma on the second coordinate](../polynomials/newton.md#mlpolytope), $L=K(X)$, valid in any polynomial coordinate system. Thus all conjugates of $X$ are distinct. Use the inclusion as one embedding and normalize the **input** plane in $M$. Avoid lines $X=a$ that are components of the branch locus or images of polar divisors of $\tau X$ or zero or polar divisors of $X-\tau X$ for $\tau$ different from the inclusion. Only finitely many lines are excluded. Any prime over a remaining line works for the inclusion, and conjugation gives the others.

**Proposition 378.** For these $a$ the normal closure of $L_d/K$ has group

$$
C_d\wr_\Omega G=(C_d)^\Omega\rtimes G.
\qquad\text{(1085)}
$$

In addition $\mathop{\mathrm{Aut}}\nolimits_K L_d=\mathop{\mathrm{Aut}}\nolimits_L L_d=C_d$, and every field $K\subseteq T\subseteq L_d$ either lies in $L$ or equals one of the $L_j$.

[Barquero-Sanchez and Calvo-Monge, Theorem 1.11 and Corollary 1.13](#bcmwreath), give the inclusion into this wreath product for a Kummer tower. Here each lift of an element of $G$ permutes the sets of $d$ roots and acts by a rotation relative to chosen roots since it fixes the roots of unity. For equality adjoin to $M$ the $d$-th roots of all $\sigma X-a$. This gives the normal closure, taking inverses for images of $u$. At $w_\sigma$ adjoining the other roots is unramified since their radicands are units and the residue characteristic is zero. Thus the remaining radicand still has valuation one, so adjoining its root has degree $d$. This works at each step in any order. The kernel has order $d^{|\Omega|}$ and the restriction to $G$ is onto.

Take the inclusion point among embeddings of $L_d$ and call its set of $d$ points over the inclusion of $L$ the block $B_0$. Its point stabilizer fixes all of $B_0$ since the action within a block is by rotations. Independent rotations move every point outside. The fixed embeddings are exactly those with image in $L_d$ by Galois correspondence. Thus only the cyclic group remains. For $T$ consider instead the block of embeddings agreeing with the inclusion on $T$. If this contains a point outside $B_0$, rotations of $B_0$ alone fix that point and hence preserve the block, since translates of a block coincide or are disjoint. It contains all of $B_0$ and $T\subseteq L$. Otherwise $L\subseteq T$ and cyclicity gives the list. In particular (1083) is exhaustive for general $a$ by $p\ge2$ (Corollary 379).

## A map that factors only rationally

Call a Keller map $H$ with $N(H)>1$ **polynomially indecomposable** if in any factorization $H=A\circ B$ by polynomial maps of the plane at least one is an automorphism. Both maps are necessarily Keller by the chain rule and dominance of $B$. Compare the normalized class of [Peretz, Definition 4.3 and Theorem 4.5](../polynomials/arcs.md#petcomp) with the [unrestricted class](../polynomials/arcs.md#what-the-literature-gives) here.

**Theorem 380.** The following existence statements are equivalent. They can involve different Keller maps.

1. Some map has an unramified boundary curve.
2. Some map has a nonidentity rational symmetry.
3. A polynomially indecomposable map admits a factorization $H=A\circ B$ with $A$ polynomial Keller of field degree greater than one and $B$ rational of field degree greater than one.
4. For each positive $n$ a polynomially indecomposable map has cyclic rational symmetry group of order at least two and divisible by $n$.

By Corollary 376, 4 implies 2 and 2 implies 1. In 3 the inner map must be nonpolynomial, giving 1 for $A$.

Assume 1. Minimize $N(F)$ **among the maps with an unramified boundary curve**. Take (1082) with $e=1$, $p$ a multiple of $n$ and $a$ general for the chosen $X$. We have $p\ge2$, $N(H)=pN(F)$ and the full symmetry group is $C_p$. Suppose there is a nontrivial polynomial factorization $H=A\circ B$. The two components of $B$ generate a field $T$ with

$$
K\subsetneq T\subsetneq L_p,\qquad
N(A)=[T:K],\qquad N(B)=[L_p:T].
\qquad\text{(1086)}
$$

If $T\supseteq L$ then $L_p/T$ is cyclic Galois, making $B$ an automorphism by Campbell. Hence $T\subsetneq L$ by Proposition 378. This gives $N(A)<N(F)$, so $A$ has no unramified boundary curve. Write the two components of $B$ as elements of $L$, obtaining $F=A\circ R$ with $R$ rational. By Theorem 373, $R$ is polynomial and hence Keller. It has field degree $N(F)/N(A)<N(F)$, so it too has no unramified boundary curve. Composition now contradicts the choice of $F$. Thus $H$ works in 4, and (1082) provides the factorization in 3.

### What changes with a different minimum?

Say $T$ **realizes** the fixed outputs if $T=\mathbb C(s,t)$ for independent $s,t$ and $P,Q$ constitute a polynomial Keller pair in $s,t$.

**Corollary 381.** Suppose $N(F)>1$ is minimal among **all** counterexamples and every boundary curve ramifies. For general $a$ the only $K\subsetneq T\subseteq L_d$ realizing the outputs is $L$, with coordinates differing from $X,Y$ by a polynomial automorphism. Indeed $T\subsetneq L$ is impossible by minimality. Otherwise $T\supseteq L$ by Proposition 378. Writing $X,Y$ in $s,t$ gives polynomials by Theorem 373, forming a Keller map by the chain rule. The extension $T/L$ is cyclic Galois so this map is an automorphism.

**Proposition 382.** Without minimality, choose $X$ polar on every boundary curve, possible by a general linear combination of the two coordinates. Write $p_D=-\nu_D(X)$. For **any** $a$, if $L_d$ realizes the outputs then

$$
\mathcal D_d=\lbrace D:e_D=1,\ d\mid p_D\rbrace\ne\varnothing,\qquad
\gcd_{D\in\mathcal D_d}p_D=d.
\qquad\text{(1087)}
$$

On the realizing plane $u$ has no polar curve. Indeed such a curve would give $X-a$ positive order divisible by $d$. Its image in $Z_F$ must be a curve. It cannot be on the boundary since $X$ would have a pole. Over the input line $X=a$ the order must be one by (1081). Thus $u$ is a nonconstant polynomial. Each irreducible component of its zero set maps to some $D$ in $\mathcal D_d$ with multiplicity of the factor in $u$ equal to $p_D/d$, again by (1081). These multiplicities have gcd one. Otherwise unique factorization makes $u$ a proper power, impossible in $L_d=\mathbb C(u,Y)$ by the valuation at $u=0$ in these independent variables. Enlarging the set of curves preserves gcd one after division by $d$. A sufficient condition is $p_D=d$ for some unramified curve by (1082). Sufficiency of the gcd condition alone remains open here.

## A test in the other direction

**Proposition 383.** Start with the [surface in the two-chart problem](../polynomials/arcs.md#the-two-charts-of-a-surface), $m\ge2$. The embedding

$$
\begin{aligned}
W_m=\lbrace b^m=a(1+aY)\rbrace&\hookrightarrow T_m=\lbrace4b^mY=z^2-1\rbrace,\\
z&=1+2aY
\end{aligned}
\qquad\text{(1088)}
$$

omits just $E=\lbrace z=-1,Y=0\rbrace$. The inverse uses $a=(z-1)/(2Y)$ or $a=2b^m/(z+1)$. A unit restricts on $a\ne0$ to a constant times a power of $a$, hence is constant since $a=0$ occurs. An étale map from $W_m$ to the plane would therefore give regular functions with

$$
dP\wedge dQ=c a^{-2}da\wedge db=c\thinspace db\wedge dY/z,\qquad c\in\mathbb C^\times.
\qquad\text{(1089)}
$$

The last form is nowhere zero on $T_m$, using $db\wedge dz/(2b^m)$ in place of $db\wedge dY/z$ near $z=0$. Both outputs would extend across $E$, or both would have poles of order at least two. Moreover if $P\in\mathbb C[b,Y]$, (1089) requires two distinct monomials $b^jY^k$ in $P$ with the same $j-mk$, in particular $\deg_b P\ge m$.

**Proof.** Pull back to a plane using

$$
Z=1+x^m y,\qquad a=x^m,\quad b=xZ,\quad Y=(Z^m-1)/x^m .
\qquad\text{(1090)}
$$

This map has generic degree $m$ since $x^m=a$, $Z=b/x$, and the form pulls back to $cm\thinspace dx\wedge dy$. The pulled-back pair is therefore a nonautomorphic Keller pair. Each component is nonconstant on both axes. Constancy on an axis would force a nonzero constant tangential derivative of the other component there and contradict the [line criterion](../curves/fibers.md#oneline).

For general constant $b$, take

$$
\begin{aligned}
x&=t^{-1},\qquad y=t^m(bt-1),\\
a&=t^{-m},\qquad Y=b^m t^{2m}-t^m,\qquad z=2b^m t^m-1 .
\end{aligned}
\qquad\text{(1091)}
$$

The order of either output is $m$ times its order along $E$ since $Y$ is transverse there. A bounded component and a pole cannot coexist. Here is the argument of [Q0061](../../cases/Q0061.md), Proposition 278, for this branch. Write $y=f(t)+t^\lambda w$ with $f(t)=t^m(bt-1)$. If the bounded component depends on $x$, then in its Taylor expansion in $y-f(t)$ some positive-degree coefficient has a pole, since $f$ is bounded. Choose $\lambda>0$ maximal among the pole orders divided by their positive degrees. The leading terms now have the form $A(w)$ and $t^{-q}C(w)$ with $A$ nonconstant, $C\ne0$, $q\ge1$. The Jacobian in $t,w$ has order $-q-1$ by these terms and $\lambda-2$ by the chain rule, a contradiction. A component in $y$ alone must be linear by the constant determinant, forcing a triangular automorphism up to exchanging outputs.

If both extend generically they extend on $T_m$ by normality, with the same form. If one has a simple pole and the other pole order $j\ge1$, set $s=1/a$ near a general point of $E$. For leading terms $A(b)/s,B(b)/s^j$ the coefficient of $s^{-j-2}$ in the determinant must vanish. This gives $AB'-jA'B=0$, so $B/A^j$ is constant. Subtracting a constant multiple of the $j$-th power of the first component from the second lowers the order. Repeating gives the excluded coexistence.

Finally $P\in\mathbb C[b,Y]$ extends and hence so does $Q$. In the chart $z=1-b^m v$ we have $4Y=-2v+b^m v^2$. Exchanging outputs to put $P$ second gives [the invariant component problem (869)](../polynomials/cyclic.md#a-symmetry-with-a-pole) with $i=m,d=2$, $S=z$, $V=4Y$. In coordinates $b,z$ along $z=0$, $P_z=0$ and $P_b$ must be nonzero. Thus the derivative of $P(b,-1/(4b^m))$ is a unit in $\mathbb C[b,b^{-1}]$. Only one nonconstant power can survive. But (1090) on the two axes shows that $P(0,Y)$ and $P(b,0)$ are both nonconstant. Both signs of $j-mk$ occur, forcing cancellation at some weight. This last restriction requires that $P$ be expressible using $b,Y$ alone.

## Sources

### SerreFixed

Jean-Pierre Serre. [How to use finite fields for problems concerning infinite fields](https://arxiv.org/abs/0903.0517v2). Version 2, 25 March 2009, §1, Theorem 1.2 and its proof, pp. 1–2. A finite group of prime power order acting on affine space in characteristic different from that prime has a fixed point over the algebraically closed field.

### BCMWreath

Adrian Barquero-Sanchez and Jimmy Calvo-Monge. [On the embedding of Galois groups into wreath products](https://arxiv.org/abs/2306.14386v1). Version 1, 26 June 2023, Theorem 1.11 and Corollary 1.13, pp. 5–6. The Kummer and cyclic cases of the embedding, under the roots of unity hypothesis.
