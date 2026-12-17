# Nonproper values and the boundary at infinity

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

Suppose a complex plane Keller map $F=(P,Q)$ is noninvertible. Its nonproperness set $S_F$ consists of finite target values approached by images of points escaping to infinity. Its components have polynomial parametrizations with constrained leading terms, and the number of missing inverse images is positive exactly on $S_F$. These constraints do not by themselves construct a counterexample. Three levels of data must be distinguished.

* The curve in the target and the number of missing inverse images.
* The curves above it, their local degrees and how they fit in a compactification of the source.
* A polynomial map on a single affine plane realizing the data.

Going down this list requires new information at each step.

## The curve seen from the target

For any dominant polynomial map of the complex plane let $N$ denote the number of points of a general fiber. [Jelonek, Proposition 6 and Theorem 15](#jelonek), identifies properness at a value with finiteness of the fiber and equality of the sum of local multiplicities to $N$. If $S_F$ is nonempty, it is a curve and

$$
\deg S_F\le
\frac{\deg P\deg Q-N}{\min(\deg P,\deg Q)}.
$$

For a Keller map each local multiplicity in the affine source is one. The number of missing points is therefore positive precisely on $S_F$. In higher dimensions the corresponding exceptional set is empty or a uniruled hypersurface. [Jelonek and Lasoń, Theorem 3.2](#jelason), obtain a covering by polynomial curves of degree at most $d-1$ for a generically finite polynomial map $\mathbb C^n\to\mathbb C^m$ of degree $d$. They take a limit of images of lines through points escaping to infinity. The degree here is the maximum component degree.

### Leading terms and one point at infinity

Choose a general linear source coordinate system so that

$$
\begin{aligned}
\deg P&=\deg_y P=ka,& [y^{ka}]P&=A,\\
\deg Q&=\deg_y Q=kb,& [y^{kb}]Q&=B,
\end{aligned}
\qquad \gcd(a,b)=1.
$$

For a Keller pair the polynomial parametrizations of the components have a common constraint. See [Chau, Theorem 4.4](fibers.md#chau99) for the dicritical expansions and [Chau, Theorem 1, equation (2)](#chau04) for the coefficients. Each component admits a parametrization of the form

$$
u=A\xi^{ma}+\cdots,\qquad v=B\xi^{mb}+\cdots
$$

with some positive integer $m$. The same $A,B,a,b$ work for all components. The field degree is constrained too. When $a\ge b$ and $b>1$, [Chau, Theorem B](fibers.md#chau99), gives $N=ra+sb\ge\min(2b,a)$ for nonnegative integers $r,s$. In particular the projective closures meet the line at infinity at the same point. If $a>b$ it is $[1:0:0]$, if $a<b$ it is $[0:1:0]$, and in the remaining case it is $[A:B:0]$. A single point of the union at infinity can carry several branches.

**A coefficient check.** With the conventions of equations (1)–(2) on p. 204 the leading terms cancel in $B^a u^b-A^b v^a$. In the printed equation (4) the corresponding factor is $A^b u^b-B^a v^a$. Substitution in the latter gives leading coefficient $A^{2b}-B^{2a}$, which need not vanish by the displayed parametrization. We use equation (2) directly. The point-at-infinity assertion above requires no choice of a root of a coefficient.

### Exceptional fibers of one coordinate

[Chau, Theorem 1 of 2003](#chau03), connects the curve with a different object, the values where $P$ fails to be a locally trivial fibration. The value $u_0$ is exceptional for $P$ exactly when $u=u_0$ has intersection multiplicity greater than one with a local branch of $S_F$. In this convention even a transverse line at a **singular branch** can count. At a node one tests the two smooth branches separately.

Three exclusions illustrate the difference between an entire curve and one component.

| Input | Consequence for a noninvertible Keller map |
| --- | --- |
| An unbranched covering outside a curve homeomorphic to $\mathbb C$ | Impossible by [Chau on Vitushkin's covering, Theorem 1.1](#vitushkin). |
| $S_F$ is simply connected, or has the special form in [Chau, Theorem 2 and Corollary 3](#chau03) | Impossible. The parametrizations $(t^k,q(t))$ in Theorem 2 describe the whole exceptional curve. Their first coordinates constrain the possible exceptional values of $P$. |
| One component of $S_F$ is isomorphic to $\mathbb A^1$ | Impossible by [Chau, p. 289 and Theorem 1.2](#chau07) and [the 2008 paper, Theorem 4](fibers.md#chausimple). Straighten it by the embedding theorem, then use the restriction on singular series. |

Thus each component has normalization $\mathbb A^1$ and must have a singular point. The polynomial parametrization gives rationality and a single missing point of the smooth completion. It may fail to be an embedding. A later [withdrawal notice by Jelonek](#jelwithdraw) distinguishes versions of a different argument about smooth nonproperness sets. None of these exclusions uses the withdrawn argument.

For the branch locus of an intermediate normalization, even containment in a contractible irreducible curve is [excluded by a different argument](stabilizers.md).

## Lost sheets at a singular value

Use the [finite normalization](../finite-maps/covers.md) $S\subset X\xrightarrow{\pi}T$. The disjointness in [Borisov, Gabber and Vasiu, Corollaries 11.4(1) and 11.8(4)](../finite-maps/covers.md#bgv), is important. In their setting the omitted primes $E_i$ of $X$ are pairwise disjoint affine lines. Their images $D_j$ in $T$ can meet each other or themselves. Write $e_i$ for the generic ramification index and $h_i$ for the degree of $E_i\to D_j^\nu$, where the superscript denotes normalization. Put

$$
T_j=\sum_{i\to j} e_i h_i .
$$

This is the loss on a general point of $D_j$. At a special point $p$, a branch $b$ is a point of some $D_j^\nu$ over $p$. For $q\in E_i$ over $b$, let $h_q$ be the local degree on the normalized curves and $\mu_q$ the local degree of the surface map $\pi$. Move the target point slightly along $b$. In a neighborhood of $q$ there are $h_q$ omitted points on $E_i$ of local degree $e_i$ each. No other omitted curve passes through $q$. The remainder

$$
k_q=\mu_q-e_i h_q
$$

is nonnegative. It vanishes except at finitely many points. Write $K_b=\sum_{q\to b} k_q$. Then Proposition 398 ([Q0079](../../cases/Q0079.md)) takes the form

$$
\begin{aligned}
N-\lvert F^{-1}(p)\rvert&=\sum_{b\text{ over }p}(T_{j(b)}+K_b),\\
N-1&=\sum_j T_j+\sum_b K_b .
\end{aligned}
$$

The first identity counts local degrees on the whole finite fiber. For the second, integrate with compactly supported Euler characteristic. The source and target planes both have Euler characteristic one. Each normalized image line contributes one copy of $T_j$. This accounts for the different branches even when the images coincide at a point.

### Comparing totals with a classical calculation

[Orevkov, Lemma 4.2 and Corollary 4.3](#orevthree), contracts the part at infinity and the connected curves mapping to single finite points before computing the same total by Euler characteristic. On one omitted line the above contribution becomes

$$
\begin{aligned}
e_i h_i+\sum_{q\in E_i}(\mu_q-e_i h_q)
&=e_i+\sum_{q\in E_i}(\mu_q-e_i),\\
\sum_{q\in E_i}(h_q-1)&=h_i-1 .
\end{aligned}
$$

The second equality follows by counting zeros of the derivative of a one-variable polynomial. The first recovers the summand in Orevkov's equation (4). **The total is already in that paper.** The branch calculation keeps track of the local splitting before summation. [Theorem 399](excess.md#what-is-forced-at-one-omitted-point) ([Q0079](../../cases/Q0079.md)) further compares the excess with the multiplicity $m_b$ of a branch under its hypotheses,

$$
k_q\le (e_i-1)h_q(m_b-1)-(h_q-1).
$$

For the proof, strictness test and a second bound on each residual branch see [excess over one branch](excess.md#what-is-forced-at-one-omitted-point). For a smooth branch this forces $h_q=1$ and $k_q=0$. A singularity of the union need not force positive excess on every branch. The count in [Q0089](../../cases/Q0089.md) uses a different open subset. It is essential to specify whether points added in the étale locus of the normalization are available as inverse images.

## What an example at infinity settles

An analytic neighborhood of a smooth rational curve of self-intersection $+1$ may look like a neighborhood of the line at infinity in $\mathbb P^2$. [Orevkov, Definition 0.1](#orevinf), calls the pair *flat* if it is biholomorphically equivalent to an open subset of $\mathbb P^2$ with the curve corresponding to a line. A meromorphic immersion in this setting has meromorphic coordinate functions and gives a holomorphic immersion off the curve. Flatness is an extra condition on the neighborhood.

1. [Orevkov's 1990 example, Proposition 0.1](#orevexample), gives a locally one-to-one, noninjective map in this setting. Its Gauss degree prevents extension to a plane polynomial counterexample. Use the [1991 correction](#orevletter) with the paper. In particular the number of contractions in §1.2 changes from 279 to 228.
2. The index of an immersion is a Gauss map degree on the oriented boundary of a tubular neighborhood. [Orevkov, Proposition 0.2 of 2001](#orevinf), constructs an example with index **one** that still fails to be an embedding. Proposition 4.1 of the same paper rules out polynomial realization of this immersion and proves that its pair is nonflat. The construction refutes a proposed local sufficient condition for injectivity. The obstruction to extending this particular example remains in force.
3. A compactification has *dicritical* components, boundary curves mapping nonconstantly to curves that meet the affine target. Even in the analytic problem one cannot prescribe the graph freely. For one dicritical component, [Domrina's 2006 theorem](#domchain) forces a specific projection property. Along the chain from a component mapping onto the target line at infinity to the dicritical component, each target boundary component has exactly one component of the chain mapping onto it, with the resolutions of §1 of that paper.

## Testing realizability on a compactification

Resolve the rational extension of $F$ to projective planes. Pullback and pushforward on the Picard groups, together with intersection numbers, degrees and the canonical divisor formula, impose many integer constraints. [Borisov](#frameworks) gives several systems of data satisfying such constraints, called *frameworks*. The word *Keller* in that paper refers to a hypothetical counterexample. The data still require polynomial equations to have a solution.

One can follow a particular system across two sources. In §3, Remark 3, Borisov describes the lack of a simple explanation for the expected failure of his first framework. [Adachi on local models, Proposition 4.1](#adalocal), puts that framework under a geometric condition called (Cpt). On a smooth compactification with normal crossing boundary, the boundary components outside the inverse image of the line at infinity form a connected linear chain. Only its last member meets that inverse image, transversely at one point. This member maps birationally onto a curve and the others are contracted. In this situation:

* Lemma 5.1(a) gives a sum of excess local degrees equal to $N-1-n$, where $n$ is the generic ramification index of the one omitted curve. This is exactly the form of the total above for one line and $h_i=1$.
* Part (b) bounds the sum of the branch $\delta$-invariants by the number of gaps of the semigroup at infinity. The paper then tests local models against the allowed global sums.
* Theorem 2.2 excludes three sets of data. Proposition 4.1 places the first framework in one of them. Corollary 1.2 reports the resulting exclusion. This last step uses the local classification in the preprint. The chain condition alone would give no such conclusion.

This is a useful test for a proposed **nonconstructive** counterexample. A consistency check on intersection numbers leaves open the possibility that additional local conditions make the parameter space empty.

### A restricted class and a second pencil

[Adachi on the boundary, Definition 2.9](#adaboundary), fixes a class called *Orevkov maps*. The hypotheses include one dicritical component, a branch curve with one place at infinity and two characteristic pairs there, and a specified component $L_1$ of the resolved target boundary that is *unsplit*. Exactly one curve of the normalization lies over $L_1$. Theorem 1.2 gives the boundary shape and relations for this class. The two toric modifications of the target in Proposition 2.3 pick out the two branching vertices. On the source, the normalization is locally toric away from the closure of the branch curve. Lemma 5.10(a) controls the chain attached to the dicritical component over the affine target, allowing that chain to be empty. Corollary 1.3 reports $N\ge10$ under these hypotheses. The enumeration leading to it and the geometric input are distinct parts of the argument.

Two further preprints illustrate different uses of those data.

* [The elliptic obstruction, Theorem 1.1](#adaelliptic), concerns the numerical family $\mathfrak S(e)$ with $e>0$ and $e\equiv1\pmod 3$. A rational surface with an elliptic fibration leads to a normal form of a critical curve. The author reports formalization of the argument starting from the normal form. We take the passage from the geometry to that form as a separate mathematical assertion.
* [The pencil, Theorems 1.2–1.3](#adapencil), under the paper's additional numerical condition (1), constructs another polynomial $\rho$. On the smooth completion of a general fiber of $\rho$ both $P$ and $Q$ have their poles at a single common point. In positive genus a limit curve bounds the dimensions of spaces of functions with a pole there by counts in a numerical semigroup. This resembles the pole-space comparisons in [Q0035](../../cases/Q0035.md) and [Q0123](../../cases/Q0123.md). The auxiliary fiber and the component fibers of $F$ need not be the same.

Neither the one-dicritical condition nor the unsplit component has been established for every possible counterexample. We have checked the statements and indicated comparisons, without verifying the preprints' complete proofs or their formalizations.

## Geometric degree as a test of a method

The number $N$ can be small even for maps with very high polynomial degree. Lower bounds on $N$ test whether the proposed local data fit within a single finite cover. They do not impose an upper bound on the possible $N$ of a counterexample.

| Source | Method and scope |
| --- | --- |
| [Orevkov, Theorem 1.1](#orevthree) | Excludes two and three sheets. The Euler characteristic identity severely restricts the three-sheeted case. |
| [Domrina and Orevkov, Theorem 0.2](#domfirst), then [Domrina, theorem and Proposition 1.2](#domsecond) | For four sheets the first argument treats one dicritical component. The second reduces the remaining possibility to two specified components and uses the boundary trees. |
| [Żołądek, Theorem 6.12](../polynomials/newton.md#zol), [Sigray, thesis summary](#sigray) | The first uses Newton–Puiseux charts to obtain invertibility through five sheets. The second describes a decorated Eggers–Wall tree and another analysis through five sheets. |
| [Jaswal, Theorem 1.1 and Corollary 1.2](#jaswal) | The 2026 preprint reports $N\ge9$ for every plane counterexample. It analyzes poles on a general fiber and gives separate estimates for ramification and for the degree of an approximate root. We have not independently checked the enumeration or all its exclusions. |

For the last line, an important intermediate statement is Proposition 6.2 of the preprint. In the normalization of that paper take $\deg f/\deg g=\alpha/\beta$ in lowest terms, $2\le\alpha<\beta$, and let $H$ be the polynomial part of $f^{1/\alpha}$ in the specified expansion. Under separation condition (6.1) **at every pole vertex**, $H$ is finite wherever $g$ is finite on the completed general fiber of $f$. A pole of $g$ of order $o$ allows at most a pole of order $o/\beta$ for $H$. Summing gives $\deg H|_{\text{fiber}}\le N/\beta$. The separation hypothesis is exactly what must be rechecked before using this estimate on another tree. Even a bound of two would only produce a map of a curve. Extending it to a finite double cover of affine surfaces is the separate obstruction in the [intermediate-field argument](../finite-maps/covers.md#the-argument-for-the-intermediate-field).

## Sources

### Jelonek

Zbigniew Jelonek. [The set of points at which a polynomial map is not proper](https://doi.org/10.4064/ap-58-3-259-266). Annales Polonici Mathematici 58 (1993), 259–266, Propositions 6–7, 11 and 14, Lemma 13, Theorem 15 and Corollary 16, especially pp. 261–264.

### JeLason

Zbigniew Jelonek and Michał Lasoń. [Quantitative properties of the non-properness set of a polynomial map](https://arxiv.org/abs/1411.5011v2). Version 2 of 2019, Definitions 2.1–2.2 and Theorem 3.2, pp. 4–5 for the statement and proof.

### Chau04

Nguyen Van Chau. [Note on the Jacobian condition and the non-proper value set](https://doi.org/10.4064/ap84-3-2). Annales Polonici Mathematici 84 (2004), Theorem 1 and Corollaries 1–2, pp. 203–204, §2, (7) and Lemma 1, pp. 205–206, and the end of §5 on p. 209. See the separate coefficient check above.

### Chau03

Nguyen Van Chau. [Two remarks on non-zero constant Jacobian polynomial maps of C²](https://doi.org/10.4064/ap82-1-4). Annales Polonici Mathematici 82 (2003), Theorems 1–2 and Corollary 3, pp. 39–40, convention on tangency below Theorem 1, §§3–4.

### Vitushkin

Nguyen Van Chau. [A Remark on Vitushkin's Covering](https://math.ac.vn/uploads/files/9901109.pdf). Acta Mathematica Vietnamica 24 (1999), 109–115, introduction and Theorem 1.1 on p. 109. The historical discussion there is a secondary account of the covering.

### Chau07

Nguyen Van Chau. [A note on singularity and non-proper value set of polynomial maps of C²](https://math.ac.vn/uploads/files/0702287.pdf). Acta Mathematica Vietnamica 32 (2007), 287–294, Theorems 1.1–1.2 and the application to a line, pp. 288–289.

### JelWithdraw

Zbigniew Jelonek. [A note on the Jacobian Conjecture](https://arxiv.org/abs/2011.03472v6). Withdrawal on 8 September 2021. The author's comment identifies an error in §2 of versions 4–5 and distinguishes versions 1–3. Used for version history only.

### OrevThree

S. Yu. Orevkov. [On three-sheeted polynomial mappings of C²](https://www.mathnet.ru/eng/im1571). Russian original of 1986, English translation in Mathematics of the USSR-Izvestiya 29 (1987), 587–596. [Author's English text](https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf), Theorem 1.1, Lemma 4.2, equation (4) and Corollary 4.3 on PDF pp. 1 and 7. [English translation DOI](https://doi.org/10.1070/im1987v029n03abeh000984).

### OrevExample

S. Yu. Orevkov. [An example in connection with the Jacobian conjecture](https://www.math.univ-toulouse.fr/~orevkov/jc-example.pdf). Mathematical Notes 47 (1990), 82–88, Proposition 0.1 and the discussion on pp. 82–83. Read with the correction.

### OrevLetter

S. Yu. Orevkov. [Letter to the editor](https://www.mathnet.ru/eng/mzm2996). Matematicheskie Zametki 49 (1991), no. 6, 148. Russian [correction](https://www.math.univ-toulouse.fr/~orevkov/mzm2996.pdf) to the diagram, contraction count and other details of the 1990 example. [English translation](https://doi.org/10.1007/bf01156597), Mathematical Notes 49 (1991), 659.

### OrevInf

S. Yu. Orevkov. [Counterexamples to the “Jacobian Conjecture at Infinity”](https://www.mathnet.ru/eng/tm244). Proceedings of the Steklov Institute of Mathematics 235 (2001), 173–201. [Author's English text](https://www.math.univ-toulouse.fr/~orevkov/jci-e.pdf), Definition 0.1 and Propositions 0.2 and 4.1, PDF pp. 1–2 and 21. For branch and fan determinants see Proclaim 1.3(c) and Proposition 1.5(d), pp. 5–6.

### DomChain

A. V. Domrina. [A Restriction on the Combinatorial Structure of Counterexamples to the Jacobian Conjecture at Infinity](https://www.mathnet.ru/eng/tm83). Trudy Matematicheskogo Instituta imeni V. A. Steklova 253 (2006), 61–66, Russian original, §1, property 2 and theorem on p. 62, proof in §3. [English translation](https://doi.org/10.1134/s0081543806020052), Proceedings of the Steklov Institute of Mathematics 253 (2006), 51–56.

### Frameworks

Alexander Borisov. [Frameworks for two-dimensional Keller maps](https://doi.org/10.37236/9210). Electronic Journal of Combinatorics 27 (2020), no. 3, P3.54, introduction, §§2–3 and Remark 3 on p. 13.

### AdaLocal

Ryosuke Adachi. [Local models of Orevkov maps over the singular points of the branch curve](https://hexagonmath.org/2612.01330v1). Hexagon preprint v1, posted 12 December 2026. Corollary 1.2, Definition 2.1, Theorem 2.2, Proposition 4.1 and Lemma 5.1, pp. 3, 5–6 and 8–10. The [disclosure](../../guides/README.md#preprint-disclosures) lists a mix of human and AI writing and human understanding of some parts.

### AdaBoundary

Ryosuke Adachi. [Orevkov maps: the boundary of a possible counterexample to the plane Jacobian conjecture](https://hexagonmath.org/2612.00809v3). Hexagon preprint v3, posted 8 December 2026. Theorem 1.2 and Corollary 1.3, p. 3, Proposition 2.3, pp. 7–8, Definition 2.9, pp. 10–11, and Lemma 5.10(a), p. 29. The definition and degree bound also occur in [version 2](https://hexagonmath.org/pdf/2612.00809v2) with the same labels. The [disclosure](../../guides/README.md#preprint-disclosures) lists a mix of human and AI writing and human understanding of some parts.

### AdaElliptic

Ryosuke Adachi. [An elliptic obstruction for Orevkov maps with the data 𝔖(e), e ≡ 1 (mod 3)](https://hexagonmath.org/2612.01005v1). Hexagon preprint v1, posted 10 December 2026. Abstract and Theorem 1.1, pp. 1–2, Definition 4.1, p. 19, Proposition 5.2 and Lemma 5.4, pp. 22–23, Lemma 5.6 and Proposition 5.7, pp. 25–26. For the [prescribed Jacobian](../elliptic/weights.md), also Proposition 3.7, p. 15, Theorem 4.3, p. 20, §5.2, p. 24, (5.5) and (6.1), pp. 25–27, Lemma 6.4, Propositions 6.5–6.9 and Theorem 6.10, pp. 28–31, and the question in §7(a), p. 32. For [the obstruction from three sections](../elliptic/four.md#an-application-with-three-sections), Definitions 2.10, 3.1, 3.5 and 3.6 on pp. 8, 11, 14–15 and Proposition 3.7 on p. 15. The division between geometry and formalization follows the abstract and Appendix A. The [disclosure](../../guides/README.md#preprint-disclosures) lists a mix of human and AI writing and human understanding of some parts.

### AdaPencil

Ryosuke Adachi. [A pencil at infinity for Orevkov maps](https://hexagonmath.org/2612.01169v1). Hexagon preprint v1, posted 11 December 2026. Theorems 1.2–1.3, condition (1) and the semigroup bound, pp. 3–4. The [disclosure](../../guides/README.md#preprint-disclosures) lists a mix of human and AI writing and human understanding of some parts.

### DomFirst

A. V. Domrina and S. Yu. Orevkov. [On four-sheeted polynomial mappings of C². I. The case of an irreducible ramification curve](https://www.mathnet.ru/eng/mzm1464). Mathematical Notes 64 (1998), 732–744. Theorem 0.2 and proof outline in the [English author copy](https://www.math.univ-toulouse.fr/~orevkov/do.pdf), §0. [English translation DOI](https://doi.org/10.1007/bf02313031).

### DomSecond

A. V. Domrina. [On four-sheeted polynomial mappings of C². II. The general case](https://www.mathnet.ru/eng/im273). Izvestiya Mathematics 64 (2000), 1–33, theorem in the introduction and Proposition 1.2, pp. 1–2. [English translation DOI](https://doi.org/10.1070/im2000v064n01abeh000273).

### Sigray

István Sigray. [Jacobian trees and their applications](https://teo.elte.hu/minosites/tezis2008/sigray_i.pdf). Eötvös Loránd University, 2008, Hungarian thesis summary, p. 5, description of Chapters 8–9. The full thesis was not used to verify a proof.

### Jaswal

Manvir Jaswal. [Plane Keller maps of geometric degree six, seven and eight](https://hexagonmath.org/2612.01596v1). Hexagon preprint v1, posted 13 December 2026. Theorem 1.1, Corollary 1.2, §§2–6, in particular Lemma 6.1, Proposition 6.2 and Corollary 6.3, pp. 18–19, and Proposition 7.2, p. 21. The [disclosure](../../guides/README.md#preprint-disclosures) lists primarily AI-generated text and human understanding of no parts.
