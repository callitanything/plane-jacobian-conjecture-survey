# An open plane and a change of ruling

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

The same affine surface can carry several families of affine lines. To use a theorem about one such family, we need to know which curve becomes a fiber, with which multiplicity, and what happens to the chosen functions. For the open plane considered below, the missing curve becomes a reduced fiber after changing the affine-line fibration. A divisibility test constrains its intersection multiplicity. All surfaces in this chapter are complex.

## Three classification questions

1. **Which surface?** Suppose $W$ is a $\mathbb P^1$-bundle over $\mathbb P^1$ with an ample section $E$, $A=E^2$. The Danilov–Gizatullin isomorphism theorem, in [Flenner, Kaliman and Zaidenberg, Theorem 1.1](#dgiso), says that the isomorphism type of $V=W\setminus E$ depends only on $A$.
2. **Which open plane?** In a [2000 meeting abstract](#russellopen), Russell reports joint work with Cassou-Noguès determining the open subsets of such a $V$ isomorphic to $\mathbb A^2$. This is a direct lead for the next two arguments. We could not check the classification in the full chapter cited as *CNR* by Flenner, Kaliman and Zaidenberg. Their reference to its Corollary 4.8 is for the surface isomorphism theorem. The relation to the formulas below remains to be checked.
3. **Which multiplicity?** [Wright, Theorem 4.3(2) and the subsequent remark](../finite-maps/surfaces.md#wrightlines) distinguish a line in the complement of the plane from a fiber with its scheme structure. The [two multiplicities on one surface](../finite-maps/surfaces.md#a-line-at-infinity-can-have-multiplicity) in [Q0065](../../cases/Q0065.md) can differ.

## A divisibility test using two determinants

Suppose $A\ge3$, let $L$ denote a fiber class and take an irreducible reduced curve $B\sim kE+L$, $k\ge1$, with

$$
W\setminus(E\cup B)\simeq\mathbb A^2 .
\qquad\text{(808)}
$$

Apply [Daigle, Lemma 1.6](#missingcurve) to the open immersion $\mathbb A^2\to V$. Both surfaces are smooth affine and the source has completion by a single rational curve, hence by a rational zigzag. There are no fundamental points, since each fiber has at most one point. Thus $F=B\setminus E$ is smooth, rational and has one place at infinity, so $F\simeq\mathbb A^1$.

Write $p_\ast$ for the image on $E$ of that place, $L_\ast$ for the fiber through it and

$$
m=(B\cdot L_\ast)_{p_\ast},\quad d=k-m,\quad P=Ak+1,\quad T=Ad+1 .
$$

Use a base coordinate $t$ with $L_\ast$ over infinity. In two affine charts of $V$ the fiber coordinates satisfy

$$
U=1/t,\qquad s=U^A s_1+C(U),\qquad C\in U\mathbb C[U],\quad \deg C\lt A.
\qquad\text{(848)}
$$

This follows from the normal bundle degree after absorbing polynomial terms in the two coordinates. Write $G(t,s)=0$ for the equation of $F$ on the finite chart, monic in $s$ of degree $k$. Indeed the closure misses the section there.

**[Q0063](../../cases/Q0063.md), Theorem 290.** We have $T\mid m$. If $d>0$, set $\ell=m/T$. There is a unique polynomial $\Pi$ of degree $\ell$ such that $t-\Pi(s)$ vanishes at the chosen place. For an integer $0\le d_1<d$,

$$
\begin{aligned}
\mathop{\mathrm{ord}}\nolimits_{p_\ast}(t-\Pi(s))&=d-d_1,& Ad_1+1&\mid d-d_1,\\
G(u+\Pi(s),s)&=c u^T s^d+\sum_{j\lt d}a_j(u)s^j,& c&\ne0.
\end{aligned}
\qquad\text{(811)}
$$

The order here is on the normalization. In particular, with weights $(\ell,1)$ on $(t,s)$, the initial form of $G$ is $s^d(s^\ell-t/\mathop{\mathrm{lc}}\nolimits\Pi)^T$.

### The local calculation

For a tree $D_0$ of smooth rational curves with simple normal crossings take the determinant of its **negative** intersection matrix, with empty determinant one. Suppose $D_0$ and one further irreducible curve $B_0$ form the boundary of an open plane in a smooth projective surface. Let $B_0$ meet the tree in just one branch, at a smooth point of the tree on $H$. Use local coordinates $x,y$ with $H=(x=0)$ and orders $a,b$ along the branch. Set $f=\gcd(a,b)$, $(R,S)=(a,b)/f$, $\delta=\det D_0$, $\delta_0=\det(D_0-H)$. Then [Q0063](../../cases/Q0063.md), Lemma 292 gives

$$
B_0^2>ab,\quad R>1\quad\Longrightarrow\quad
\delta_0 R+\delta S=1 .
\qquad\text{(813)}
$$

Follow the branch by blowups until the exceptional divisor with orders $(R,S)$ appears. Each step subtracts the smaller order from the larger. The drop in the product of orders equals the square of the multiplicity. Include the last blowup at equal orders. The strict transform of $B_0$ now has square $B_0^2-ab>0$.

Removing the new exceptional divisor from the reduced transform of the tree leaves sides of determinants $\delta_0R+\delta S$ and $R$. To see the first formula, use the primitive rays $v_i$ from $(1,0)$ to $(0,1)$, excluding the second coordinate axis from the tree. For $v_0=(1,0)$ and $v_1=(N,1)$ the determinants up to but excluding the ray are $\delta_0$ and $\delta+N\delta_0$. With self-intersections $-n_i$, both the rays and the determinants obey $z_{i+1}=n_i z_i-z_{i-1}$. The other side is the determinant of the two bounding rays $(R,S),(0,1)$ by [Orevkov, Proposition 1.5(d)](boundary.md#orevinf).

Pass to a common resolution with the projective completion of the open plane, using blowups on the boundary. The strict transform of its line at infinity lies in the support of the total transform of the positive-square curve. Otherwise that transform would be exceptional over the projective plane, impossible by negative definiteness. Thus neither side contains the line. Further blowups preserve these side determinants by use of total transforms and the new exceptional classes. By [Orevkov, Proclaim 1.3(c)](boundary.md#orevinf), at most one branch away from the line has determinant different from one. Since $R>1$, the other determinant is one.

### Applying the test twice

First take $D_0=H=E$, $x=1/s_1$, $y=U$ and $B_0=B$. Then $a=P$, $b=m$ and $B^2-Pm=kT+d>0$. Thus $(P-Am)/\gcd(P,m)=1$. Since $P-Am=T$, this proves $T\mid m$.

Assume $d>0$. At the new exceptional curve use $\xi=1/s$, $\chi=t/s^\ell$. In (848) the respective monomials before multiplication by units have exponents $(1,-A),(\ell,-A\ell-1)$ of determinant $-1$. Their orders on the exceptional divisor are one and zero. The units restrict to one there. Near the point where the branch meets it, $\xi$ is a local equation, $\chi$ a unit and a coordinate along the divisor.

On the normalization put $\xi=\tau^T$. Remove from $\chi$ all terms of degrees divisible by $T$ up through $\ell T$, giving $\xi^\ell(t-\Pi(s))$ of order $v$. The function $s$ has just one pole of order $T$. The other poles of $t$ have total order $d$, and $s$ is regular there by (848). Thus $t-\Pi(s)$ is nonzero. If it vanishes at our place its order is at most $d$. Consequently $0<v\le\ell T+d=k$ and $T\nmid v$, since $d<T$.

Apply (813) with coordinates $\xi$ and $\eta=\chi-\xi^\ell\Pi(1/\xi)$. Now $(a,b)=(T,v)$, $\delta=-A$ and $\delta_0=1\cdot(A\ell+1)$ by the two determinants in the first application. The excess of the new square over $Tv$ is $T(k-v)+d>0$. Therefore

$$
\gcd(T,v)=(A\ell+1)T-Av=A(k-v)+1\lt T .
$$

Putting $d_1=k-v$ gives $0\le d_1<d$ and the divisibility in (811). This proves the required vanishing, and a nonzero polynomial in $s$ cannot vanish at its pole, giving uniqueness.

Finally $u=t-\Pi(s)$ has total pole order $d$ and $s$ has total pole order $T$. Since $u,s$ generate the function field, the transformed equation has degrees $d$ in $s$ and $T$ in $u$. As $s\to\infty$ all $T$ roots in $u$ tend to zero. Hence the coefficient of $u^T$ has strictly larger $s$-degree than the others. This gives (811).

## Turning the missing curve into a reduced fiber

**[Q0065](../../cases/Q0065.md), Theorem 297.** Under (808) there is another affine-line bundle structure on $V$ over $\mathbb P^1$ for which $F$ is a fiber of multiplicity one. Its added section still has square $A$.

If $d>0$ use (811). If $d=0$, $t$ has its only pole at the chosen place and $s$ has pole order $P-Am=1$ there. Hence $t=\Pi(s)$ on the curve. In either case set $u=t-\Pi(s)$ and $v=1/u$. Put

$$
v_0(U)=\frac{U}{1-U\Pi(C(U))},\qquad
\widehat C(v_0(U))\equiv C(U)\pmod{U^A}
$$

with $\widehat C(0)=0$, $\deg\widehat C<A$. Such $\widehat C$ exists uniquely since $v_0=U+O(U^2)$. The new transition is $s=v^A\widehat s_1+\widehat C(v)$. Near $U=0$, $v/U$ is a unit and $v-v_0(U)$ is divisible by $U^{A+2}$, giving a regular coordinate $\widehat s_1$. Conversely $U=v/(1+v\Pi(s))$. With $\delta=s-C(U)$ one has $v-v_0(U)\in(U^2\delta)$, hence $\delta\in(U^A,U^2\delta)$ and $\delta/U^A$ is regular. This proves the two gluings describe the same surface.

If $d=0$ then $F$ is now $u=0$. Otherwise take the new finite coordinates $(v,\widehat s_1)$ and reverse the transition, replacing $C$ by $C_{\rm new}(u)=-u^A\widehat C(1/u)$. The compactified fibers add a section of square $A$, again ample because the complement is affine and every other complete curve meets the section.

The old and new rulings share the fiber over the old infinity. Its class generates $\mathop{\mathrm{Pic}}\nolimits(V)=\mathop{\mathrm{Pic}}\nolimits(W)/\mathbb Z[E]$. Thus the divisor of $G$ on $V$ is $F$ minus that fiber. The equation $G/u$ on the new finite chart has leading coefficient $cu^{T-Ad-1}=c$ in $\widehat s_1$ by (811). The new closure has class $dE_{\rm new}+L_{\rm new}$ with the meeting point again over infinity. Repeat with $k$ reduced to $d<k$. This process ends.

**Consequence for Wright's condition.** The final charts of $V$ have the form

$$
U=1/X,\qquad Y=U^A Y_1+C_{\rm end}(U),\qquad F=(U=0),
$$

where $C_{\rm end}(0)=0$ and $\deg C_{\rm end}<A$. It is nonzero since $V$ contains no complete curve. If a morphism $V\to\mathbb A^2$ were étale on $V\setminus F$, restriction to that plane would give a Keller pair in [Wright's subalgebra](../finite-maps/surfaces.md#wrightlines). Hence $[U]C_{\rm end}=0$ by Theorem 3.3. This test can be applied in the final charts even when $d>0$ initially. The new projection can change the fiber degrees of the original functions $q,z$. In particular the transformation does not put a pair back under the hypotheses of the [graph calculation](lower.md).

## What changes if one pole has smaller order?

Return to the [normalization at infinity](ruling.md#a-point-selected-by-the-input-plane). Take $M=\mathbb C(x,y)$ with $N=[M:\mathbb C(z,q)] > 1$, $J(z,q)\in\mathbb C^\times$ and the degree ratio $D/h$ in lowest terms with $D,h\ge2$. Write $a_i$ for the pole orders of $z$ over $\mathbb C(q)$ and $b_j$ for those of $q$ over $\mathbb C(z)$. The following implication needs smoothness of the normalized central fiber $C_0$.

**[Q0070](../../cases/Q0070.md), Theorem 325.** Each $a_i$ divides $D$, each $b_j$ divides $h$ and **at most one** of these orders is a proper divisor, counting both lists together.

* Use the [local model](ruling.md#a-point-selected-by-the-input-plane) before assuming divisibility. For $r=1/v$ near a sufficiently small **nonzero** value the branch limits are avoided. At a pole of order $a_i$, take $z=t^{-a_i}$, so $t^{a_i}=\varepsilon^D r$. After choosing a root of the unit $r$, each branch of the normalization has $\varepsilon=\sigma^{a_i/\gcd(a_i,D)}$. Reducedness of $C_0$ forces this exponent to be one. For the other divisibility, the unramified sheets over $v=0$ are permuted by the cyclic group of order $h$. Moving to a general finite $z$ at large $q$ gives the cycle lengths $b_j$. An orbit has length dividing $h$.
* In the normalization of $\mathbb P(1,D,h)$, the boundary is the quotient $C_0/\mu_h$. In the chart $z=\delta^{-D}$, $u=\delta^h q$, an order $a_i=D/c$ gives $a_i$ sheets $t=\xi\delta^c$ with $\xi^{a_i}=1$. The group $\mu_D$ acts transitively on these and has stabilizer of order $c$ with weights $(1,h)$ on $\delta,u$. In the $\varepsilon,v$ chart an order $b_j=h/e$ gives a stabilizer of order $e$ in $\mu_h$, with weights $(1,D)$. Coprimality of $D,h$ makes both weights prime to the respective stabilizer orders. The resulting singularities are of types $\frac1c(1,h)$ and $\frac1e(1,D)$. Each such point contributes a chain on the minimal resolution, with determinant $c$ or $e$ by the lattice calculation in [Reid, §§2–3](#reidhj) or the fan determinant in [Orevkov](boundary.md#orevinf).
* The source plane embeds openly off the boundary by normality and the birational quasi-finite case of Zariski's main theorem. A missing curve maps to a component of the nonproperness set. By [Chau, Theorem 4.4 (E1)](fibers.md#chau99) the two parametrizing polynomials have degree ratio $D/h$ after the required normalization. Their ratio $z^h/q^D$ tends to a finite nonzero value. The closures thus miss both end charts' singular points.
* On a common resolution with the source projective plane, the strict transform of its line at infinity lies over the general-direction point, also away from these end singularities. The chains occupy distinct branches at the strict boundary and none contains that line. Further blowups preserve their determinants. Apply Proclaim 1.3(c) again. There can be at most one determinant greater than one.

For a comparison of the base change alone, [Flenner, Kaliman and Zaidenberg, Definition 2.2 and Lemma 2.3](#fkzchange) use a cyclic cover and normalization to obtain reduced fibers for a normal affine surface fibered by affine lines over a smooth affine curve. That input differs from the positive-genus generic fiber here. The bound of one comes from the **plane boundary tree**.

For $h=2$, assume $a_i\mid D$ for all $i$ and smoothness at the general-direction point. [Q0056, Theorem 251](ruling.md#a-quadratic-base-change) supplies smoothness of $C_0$. [Q0069, Theorem 320](elimination.md) excludes the case of zero exceptions. Exactly one remains. In the $b_j=1$ case the chain is a single $(-2)$-curve. In the other case the chain from the boundary has squares $-2,-(c+1)/2$. This identifies a remaining obstruction to the uniform-pole argument. No existence of a Keller pair with this boundary follows.

## Sources

### DGIso

Hubert Flenner, Shulim Kaliman and Mikhail Zaidenberg. [On the Danilov-Gizatullin Isomorphism Theorem](https://arxiv.org/abs/0808.0459v1). Preprint, v1 (2008), §1, Theorem 1.1 and the reference immediately following it, p. 1.

### RussellOpen

Peter Russell. [Birational endomorphisms of ℂ² and rational surfaces of the form ruled surface ∖ ample section](https://www2.cms.math.ca/Events/winter00/abs/ag.html). Canadian Mathematical Society, Winter 2000 meeting, Algebraic Geometry abstracts, Russell's entry. An announcement of joint work with Pierrette Cassou-Noguès.

### MissingCurve

Daniel Daigle. [Triangular derivations of k&#91;X,Y,Z&#93;](https://doi.org/10.1016/j.jpaa.2009.10.004). Journal of Pure and Applied Algebra 214 (2010), 1173–1180. In the author version, §§1.1–1.3, Lemma 1.6(a)–(b), pp. 2–4.

### ReidHJ

Miles Reid. [Surface cyclic quotient singularities and Hirzebruch–Jung resolutions](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/reid.pdf). Edinburgh copy, Proposition 2.2, Example 2.6 and Theorem 3.2, pp. 6, 8 and 10. For weight one in both coordinates see also the example in §1.

### FKZChange

Hubert Flenner, Shulim Kaliman and Mikhail Zaidenberg. [Cancellation for surfaces revisited. I](https://arxiv.org/abs/1610.01805v2). Preprint, v2 (2017), Definition 2.2 and Lemma 2.3, pp. 8–9. For the [standard charts](../finite-maps/planes.md#standard-charts-and-the-converse-question) see Proposition 3.3, p. 19, and Example 3.9, pp. 21–23.
