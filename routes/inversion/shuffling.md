# What subtree shuffles and local tensor prices can detect

[Survey](../../README.md) · [Inversion and tensors](../README.md#inversion-and-tensors) · [Notation](../../guides/README.md) · [Sources](#sources)

In the [tree formula](inversion.md#what-the-tree-weights-mean) for a formal inverse, three different objects can vanish. One tree can give zero, a sum over reorderings along a path can give zero, or the sum over **all** trees of a given size can give zero. A nilpotency identity gives the second. Only the last is needed for termination. An example below has identical local tensor prices for two systems of multiplications, yet at the same size one has a nonzero sum and the other has no surviving tree at all.

In this chapter $d\ge2$ is an arity, $p\ge1$ is a bound on an **ordinary** nilpotency index and $k$ counts internal vertices. The dimension of the vector space is allowed to vary. In particular, no restriction on the number of variables follows from the word *planar* in a tree enumeration. All coefficients have characteristic zero.

## A test with the quantifiers reversed

Fix $d$ and $p$. A full ordered tree has $d$ children at each internal vertex and $1+(d-1)k$ leaves. Mark a descending path with $p$ edges, starting anywhere. Permute the $(d-1)p$ subtrees hanging off the path at its first $p$ vertices, keeping the subtree at the last vertex fixed. The sum of the distinct resulting trees is a shuffle vector. In the space with ordered trees as basis, ask whether the vector of all ones belongs to the linear span of the shuffle vectors.

[Bisi and coauthors, Conjecture 1.3 and Lemma 3.3](inversion.md#bisi) explain the eventual test and the vanishing mechanism. Here is the useful converse in [van Rijn's reduction](#vanrijnsubtree). These conditions are equivalent.

1. The test succeeds for every $k$ beyond a threshold depending only on $d,p$.
2. For all homogeneous $H$ of degree $d$ with $(DH)^p=0$, the maps $I-H$ have polynomial inverses of degree bounded in terms of $d,p$ alone.
3. The same degree bound exists when restricted to triangular automorphisms of this form.

The third condition already detects any failure, even one caused by a map with a collision.

**Keeping the multiplicities.** Let $q$ forget child orders and $s$ send each unordered tree to the average of its distinct ordered forms. Then $sq$ fixes the total vector. It preserves the shuffle span as well. Number the hanging subtrees before shuffling. Summing over all assignments of these labels multiplies the shuffle sum by a positive integer, accounting for copies that agree. Choose independent uniform permutations of the children at each internal vertex of the fixed part and within each numbered subtree. Carry the latter choices along with each subtree. For fixed choices the new path and slots are fixed, and all assignments still give a multiple of a shuffle sum. For each fixed assignment the average over choices gives $sq$ since each orientation has equally many preimages. Interchanging the finite sums proves preservation. Thus it suffices to project by $q$, **counting** each unordered shape with the number of its ordered forms. A sum giving weight one to each shape tests another vector.

**The algebra of the test.** Unordered trees are a basis for the free algebra on $x$ with one symmetric $d$-linear product $\mu$, given by grafting. Write $L_a b=\mu(b,a,\ldots,a)$. Factor out all substitutions of the polarization of $L_a^p b=0$ in the repeated argument, and the ideal they generate. This is precisely the projected shuffle space. Polarization sums all assignments of the off-path arguments. Substituting for $b$ fixes the bottom. Multiplying by further factors puts the path below the root. Conversely choose child orders and slots for any such substitution in its enclosing tree to lift it to a shuffle up to a nonzero scalar.

Denote this graded quotient by $A_{d,p}$. Its weighted total $U_k$ is the coefficient in

$$
G=x+t\mu(G,\ldots,G)=\sum_{k\ge0}t^kU_k.
$$

For a polynomial map $H$, polarize to obtain $H(a)=\mu(a,\ldots,a)$. Then $DH(a)=dL_a$. Evaluating $x$ at any vector gives the corresponding coefficient of $(I-tH)^{-1}$, homogeneous of degree $1+(d-1)k$. This proves the first implication, since termination turns both formal inverse identities into polynomial identities. The second implies the third immediately.

If $U_k\ne0$, truncate the algebra above grade $k$. This retains $U_k$ in a finite-dimensional space. Take $H(a)=\mu(a,\ldots,a)$ on that space. Output grade $j$ uses only smaller grades, whose sum is $j-1$. Thus $I-H$ is triangular. Terms with more than $k$ vertices vanish on every input and evaluation at $x$ retains the term of degree $1+(d-1)k$. The exact inverse degree contradicts any proposed bound if failures occur arbitrarily late. This proves the converse. It also explains the difference between controlling every dimension separately and controlling one order $p$ uniformly.

## Fixed lengths in the cubic case

For $d=3$ some useful comparisons are as follows. Here the sign is chosen for $I-H$.

* If $(DH)^2=0$, Euler's formula gives $(DH)H=0$. The derivation in direction $H$ kills the components of $H$, so translation by $tH$ preserves $H$ by the Taylor formula. The inverse is $I+H$.
* If $(DH)^3=0$ and $DH$ is symmetric, [Wright, Theorem 3.2](#wrightcomb) gives degree at most $5$.
* Under the same cube-zero condition, suppose the rational function field kernel of $DH$ is spanned by constant vectors. [Yan and de Bondt, Theorem 5.3](#yanker) give the inverse $X+H(X+H(X))$. This includes cubes of linear forms and yields degree at most $9$. For that subclass see also [Adamus and coauthors, Theorem 3](#abch). The [independent-input identity](matrices.md#independent-inputs-and-a-common-flag) of length three also suffices for the bound $9$.
* For unrestricted homogeneous cubics the bound $9$ fails. The two examples below reach degrees $29$ at index three and $207$ at index four. At every length at least seventeen there is no dimension-independent bound.

### Verifying the sharp upper bound

[Van Rijn's cube-zero note](#vanrijncube) gives $29$ as a sharp bound. For the upper bound the required finite interval is particularly short. At $k=15,\ldots,28$ the desired inverse coefficients have degrees $31,33,\ldots,57$. At $k=29$ and beyond, each split $i+j=k$ into positive integers uses at least one index $\ge15$. By [Zhao's recurrence](inversion.md#zrec) for the polynomial maps $N_i$, induction gives

$$
(k-1)N_k=\sum_{i+j=k}(DN_i)N_j=0 .
$$

This argument requires vanishing as polynomials in the input. A single value of $N_i$ would leave its derivative uncontrolled. Universal membership supplies exactly the required identities.

The note gives a rational computation for $U_{15},\ldots,U_{18}$ and full rank of relation matrices in grades $19,\ldots,28$ modulo $1\thinspace000\thinspace000\thinspace009$. Each column at grade $k$ is an unordered triple of basis elements of lower grades adding to $k-1$. Each root relation is the symmetrization of six arguments along a path, with the bottom argument fixed. Lower relations are already imposed in the factors. The full-rank step needs both a valid reduction of the lower products at the prime and a nonzero minor exhausting the columns. A single target lying in the span after reduction would not prove rational membership. Here is a [reproduction using only data from the note](../../tools/check_shuffle.py). It also proves that the first successful grade is exactly $15$.

1. Start with the single leaf of grade zero and index zero. For a grade $k$ enumerate nondecreasing **grade triples** of sum $k-1$ in lexicographic order. Within each triple take nondecreasing basis indices lexicographically. Number the resulting columns consecutively, continuing from the preceding grade. Sorting just on index triples gives a different order starting at grade fifteen.
2. Through grade eighteen the data supply proposed rational relations with one distinct pivot each and other terms in free columns. Check all denominators at the proof prime. Regenerate **every** root relation from a bottom and six off-path basis elements of total grade $k-3$. Choosing two labelled positions for each successive level counts the polarization divided by $2^3$. Each resulting row must reduce to zero over the rationals. Its coordinates in the pivot columns are its coefficients in the proposed basis. Verify that these coordinates span all pivot columns modulo the prime. A nonzero minor now proves spanning over the rationals too. These two inclusions justify the same multiplication tables over both fields, by induction from lower grades.
3. Compute $U_k$ over the rationals by weighting each unordered product by its number of orders, namely $1$, $3$ or $6$. At grades $15,16,17,18$ the quotient dimensions are $16,13,9,2$. The weighted vector is zero in **each**. It was nonzero at every earlier grade.
4. At grades $19$ through $28$ check the supplied choices of substitutions and regenerate the rows at the same prime. Every skipped lower product of grade at least $19$ belongs to a piece already proved zero. All columns are pivots, including all $37\thinspace406$ at grade $28$. Equivalently, in the original free integral tree space the ideal of relations spans the whole grade modulo the prime. Polarizations have integral coefficients and the same substitutions generate the ideal after reduction. A full-rank minor of integral relations therefore gives the same conclusion over the rationals.

Thus the finite gap used above is present. The computation does not require whole graded pieces to vanish at grades $15$ through $18$. It makes no assertion about the vanishing of all mixed-input trees.

### Two witnesses with positive weights

Use the data in [48 variables](#vanrijnsmall) and [58 variables](#vanrijnhigh), numbered from zero. In each file the output of a monomial has larger index than each input. The positive integer weight of that output is the sum of the three input weights. In the first file convert grades to weights by $w_i=2g_i+1$. In each case $x_0$ is the unique variable of weight one and the last coordinate has the unique largest weight $D$.

This makes $I-H$ triangular and its inverse weight preserving by successive substitution, so the ordinary inverse degree is at most $D$. To see whether the top term survives, set the target to $s e_0$. The inverse coordinates equal $v_i s^{w_i}$ where

$$
v_0=1,\qquad v_i=H_i(v_0,\ldots,v_{i-1})\quad(i>0).
$$

With $c=8803690708443294969/95329784685296$, the two computations give

| Variables | Cubic monomials | First zero power of $DH$ | $D$ | Last coefficient |
| ---: | ---: | ---: | ---: | ---: |
| 48 | 1,213 | 3 | 29 | $c$ |
| 58 | 1,248 | 4 | 207 | $-2c^7$ |

The [independent computation](../../tools/check_trees.py) checks the weights, triangularity and both coefficients over the rationals. It forms the Jacobian and multiplies polynomial matrices, verifying the first zero power in each row of the table. For example, in the second case $((DH)^3) _ {48,0}$ has coefficient $36$ on $x _ 0^2 x _ 2^3 x _ {10}$. This proves a lower bound at index four. It supplies no uniform upper bound there.

### A collision and a family of automorphisms

Take the [eighteen-variable companion](matrices.md#a-collision-that-survives-the-cubic-reduction), written $I+H$. For the convention in [van Rijn's (S1)–(S3)](#vanrijnindex) put $H'=S^{-1}H S$ where $S$ halves coordinate eleven in one-based numbering. Leave all other coordinates unchanged. The [reconstruction](../../tools/check_cubic.py) from the twelve-variable formulas gives a cubic perturbation with $45$ terms. The polynomial matrix $M=DH'$ satisfies

$$
M^{17}=0,\qquad (M^{16})_{4,18}
=288x_1^{10}x_2^4x_3^3 w^{15}.
$$

We checked all entries by exact multiplication. At power sixteen there are five nonzero entries containing ten monomials in total. The [data comparison](../../tools/check_trees.py) also checks all terms, the two inputs transformed by $S^{-1}$ and their common image. The sign for the quotient above is $-H'$. An inverse terminating at any grade would give a polynomial left inverse, impossible at the collision. The same evaluation works at **every** $p\ge17$, since $M^p=0$. This gives failures at arbitrarily large grades for each such $p$. It says nothing about failure at smaller $p$.

The same note makes the quantifiers tangible without constructing the whole free algebra. Over $K[t]/(t^{m+1})$ put $Y=\sum_{j=0}^m t^j y_j$ and take the coefficient map of

$$
Y\longmapsto Y+t H'(Y).
$$

It is triangular on $18(m+1)$ variables. Its nonlinear derivative acts on tangent series by $tM(Y)$, of exact index seventeen for $m\ge16$ by taking constant inputs and the displayed witness. If $G_j$ is coefficient $j$ of the formal inverse of $I+tH'$, the inverse degree here is exactly

$$
\max\lbrace2j+1:0\le j\le m,\ G_j\ne0\rbrace.
$$

Indeed substitution of the target series into $G_j$ gives degree at most $2j+1$ in its coefficients. Setting the positive target grades to zero exhibits $G_j$ in output grade $j$. The maximum therefore grows without bound. All these coefficient maps **are** automorphisms. The seed has a collision. Unbounded degrees in varying dimension by themselves would never certify a collision.

## The price of a multiplication misses a sign

The following argument from [van Rijn's price comparison](#vanrijnprices) directly tests the use of [Euclidean tensor prices](tensors.md#oa379a) in tree inversion. Only invariance under invertible linear maps on separate tensor factors is needed. In particular the obstruction survives measuring **all** placements or using all ordinary spectral points.

Suppose a cubic $H$ on $K^n$ has exact index $p\ge2$ and $I-H$ has inverse degree $D>3^{p-1}$. Adjoin a chain on $p$ coordinates and consider

$$
\begin{aligned}
C_p(z)&=(0,z_0^3,\ldots,z_{p-2}^3),\\
H_\pm(x,y,z)&=\left(\tfrac12 H(x+y),\ \pm\tfrac12 H(x+y),\ C_p(z)\right).
\end{aligned}
$$

The coefficient supports agree. Changing the sign on the second output block alone is an invertible map on the output factor of the polarized tensor. All local prices agree. On **conjugating** both systems by $u=x+y$, $v=x-y$, the perturbations become

$$
\begin{aligned}
\widetilde H_+(u,v,z)&=(H(u),0,C_p(z)),\\
\widetilde H_-(u,v,z)&=(0,H(u),C_p(z)).
\end{aligned}
$$

The chain derivative is strictly subdiagonal with a nonzero product of its $p-1$ subdiagonal entries. The inverse of $I-C_p$ successively adds the cube of the preceding inverse coordinate, giving degree $3^{p-1}$. The first two blocks contribute $D$ on the plus side and only $3$ on the minus side. The minus derivative there squares to zero, so the chain ensures that both full derivatives have index $p$.

| Variables $2n+p$ | Index | Plus inverse degree | Minus inverse degree |
| ---: | ---: | ---: | ---: |
| 99 | 3 | 29 | 9 |
| 120 | 4 | 207 | 27 |

At $D$ leaves some plus tree survives because their sum on equal inputs is nonzero. Every minus tree there is zero, even as a multilinear map. On the first two blocks every multiplication sends its output to $v$ while reading only $u$, so any internal child breaks the composition. On the chain assign weight $3^j$ to coordinate $j$. The weights add, so no tree with more than $3^{p-1}$ leaves survives. This pinpoints the lost information. The output basis at one vertex must be paired with the input basis at the next. Independent changes at the vertices can destroy that pairing.

**Actual cancellation.** For the original 48-variable example write

$$
DH(te_0+se_1)=t^2 A+ts B+s^2 C .
$$

The six contributions to $[t^4s^2]\thinspace(DH)^3 e_0$ are small enough to see directly after differentiation. The [script](../../tools/check_trees.py) evaluates the matrix words from right to left.

| Word | Value on $e_0$ |
| --- | --- |
| $A^2 C$ | $27 e_6$ |
| $A B^2$ | $-108 e_6$ |
| $A C A$ | $27 e_7$ |
| $B A B$ | $0$ |
| $B^2 A$ | $108 e_8$ |
| $C A^2$ | $81 e_6-27 e_7-108 e_8$ |

The nonzero vectors all have price zero and their sum vanishes. The [upper estimate for a sum](tensors.md#from-linear-maps-to-distances) is compatible with this and with a nonzero result. Conversely one can price the **completed** matrix of relations and then the same matrix augmented by the desired column. At two distinct sites the price is distance times the base-two logarithm of matrix rank, since a matrix of rank $r$ and a wire of dimension $r$ restrict to each other. This comparison is precisely the original rank test.

For the plane the lesson is specific. A tensor method must retain the contractions or give an independent theorem that the signed compositions are detected. The examples concern high-dimensional cubic maps. They leave open what can be deduced by exploiting that the two rows of a plane differential come from two polynomials in the same two variables.

## Sources

### WrightComb

David Wright. [The Jacobian Conjecture as a problem in combinatorics](https://arxiv.org/abs/math/0511214v2). Preprint v2 (2006), Theorem 3.2 and Proposition 3.4, p. 8.

### YanKer

Dan Yan and Michiel de Bondt. [Some Remarks on the Jacobian Conjecture and Drużkowski mappings](https://arxiv.org/abs/1302.5864v3). Preprint v3 (2014), Theorem 5.3, Corollary 5.4 and Remark 5.8, pp. 11–13. The inverse formula gives the bound used here.

### ABCH

Elżbieta Adamus, Pawel Bogdan, Teresa Crespo and Zbigniew Hajto. [Jacobian Conjecture and Nilpotency](https://arxiv.org/abs/1508.02012v1). Preprint v1 (2015), Theorem 3, pp. 3–4. Its components are cubes of linear forms.

### VanRijnSubtree

Roy van Rijn, jacobian-research. [Exact subtree shuffling and uniform inverse degrees](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/SUBTREE_SHUFFLE_AND_INVERSE_DEGREE.md). Public research note, snapshot of 15 December 2026 UTC, “Passing from planar trees to symmetric products” and “Inverse-degree interpretation”. See also [Bisi and coauthors](inversion.md#bisi), pp. 4–5 and 16 of v3. Their Lemma 3.3 is stated for $p$ at most the dimension. Polarization above works for any $p$.

### VanRijnCube

Roy van Rijn, jacobian-research. [Sharp inverse degree for cubic maps with cube-zero Jacobian](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/CUBIC_CUBE_ZERO_SHUFFLE_EXTENSION.md). Public research note, snapshot of 15 December 2026 UTC, §§2–5 and [cubic_cube_zero_shuffle_certificates.json.gz](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/cubic_cube_zero_shuffle_certificates.json.gz). For the quotient computation see [the reproduction instructions](../../CONTRIBUTING.md#external-data-for-the-tree-comparisons).

### VanRijnSmall

Roy van Rijn, jacobian-research. [A 48-variable cubic map with cube-zero Jacobian and inverse degree 29](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/CUBIC_CUBE_ZERO_SHARP48.md). Public research note, snapshot of 15 December 2026 UTC, “Definition of the map” through “Exact Jacobian identity” and [cubic_cube_zero_sharp48.json](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/cubic_cube_zero_sharp48.json).

### VanRijnHigh

Roy van Rijn, jacobian-research. [A cubic index-four map with inverse degree 207](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/CUBIC_INDEX_FOUR_SYZYGY58.md). Public research note, snapshot of 15 December 2026 UTC, “The map” and “Inverse degree”, with [cubic_index_four_syzygy58.json](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/cubic_index_four_syzygy58.json).

### VanRijnIndex

Roy van Rijn, jacobian-research. [A cubic index-seventeen collision and failure of uniform subtree shuffling](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/CUBIC_INDEX_SEVENTEEN_SHUFFLE_FAILURE.md). Public research note, snapshot of 15 December 2026 UTC, (S1)–(S3), (S5)–(S6) and [cubic_index_seventeen_shuffle_failure_inputs.json](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/cubic_index_seventeen_shuffle_failure_inputs.json). We reconstructed the example independently and compared the scaled input.

### VanRijnPrices

Roy van Rijn, jacobian-research. [Local tensor prices and cubic Engel cancellations](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/subtree-shuffling/TENSOR_PRICE_ENGEL_OBSTRUCTION.md). Public research note, snapshot of 15 December 2026 UTC, the paired construction, the six matrix words and the final comparison of ranks. See the [verification instructions](../../CONTRIBUTING.md#external-data-for-the-tree-comparisons).
