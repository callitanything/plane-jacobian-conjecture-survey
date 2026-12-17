# Fibers, pencils and the genus of an intermediate curve

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md)

Let $F=(P,Q)$ be a complex plane Keller map. No component has an affine critical point. A special fiber of $P$ may a priori be disconnected. Several genus and irreducibility hypotheses force invertibility, but they apply to different choices of fibers and directions. Here a **rational polynomial** means one whose general fiber is irreducible and has geometric genus zero. The number of missing points on its smooth projective completion still matters. A **coordinate** is a component of a polynomial automorphism. Once $P$ is a coordinate, the Jacobian condition makes $Q$ linear with nonzero constant leading coefficient in a complementary coordinate, so $F$ is invertible.

## Read the quantifiers first

| Input | Output | Where the hypothesis enters |
| --- | --- | --- |
| $P$ rational, every fiber of $P$ irreducible | $P$ is a coordinate even without $Q$ | One horizontal curve, then one point at infinity. [Neumann and Norbury, Theorem 2](#nnrat) |
| Every fiber of $P$ irreducible, all of the same genus | $P$ is a coordinate even without $Q$ | Adjunction and an Euler characteristic count. [Chau, Theorem 3](#chaugenus) |
| $P$ simple in the sense defined below, with a polynomial mate | $F$ is invertible | A boundary curve mapping onto a curve of finite values would give an embedded affine line. [Chau, Theorem 2](#chausimple) |
| Both $P$ and $Q$ rational | $F$ is invertible | Compare genera under a change of pencil, then count polar branches. [Chau, v3, Theorem 2](#chaurat) |
| $F$ has finite fibers and every member $aP+bQ=0$ of the pencil at the origin is irreducible and rational | Invertibility, the Keller condition and the origin being a regular value with nonempty fiber are equivalent | Count horizontal components, including those over base points. [Chau, Theorem 2](#chaupencil) |
| $F$ is a noninvertible Keller map and all fibers of a fixed $P$ are irreducible | The general fiber of $P$ has genus at least two | Monodromy on the punctured curve. [Friedland, Corollary (5.2)](../polynomials/exactness.md#fri99) |

The two independent uses of *general* deserve care. One may fix $P$ and vary $t$ in $P=t$. Or one may first choose a general direction $[\alpha:\beta]$ and then vary $t$ in $\alpha P+\beta Q=t$. The second test can miss an exceptional direction. Similarly, a pencil through a point contains every direction but only one member in each direction.

## How a fibration yields a coordinate

A nonconstant polynomial on the plane is **primitive** here if its general fiber is connected. A Keller component is primitive. A nontrivial decomposition $P=h(P_0)$ would make $dP$ vanish above a critical value of $h$, and the primitive decomposition of plane polynomials is recalled in [Kaliman, p. 285](#kalhorizontal). For a general smooth fiber of genus $g$ with $r$ punctures, put $\chi_{\rm gen}=2-2g-r$. [Suzuki, §§2–3](#suzuki) gives the count

$$
\sum_{a\in\mathbb C}\bigl(\chi(P^{-1}(a))-\chi_{\rm gen}\bigr)
=1-\chi_{\rm gen}=2g+r-1 .
$$

Only finitely many fibers contribute. Equivalently, remove a finite exceptional set from the line, use multiplicativity over the topological fibration there and add back each special fiber. A submersion can still have a topology change at infinity. Even the elementary $P=x-x^2y$ has general fiber $\mathbb C^\times$ and a zero fiber consisting of an affine line and a disjoint copy of $\mathbb C^\times$. The jump is one.

Choose a smooth compactification on which $P$ extends to a morphism to $\mathbb P^1$. Among the boundary curves, those mapping onto the base are **horizontal** for $P$. Let their number be $\delta$ and their degrees $d_1,\dots,d_\delta$. The general fiber meets them at $\sum_i d_i$ points. If $r_a$ is the number of irreducible components of the affine fiber over $a$, [Kaliman, Corollary 2](#kalhorizontal) gives

$$
\sum_a(r_a-1)\le\delta-1,
$$

with equality for a rational polynomial. [Daigle, Theorem 1.11](#daigle) also gives the rational case over algebraically closed fields of arbitrary characteristic. In characteristic zero a rational polynomial generates the function field together with some **rational** function. The stronger choice of a polynomial second generator for this field requires a place of degree one by Theorem 1.10. Neither assertion alone makes the polynomial a coordinate of the ring.

For a rational $P$ with all fibers irreducible, equality yields $\delta=1$. [Neumann and Norbury, Proposition 3](#nnrat) identify $\gcd(d_i)$ with the number of components of the general fiber. Thus the one horizontal curve has degree one and the general fiber is a line. The embedding theorem straightens it. Since a fiber $P-a=0$ in question is reduced and irreducible, the transformed equation is a scalar multiple of the line equation. This last step upgrades a statement about a curve to a statement about a polynomial.

The degree calculation underlying straightening is worth isolating. For a parametrized line with $\mathbb C[u(t),v(t)]=\mathbb C[t]$, [Abhyankar and Moh, Theorem (1.1)](#amline) give divisibility in one direction between the two nonconstant degrees. Cancel the leading term of the higher degree by a polynomial in the other coordinate. Descending degree sum gives a linear coordinate. Compare [Suzuki, §5](#suzuki) and [Lê and Weber, p. 375](#leweber). This same idea applies if a Keller map restricts injectively to a single **source** line, as explained by [Gwoździewicz, Theorem 1.1](#oneline). The nonvanishing derivative and injectivity give an embedding of the line. After straightening, the map fixes $(t,0)$. If both component degrees exceeded one, the [proportional polygons](../polynomials/newton.md#nn) would force a pure $x$-power in the second component, which vanishes on the line. Hence the map has a linear component and is invertible. This also gives [four exclusions for weighted supports](../polynomials/sparse.md#an-earlier-line-theorem-covers-four-exclusions).

### When the common genus is initially unknown

In [Chau's constant-genus argument](#chaugenus), resolve $P$ minimally on a smooth projective surface. Adjunction and negativity of vertical components show that, under irreducibility and equality of the genera of the normalizations, the completed fibers over **finite** values are smooth and irreducible. In the proof of Lemma 1 the boundary components in a putative reducible fiber have self-intersection at most $-2$. The strict transform of the affine component has negative self-intersection. The resulting inequality for the canonical intersection contradicts equality of the genera.

Write $m$ for the number of components of the boundary and $m_\infty$ for the number in the fiber at infinity. Then $m-m_\infty=\delta$. The Euler characteristics of the compact surface and the fiber at infinity are $2+m$ and $1+m_\infty$. The count for a fibration over $\mathbb P^1$ becomes

$$
1+m_\infty-(2-2g)=2+m-2(2-2g),
\qquad \delta=1-2g .
$$

Thus $g=0$ and $\delta=1$, recovering the preceding situation. A constant genus on a dense open subset would give no such conclusion.

## Two ways to constrain the missing points

**Simplicity.** A polynomial is *simple* if on a resolution at infinity every horizontal curve maps with degree one. This condition leaves the number of horizontal curves open. [Lê, Theorem 3.2 and Corollary 3.8](#lesimple) treat simple rational polynomials. Section 2.1 there details one configuration of exceptional curves and leaves the general case of an auxiliary argument to the reader. [Chau, Theorem 2](#chausimple) gives a separate argument requiring simplicity alone.

The latter proof works on a compactification of the **map**. A boundary curve on which $F$ varies with finite values produces a component of the nonproperness set. If $P$ has degree one there, its value is a parameter and the image in the finite target is a polynomial graph. If $P$ is constant there, the image is a vertical line. Both are isomorphic to $\mathbb A^1$. Theorem 4 in that paper excludes such a component for an everywhere nonsingular map. There are thus no nonproper values. This also explains the consequence of [Kaliman, Theorem 5](#kalhorizontal). For a rational polynomial at most one horizontal curve can have degree greater than one. If the map were noninvertible, the possible exception would be essential.

**Polar branches.** On the completion of $P=a$ call a branch *polar* if $Q$ has a pole there. Every affine component needs at least one such branch since $Q$ is nonconstant on it. A missing point where $Q$ has a finite limit contributes differently. [Chau, Corollary 3.7 and Theorem 4.5](#chau99) gives constancy of the number of poles and formulas distinguishing the two kinds of punctures. For general fibers of the two coordinate functions, with Euler characteristics $\chi_P,\chi_Q$ and geometric degree $N$ of $F$, the proof of Theorem C gives

$$
\deg P\thinspace(N-\chi_Q)=\deg Q\thinspace(N-\chi_P).
$$

For example, if the degrees differ but $\chi_P=\chi_Q$, then $N=\chi_P\le1$, so $N=1$. The formula does not equate the genera.

[Chau, v3, Lemma 1 and Theorem 2](#chaurat) use more when both generic fibers are rational. A genus comparison under a change of target direction allows one to work with rational general members of a pencil. Resolve the rational map given by the ratio of the components after a suitable translation. The strict transform of $P=0$ occurs with multiplicity one. The tree of a fiber of a ruled surface, together with connectedness of the boundary at infinity, gives one intersection there and hence one polar branch. Constancy then forces irreducibility for every $P=a$. This is the step from a chosen member to the entire family.

A closely related count starts with a **pencil through a specified target point**. For the finite-fiber maps of [Chau, Theorem 2](#chaupencil), the assumption on every $aP+bQ=0$ yields exactly two horizontal components of the resolved pencil, counting the ones over the base points in the affine plane. A nonempty regular fiber over the origin then uses up one of them. The other has to account for the poles, leaving no component for a nonproper value curve. The proof deals separately with a missing origin under the Keller hypothesis. Dropping the Jacobian condition requires the nonempty regular fiber, or the general-center hypothesis of Theorem 3.

## A prescribed component of a special fiber

A single component is a different input from a whole rational fiber. Suppose, over a field of characteristic zero, that $f,g$ are polynomials with $J(f,g)=1$ and that a component of $f=0$ is

$$
u=x^m y-P(x)=0,\qquad m\ge1,\quad P(0)\ne0.
$$

Here $P$ is a univariate polynomial. The component is a punctured line. In the Laurent chart $v=x^{-1}$, [Yu, Theorem 1](#yuslope) gives

$$
\begin{aligned}
f&=a u v^r+\sum_{i\ge2,j}a_{ij}u^i v^j,\qquad a\ne0,\\
1&\le r\le m-2,\qquad
0<\max_{i\ge2,\ a_{ij}\ne0}\frac{j-r}{i-1}\lt r.
\end{aligned}
$$

The maximum is over a nonempty set. In particular $x^2y=1+x$ is ruled out, even as one of several components. For $m=3$ the inequalities still permit $r=1$. They do not imply that such a pair exists.

**Why the choice of Laurent variable matters.** Write $D_z(A,B)=z(A_uB_z-A_zB_u)$. Then $D_v(f,g)=v^{m-1}$. At $u=0$ both factors $f_u(0,v)$ and $v g_v(0,v)$ are Laurent units. The latter has no constant term. Subtracting a constant gives $g(0,v)=bv^k$ with $b\ne0$ and $k=m-1-r\ne0$.

* With linear term $auz^\ell$ and mate restriction of positive exponent $d$, a monomial right side forces $j<i\ell$ for every nonlinear term. Otherwise the largest slope $t=(j-\ell)/(i-1)$ is at least $\ell$. Use weights $(-t,1)$ and take the largest $u$-degrees $I,H$ on the two top faces. The top $u$-degree in the bracket has coefficient multiplier $Iw+H(t-\ell)>0$, where $w\ge d$ is the mate's weight. No lower face can cancel it.
* If $k<0$, take $z=x$, so $\ell=-r$ and $d=-k$. Write $P=x^mQ+R$, $\delta=\deg R<m$. On $y=Q(x)$ the linear term has highest exponent $\delta-r<0$. Every other term has strictly smaller exponent. This contradicts polynomiality in $x$. Thus $k>0$ and the bound in $v$ applies.
* If $r$ were the highest $v$-exponent of $f$, removing multiples of powers of $f$ from $g$ reduces its highest exponent to $k$. Indeed for a larger exponent $w$ the two leading coefficients $A,B$ satisfy $wA'B=rAB'$. Since $A$ has a simple zero at zero, $w=rh$ with $h$ the order of $B$ there and $B$ a scalar multiple of $A^h$. At exponent $k$ the equation becomes $kA'B-rAB'=1$. A positive top exponent forces its coefficient to vanish at $u=-P(0)$, by substituting $y=v^m(u+P(1/v))$ into the original polynomial. If $r>0$ both coefficients vanish there. For $r\le0$ the leading factor $k\deg A-r\deg B$ is positive and both polynomials are nonconstant. Each case contradicts the equation.

Thus some nonlinear $j$ exceeds $r$ while all satisfy $j<ir$. The argument exploits the embedding of this punctured line in the plane. Compare the [classification by the general fiber](#how-a-fibration-yields-a-coordinate) and the [role of the next term along an arc](../polynomials/cyclic.md).

## Genus bounds and their scope

The rational case with irreducible fibers is historically associated with [Razar](#razar). The statement used here is supported independently by [Neumann and Norbury](#nnrat). For genus one [Friedland, Theorem (2.11)](../polynomials/exactness.md#fri99) considers a primitive polynomial $P$ and a polynomial $Q$ noninjective and unramified on the affine fibers outside finitely many levels. If the general fiber is a punctured sphere or punctured elliptic curve, some $P-a$ is reducible. In genus one the ratio of a holomorphic differential on the compact elliptic curve to $dQ$ is a meromorphic function with divisor supported on punctures. Its logarithmic differential removes the scalar ambiguity in the holomorphic differential. This leads to the monodromy obstruction. In Corollary (5.2), “Jacobian pair” already assumes failure of invertibility. The hypothesis about every fiber of the given $P$ is explicit.

For comparisons, fix a direction by taking $P$ as first coordinate, and consider

$$
K=\mathbb C(P),\qquad K(Q)\subsetneq M\subseteq \mathbb C(x,y).
$$

The smooth projective curve of $M/K$ can be a proper quotient of the completed generic fiber. A lower bound on the source genus need not descend under a finite map to a quotient. Riemann–Hurwitz has the opposite direction for the relevant inequality.

* [A public project note on a proper intermediate field](#sectiongenus) excludes genus one for the **general section** of a specified linear system on the projective normalization. [Its full-field counterpart](#fullgenus) relates the sectional genus to a general affine line when the field is the entire source field. These are project arguments. The second explicitly limits the identification to general directions and distinguishes proper intermediate fields.
* [Theorem 108 (Q0029)](genus.md) treats the curve of $M/K$ for a **fixed** first coordinate. Its genus-zero exclusion uses motion of the branch values of $Q$ and a separate pole calculation when there are at most two poles. The later project argument culminating in [Q0055, Theorem 242](../elliptic/four.md#which-genus-one-exclusion), also excludes genus one. It uses intermediate reductions on differentials, degenerating elliptic curves and four poles in [Q0030](../../cases/Q0030.md) and [Q0052](../../cases/Q0052.md)–[Q0054](../../cases/Q0054.md). Read these as internally checked arguments with specified inputs and review limits. A complete independent verification of this chain and its priority remains outstanding.

The difference has consequences. Taking the full field in the fixed-direction genus-zero claim would give invertibility for a single rational component with no condition on its special fibers. Indeed a noninvertible map has degree greater than one, so the displayed strict inclusion holds. This would imply the assertion in [Lê, Conjecture 3.2](#lequestion) for rational polynomials. A proof for a general pencil direction alone does not give this conclusion.

### Counting ramification in a fixed coordinate

A comparison from [van Rijn's directional argument](#vanrijndirection) helps separate the fixed and general directions. Let $X=\mathbb A^2$ be the source of a hypothetical counterexample over $\mathbb C$. Write $W$ for the finite normalization of the target in the **full** source field and $N>1$ for the generic degree. For any polynomial target coordinates $p,q$ take $P=p\circ F$, $Q=q\circ F$. On the normalization of each branch curve $B_i$ let $w_i$ be the degree of $p$. For an omitted prime $E$ above $B_i$ write $e_E,d_E$ for its ramification index and residue degree. Let $g_p$ be the genus of the completed general fiber of $P$ and $r_p$ the number of poles of $Q$ there. Then

$$
R_p=\sum_i w_i\sum_{E\to B_i}(e_E-1)d_E
=N+2g_p+r_p-2\ \ge N.
$$

The [nonproper value curve](boundary.md#the-curve-seen-from-the-target) is finite over the $p$-line. Each component is polynomially parametrized and none is a coordinate line by [Chau](boundary.md#chau07). Hence $p$ is nonconstant on every component. A general $p$-line meets the branch locus transversely. Its punctured part surjects on the fundamental group of the branch complement. Indeed, off finitely many base values the punctured lines form a bundle. Over a closed disk containing the exceptional values and the loops around them, a sufficiently large constant $q$ lifts these loops to loops contractible in the whole complement. Loops in the complement can be moved off the excluded lines. Thus the slice of the connected finite cover is connected. Riemann–Hurwitz now counts $R_p$ at finite values and $N-r_p$ over infinity. For the same equality written as a sum over punctures, see [Bado, Theorem 1](../elliptic/valuation.md#badolocal).

For a disk around **any** finite $p$-value, the region of sufficiently large $|q|$ misses the entire nonproper value curve. The covering there is a union of covers of a punctured disk pulled back over the first factor. This keeps even the multiset of pole orders constant. Each component of every affine fiber requires a pole. If $R_p=N-1$ we get $g_p=0$, $r_p=1$ and all fibers irreducible. [Neumann and Norbury](#nnrat) give a coordinate, contradicting $N>1$. Equality $R_p=N$ requires $g_p=0$ and two poles. It cannot hold for both coordinates by [Chau's two-component theorem](#chaurat). For a general linear direction compare the [trace discriminant](../finite-maps/trace.md#the-places-over-the-line-at-infinity).

**What smoothness buys.** The [smooth-normalization argument](#vanrijnsmooth) assumes that $W$ itself is smooth. Normalize $\mathbb A^1_p\times\mathbb P^1_q$ in the same field to get a projective family $S$ over the $p$-line. At $q=\infty$ the punctured covers extend as power maps in a transverse coordinate. The added reduced divisor $H$ consists of $r_p$ disjoint sections, since the base has no nontrivial connected finite étale cover. Thus $S$ is smooth. Fibers are connected by Stein factorization and flatness holds over the smooth base curve. Every component meets $H$ by finiteness. Each also meets $X$, since all omitted primes in $W$ are horizontal. Therefore each has multiplicity one by submersivity on $X$, and the Cartier fibers are reduced.

On $W$ the class of $K_W$ is $\sum_E(e_E-1)[E]\ne0$ by [freeness on the omitted primes](../finite-maps/covers.md#sourcedual) and purity. Two cases would make it zero.

* If $(g_p,r_p)=(0,2)$, each fiber is either a smooth projective line or two such lines meeting transversely once, with one section on each. This follows from arithmetic genus zero, reducedness and the bound of two components. On each component the fiber dualizing bundle twisted by the marked points has degree zero by adjunction. It is trivial on the whole fiber, since two trivializations can be matched at a single node. Hence $\omega_{S/\mathbb A^1}(H)$ is pulled back from the base by cohomology and base change and evaluation.
* If $(g_p,r_p)=(1,1)$, the single section forces every fiber to be integral. Each is Gorenstein of arithmetic genus one. Its dualizing bundle has degree zero and a nonzero section by duality, hence is trivial. The same argument applies to $\omega_{S/\mathbb A^1}$.

Every line bundle on the base is trivial. Restriction to $W$ gives the contradiction, so $R_p\ge N+1$. The smoothness hypothesis cannot be inferred from the original affine source being smooth. The note also gives a stronger conditional test. Suppose some ramified omitted prime has index $e\ge3$ and at **every** point its germ is a cyclic power map along an immersed branch. The restriction of $p$ to the branch normalization has degree at least two, since degree one would give a polynomial graph. At a finite critical point of order $m\ge2$ the fiber germ is $t^m+v^e=0$ in suitable analytic coordinates. The transverse coefficient is a unit because $dp$ never vanishes. Such a singularity is no ordinary node, incompatible with a reduced fiber of arithmetic genus zero on a smooth surface. Then $g_p\ge1$ and $R_p\ge N+2$.

### Which version says what?

[Chau's second version](#chauratold) announced the one-component assertion. [Version 3](#chaurat) assumes two rational components and explicitly raises the single-component question in §5. The author acknowledges errors in early versions.

The version matters even when reading a later journal article. [Joe, Theorems 5 and 6](#joepolar) moves from a criterion with conditions on **every** fiber to a statement with rational general fiber for $P$ **or** $Q$. The source [4] printed for Theorem 6 is explicitly the second version of Chau's manuscript. The brief discussion of a unique section there does not supply an independent verification of the one-component assertion.

A [different manuscript by Chau](#chauwithdrawn) was withdrawn over Lemma 3.3. [Assi's withdrawal notice](#assiwithdrawn) concerns an incomplete argument for the main result of another paper. These records give no independent proof of the fixed-direction claim. The distinction between an earlier announcement and a verified result is especially important when judging possible rediscovery.

## Sources

### Suzuki

Masakazu Suzuki. [Propriétés topologiques des polynômes de deux variables complexes, et automorphismes algébriques de l'espace C²](https://www.jstage.jst.go.jp/article/jmath1948/26/2/26_2_241/_pdf). Journal of the Mathematical Society of Japan 26 (1974), 241–257. §§2–3, especially pp. 245–246 and Theorem 2, and §5, pp. 251–252.

### KalHorizontal

S. Kaliman. [Two remarks on polynomials in two variables](https://msp.org/pjm/1992/154-2/pjm-v154-n2-p07-p.pdf). Pacific Journal of Mathematics 154 (1992), 285–295. Primitive hypothesis on p. 285, Theorem 1 and Corollary 2, pp. 287–288, and Theorem 5 on horizontal components.

### NNRat

Walter D. Neumann and Paul Norbury. [Nontrivial rational polynomials in two variables have reducible fibres](https://arxiv.org/abs/math/9805093v1). Version of 1998, Theorems 1 and 2, p. 1, Proposition 3, p. 2. The authors credit an earlier implicit result of Miyanishi and Sugie for Theorem 2.

### Daigle

Daniel Daigle. [Generally rational polynomials in two variables](https://arxiv.org/abs/1307.3752v1). Version of 2013, Definitions 1.1 and 1.3 and Theorems 1.5, 1.10 and 1.11, pp. 1–4, and (18) in the proof of Theorem 1.11, p. 15. In positive characteristic distinguish a purely inseparable extension from equality of fields.

### AMLine

S. S. Abhyankar and T. T. Moh. [Embeddings of the line in the plane](https://gdz.p.sub.uni-goettingen.de/download/pdf/PPN243919689_0276/LOG_0017.pdf#page=2). Journal für die reine und angewandte Mathematik 276 (1975), 148–166. §1, Main Theorem (1.1), p. 148. The degree condition involving positive characteristic there is automatic here. [DOI](https://doi.org/10.1515/crll.1975.276.148).

### LeWeber

Lê Dũng Tráng and Claude Weber. [A geometrical approach to the Jacobian conjecture for n = 2](https://www.jstage.jst.go.jp/article/kodaimath1978/17/3/17_3_374/_pdf). Kodai Mathematical Journal 17 (1994), 374–381. The embedded-line argument and local triviality on p. 375.

### OneLine

Janusz Gwoździewicz. [Injectivity on one line](https://arxiv.org/abs/alg-geom/9305008v1). Version of 1993. Theorem 1.1 and §2, especially Lemma 2.3, pp. 1–2.

### Razar

Michael Razar. [Polynomial maps with constant Jacobian](https://doi.org/10.1007/BF02764906). Israel Journal of Mathematics 32 (1979), 97–106. Publisher metadata and abstract only. The attribution of the rational case is from [Neumann and Norbury, Theorem 1](#nnrat) and [Chau, Theorem 1](#chaurat).

### ChauGenus

Nguyen Van Chau. [A note on the plane Jacobian conjecture](https://www.impan.pl/shop/publication/transaction/download/product/84755). Annales Polonici Mathematici 105 (2012), Theorem 3 and §2, pp. 14–16. Compare [the 2010 preprint](https://arxiv.org/abs/1005.3866v2), Lemmas 1 and 2.

### LeQuestion

Lê Dũng Tráng. [The Jacobian conjecture for rational polynomials](https://math.ac.vn/uploads/files/0702295.pdf). Acta Mathematica Vietnamica 32 (2007), 295–301. Conjecture 3.2, p. 299.

### LeSimple

Lê Dũng Tráng. [Simple rational polynomials and the Jacobian conjecture](https://ems.press/journals/prims/articles/2155). Publications of the Research Institute for Mathematical Sciences 44 (2008), 641–659. §2.1, p. 646, Theorem 3.2, p. 651, and Corollary 3.8, p. 658.

### ChauSimple

Nguyen Van Chau. [Plane Jacobian conjecture for simple polynomials](https://www.impan.pl/shop/en/publication/transaction/download/product/85382). Annales Polonici Mathematici 93 (2008), Theorems 2–4 on p. 248 and §§3–4, especially Lemma 1 and the proof of Theorem 2.

### Chau99

Nguyen Van Chau. [Non-zero constant Jacobian polynomial maps of C²](https://doi.org/10.4064/ap-71-3-287-310). Annales Polonici Mathematici 71 (1999), 287–310. Theorem B, p. 288, (2.5), (2.8) and Definition 2.2, pp. 290–291, Lemma 3.1 on pp. 293–294, Definition 3.4, Remark 3.5(iv), Theorem 3.6 and Corollary 3.7 on pp. 296–297, Theorem 4.1 on pp. 301–302, Lemma 4.3 and the following remark on p. 304, §4.3, (4.4) on p. 305, Theorems 4.4 and 4.5 and proof of Theorem C on pp. 304–306.

### ChauRat

Nguyen Van Chau. [Plane Jacobian Conjecture for rational polynomials](https://arxiv.org/abs/0804.3172v3). Version 3, 2010. Theorem 2, Theorem 4, Lemma 1 and §§4–5, pp. 1–5. The scope of this version is crucial.

### ChauRatOld

Nguyen Van Chau. [Plane Jacobian Conjecture for rational polynomials](https://arxiv.org/abs/0804.3172v2). Version 2, 2008. Earlier abstract for the change in hypotheses only.

### ChauWithdrawn

Nguyen Van Chau. [Plane Jacobian problem for rational polynomials](https://arxiv.org/abs/0801.4138v2). Withdrawal notice, April 2008, concerning the proof of Lemma 3.3. Separate identifier.

### AssiWithdrawn

Abdallah Assi. [The plane Jacobian conjecture for rational curves](https://arxiv.org/abs/1807.03991v3). Withdrawal notice, July 2019, concerning the main argument on p. 4.

### ChauPencil

Nguyen Van Chau. [Pencil of irreducible rational curves and Plane Jacobian conjecture](https://arxiv.org/abs/0905.3939v3). Version of 2010, Theorems 2–3, p. 2, Lemmas 1–2 and the proof on pp. 4–6. See in particular the nonempty-fiber convention on p. 6.

### SectionGenus

The dcposch/jc2 project. [Genus-one finite block landings: reflexive adjunction and the nonfree dual](https://github.com/dcposch/jc2/blob/15dcad7b1e65e8cb3d39e9aaac1d4c44063ec4fc/xmodel/genus-one-block-landing-astra-20260912.md). Public working note, 12 September 2026, opening claim and §1. Comparison of the claim and inputs only. The note itself describes its status as provisional.

### FullGenus

The dcposch/jc2 project. [Full-normalization genus: source scope and pencil history](https://github.com/dcposch/jc2/blob/15dcad7b1e65e8cb3d39e9aaac1d4c44063ec4fc/xmodel/full-normalization-genus-scope-astra-20260912.md). Public working note, 12 September 2026, §1 and the distinction between a general member of the complete system and the linear system coming from the target. This comparison does not verify the earlier genus exclusions it assumes.

### VanRijnDirection

Roy van Rijn, jacobian-research. [Directional ramification of a plane Keller map](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/monodromy-theory/KELLER_DIRECTIONAL_RAMIFICATION_AND_POLAR_ENDS.md). Public research note, snapshot of 15 December 2026 UTC, opening theorem and “Meridians and polar ends”. The pole count excludes points with finite limiting second coordinate.

### VanRijnSmooth

Roy van Rijn, jacobian-research. [Polar boundary of a smooth finite plane Keller normalization](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/monodromy-theory/KELLER_SMOOTH_NORMALIZATION_POLAR_BOUNDARY.md). Public research note, snapshot of 15 December 2026 UTC, opening theorem, compactification, canonical class and low genus sections. For two sections the text above checks fiberwise triviality directly in place of contracting components.

### JoePolar

Dosang Joe. [A polar, the class and plane Jacobian conjecture](https://doi.org/10.4134/BKMS.2010.47.1.211). Bulletin of the Korean Mathematical Society 47 (2010), 211–219. §2.3, Theorems 5–6 on [p. 216](https://scispace.com/pdf/a-polar-the-class-and-plane-jacobian-conjecture-52w2p0ly58.pdf#page=6), and reference [4] on p. 219. The comparison concerns the input used by the paper.

### YuSlope

Yi Yu. [The Plane Jacobian Conjecture (arXiv:math/0608009): Pole-Order and Slope Bounds for xᵐ y = P(x) Fibre Components](https://doi.org/10.5281/zenodo.24703970). Zenodo preprint, posted 1 December 2026, manuscript dated 30 November. Theorem 1, (1), (2) and Remark 1, pp. 1–4. The identifier in the title points to the [background problem](https://arxiv.org/abs/math/0608009), not to this preprint. The author describes the AI provenance and review status on pp. 1 and 5. We checked this argument without assessing the priority discussion.
