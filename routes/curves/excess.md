# Excess over a branch and contact with the discriminant

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

For a polynomial map of geometric degree $d$, count $d$ minus the number of distinct affine inverse images. Each branch of the nonproper value set accounts for a loss of sheets at its generic point. For a hypothetical complex plane Keller counterexample, the additional loss at a boundary point is nonnegative and is positive exactly when the corresponding local branch of the image curve is singular. The resulting count controls an application of [the lower bound for contact](approach.md) to the preimage of a branch curve.

## The unit of counting

Keep the notation of [the missing-sheet identities](boundary.md#lost-sheets-at-a-singular-value), now using $d$ for the degree and $d_q$ for the local degree of $\pi:X\to\mathbb A^2$. The omitted lines $E_i$ are disjoint. Each maps to one of the curves $D_j$ with normal ramification index $e_i$ and degree $h_i$ along the line to $D_j^\nu$. The affine normalization $D_j^\nu$ is an affine line, and $D_j$ must have a singular point by [Chau, Theorem 4](fibers.md#chausimple). Write $b$ for a finite point of this normalization, thus a local branch of multiplicity $m_b$ at $p(b)\in D_j$. For $q\in E_i$ over $b$, write $h_q$ for the local degree on the lines. Set

$$
\begin{aligned}
H_j&=\sum_{i\to j}h_i,&R_j&=\sum_{i\to j}(e_i-1)h_i,&T_j&=R_j+H_j,\\
k_q&=d_q-e_i h_q,&K_b&=\sum_{q\to b}k_q,&K_j&=\sum_{b\in D_j^\nu}K_b.
\end{aligned}
\qquad\text{(1120–1121)}
$$

Here $k_q$ counts the **additional** missing sheets at $q$, by moving the target point slightly along $b$. The [Euler characteristic calculation](boundary.md#comparing-totals-with-a-classical-calculation) of [Q0079](../../cases/Q0079.md), Proposition 398, gives

$$
\begin{aligned}
T(p)&=d-\lvert F^{-1}(p)\rvert=\sum_{p(b)=p}(T_{j(b)}+K_b),\\
d-1&=\sum_j(T_j+K_j).
\end{aligned}
\qquad\text{(1122)}
$$

[Orevkov, Lemma 4.2](boundary.md#orevthree), already has the total. [Adachi, Lemma 5.1(a)](boundary.md#adalocal), uses a total excess under condition (Cpt). [McCrary, p. 9](#mccrary), raises the possibility that shared escaping sheets at an intersection could make the correction negative. For a plane Keller map each omitted point lies on exactly one omitted line and maps to exactly one normalized branch. Hence $T(p)\ge\sum_{j:p\in D_j}T_j$, even counting each curve only once on the right. The formula also counts distinct branches on a single curve.

## What is forced at one omitted point?

**[Q0079](../../cases/Q0079.md), Theorem 399.** Abbreviate $e=e_i$, $h=h_q$, $m=m_b$ and $k=k_q$. Then

$$
0\le k\le(e-1)h(m-1)-(h-1),\qquad k>0\ \Longleftrightarrow\ m>1.
\qquad\text{(1123)}
$$

For $m>1$ take a primitive parametrization $(t^m,B(t))$ with general first coordinate and center at zero. Define

$$
\begin{aligned}
l&=\max_{\zeta^m=1,\ \zeta\ne1}\mathop{\mathrm{ord}}\nolimits_t(B(t)-B(\zeta t)),\\
C&=\sum_{\zeta^m=1,\ \zeta\ne1}\mathop{\mathrm{ord}}\nolimits_t(B(t)-B(\zeta t))-(m-1).
\end{aligned}
$$

These give the last characteristic exponent in the parameter and the conductor. Only the formulas are needed. A second constraint is

$$
k(m+l)>e\big(h(C-1)+1/a\big),
\qquad\text{(1124)}
$$

where $a$ is the local degree of the smooth cover constructed below, equal to one at a smooth point of $X$.

### Transpositions on a slice

For $e=1$, [Borisov, Gabber and Vasiu, Corollary 11.8(1)](../finite-maps/covers.md#bgv), gives étaleness at $q$, hence $d_q=h=m=1$. For $e>1$ the only branch locus of the finite germ at $q$ is $b$. A transverse slice $x=x_0$ in a small bidisc, $x_0\ne0$ general and small, meets it in $m$ distinct points. A loop about each gives $h$ cycles of length $e$ and fixed points.

These permutations act transitively on the $d_q$ sheets. Indeed the source of the finite germ can be taken connected over the bidisc. Every component maps onto the bidisc by finiteness and openness and there is only $q$ over the origin. The complement of the inverse curve stays connected by normality. Off $x=0$ the target complement fibers over a punctured disc with fiber a disc minus $m$ points. A section at constant outer second coordinate gives a base loop contractible upon restoring $x=0$. Loops can avoid $x=0$ by perturbation. Thus the slice generates the monodromy. Writing the cycles as products of transpositions gives a connected graph, so $d_q-1\le mh(e-1)$. This proves the upper bound and settles $m=1$.

### The residual curve

Near $q$ use the plane with just $E_i$ added. By [Borisov, Gabber and Vasiu, Theorem 11.2(1), (3.a), (3.c) and Corollary 11.8](../finite-maps/covers.md#bgv), there is a fibration with this line supporting the fiber at infinity. Pull back by the power map of degree its multiplicity and normalize. The resulting surface is smooth with smooth reduced special fiber, using the line bundle charts. Away from the special fiber the cover is étale in this neighborhood and at its generic point it is unramified by extracting the root of a unit.

Choose a point over $q$ and take the finite germ of degree $a$ there, using the identity instead when $q$ is smooth. The reduced inverse boundary has one branch. Its degree over the boundary germ is $a$, since generically the cover is unramified there and all sheets over this boundary stay on it. In coordinates $s,u$ with boundary $s=0$, the composite $\phi$ has degree $ad_q$ and degree $h'=ah$ along the boundary to the normalization of $b$. Take a reduced equation $f$ of $b$. Then

$$
J\phi=s^{e-1}L,\qquad f\circ\phi=s^eW,\qquad L(0,0)\ne0,\quad s\nmid W .
\qquad\text{(1125)}
$$

The Jacobian vanishes only along the boundary, with order determined generically. The residual curve $W=0$ is reduced since $\phi$ is étale away from the boundary. The following two steps only require this smooth local description with a finite germ and one boundary branch.

Take $m>1$ and $f$ monic, the product of the $m$ conjugate factors $y-B(\zeta t)$ for $x=t^m$. Compute $d\phi_1\wedge d(f\circ\phi)$, divide by $s^{e-1}$ and set $s=0$ to get

$$
-e\thinspace\partial_u\phi_1(0,u)W(0,u)=f_y(\phi(0,u))L(0,u).
$$

The two orders of the derivatives are $h'm-1$ and $h'(C+m-1)$ respectively. Hence

$$
\mathop{\mathrm{ord}}\nolimits_u W(0,u)=h'(C-1)+1 .
\qquad\text{(1126)}
$$

The polar contribution is the [conductor formula of Granja, Proposition 10(b)](#granjapolar). Each difference in the definition of $C$ has order at least $m+1$. Thus (1126) is positive, so there is a residual branch over $b$ and $ak>0$. This proves the strictness assertion of (1123).

* For an ordinary cusp with $m=2$, $C=2$ and $h'=1$, (1126) gives two. Compare [Ciliberto, Miranda and Teicher, §2](#cmtpillow), for the residual curve of a general projection with nodes and cusps.
* [Casas-Alvero, Theorem 4.1 and Proposition 5.3](#casaslocal), measures the multiplicity at the source of the whole pullback of a curve germ by a planar analytic map. Theorem 6.1 there computes the multiplicity of the Jacobian curve. In (1126) one first removes the ramified component and then intersects with that component.

### An inequality for each remaining branch

For a branch $\gamma$ of $W=0$ write $b_\gamma$ for its intersection number with $s=0$ and $k_\gamma$ for its local degree over the normalized target branch. Then

$$
e b_\gamma\le k_\gamma(m+l)-1.
\qquad\text{(1127)}
$$

Consider the map $(t,w)\mapsto(t^m,B(t)+t^l w)$. For $t\ne0$ and $|t|,|w|$ sufficiently small the only parameter mapping into $b$ has $w=0$. Indeed dividing the differences from the other conjugates by $t^l$ gives functions bounded away from zero. Compare [Neumann and Pichon, §§7–8](#npcarrousel), on lifting regions around the discriminant of a generic linear projection. They distinguish the rate of a wedge from the last characteristic exponent. Here the specific power $l$ separates the other conjugates.

Set $t=\xi^{k_\gamma}$. The normalized branch $\gamma$ lifts the map at $w=0$. For $\xi\ne0$ this gives an étale local choice. Off both axes the bidisc has two generating loops. A small loop in $w$ fixes the choice by its regularity at $w=0$. A loop in $\xi$ does too since on a fixed circle the given lift at $w=0$ extends to a uniform neighborhood by compactness. Hence we have a single-valued lift $(s,u)$ on the punctured $\xi$-disc times a $w$-disc.

Finiteness bounds the lifted functions and they extend across $\xi=0$ with both values zero. The first has no zeros for $\xi\ne0$, so it is a power of $\xi$ times a unit. Setting $w=0$ identifies the power as $b_\gamma$. Also $\xi\mid u$. Consequently $\xi^{b_\gamma}$ divides the Jacobian of the lift. By (1125) the composite Jacobian has order at least $e b_\gamma$ and by the parametrization its order is exactly $k_\gamma(m+l)-1$. This proves (1127). Sum over the nonempty set of residual branches. Their intersection numbers sum to (1126) and their degrees to $ak$ by counting the off-boundary points above a nearby value on $b$. This yields (1124).

### A rank-one check

**Lemma 400.** At a smooth $q$ with $d\pi$ of rank one we have $e>1$ and

$$
h=1,\qquad d_q=1+m(e-1),\qquad k=(m-1)(e-1).
\qquad\text{(1128)}
$$

Choose a transverse first target coordinate whose pullback $v$ has nonzero differential. Complete it by a parameter $u$ so that the boundary has equation $v=u^r$ for $r=mh$. Choose $du$ independent of $dv$ and nonzero along the boundary tangent and absorb a unit into $u$. Subtract a function of $v$ from the second output. It now has the form

$$
\int_0^u(v-z^r)^{e-1}A(z,v)\thinspace dz,\qquad A(0,0)\ne0.
$$

At $v=0$ its order $n=1+r(e-1)$ gives the local degree. On the boundary the order is the same by the nonzero leading coefficient $A(0,0)\int_0^1(1-z^r)^{e-1}dz$. Since $h$ divides both $r$ and $n$, it equals one. For $m>1$ all differences with nontrivial conjugates have order $n$ by coprimality, so $l=n$.

## What is gained by using a branch curve?

Use general linear output coordinates $x,y$ of determinant one. Write the normalization of $D_j$ as $(A_j(t),B_j(t))$, and $a_j=\deg A_j=\deg D_j\ge2$. Choose the projection transverse to each branch at all singularities and intersections of the curves. Each $D_j$ has a monic equation $f_j$ in $y$ of degree $a_j$. Let $I$ index all $D_j$, and $J$ just those with $R_j>0$. The roots of the $f_j$ for $j\in J$ give the finite branch values of the top cover in [Theorem 384](approach.md#the-input-from-the-plane). Indeed a general vertical line avoids special boundary points, and its inverse has indices $e_i$ at the boundary by transversality.

Fix $j\in J$. Put $x=A_j(t)$, and take the following maxima over all finite branch values $\beta$ distinct as functions from $B_j(t)$, with orders normalized on the parameter line and then extended.

$$
\ell_b=\max_{\beta\ne B_j}\mathop{\mathrm{ord}}\nolimits_b(B_j-\beta),\qquad
L_j=-\max_{\beta\ne B_j}\mathop{\mathrm{ord}}\nolimits_\infty(B_j-\beta).
\qquad\text{(1129)}
$$

Here $\ell_b\ge0$ by integrality. It includes other local branches, unlike $l$ in (1124). The sign of $L_j$ is unrestricted. Let $L_j^0$ use just the other roots of $f_j$. Then $L_j^0\ge L_j$ and $L_j^0$ is integral. Indeed $A_j$ is totally ramified at infinity, and the other parameters there have Laurent expansions obtained by multiplying the chosen $a_j$-th root of $1/A_j(t)$ by roots of unity.

**Proposition 401.** Let $S_j$ sum the left side of [(1093)](approach.md#the-input-from-the-plane) over **all irreducible components** of the affine preimage of $D_j$, with $L$ in [Theorem 384](approach.md#the-input-from-the-plane) equal to the full source field. Then

$$
S_j=-(d-T_j)L_j+\sum_{b\in D_j^\nu}(T(p(b))-T_j)\ell_b .
\qquad\text{(1130)}
$$

Indeed the base change of $F$ to the normalized curve is smooth over $\mathbb C$, finite over the affine preimage and generically its normalization, hence is the normalization. Every component dominates $D_j$ by quasi-finiteness. The total degree over the parameter line is $d-T_j>0$, since a nonconstant pullback of a defining polynomial has zeros. On completion, all points over $t=\infty$ are ends. Over a finite $b$ just $d-T(p(b))$ affine points remain, each of local degree one. The rest of the degree is carried by ends over **finite** parameters. Orders scale by the local degrees, giving (1130).

## When positivity is automatic

**Theorem 402.** Suppose every nonproper value curve is a branch curve, so $I=J$, and above these curves the surface and boundary are smooth near the boundary, with $\mathop{\mathrm{rank}}\nolimits d\pi\ge1$ there. Then $S_j>0$ already follows from local degrees, intersection numbers and the genus input. We derive the comparison first without the extra hypotheses.

### Projecting all branches

For $c\in D_l^\nu$ set

$$
\begin{aligned}
M_l&=\sum_{c\in D_l^\nu}(m_c-1),& W_l&=R_l(a_l-1-M_l),\\
\delta_c&=R_l(m_c-1)-K_c,& \delta_l^\ast&=\sum_{c\in D_l^\nu}\delta_c .
\end{aligned}
$$

Here $\delta_c$ is the difference from a degree bound, unrelated to the usual delta invariant. Put $\delta(p)=\sum_{p(c)=p}\delta_c$. Counting zeros of $A_l'$ gives $M_l\le a_l-1$ and (1123) gives $\delta_c\ge0$ on summing over $q$. For $l\notin J$ we have $W_l=\delta_l^\ast=K_l=0$.

Let $g$ be the genus of the completed general first-coordinate fiber and $r$ the number of poles of the second coordinate there. Then

$$
\begin{aligned}
G&=2g-2+r=\sum_{l\in J} R_l a_l-d,\\
T_l+K_l&=R_l a_l+H_l-W_l-\delta_l^\ast,\\
\sum_{l\in J}(W_l+\delta_l^\ast)&=G+1+\sum_{l\in I}H_l .
\end{aligned}
\qquad\text{(1131)}
$$

The first equality uses Riemann–Hurwitz with ramification $d-r$ over infinity. The second line follows from the definitions, and the third uses (1122). By [Theorem 242](../elliptic/four.md#which-genus-one-exclusion), $g\ge2$, so $G\ge3$.

### Measuring the finite terms

For another branch $c$ at $p=p(b)$ on a branch curve, let $I(b,c)$ be the intersection multiplicity. For the conductor $C_b$ use the sum defined above and set it to zero on a smooth branch. Summing orders of differences from the roots on another branch or the other conjugates of one's own branch gives

$$
m_c\ell_b\ge I(b,c),\qquad
(m_b-1)\ell_b\ge C_b+m_b-1\quad(m_b>1).
\qquad\text{(1132)}
$$

By (1122) and the definitions, with the sum over the other branches at $p$,

$$
\begin{aligned}
T(p)-T_j&=K_b+\sum_{c\ne b}(T_{j(c)}+K_c),\\
T_l+K_c&=m_cR_l+H_l-\delta_c\qquad (j(c)=l).
\end{aligned}
\qquad\text{(1133)}
$$

In the finite term of (1130) at $b$, set aside the subtraction $\ell_b\delta(p)$. For the branches of $D_j$ itself, (1132) leaves at least

$$
R_j\Big(C_b+m_b-1+\sum_{c\ne b,\thinspace j(c)=j}I(b,c)\Big).
$$

For those of each other $D_l$ with $l\in J$ it leaves at least

$$
(R_l+H_l/a_l)\sum_{j(c)=l}I(b,c)
$$

since $m_c\le a_l$. The nonbranch curves have nonnegative contribution.

Sum over $b$. For the self contribution the sum of the parenthesized expressions is

$$
\deg_t f_{j,y}(A_j,B_j)-(a_j-1-M_j).
$$

Indeed at singularities the polar is the product of all the differences with the other roots. At a smooth point where only the projection ramifies, $B_j$ is a local coordinate and the order of $f_{j,y}$ is that of $A_j'$ by differentiating $f_j(A_j,B_j)=0$. These latter orders sum to $a_j-1-M_j$. For a different branch curve, $l\in J\setminus\lbrace j\rbrace$, the sum of the intersection numbers is $\deg_t f_l(A_j,B_j)$. Evaluate the products at infinity to obtain

$$
\deg_t f_{j,y}(A_j,B_j)\ge(a_j-1)L_j^0,\qquad
\deg_t f_l(A_j,B_j)\ge a_l L_j .
$$

Combining with (1130) and (1131) gives, still without the rank hypothesis,

$$
\begin{aligned}
S_j\ \ge{}&
\Big(G+\sum_{l\in J}H_l\Big)L_j
+R_j(a_j-1)(L_j^0-L_j)\\
&-W_j-\sum_{b\in D_j^\nu}\ell_b\delta(p(b)).
\end{aligned}
\qquad\text{(1134)}
$$

### The sign test

Now assume the extra hypotheses of Theorem 402. The rank-one calculation and the étale case give $\delta_c=0$ for every $c$. Hence $W=\sum_l W_l=G+1+\sum_l H_l\ge5$. Write $L=L_j$.

* If $L\ge2$, the right side of (1134) is at least $(W-1)L-W_j\ge W-2$.
* If $1<L<2$, integrality gives $L_j^0\ge2$. Since $R_j(a_j-1)\ge W_j$, the bound is at least $(W-1)L-W_j(L-1)\ge W-L$.
* For $0<L\le1$, each other component contributes at least $(R_l a_l+H_l)L\ge(T_l+K_l)L$ at finite points. By (1122) the self contribution must beat $(1+K_j)L$. When $K_j>0$, the branches with positive excess have $\ell_b\ge m_b+1\ge3$, giving at least $3K_j>1+K_j$. When $K_j=0$, all branches on $D_j$ are smooth by $R_j>0$ and (1123). Some singular point of $D_j$ therefore has at least two branches. Counting each against the other gives at least $2T_j$.
* For $L<0$ use (1130) directly. At $L=0$ the same self contribution is positive.

This proves the sign assertion. The calculation leaves open the **size** of each individual contribution compared with the uniform lower bound in [(1093)](approach.md#the-input-from-the-plane), and its analogue for intermediate covers.

## Sources

### McCrary

Brandon D. McCrary. [Algebraic Topology, Global Invertibility, and Combined Topological–Geometric Approaches to the Planar Jacobian Conjecture: Post-July 2026 Synthesis & Epistemic Audit](https://zenodo.org/records/24646194). November 2026, corrected edition, p. 9 on corrections at intersections. The comparison above is local to that passage.

### GranjaPolar

Angel Granja. [Apéry basis and polar invariants of plane curve singularities](https://msp.org/pjm/1989/140-1/pjm-v140-n1-p06-p.pdf#page=11). Pacific Journal of Mathematics 140 (1989), Proposition 10(b) and proof, pp. 94–95. Interchange the coordinate names to use the transverse projection here.

### CMTPillow

Ciro Ciliberto, Rick Miranda and Mina Teicher. [Pillow Degenerations of K3 Surfaces](https://arxiv.org/abs/math/0209297v1). Version 1, 23 September 2002, §2, pp. 2–3, on a general projection with nodes and cusps.

### CasasLocal

Eduardo Casas-Alvero. [Local geometry of planar analytic morphisms](https://doi.org/10.4310/AJM.2007.v11.n3.a3). Asian Journal of Mathematics 11 (2007), 373–426, Theorem 4.1, p. 379, Proposition 5.3 and Theorem 6.1, pp. 382–383. Its notation for the multiplicity and height of the morphism differs from ours.

### NPCarrousel

Walter D. Neumann and Anne Pichon. [Lipschitz geometry of complex surfaces: analytic invariants and equisingularity](https://arxiv.org/abs/1211.4897v3). Version 3, 17 February 2016, §§7–8, pp. 15–18, especially Remark 8.3. The corresponding passage is Remark 8.4 on p. 18 of [the authors' manuscript](https://www.math.columbia.edu/department/neumann/preprints/Zariski-final.pdf#page=18).
