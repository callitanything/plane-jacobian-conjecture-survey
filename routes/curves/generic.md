# The inverse image of a general line

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

For a dominant quasi-finite polynomial map of the complex plane, suitable target coordinates make the inverse image of a general line geometrically integral and its poles rational over the field of the line. The resulting units and Jacobian endomorphisms are calculated using the two parameters of the line. Fixing one point leaves one parameter, while fixing two points with distinct images leaves none. Two theorems from the literature enter at different stages.

* [Kaliman, Lemmas 1–8](../polynomials/exactness.md#kalreduction) gives a change of target coordinates controlling reducible inverse images. The argument with a finite covering off a curve also works for the quasi-finite maps considered here.
* [Mori, §4](#morisystem) studies the Jacobian of a generic member of a linear system on a smooth projective surface. His **Theorem 4.6** gives the rank over the field of the generic member, with equality under an irreducibility hypothesis. His construction of the two-point incidence ring is particularly close to the calculation below.

This includes maps with ramification. The conclusions by themselves cannot detect whether a given quasi-finite map is étale.

## The field and the two parameters

Take a dominant quasi-finite polynomial map $F:\mathbb A^2_{\mathbb C}\to\mathbb A^2_{\mathbb C}$ of field degree $N$. In suitably chosen **polynomial** target coordinates $z,q$ let $P=z\circ F$, $Q=q\circ F$, and put

$$
K=\mathbb C(\lambda,t),\qquad \ell=\lbrace z+\lambda q=t\rbrace,\qquad
U=F^{-1}(\ell).
\qquad\text{(1005)}
$$

The slope parameter $\lambda$ and intercept $t$ are algebraically independent. Write $C$ for the smooth projective completion of $U$ and $q$ also for the function $Q$ on $C$. The coordinates satisfy the following properties by Lemma 347 ([Q0073](../../cases/Q0073.md)).

1. All $P+cQ-s$ are irreducible for all $s$, except possibly for finitely many slopes $c$. At **every** fixed slope they are irreducible for general $s$, and so is $Q-s$. The exceptional sets persist over algebraically closed extensions.
2. The curve $U$ is smooth and geometrically integral. The map $q:C\to\mathbb P^1$ has degree $N$, and every pole of $q$ is $K$-rational.
3. Off a fixed reduced curve $\Gamma$ with no linear component, $F$ is finite étale. Every point of $C\setminus U$ where $q$ is finite lies over $\ell\cap\Gamma$.

The coordinates matter. For example, before changing coordinates, $(x^n,y)$ with $n>1$ gives $x^n+\lambda y=t$. Its generic inverse line has completion of genus zero. A statement prescribing a positive endomorphism rank for **these** coordinates would be false.

### Choosing the coordinates

Normalize the target in the source function field. The source embeds as an open subset by the quasi-finite birational form of Zariski's main theorem. Take a reduced plane curve containing the image of the complement and the branch locus of the finite map, adding a component if necessary. Denote it by $\Gamma$ also after changing coordinates.

Choose affine coordinates $u,v$ with $v=1$ in general position, so $v$ has a pole on each branch at infinity of $\Gamma$. The following explains the use of [Kaliman, pp. 46–50](../polynomials/exactness.md#kalreduction).

* If the complement of $\Gamma$ on a smooth irreducible affine curve surjects on the fundamental group of the plane complement, its inverse image there is connected by transitivity of the covering. It is smooth, hence irreducible. Each component of the full inverse image dominates the curve by quasi-finiteness and therefore meets this open set. This is the argument of Lemma 1. Empty fibers on the excluded curve cause no problem.
* A line in general position has this surjectivity, as in the proof of Lemma 4. Apart from directions exceptional at infinity one needs to consider pencils through singular points and the families of tangent lines. In each such family it suffices to find one line with surjectivity. Generating loops persist on nearby members by Lemma 3. Reducibility is constructible by the bounded degrees of possible factors. Hence in an irreducible one-parameter family the remaining exceptions are finite, as in Lemmas 5–7.
* Lemma 8 produces $z=u+g(v)$, $q=v$. In the construction take $g(v)=c_0(v-1)h(v)$ with $h,h'$ vanishing at the $v$-values of all singular points and of one chosen smooth point with $dv\ne0$ on each component (all away from $1$), $h(1)\ne0$ and $|c_0|$ sufficiently large. The chosen tangents and pencil members pull back to deformations of $(v-1)h(v)=0$ with the simple component $v=1$. One may give $h$ sufficiently high degree that $z$ has larger pole order than $q$ on every branch at infinity of $\Gamma$.

In particular the new $\Gamma$ has no line component. No line pulls back with a multiple component since each component dominates the line and the map is étale over its general point. For every finite $c$, the lines $z+cq=s$ avoid $\Gamma$ at infinity and meet it transversally in the affine plane for general $s$. For $q=s$ apply general position **before** the shear. Constructibility gives the assertions over extensions. It also shows that in the projective plane parametrizing lines the bad affine lines form at most a finite set.

### Why each pole is rational

Above a generic affine line the normalized target is smooth along the inverse curve. The line avoids the images of the finitely many singularities of the normal surface. Along each divisorial ramification component its image is met transversally at general points, and the map on the component is separable. This proves smoothness on the finite part. Each component dominates the line, so this finite part is precisely the part of $C$ over finite $q$, giving the degree and the assertion about the missing points.

Spread the finite map to $\mathbb P^1_q$ over an open subset of the parameter plane where the family is smooth and the reduced poles form a finite étale cover. Given a loop there, enclose it in a bounded polydisc in the **full** parameter plane. The ratio $|z/q|$ tends to infinity along $\Gamma$ as $|q|\to\infty$. Thus for $R$ large the pullback by $(\lambda,t,q)\mapsto(t-\lambda q,q)$ is a finite covering over the product of the polydisc and $|q|>R$. Above a large circle the components over each point of the loop correspond continuously to the poles, by the local model at a pole and compactness of the loop. The loop contracts in the polydisc, so it cannot permute these circles. This proves trivial monodromy of the finite étale cover of poles and hence the assertion over $K$. It does not require a smooth family over the whole polydisc.

## Mori's theorem in this setting

Let $G$ be the Galois group of the normal closure of the function field extension, acting transitively on the $N$ sheets. Denote by $s$ the number of its orbits on **ordered pairs** of sheets, including the diagonal orbit. We first explain exactly what [Mori, Theorem 4.6](#morisystem) supplies.

Resolve the rational map from the projective source plane to the projective target plane defined by $1,P,Q$, leaving the affine source untouched. The resulting smooth projective surface $X$ is rational. Pull back the three-dimensional space of linear forms on the target. Its projective linear system has dimension two. In the notation of Mori's Definitions 1.1–1.2 the following conditions hold.

| Condition | Verification |
| --- | --- |
| $(N_1)$ | There is no fixed component. The map has two-dimensional image and the extension is separable. |
| $(GS)$ | The generic member is smooth by Bertini in characteristic zero. It meets the affine source in $U$. Boundary curves cannot be components of a generic member since there are finitely many, each with a fixed nonempty image. Thus the member is $C$. |
| $(IR)$ | Use the affine source as the fixed dense open in the definition. At every codimension-one point of the dual plane the restriction is geometrically integral by the coordinate choice. Indeed the bad affine lines are confined to finitely many points and the line at infinity is one further point. |

Here $J(X)=0$, so the quotient of the generic Jacobian by the image of $J(X)$ is the full Jacobian. In (1.1) the spectrum of the tensor square of the source field over the target field has $s$ points, since the two embeddings are classified up to simultaneous $G$-action. The correction is one because the linear space of sections has dimension three. Thus (4.15) with equality yields

$$
\mathop{\mathrm{rank}}\nolimits_{\mathbb Z}\mathop{\mathrm{End}}\nolimits_K(\mathop{\mathrm{Jac}}\nolimits C)=s-1 .
$$

The subscript $K$ matters. Mori's Theorem 1.3 treats endomorphisms after algebraic closure with the additional condition $(SR)$ on singular members. We have made no such check. [Mori's later Proposition 3](#morihyper) also has an orbit count, this time an upper bound from two-torsion for the hyperelliptic curve associated to a separable irreducible polynomial of odd degree in characteristic different from two. There the point stabilizer acts on the remaining roots.

## The integral ring

Write $B=\mathop{\mathrm{End}}\nolimits_{\mathbb ZG}(\mathbb Z^N)$, the integral matrices commuting with the permutations. Let $T$ be the all-ones matrix. Its span is a two-sided ideal since all row sums and all column sums of each such matrix agree by transitivity.

**[Q0073](../../cases/Q0073.md), Theorem 350.** With the preceding coordinates,

$$
B/\mathbb Z T\ \simeq\ \mathop{\mathrm{End}}\nolimits_K(\mathop{\mathrm{Jac}}\nolimits C)
\qquad\text{(1013)}
$$

as rings. For $N>1$ and doubly transitive $G$ this ring is $\mathbb Z$. Over $\mathbb Q$ the general answer is the endomorphism ring of the sum-zero subrepresentation as a $\mathbb QG$-module.

The proof separates the rank calculation from integral generation and the product. Mori's proof already treats divisors of the two-point incidence space integrally, especially (4.5)–(4.6), Lemma 4.3 and (4.9)–(4.10). In his notation $r=2$ here. After Lemma 4.3 he writes the remaining calculation for $r>2$ and indicates the similar case $r=2$. We give the short localization in this case. We do not attribute the ring formula as stated to Mori or claim priority for it.

1. **Integral generators.** A rational pole gives a $K$-point. By [Milne, Corollary 6.3](#milnecor), the additive group on the right is the divisor class group of $C\times_K C$ modulo pullbacks from the two factors. Trivialize on the two slices through the point by subtracting pullbacks. Restricting to $U\times_K U$ removes only pullbacks of point divisors. For points $u_1,u_2$ of the two affine source planes write $P_i=P(u_i)$, $Q_i=Q(u_i)$. On $Q_1\ne Q_2$ one recovers

$$
\lambda=(P_2-P_1)/(Q_1-Q_2),\qquad t=P_1+\lambda Q_1.
\qquad\text{(1014)}
$$

The coordinate ring here is the localization of a polynomial ring in four variables over $\mathbb C$, inverting $Q_1-Q_2$ and the nonzero elements of $\mathbb C[\lambda,t]$ under (1014). Dominance gives the independence of the two recovered parameters. This ring is factorial, so the prime divisors above $Q_1=Q_2$ generate the required group over $\mathbb Z$.

2. **Which divisors?** Both copies of $q$ are quasi-finite, so every such divisor dominates the common $q$-line. At its generic point $q=b$ we have

$$
K(b)=\mathbb C(t-\lambda b,b)(\lambda),
$$

a purely transcendental extension of the generic target field. This leaves $G$ unchanged. The components correspond to the $s$ orbits of ordered pairs. Their indicators form an integral basis of $B$. Use row index for the output sheet and column index for the input sheet. The sum of the correspondences is the full fiber product, with multiplicity one generically by separability. It acts by $q^\ast q_\ast$ through the Jacobian of $\mathbb P^1$ and hence by zero.

3. **Product and kernel.** Away from the branch values, composing these correspondences counts intermediate sheets, precisely matrix multiplication. On $C^3$ the two pulled-back correspondences meet properly since the threefold fiber product over the $q$-line is finite over that line. Every curve in the intersection dominates the line. Thus the calculation on the étale locus determines the product cycle globally. Equivalently, one can act on differences of points in generic fibers as below. The resulting surjection from $B/\mathbb Z T$ is an isomorphism by Mori's rank formula. The source is free of rank $s-1$ because $T$ is primitive, so a kernel of rank zero is zero.

This explains how much of the ring computation is accounted for by the earlier incidence method. A rank calculation in isolation would still allow an order of finite index. The unit calculation that follows has a separate geometric conclusion about the boundary, and yields a second proof of faithfulness without the rank theorem.

## Units after separating the missing points

For a smooth affine curve the group of units modulo constants is the kernel of the map from divisors supported on its boundary to the Picard group of its smooth completion. Indeed the kernel consists of principal divisors, and a rational function giving one of these is a unit on the affine curve, unique up to a scalar. See [Ford, (1)](#fordunits). Compare [Chen, Vemulapalli and Zhang, Proposition 3.4 and the following discussion](#cvzunits) for the setting of very affine varieties, which admit closed embeddings in tori. Computing this kernel after extending the field is the substantive step. Ford's Theorem 3.5 gives constant units for the complement of a sufficiently general fiber of a prime-order cyclic quotient of a positive-genus smooth projective complex curve by a group with quotient $\mathbb P^1$. In his Example 3.8 the equation $y^2=x^4-1$ gives the exceptional unit $x^2-y$. Here the map to the $q$-line can have a general permutation group. For the quite different unit lattice that can occur when only the level of one fixed polynomial moves, see [a family of superelliptic curves](units.md#units-that-appear-after-base-change).

Let $\bar K$ be an algebraic closure of $K$. Choose finitely many distinct irreducible plane curves $D_i$ over $\mathbb C$ of degrees $d_i\ge2$ whose union contains $\Gamma$. Write their irreducible equations as $A_i(z,q)=0$ and put

$$
\begin{aligned}
\Omega_i&=\ell_{\bar K}\cap D_i,\qquad w=(a_w,b_w)\in\Omega_i,\\
A_i(P,Q)&=c_i\prod_j H_{ij}^{m_{ij}}
\end{aligned}
$$

with the factorization on the affine source. The sets $\Omega_i$ are disjoint and each consists of $d_i$ distinct points. From $C_{\bar K}$ delete the set $Z$ consisting of all poles of $q$ and all the fibers $q^{-1}(b_w)$. Denote the result by $U^\circ$.

**[Q0073](../../cases/Q0073.md), Theorem 348.** The units of $U^\circ$ modulo constants are generated by the restrictions of $H_{ij}$ and $q-b_w$. The only relations are generated by

$$
\prod_j H_{ij}^{m_{ij}}\ \sim\ \prod_{w\in\Omega_i}(q-b_w)
\qquad\text{(1008)}
$$

for each $i$, where $\sim$ denotes equality up to a nonzero constant. On $U_{\bar K}$ all units are constant. The classes of the points of $C_{\bar K}\setminus U_{\bar K}$ are integrally independent in $\mathop{\mathrm{Pic}}\nolimits(C_{\bar K})$. Deleting the inverse image of a single $w$ from $U_{\bar K}$ adds exactly the generator $q-b_w$.

### Detecting relations at affine points

Equation (1008) follows from restricting $A_i$ to the generic line. For every $i,j$ the curve $H_{ij}=0$ dominates $D_i$ by quasi-finiteness. It has an affine point over each generic $w\in\Omega_i$. There the map between the two curves is étale, and the line meets $D_i$ transversally. Thus $H_{ij}$ vanishes simply on $U$, the other factors are units there and $q-b_w$ has order $m_{ij}$. In a rational combination

$$
\sum_{i,j}u_{ij}\mathop{\mathrm{div}}\nolimits H_{ij}
+\sum_{i,w\in\Omega_i}v_{iw}\mathop{\mathrm{div}}\nolimits(q-b_w)
\qquad\text{(1009)}
$$

the coefficient at such a point is $u_{ij}+m_{ij}v_{iw}$. If all the affine coefficients vanish, the $v_{iw}$ are constant in $w$ for each $i$, and we have only combinations of (1008). For integral coefficients these combinations are integral.

### Getting the rational span by a norm

Let $L\subseteq\mathbb Q^Z$ be the span of principal divisors supported on $Z$, and $M$ the span of (1009). If $L\ne M$, take a nonzero element of $L$ orthogonal to $M$ for the standard inner product and clear denominators to get a principal divisor. Pick a point $p$ with nonzero coefficient. Over any intermediate field $k'$ making $p$ rational, take the norm of the function from a finite extension of definition. This adds conjugate divisors and cannot cancel the coefficient at $p$. The sum remains orthogonal to $M$ since the Galois action permutes the points and preserves $M$. It suffices to show that every divisor so obtained belongs to $M$.

* If $p$ is a pole, take $k'=K$. Extend the constants $\mathbb C(\lambda)$ to their algebraic closure. The coordinate ring in question is a localization of $\overline{\mathbb C(\lambda)}[x,y]$, inverting all $H_{ij}$ and all nonzero polynomials in $t=P+\lambda Q$. These last polynomials split into factors $P+\lambda Q-s$ up to scalars, each irreducible by the choice of coordinates. Unique factorization leaves only the $H_{ij}$ modulo units in the base field.
* If $q(p)=b_w$, write $a=a_w$, $b=b_w$. The field $\mathbb C(a,b)$ is the function field of $D_i$ and $\lambda$ is transcendental over it, with $t=a+\lambda b$. Set $k_0=\overline{\mathbb C(a,b)}$, $k'=k_0(\lambda)$. The finite points over $w$ in the normalized target are defined over $k_0$ before adjoining the slope, so $p$ is $k'$-rational. Invert $Q-b$ to eliminate $\lambda=(a-P)/(Q-b)$. Now localize $k_0[x,y]$ at the $H_{ij}$, at $Q-b$ and at the family $(P-a)+c(Q-b)$ for $c\in k_0$. The latter supplies the inverses needed to work over $k_0(\lambda)$. Both $b$ and every $a+cb$ for $c\in\mathbb C$ are transcendental over $\mathbb C$ since $D_i$ is nonlinear. A slope outside $\mathbb C$ is never exceptional. Thus $Q-b$ and every member of the family are irreducible. On the curve the latter become $(c-\lambda)(Q-b)$, leaving the generators $H_{ij},q-b$.

This proves $L=M$. A unit on $U_{\bar K}$ has no affine zeros or poles. The coefficient calculation gives divisor zero, hence constancy. This also proves the asserted independence of boundary classes.

### Clearing denominators by a transposition

Fix two points $w,w'$ of $\Omega_i$. There is a Galois element interchanging them while fixing all other intersections. Indeed, the incidence variety of ordered distinct pairs on $D_i$ over the space of lines is irreducible because a pair determines a line. This gives double transitivity. At a general smooth point write $z=z(q)$. Since $D_i$ is nonlinear, $z''\ne0$ generically. On its family of tangents one has $\lambda=-z'$, $t=z+\lambda q$, giving $dt/d\lambda=q$. Thus a general tangent determines its contact point uniquely and cannot generically be tangent to another component. Nor can this family be a pencil through a fixed point. Avoiding the finitely many singular points, intersections and points at infinity, a loop around ordinary tangency exchanges just two points. Conjugation gives the required transposition.

Represent an integral principal divisor by (1009) with rational coefficients. Subtract its conjugate. The result is the principal divisor

$$
(v_{iw}-v_{iw'})\mathop{\mathrm{div}}\nolimits
\left(\frac{q-b_w}{q-b_{w'}}\right).
$$

If the reduced denominator were $e>1$, Bézout's identity and algebraic closedness would give $(q-b_w)/(q-b_{w'})=h^e$. For distinct $e$-th roots of unity $\zeta,\eta$ the function $(h-\zeta)/(h-\eta)$ has zeros and poles only at poles of $q$. This contradicts constancy of units on $U_{\bar K}$. Thus each difference is integral. Use (1008) to make one $v_{iw}$ zero for each $i$, giving integral $v_{iw}$ throughout. The affine coefficients now give integral $u_{ij}$. If just one fiber over $w$ is removed from $U_{\bar K}$, use a second point in $\Omega_i$ for the zero normalization. Vanishing at all other affine points leaves only $q-b_w$.

## A subgroup detecting correspondences

Let $b$ now be transcendental over $\bar K$, and $p_1,\ldots,p_N$ the points of $q^{-1}(b)$ over $\overline{K(b)}$. **[Q0073](../../cases/Q0073.md), Corollary 349.** The map

$$
\begin{aligned}
\lbrace(n_i)\in\mathbb Z^N:\ \sum_i n_i=0\rbrace
&\longrightarrow \mathop{\mathrm{Jac}}\nolimits(C)(\overline{K(b)}),\\
(n_i)&\longmapsto [\textstyle\sum_i n_i p_i]
\end{aligned}
\qquad\text{(1012)}
$$

is injective. Its image meets the subgroup generated by differences of boundary points only at zero.

Indeed $a=t-\lambda b$, $b$ and $\lambda$ are algebraically independent. In the second norm argument above one can omit the $H_{ij}$ when studying $U$ with this one fiber deleted. All $p_i$ are rational over $k_0(\lambda)$ simultaneously, and the only generator there modulo constants is $q-b$. Taking norms shows that every geometric unit on this smaller open set has the same order at all $p_i$. Remove the corresponding integral power of $q-b$ since this fiber is unramified. No new relation among the original boundary points arises under an extension of algebraically closed fields, since the dimension of the space of sections of a degree-zero divisor is preserved. Thus the residual unit is constant. This proves both assertions.

The orbit correspondences act on (1012) by their indicator matrices. A matrix acting as zero there has identical columns, so by transitivity it is an integral multiple of $T$. This proves the kernel assertion in (1013) independently of Mori's rank formula. With additive generation, the faithful action on this subgroup also proves the assertion about multiplication. The additional information is the position of this free subgroup relative to the boundary, a question not decided by the rank of the endomorphism ring.

## Sources

### MoriSystem

Shigefumi Mori. [The endomorphism rings of some abelian varieties](https://doi.org/10.4099/math1924.2.109). Japanese Journal of Mathematics, New Series 2 (1976), 109–130. [Published text](https://www.jstage.jst.go.jp/article/math1924/2/1/2_1_109/_pdf/-char/en#page=3), conventions on pp. 110–111, Definitions 1.1–1.2, (1.1), Theorem 1.3, pp. 111–112. For the field of definition see [§4](https://www.jstage.jst.go.jp/article/math1924/2/1/2_1_109/_pdf/-char/en#page=11), Proposition 4.1, Lemmas 4.2–4.5, (4.5)–(4.10) and Theorem 4.6, especially (4.15) and the equality statement, pp. 119–123.

### MoriHyper

Shigefumi Mori. [The endomorphism rings of some abelian varieties II](https://doi.org/10.4099/math1924.3.105). Japanese Journal of Mathematics, New Series 3 (1977), 105–109. [Proposition 3 and proof](https://www.jstage.jst.go.jp/article/math1924/3/1/3_1_105/_pdf#page=3), pp. 107–108.

### MilneCor

J. S. Milne. [Jacobian Varieties](https://www.jmilne.org/math/xnotes/JVs.pdf#page=20). Revision of 12 June 2021, Corollary 6.3 and its proof, p. 20. We order the two factors so a point of the first gives a divisor on the second.

### FordUnits

Timothy J. Ford. [The Group of Units on an Affine Variety](https://arxiv.org/abs/1303.5687v2). Preprint, v2 (2013), proof of Lemma 1.1, (1), p. 2, the cyclic covers in §2, especially Conjecture 2.9 and Theorems 2.10 and 2.12 on pp. 11–12, Theorem 3.5, p. 15 and Example 3.8, p. 16.

### CVZUnits

Justin Chen, Sameera Vemulapalli and Leon Zhang. [Computing Unit Groups of Curves](https://arxiv.org/abs/1808.02742v1). Preprint, v1 (2018), Theorem 2.3, the definition of very affine on p. 3, Proposition 3.4 and the following discussion of the kernel on p. 5.
