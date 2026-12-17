# Tensor geometry and the information lost by a contraction

[Survey](../../README.md) · [Inversion and tensors](../README.md#inversion-and-tensors) · [Notation](../../guides/README.md) · [Sources](#sources)

At a good prime the rank of a character matrix counts the distinct outputs of the reduced map. A collision lowers the rank, but increasing the precision leaves the fraction of missing outputs unchanged. Combining losses at different primes by a height bound requires [one common object](#what-must-be-common-to-the-primes). A separate construction problem asks when a two-vector satisfying a linear equation is the wedge of just two polynomials.

This chapter distinguishes the asymptotic spectrum, a recent family of geometric functionals, and ordinary linear algebra. It gives one conditional application in full. For direct contractions in the formal inverse see [trees](inversion.md). For tests on the matrix of an individual pair of points see [collisions](../finite-maps/collisions.md).

## From linear maps to distances

Fix $k\ge2$ sites. A tensor in $V_1\otimes\cdots\otimes V_k$ restricts to another if linear maps at the individual sites take the first tensor to the second. Multiply tensors by taking tensor products and grouping corresponding sites. A direct sum places the summands in separate blocks **at every site**. A spectral point $\Phi$ preserves these products and sums, takes values in the nonnegative reals, has $\Phi(0)=0$ and $\Phi(1)=1$, and cannot increase under restriction. For example, view one factor against all the others as a matrix. Its rank has all these properties. [Christandl, Vrana and Zuiddam](#cvz) explain the relation of such tests to asymptotic rank and subrank.

A wire of dimension $q$ between two sites shares one index. Several independent wires give a product. Contracting them with tensors prescribed at the sites amounts to applying local linear maps. More generally, a label shared among the sites of a set $I$ gives

$$
\Delta_I(q)=\sum_{i=1}^q\bigotimes_{s\in I}e_i .
$$

In [the manuscript on Euclidean geometry and the asymptotic spectrum](#oa379a) the factors are assigned locations in a real Hilbert space. All factors at one location may be processed together. For a finite set $S$ of positive diameter the manuscript asserts the existence of

$$
H(T)=w(S)\log_2\Phi_S(T),\qquad
H(\Delta_I(q))=w(I)\log_2 q
\quad(\varnothing\ne I\subseteq S).
$$

Here $w$ is the normalized mean width. In the auxiliary plane it is half the perimeter of the convex hull, with the length of a segment and zero for a point. Enlarging $S$ and inserting trivial factors preserves $H$. Thus one geometric assignment must work for all the tensors being compared. The plane of **index locations** has no prescribed relation to the source of a Keller map. For three noncollinear sites a shared bit costs half the perimeter, while three independent bits on the edges cost the whole perimeter.

We call $H$ a *price* following the manuscript. Prices add on products and do not increase under local linear maps. A sum in the same spaces is a restriction of a direct sum by adding blocks at each site. Hence

$$
H\left(\sum_{i=1}^m T_i\right)
\le \max_i H(T_i)+w(S)\log_2 m .
\qquad\text{(2159)}
$$

We put $H(0)=-\infty$. The sum bound entails a cost for remembering which term was used. It is small per copy for a polynomial number of terms in a tensor power.

A [pair of explicit cubic constructions](shuffling.md#the-price-of-a-multiplication-misses-a-sign) illustrates the distinction between local prices and actual cancellation. Changing the sign of one output block preserves all prices at the vertices and the exact nilpotency index. At the top inverse degree of one system every tree in the other system vanishes.

### A guide to the comparison arguments

For a Keller map the factors might index points, coefficients or primes. A comparison must use the same placement of those indices in every summand and still distinguish a collision after contraction. The following [manuscripts](#oaset) illustrate parts of this requirement. No proposed solution to another problem is used as a premise.

* **Which operations are allowed?** The [matrix multiplication argument](#oa107a) uses the tensor restriction order. The [Fourier circuit argument](#oa130b) obtains a cost functional by separation and compactness under a hypothesis excluding simultaneous savings on matrices. A plane application would have to identify the permitted operations on the coefficient or character matrices.
* **Can one use the same locations for all terms?** The [comparison of paths, trees and grids](#oa379b) places the ends of a cut edge at opposite vectors. The [circuit lower bound](#oa379c) treats summands with different cuts in a common placement and charges for the choice of summand. A placement chosen separately for each collision would need a similar justification.
* **What survives projection?** The [Fourier transform comparison](#oa379d) relates rank and support at four sites. The [tape model](#oa379e) compares independent bits with available wires under a weak exponential time hypothesis. In the [matrix product comparison](#oa379f) the three edges are measured against the label of a decomposition term. The Euclidean triangle alone gives a ratio of two. The stronger argument also uses compression and duplicate detection. The [sunflower argument](#oa379g) accounts for spurious matches between separately chosen words and a shared word. The same issue arises when equal character rows are used to detect actual coincidences of outputs.
* **How exact is a contraction?** The [square-grid construction](#oa265b) uses approximation in trace norm. A [Boolean network](#oa378a) is contracted over a truncated polynomial ring. An exact vanishing argument in characteristic zero would have to control the approximation error or justify lifting beyond the truncation.

## A rectangle of character values

Here and through the local counting test, $\log$ has base two and $\ln$ is natural. Work over $\mathbb C$. Place $A,A'$ on the left and $B,B'$ on the right of a rectangle of width $W>0$ and height $L\ge0$, with $A,B$ on top. Write $D=\sqrt{L^2+W^2}$. Given a nonzero matrix $M$ put

$$
\begin{aligned}
T(M)&=\sum_{i,j}M_{ij}\thinspace e_i^A\otimes e_i^{A'}
\otimes e_j^B\otimes e_j^{B'},\\
P(M)&=H(T(M)).
\end{aligned}
$$

At height zero the matrix between the two remaining sites has rank $\mathop{\mathrm{rank}}\nolimits M$. The price is $W\log\mathop{\mathrm{rank}}\nolimits M$, since a matrix of rank $r$ and $\Delta_{\lbrace A,B\rbrace}(r)$ restrict to each other. Collapsing the **width** instead gives a diagonal matrix and price $L\log|\mathop{\mathrm{supp}}\nolimits M|$ when $L>0$. These rank calculations are elementary.

**Inputs to the conditional result.** Assume the geometric rules above, with one compatible price on the whole plane. In addition assume [379d, Price on a rectangle](#oa379d) for the full complex character table $C_G=(\chi(g))_{g\in G,\chi\in\widehat G}$ of every finite abelian group, written additively.

$$
P(C_G)=(L+D)\log |G|.
\qquad\text{(2160)}
$$

For comparison, a permutation matrix of size $N$ uses a single label at the four corners, of price $(L+W)\log N$. A permutation of the **rows of a character table** still has the full character table price.

### An estimate for repeated rows

**[Q0119](../../cases/Q0119.md), Theorem 807, conditional on the two inputs.** Take $|X|=|G|=N$ and any function $f\colon X\to G$. Put

$$
\begin{aligned}
M_f&=(\chi(f(x)))_{x,\chi},&
Y&=f(X),& R&=|Y|,\\
s_y&=|f^{-1}(y)|,& a&=(L+D)/2,& \theta&=L/a .
\end{aligned}
$$

Define the loss $\delta(f)=(L+D)\log N-P(M_f)$. Then

$$
\begin{aligned}
\frac{D-L}{2}\log\frac NR
&\le a\log\frac{N}{\sum_{y\in Y}s_y^\theta}\\
&\le \delta(f)\le (L+W)\log\frac NR .
\end{aligned}
\qquad\text{(2161)}
$$

In particular, equality with the full table price detects bijectivity. For $Y$ a coset of a subgroup and all multiplicities equal,

$$
\delta(f)=(D-L)\log(N/R).
\qquad\text{(2162)}
$$

**Proof.** Take $n$ copies, identifying the product with the matrix for $f^n\colon X^n\to G^n$ acting coordinatewise. Partition words in $Y^n$ by the counts $n_y$ of their letters. For one such class write $r$ for the number of words and $s=\prod_y s_y^{n_y}$ for the number of input rows per word. Keep the rows of this class and set all others to zero. The resulting price is at most

$$
L\log s+a\log r+an\log N .
\qquad\text{(2163)}
$$

Indeed, share the word among $A,A'$ and the center $O$, and its preimage number between $A,A'$ alone. Share the column character among $B,B',O$. Each of the two triangles has half perimeter $a$. At $O$ apply the linear functional sending each word and character basis pair to the corresponding character value. The two left sites send the word and preimage number to the prescribed row basis vector. The numbering is independent of the column. The operations also work when $L=0$, since duplicating a basis label at a single site is a local linear map on the basis.

The multinomial expansion gives $rs^\theta\le(\sum_y s_y^\theta)^n$. There are at most $(n+1)^R$ classes. By (2159),

$$
\begin{aligned}
nP(M_f)\le {}& an\log N+an\log\left(\sum_y s_y^\theta\right)\\
&+(L+W)R\log(n+1).
\end{aligned}
$$

Divide by $n$ with $f,L,W$ fixed and let $n$ tend to infinity. This proves the middle inequality in (2161). The first follows from $\sum_y s_y^\theta\le R^{1-\theta}N^\theta$ for $0\le\theta<1$, counting only positive multiplicities at $\theta=0$.

For the reverse bound, select one row per word. If $k$ translates of $Y^n$ cover $G^n$, assign each element to the first translate containing it. The row assignment is again independent of the column. In each copy keep the assigned rows, relabel them on the left, and multiply one column leg by the character of the translating element. Adding these tensors gives the full table. Thus

$$
nP(C_G)\le nP(M_f)+(L+W)\log k .
$$

Take $k=\lceil(N/R)^n(n\ln N+1)\rceil$. For independent uniform translates the expected number of uncovered elements is $N^n(1-(R/N)^n)^k<1$. This suffices after division by $n$ and passage to the limit. Compare [Bollobás, Janson and Riordan](#bjr) for a covering bound using the harmonic sum up to the size of the translated set.

Finally translate a coset to its subgroup $U$. Restriction from $\widehat G$ onto $\widehat U$ is surjective. To extend over one more generator $v$, take the least positive $m$ with $mv$ in the current group. Given a character $\chi$ there, assign to $v$ a root of $z^m=\chi(mv)$. This defines a consistent extension. Every character of $U$ thus occurs $N/R$ times by the kernel size. With equally many copies of each row, reordering gives $T(C_U)$ times two independent labels of size $N/R$, one shared on each vertical side. The price is $(L+D)\log R+2L\log(N/R)$, proving (2162).

### What survives higher precision

**[Q0119](../../cases/Q0119.md), Proposition 808.** Let $\mathcal O$ be a discrete valuation ring with uniformizer $\pi$ and residue field of size $q$. Let $F$ be a polynomial pair over $\mathcal O$ with invertible derivative at every residue point. For $m\ge1$ let $f_m$ be the induced map on $G_m=(\mathcal O/\pi^m)^2$ and use subscripts $m$ for the counts above. Without a price hypothesis,

$$
s_{m,y}=s_{1,\bar y},\qquad
\frac{R_m}{N_m}=\frac{R_1}{N_1},\qquad
\mathop{\mathrm{rank}}\nolimits_{\mathbb C} M_{f_m}=R_m .
\qquad\text{(2164)}
$$

Indeed, any lift $z$ of an input modulo $\pi^m$ can be corrected by $\pi^m v$. The change in output modulo $\pi^{m+1}$ is $\pi^m DF(z)v$. There is exactly one choice of the residue vector $v$ for a prescribed next digit. Each residue output lifts in $q^{2(m-1)}$ ways. This multiplies both $R_1$ and $\sum_{y\in Y_1}s_{1,y}^{\theta}$ by the same factor. Distinct rows of the full character table are orthogonal, since multiplying the character index by a character separating the two elements preserves the sum and multiplies the inner product by a scalar different from one.

Consequently both bounds on the price loss in (2161) are independent of precision. This argument alone does not compute the loss. For $F=(x-x^p,y)$ over $\mathbb F_p[[\pi]]$ the image modulo $\pi$ is $\lbrace0\rbrace\times\mathbb F_p$. Its inverse image under reduction is the full image at each higher precision. Each attained value has $p$ preimages. By (2162) the loss is $(D-L)\log p$ at all precisions. The same counts apply over $\mathbb Z_p$ where the determinant is a unit at every input but is a nonconstant polynomial.

A complex counterexample would have a [collision](../foundations/scope.md). Normalize two such inputs to $(0,0),(1,0)$ and the determinant to one. The coefficient equations have a solution over a number field by the weak Nullstellensatz. To keep the degrees, impose $ct=1$ for a selected nonzero leading coefficient of each component using separate variables $t$. At every finite place where the new coefficients are integral, the two points remain distinct with equal outputs. This includes all but finitely many places. This forces a positive conditional loss, yet the groups, tensor sizes and character tables vary with the place. There is no sum over primes in (2161).

## What must be common to the primes?

Compare [Salberger, Lemma 1.11 and the proof of Theorem 1.2](#salberger). For primitive integral tuples on a projective hypersurface one chooses monomials $F_j$ and forms the matrix $(F_j(\xi_l))_{j,l}$. At many primes of geometrically integral reduction the argument collects divisors of **its one determinant**. A size estimate for that integer can then force it to vanish. The choice of forms also prevents a nontrivial relation among them from being a multiple of the hypersurface equation. The character tables above supply no such fixed integer.

Three arithmetic comparisons impose different requirements on a single tensor. In particular, their bounds do not permit choosing a new matrix for each prime.

**A decomposition with two errors.** In [the arithmetic tensor geometry manuscript](#oa382a) let $Y$ be a product of shared labels on subsets of a finite planar set $S$. Write $Y=Z+G+E$ in the same array, where $Z$ has entries in $2^{-b}\mathbb Z$, $G$ in $2^q\mathbb Z$, $b\ge0$ and $q\ge1$ are integers. Here $Y$ denotes a tensor, independently of the preceding image set. Put

$$
\alpha=\log_2(1+3\Vert E\Vert_F/\Vert Y\Vert_F),\qquad
\beta=\frac{b}{b+q}.
$$

Let $\mathcal P$ be the pointwise supremum over compatible ordinary complex spectral functionals with the prescribed value on every shared label in the plane. They agree on $Y$. For $\alpha+\beta<1$ the manuscript asserts

$$
\begin{aligned}
&(1-\alpha-\beta)(\mathcal P(Y)-\mathcal P(Z))\\
&\qquad\le(\alpha+\beta)\mathop{\mathrm{diam}}\nolimits(S)\log_2 D_Y
+w(S)\log_2 3 .
\end{aligned}
$$

$D_Y$ counts **all** entries, including zeros. Even an error tending to zero can matter after multiplication by $\log_2 D_Y$. The argument uses amplification in powers and a trace with different sizes at the conjugates.

**A fixed field.** In [the comparison with Hodge filtrations](#oa382b) fix a totally imaginary number field $K$ and use natural logarithms. For a place $v$ above $v_0$ put $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$. The comparison asserts the existence of a geometric $H$ and, for each scale $\lambda>0$, distributions of local functionals $P_v$ with

$$
\sum_v n_v\big(\mathbb E P_v(T)-H(T)\big)\ge0
$$

for every nonzero placed tensor $T$ over $K$. Local monotonicity uses maps of operator norm at most one. Archimedean and finite places have different rules for direct sums.

**Simultaneous scales.** In [the simultaneous adelic comparison](#oa385c) the claimed comparison over $\overline{\mathbb Q}$ uses one $H$ and a probability law per prime on a place above the prime and a local functional $P_1$. For placements $\mathbf x$ use $P_\lambda(T;\mathbf x)=\lambda P_1(T;\mathbf x/\lambda)$. For all nonzero tensors with algebraic integer entries and all $\lambda>0$,

$$
\begin{aligned}
0&\le H(T)-P_\lambda(T),\\
\sum_p\mathbb E_{\lambda,p}\big[H(T)-P_\lambda(T)\big]
&\le\lambda h_\infty(T).
\end{aligned}
$$

The height on the right averages the logarithm of the Frobenius norm over the conjugates. A family $T_p$ would allow one inequality per member, each with its own height. Substitution of $T_p$ into the term indexed by $p$ in one inequality would need another argument. Even at a fixed prime the geometric difference (2161) and the difference $H-P_\lambda$ have different definitions.

### Where the extra input enters

* **Filtrations.** [The manuscript on monodromy and periods](#oa382c) uses a comparison adapted to representations, transversality and orbit bounds for periods. Finite permutation monodromy supplies only part of these data. [The argument on Schanuel’s conjecture](#oa382d) distinguishes the choice of a line from a nearby branch according to algebraicity at an endpoint. [The Mumford–Tate manuscript](#oa382e) treats a comparison of filtrations and [the odd zeta values manuscript](#oa382f) identifies groups at each finite weight. [The Leopoldt and Gross–Kuz’min manuscript](#oa382g) uses the two-error estimate, whereas [the p-adic Schanuel argument](#oa382h) uses adelic comparison.
* **Local recovery.** [The argument on the abc conjecture](#oa383a) fixes a functional across scales. In [the manuscript on Vojta’s conjecture](#oa383b) adding the target to auxiliary information costs little when the target can already be read locally, yet a decoding in the other direction forces a cost. [The mixed Shimura comparison](#oa383c) takes a field containing $i$. The selection in [the Dedekind zeta function argument](#oa384a) requires prime intervals with a simultaneous excess at many dilations to construct a single tensor.
* **Heights and powers.** [The height comparison on the projective line](#oa385d) imposes stability conditions on marked points with flags and weights on the projective line. [The Beal manuscript](#oa385a) uses covers of degrees six and twelve to turn divisibilities into proximity to six targets. The loss at order three requires additional arguments. In [the analysis of powerful progressions](#oa385b) the choice of a frequency band affects the sign of the comparison between local gain and height.

One specific distinction in [the sections on joint capacity and polynomial window increments](#oa385c) bears on injectivity. Several linear readings on common variables admit a bound involving valuations of minors. Equality has hypotheses on independent residue labels and their field sizes relative to the band of radii. For a **single** polynomial with a fixed finite set of possible exponents on independent fresh ring variables in the specified rescaled limit, the zero-floor window $f$ in the integral is replaced by

$$
(f-\beta/r)_+,\qquad
\beta=\min_{\nu\ne0}\lim_b b\thinspace\mathop{\mathrm{val}}\nolimits(c_{\nu,b}),
$$

where $c_{\nu,b}$ are the coefficient sequences, $r$ the radial parameter and $t_+=\max(t,0)$. Both $x$ and $x^m$ with $m>1$ have $\beta=0$. This single reading loses a distinction crucial to inversion. The formula concerns a limit system and gives no corresponding count of fibers over a fixed finite field.

## When a tensor must be simple

In [the manuscript on secret key distillation](#oa272a) quadratic monomials and exterior products encode a rank condition. In the indicated construction a product vector in the image would force twenty directions to be covered by two quadrics, each containing at most nine of them. A related question about the *shape* of a solution arises for Keller pairs. Here is the elementary test from [Q0119](../../cases/Q0119.md).

Fix $d\ge1$, $a=(0,0)$ and $b=(1,0)$. Take $V_d$ to consist of polynomials of degree at most $d$ with equal values at $a,b$, modulo constants. Alternation gives a linear map

$$
B_d\colon \bigwedge^2 V_d\longrightarrow \mathbb C[x,y]_{\le 2d-2},
\qquad p\wedge q\longmapsto J(p,q).
$$

A Keller pair of degree at most $d$ sending $a$ and $b$ to the same value exists precisely when $B_d^{-1}(1)$ contains a decomposable element. Indeed, divide the first component by the constant Jacobian determinant to normalize it to one. Conversely, choose representatives for the two factors. Their values agree at $a,b$ and their Jacobian is one. For $d\ge3$ put $f=x(x-1)$, $k=xf$, $g=(6x-1)y$. Then

$$
B_d(f\wedge g-4k\wedge y)=f'(6x-1)-4k'=1 .
\qquad\text{(2158)}
$$

The four vectors are independent modulo constants. The square of this two-vector under the exterior product is $-8 f\wedge g\wedge k\wedge y\ne0$, so it has rank four. Solvability of the linear system alone is automatic in this range. Also $f\wedge k$ is a nonzero decomposable element of the **kernel**, which matters for attempts to project a Grassmannian. Even a certificate that this fiber misses the simple vectors would need [coefficients of growing degree](../foundations/existence.md#degree-needed-to-prove-emptiness).

### Three further tests in the plane

The following comparisons use ordinary algebra. None uses the existence of the prices hypothesized above.

* **Keep the two ends of a product.** [Q0121](../../cases/Q0121.md) represents successive digit operations by linear maps. An entry between prescribed endpoints can distinguish two operators whose difference belongs to a square-zero ideal of the operator algebra. Closing a product by a trace can erase it. Indeed, products in that ideal still square to zero and have zero trace. Separating the operators leaves the problem of a common nonzero functional respecting both multiplications.
* **Keep one matrix.** [Q0122](../../cases/Q0122.md) studies the elementary divisors for homogenized partial derivatives. Relations among minors of the same matrix survive a simultaneous basis change. Separately minimizing valuations in different lattices requires a proof that the minima can be realized together.
* **Keep one pair of functions.** [Q0123](../../cases/Q0123.md) asks for a volume form to be $du\wedge dv$ for two global regular functions. Finite-order agreement on charts can require growing degrees. On the proof side, its determinant bound concerns a single form compatible with multiplication on a finite normalization. [Q0124](../../cases/Q0124.md) examines what differentiating on the plane can change. Avoiding a finite list of divisors would still leave the total degree of the determinant uncontrolled.

## Sources

### CVZ

Matthias Christandl, Péter Vrana and Jeroen Zuiddam. [Universal points in the asymptotic spectrum of tensors](https://arxiv.org/abs/1709.07851v3). Preprint, v3, 2018, pp. 3–4 and 6–7, Theorem 1.1 and Example 1.4. The spectral theorem is background. Only the algebraic rules and the rank example are used.

### BJR

Béla Bollobás, Svante Janson and Oliver Riordan. [On covering by translates of a set](https://arxiv.org/abs/0910.3815v1). Preprint, v1, 2009, pp. 4–5, Theorem 3.1 and Corollary 3.2, especially (3.6). The [revision history](https://arxiv.org/abs/0910.3815v2) also lists v2 of 2010. The locators here refer to v1.

### Salberger

Per Salberger. [Counting rational points on projective varieties](https://doi.org/10.1112/plms.12508). Proceedings of the London Mathematical Society 126 (2023), 1092–1133. Lemma 1.11 and the proof of Theorem 1.2, pp. 1100–1102.

### OASet

OpenAI. [Manuscript list](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/CONTENTS.md) and [scope](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/README.md), snapshot of 752 manuscripts in 380 series checked on 16 December 2026. The suffix letters below follow list order within a series. These are selected passages from manuscripts. Their results have not been verified here in full. The authors distinguish finite Euclidean configurations from extension to a Hilbert space in [379](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/379.md#L15-L17). General tensor estimates lie outside the stated comparator scope in [382](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/382.md#L24). In [385](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md#L12-L14) they describe a different proof for Beal's conjecture and exclude the main results of the other three papers from the formalization. No build or axiom audit is asserted here.

### OA379a

OpenAI. [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026). Model-generated preprint, 2026-11-24. [Selected passages only](#oaset). The full result has not been checked here. [intro.tex, 12–59](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L12-L59), [intro.tex, 77–90](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L77-L90), [intro.tex, 166–202](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L166-L202), [prices.tex, 87–131](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L87-L131).

### OA379b

OpenAI. [Paths, trees and grids separate Valiant’s hierarchy](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026). Model-generated preprint, 2026-11-24. [Selected passages only](#oaset). The full result has not been checked here. [cuts.tex, 26–55](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/cuts.tex#L26-L55), [cuts.tex, 75–95](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/cuts.tex#L75-L95).

### OA379c

OpenAI. [Circuit lower bounds for Hamiltonian cycle and the permanent](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026). Model-generated preprint, 2026-11-24. [Selected passages only](#oaset). The full result has not been checked here. [comparison.tex, 100–139](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/comparison.tex#L100-L139).

### OA379d

OpenAI. [The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026). Model-generated preprint, 2026-11-24. [Selected passages only](#oaset). The full result has not been checked here. [geometry.tex, 3–19](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L3-L19), [geometry.tex, 82–98](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L82-L98), [geometry.tex, 153–177](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L153-L177), [geometry.tex, 386–394](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L386-L394).

### OA379e

OpenAI. [The logarithmic exponent of integer multiplication on tapes](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026). Model-generated preprint, 2026-11-24. [Selected passages only](#oaset). The full result has not been checked here. [intro.tex, 22–34](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/intro.tex#L22-L34), [intro.tex, 176–196](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/intro.tex#L176-L196).

### OA379f

OpenAI. [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026). Model-generated preprint, 2026-11-24. [Selected passages only](#oaset). The full result has not been checked here. [intro.tex, 95–130](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L95-L130), [intro.tex, 138–155](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L138-L155).

### OA379g

OpenAI. [An exponential bound for sunflowers](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/An-exponential-bound-for-sunflowers-November-24-2026). Model-generated preprint, 2026-11-24. [Selected passages only](#oaset). The full result has not been checked here. [intro.tex, 97–150](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/intro.tex#L97-L150).

### OA382a

OpenAI. [Arithmetic tensor geometry](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 234–268](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268), [main.tex, 343–390](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L343-L390), [main.tex, 170–190](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L170-L190).

### OA382b

OpenAI. [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 386–414](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L414), [main.tex, 476–502](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L476-L502), [main.tex, 13781–13810](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L13781-L13810), [main.tex, 326–350](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L326-L350).

### OA382c

OpenAI. [Monodromy and algebraic relations among periods](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 2582–2594](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2582-L2594), [main.tex, 2700–2715](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2700-L2715), [main.tex, 3210–3225](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3210-L3225).

### OA382d

OpenAI. [Schanuel’s conjecture](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 181–195](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L181-L195).

### OA382e

OpenAI. [The Mumford–Tate conjecture for abelian varieties](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 180–199](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L180-L199).

### OA382f

OpenAI. [Algebraic independence of odd zeta values](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 268–282](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L268-L282).

### OA382g

OpenAI. [The conjectures of Leopoldt and Gross–Kuz’min](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 877–892](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L877-L892).

### OA382h

OpenAI. [The p-adic Schanuel conjecture](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-p-adic-Schanuel-conjecture-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 4125–4140](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L4125-L4140), [main.tex, 6958–6972](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L6958-L6972).

### OA383a

OpenAI. [The abc conjecture](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-abc-conjecture-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 3497–3522](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L3497-L3522).

### OA383b

OpenAI. [Vojta’s conjecture and strong Bombieri–Lang](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 2145–2165](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2145-L2165).

### OA383c

OpenAI. [Effective Zilber–Pink for mixed Shimura varieties](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 8729–8752](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L8729-L8752).

### OA384a

OpenAI. [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026). Model-generated preprint, 2026-12-11. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 682–704](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L682-L704).

### OA385a

OpenAI. [Beal’s conjecture and primes of order three](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026). Model-generated preprint, 2026-12-14. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 149–166](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L149-L166), [main.tex, 270–315](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L270-L315), [main.tex, 402–455](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L402-L455).

### OA385b

OpenAI. [The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026). Model-generated preprint, 2026-12-14. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 508–555](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L508-L555).

### OA385c

OpenAI. [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026). Model-generated preprint, 2026-12-14. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 215–243](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L243), [main.tex, 482–501](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L482-L501), [main.tex, 8301–8333](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8301-L8333), [main.tex, 9823–9846](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9823-L9846), [main.tex, 192–214](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L192-L214).

### OA385d

OpenAI. [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026). Model-generated preprint, 2026-12-14. [Selected passages only](#oaset). The full result has not been checked here. [main.tex, 844–861](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L844-L861), [main.tex, 1580–1607](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1580-L1607).

### OA107a

OpenAI. [An Upper Bound of 9/4 for the Matrix Multiplication Exponent](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026). Model-generated preprint, 2026-10-02. [Selected passages only](#oaset). The full result has not been checked here. [paper.tex, 114–118](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L114-L118), [paper.tex, 154–199](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L154-L199).

### OA130b

OpenAI. [Finite tensor savings and exact Fourier circuits](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026). Model-generated preprint, 2026-09-25. [Selected passages only](#oaset). The full result has not been checked here. [01-introduction.tex, 180–209](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/01-introduction.tex#L180-L209).

### OA265b

OpenAI. [Polynomial PEPS approximation of gapped square-grid ground states](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026). Model-generated preprint, 2026-09-24. [Selected passages only](#oaset). The full result has not been checked here. [04-compression.tex, 145–161](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/04-compression.tex#L145-L161).

### OA378a

OpenAI. [The Exponential Time Hypothesis is False](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026). Model-generated preprint, 2026-10-25. [Selected passages only](#oaset). The full result has not been checked here. [quantitative-reduction.tex, 12–40](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex#L12-L40).

### OA272a

OpenAI. [Entanglement with zero distillable secret key in local dimension ten](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026). Model-generated preprint, 2026-09-27. [Selected passages only](#oaset). The full result has not been checked here. [geometry.tex, 1–38](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/build/source/sections/geometry.tex#L1-L38), [geometry.tex, 199–223](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/build/source/sections/geometry.tex#L199-L223).
