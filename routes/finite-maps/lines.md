# Fibrations by affine lines and a nowhere vanishing two-form

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

An étale map from a smooth surface $S$ **to** the plane supplies a regular two-form that never vanishes. In fact the form is exact,

$$
dP\wedge dQ=d(P\thinspace dQ).
$$

On an affine surface fibered by lines over a complete curve, these two properties put different constraints on the singular fibers. The first counts fibers. The second forces a whole open plane. The [opposite direction of the map](surfaces.md) does not provide this pullback argument.

For the condition on the minimum multiplicity that allows an étale map **from** the plane, see [Theorem 486](domination.md).

## A distinction in the literature

[Wright, Theorem 4.3](surfaces.md#wrightlines) starts with a hypothetical plane counterexample. He gets a **normal** affine surface containing an open plane, with a map to $\mathbb P^1$ restricting to a coordinate projection there. One fiber has support the added curve. His map to the affine plane is required to be étale on the open plane. One cannot assume smoothness of the entire surface, reducedness of that fiber or étaleness along it on this basis.

For a smooth affine surface, the following three sources by Miyanishi differ in scope.

* [Oberwolfach report, Definition 2.5 and Theorem 2.9](surfaces.md#miowr). A Platonic fibration has base $\mathbb P^1$, irreducible fibers and three multiple fibers of multiplicities $(2,2,m)$ for $m\ge2$, $(2,3,3)$, $(2,3,4)$ or $(2,3,5)$ up to permutation. The report states that the surface admits no étale map to the plane. It gives no proof at this point.
* [Journal of Algebra, 2005, Theorems 3.3 and 3.5](#mipseudo). Theorem 3.3 states the nonexistence of an étale map to the plane from an affine pseudo-plane of type $\mathrm{ML}_0$ or a Platonic $\mathbb A^1$-fiber space. Theorem 3.5 also includes the Platonic case for a target with trivial canonical divisor. In the Platonic part of the proof of Theorem 3.3 the author assumes the canonical divisor of the source is trivial, passes to a finite étale cover and retains one component in each reducible fiber. Lemma 3.4 identifies the resulting open surface with $\mathbb P^1\times\mathbb P^1$ minus the diagonal. The last step invokes the first case of the proof.
* [Lectures, Theorem 2.5.6 and Remark 2.5.9](#milect). The first rules out such a map with a possible exception for $(2,2,m)$ with $m>5$. The remark concerns maps to affine surfaces with trivial canonical divisor and retains the exception. On [p. 121](https://arxiv.org/pdf/1504.07179v1#page=127) Miyanishi explains that the argument lacks the inequality $\alpha m>k$, which he formulates as Conjecture 2.5.8. We have not reconciled this qualification with the 2005 article or checked all later corrections. The separate [2006 article](#miapproach) remains a bibliographic lead.

The result below excludes even a nowhere vanishing form in the three-multiple-fiber situation. This covers the indicated exceptional multiplicities under the same line-fibration hypotheses. It does not prove the local inequality of Conjecture 2.5.8 in the lectures. The scope of the literature comparison leaves priority open.

## What is counted

**Project result ([Q0089](../../cases/Q0089.md), Theorem 488).** Let $\rho:S\to C$ be a surjection from a smooth irreducible affine complex surface onto a smooth complete curve. Assume that its generic fiber over $\mathbb C(C)$ is an affine line and that the reduction of every closed fiber is a finite disjoint union of affine lines. The condition applies even when a component occurs with multiplicity greater than one. Put

* $s$ equal to the number of **nonreduced** fibers, including a fiber with some component of multiplicity greater than one even if the gcd of all component multiplicities is one,
* $r$ equal to the number of **reduced reducible** fibers.

If $\omega$ is a nowhere vanishing regular two-form on $S$, then

$$
C\simeq\mathbb P^1,\qquad 2s+r<4.
\qquad\text{(1330)}
$$

If also $\omega=d\alpha$ for a regular one-form $\alpha$, then $s=1$, $r=0$, **every** component of the unique nonreduced fiber has multiplicity at least two and deleting this fiber gives $\mathbb A^2$.

There is no hypothesis of domination by the plane. The proof extracts zeros of the leading coefficients of regular functions on the generic line. Too many prescribed zeros would leave only linear growth in the fiber degree. An affine surface needs at least quadratic growth.

### A test of the distinction

Take $S=(\mathbb P^1\times\mathbb P^1)\setminus\Delta$. The diagonal is an ample section of square two. Thus $S$ is affine, its canonical bundle is trivial by the formula $K_{\mathbb P^1\times\mathbb P^1}\sim-2\Delta$, and projection gives an affine-line bundle with no degenerate fibers. By the exact case of Theorem 488, **no** nowhere vanishing regular two-form on $S$ is exact. [Dubouloz, Theorem 1 and §1.2](#dubcomplete) give on the same surface other fibrations over $\mathbb P^1$ with a unique singular fiber, irreducible of any prescribed multiplicity $m\ge4$. Here (1330) controls the number of exceptional values while the multiplicity is unbounded. Testing exactness using only the counts for one of these other fibrations would miss the obstruction.

## Two integral translates

**Lemma 489.** Let $R$ be a discrete valuation ring with normalized valuation $v$. Take $B$ in its fraction field with $v(B)=-h<0$. If $A(z)=\sum_{i=0}^n a_i z^i$ satisfies $A(z),A(z+B)\in R[z]$, then

$$
v(a_n)\ge h\lceil n/2\rceil .
\qquad\text{(1331)}
$$

Assume $a_n\ne0$. Write $-M$ for the minimum coefficient valuation of $A(Bw)$. If $M\le0$ then $v(a_n)\ge hn$. Otherwise multiply by $\pi^M$ for a uniformizer $\pi$ and reduce. The resulting polynomial is nonzero of degree at most $n$. Before reduction, the coefficient of $w^i$ has valuation at least $M-hi$. The expansion in $w-1$ has the same bound because $A(Bw)=A(B(w-1)+B)$. The reduction therefore has zeros at $0,1$ of orders at least $\lceil M/h\rceil$. Hence $M\le h\lfloor n/2\rfloor$, giving (1331) from $v(a_n)\ge hn-M$.

The ceiling in (1331) can be attained. For $q=\lceil n/2\rceil$ take $A(z)=\pi^{hq}z^q(z-B)^{n-q}$. Before translating, integrality uses $q\ge n-q$. After translating, the factor $(z+B)^q$ consumes exactly the available power of $\pi$.

## How poles arise

**Lemma 490.** Keep the surface, fibration and nowhere vanishing form of Theorem 488. Fix a base point $p$ and a component of multiplicity $m>1$. Retain just that component over $p$, take the base change $u=t^m$ in a local parameter $u$ and normalize. On the resulting surface choose two of the components over $p$. There are fiber coordinates $w_0,w_1$ on charts containing the respective components for which the pulled-back form is $dt\wedge dw_i$ and

$$
w_1-w_0=B(t),\qquad h=-v_t(B)\ge2.
\qquad\text{(1332)}
$$

Here one may take two successive components under the cyclic action. If the original fiber has two components of multiplicity one, retain them directly with $t=u$. Then the same construction gives $h\ge1$, improved to $h\ge2$ when $\omega$ is exact.

**Existence of charts.** Work over a small affine open neighborhood of $p$ on which $u$ is étale with the single zero $p$. Away from $p$ on this open we can arrange a product by spreading out the coordinate on the generic line. Only finitely many base points require special treatment. A morphism from an affine variety to a separated curve is affine by the closed graph embedding. Deleting finitely many fiber components preserves affineness of the surface here. Their union is the support of an effective Cartier divisor on a smooth surface, and its complement is affine over the surface, as is seen locally by inverting one equation.

After retaining the component of multiplicity $m>1$ the normalized cover is finite étale over the retained surface. Indeed, locally $u$ is a unit $v$ times $x^m$, where $x$ cuts out the smooth component. Solve $w^m=v$ étale locally. Normalization then separates the $m$ branches of $t^m=s_0^m$ for that rescaled parameter $s_0$. Off the component the base change was already étale. The cover of the retained line is trivial since $\mathbb A^1_{\mathbb C}$ has no nontrivial connected finite étale covers. A generator $\sigma$ with $t\mapsto\zeta t$, $\zeta$ a root of unity of order $m$, permutes the $m$ lines cyclically, as it does the branches at each point. Each has multiplicity one over the new base.

In either case, retaining one simple line at a time gives a Zariski locally trivial affine-line bundle by [Dubouloz, Definition 1 and Proposition 3](#dubcylinder). Indeed the morphism is affine, with affine generic line and all scheme fibers reduced and irreducible. Shrink the base further to trivialize each bundle. On a product chart the form is a unit times $dt\wedge dw_i$. All units in a polynomial ring over a domain come from the base, so we may rescale $w_i$ to absorb the unit. Any change of coordinates of a line over a field is affine-linear, and comparing forms makes the slope one. The translation $B$ has a pole. Otherwise the section $w_0=0$ would extend to both charts over $p$ with distinct specializations, contrary to separatedness.

**Cyclic cancellation.** When $m>1$, use a common neighborhood stable under $\sigma$ and choose

$$
w_i=\zeta^{-i}w_0\circ\sigma^{-i},\qquad B_i=w_{i+1}-w_i
$$

with indices modulo $m$. Invariance of the pulled-back form gives the required normalization. In the completed local field,

$$
B_{i+1}(\zeta t)=\zeta^{-1}B_i(t),\qquad \sum_i B_i=0.
\qquad\text{(1333)}
$$

The coefficients of $t^{-1}$ are all equal and sum to zero. Thus each pole has order at least two. Summing consecutive translations gives the same conclusion for any two distinct components since their translation still has a pole.

**Exactness for two simple components.** Write $\omega=d\alpha$. The one-form $\alpha+w_i\thinspace dt$ is closed. Integrate its $dw_i$ coefficient as a polynomial in $w_i$. Subtracting this differential leaves a multiple of $dt$ independent of $w_i$ by closedness. Thus on the chart the form equals $dH_i+\lambda_i$ with $H_i$ regular and $\lambda_i$ a regular base form. Subtract the two decompositions and restrict to the generic section $w_0=0$. We obtain $B(t)\thinspace dt$ as a rational differential of a function plus a form regular at $p$. Its residue vanishes, again ruling out a simple pole.

## Zeros and the growth of regular functions

**Proof of (1330).** Use a local parameter $u$ on $C$. Choose a coordinate $y$ on the generic line so that $\omega=du\wedge dy$. The form relative to $du$ is a unit times the differential of any initial coordinate on the line. The unit belongs to $\mathbb C(C)^\ast$, so we can absorb it. For a regular function on $S$ write

$$
A=a_n(u)y^n+\cdots+a_0(u).
$$

The leading term defines a rational section $a_n(u)(\partial/\partial u)^{\otimes n}$ of $T_C^{\otimes n}$. Indeed if $u=u(t)$, a normalized coordinate for $dt$ has the form $w=(du/dt)y+b(t)$. The new leading coefficient is $a_n(u(t))(du/dt)^{-n}$. This also describes the effect of a ramified change of base.

Use $v_p(a_n)$ for the order in a regular parameter at $p$. A component of multiplicity one gives $v_p(a_n)\ge0$ by using the product chart retaining this line. At a reduced reducible fiber take two such charts. On both of them the coefficients of $A$ are integral at $p$, and the two expressions differ by translation. Lemmas 489–490 give

$$
\begin{aligned}
v_p(a_n)&\ge\lceil n/2\rceil,\\
v_p(a_n)&\ge n\quad\text{if }\omega=d\alpha.
\end{aligned}
\qquad\text{(1334)}
$$

At a nonreduced fiber choose **one** component of multiplicity $m>1$. Pull back to the charts for $u=t^m$. The leading coefficient has order $m v_p(a_n)-(m-1)n$. Applying (1331) with $h\ge2$ gives

$$
m v_p(a_n)-(m-1)n\ge2\lceil n/2\rceil,\qquad v_p(a_n)\ge n.
\qquad\text{(1335)}
$$

These bounds use one pair of charts over the base point and require no relation among the other multiplicities.

Let $L_n$ consist of the regular functions of fiber degree at most $n$. Then $L_0=\mathbb C$. A pole of a base function would remain a pole on every component above that value, and a complete curve has only constant regular functions. For $n>0$, taking the coefficient of $y^n$ embeds $L_n/L_{n-1}$ in the space of sections of $T_C^{\otimes n}$ with the prescribed zeros. After subtracting their divisor the line bundle has degree

$$
n(2-2g)-ns-r\lceil n/2\rceil,\qquad g=g(C).
\qquad\text{(1336)}
$$

If $2-2g\le s+r/2$, all these degrees are nonpositive. Each section space has dimension at most one, so $\dim L_n\le n+1$. Choose two algebraically independent regular functions on the affine surface, both in some $L_d$. Their monomials of total degree at most $N$ give $\binom{N+2}{2}$ independent elements of $L_{dN}$, a contradiction for large $N$. Thus $2-2g>s+r/2$, proving (1330). For an exact form, (1334) allows the stronger subtraction $nr$ in (1336), giving $s+r\le1$.

## Why exactness forces an exceptional fiber

Suppose every fiber contains a component of multiplicity one. Keep one such component at each exceptional value. This removes only finitely many curves. The remaining surface is affine and by the same bundle criterion it is locally a product over $\mathbb P^1$. It trivializes over either standard affine chart. Indeed affine-linear transition maps have a linear part defining a line bundle, trivial on $\mathbb A^1$. The resulting translation cocycle splits by vanishing of the first cohomology of the structure sheaf on the affine chart.

Let $t=u^{-1}$ on the overlap and choose normalized fiber coordinates $y,w$ so $\omega=du\wedge dy=dt\wedge dw$. Then

$$
w=-u^2 y+B(u),\qquad B\in\mathbb C[u,u^{-1}].
$$

Translations of $y$ by polynomials in $u$ remove terms of degree at least two in $B$. Translations of $w$ by polynomials in $t$ remove the nonpositive powers. Thus we may assume $B(u)=cu$. The case $c=0$ gives a zero section, impossible since an affine variety contains no complete curve.

If $\omega=d\alpha$, the forms $\alpha+y\thinspace du$ and $\alpha+w\thinspace dt$ are closed on their charts. Each is exact there by polynomial integration on the plane. Subtract on the overlap,

$$
w\thinspace dt-y\thinspace du=-c\thinspace du/u.
$$

The restriction to $y=0$ is exact and has residue $-c$ at zero, forcing $c=0$. This contradiction proves that one fiber has **no** simple component. Since $s+r\le1$, every other fiber is reduced irreducible. Over the complement of this value the affine-line bundle is trivial over $\mathbb A^1$. This proves the last assertion of Theorem 488.

**Two checks on the hypotheses.** Over $\mathbb P^1$ the cotangent bundle has the same transition with $c=0$. The differentials of $-y\thinspace du=-w\thinspace dt$ give a nowhere vanishing exact form with no singular fiber. The complete zero section prevents affineness. With an affine surface but an incomplete base, the projection of the affine plane onto a line also has an exact nowhere vanishing form and no singular fiber.

For the [diagonal complement](#a-test-of-the-distinction), use coordinates $u,v$ on the factors. Over finite $u$ put $y=1/(v-u)$, which includes $v=\infty$ as $y=0$. Over finite $t=1/u$ put $w=1/(1/v-1/u)$. On the overlap $w=-u^2y-u$. The surviving term has $c=-1$. Every unit is constant since it is constant on each affine line and descends to the complete base. Thus rescaling the nowhere vanishing form cannot make its residue obstruction disappear.

## Scope of the application

For the three multiple fibers in the Platonic case one has $s=3$. Already the first bound rules out a trivial canonical bundle. In particular an étale map from such a surface to **any** smooth surface with trivial canonical bundle is impossible by pullback. For the fiber description over $\mathbb P^1$ see [Miyanishi, Lemma 1.4.3(1)](#milect). The result only concerns a surface carrying the stated fibration. Producing that fibration on a hypothetical counterexample's normalization and controlling what happens along its boundary are separate steps.

The local argument can also be compared with [Dubouloz, Examples 7–8 and Theorem 9](#dubcylinder). That description replaces the base by a smooth algebraic space to separate components and account for multiplicities. Here the translation of two fiber coordinates and its residue enter a bound on global functions. The trivializations used in the proof require only his Proposition 3.

## Sources

### MiLect

Masayoshi Miyanishi. [Lectures on Geometry and Topology of Polynomials – Surrounding the Jacobian Conjecture](https://arxiv.org/abs/1504.07179v1). Lecture notes, v1 (2015). See also [the preface, p. ii](https://arxiv.org/pdf/1504.07179v1#page=4), Lemma 2.2.1 on p. 69, Example 2.2.6 on pp. 79–80 and Theorem 2.3.4 on p. 91 for [curve complements and a comparison surface](../polynomials/complements.md). For affine lines see Lemma 1.4.3(1)–(2) on p. 20, Lemma 2.5.2 and its context on pp. 106–107, Lemma 2.5.5 on pp. 114–115, Theorem 2.5.4(4) on p. 110, terminology on p. 114 and the use of three multiple fibers on p. 119, Theorem 2.5.6 on [p. 116](https://arxiv.org/pdf/1504.07179v1#page=122), Conjecture 2.5.8 and Remark 2.5.9 on [p. 121](https://arxiv.org/pdf/1504.07179v1#page=127). Theorem 2.5.4 itself has additional covering hypotheses.

### MiPseudo

Masayoshi Miyanishi. [Affine pseudo-coverings of algebraic surfaces](https://doi.org/10.1016/j.jalgebra.2005.01.042). Journal of Algebra 294 (2005), 156–176. Printed edition, §1, pp. 157–160, Lemmas 1.1, 1.2(2) and 1.4 and Definition 1.5, pp. 162–167, Lemmas 1.9, 1.10 and 1.13 and Remark 1.11(3) on p. 164. See also §3, pp. 173–175, especially Theorem 3.3, Lemma 3.4 and Theorem 3.5.

### MiApproach

Masayoshi Miyanishi. [A geometric approach to the Jacobian conjecture in dimension two](https://doi.org/10.1016/j.jalgebra.2006.02.020). Journal of Algebra 304 (2006), 1014–1025. Bibliographic lead. The full text has not been checked.

### DubCylinder

Adrien Dubouloz. [A¹-cylinders over smooth A¹-fibered surfaces](https://arxiv.org/abs/2002.12838v1). Preprint, v1 (2020), Definition 1 and Proposition 3, p. 2, Examples 7–8 and Theorem 9, pp. 2–3. The PDF title includes “affine” before “surfaces”.

### DubComplete

Adrien Dubouloz. [Fibrations by affine lines on rational affine surfaces with irreducible boundaries](https://arxiv.org/abs/2205.15098v1). Preprint, v1 (2022), Theorem 1, p. 1 and §1.2, p. 3 between Lemma 3 and Theorem 4, for the class group and canonical divisor.
