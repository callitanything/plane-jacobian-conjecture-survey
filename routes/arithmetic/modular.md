# Reduction modulo primes and the role of a degree bound

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

For any fixed degree bound, invertibility over $\mathbb C$ is equivalent to a permutation test over all sufficiently large prime fields. The bound must be fixed before the prime varies. At a given prime there are Keller maps with several sheets, even when their number is prime to the characteristic.

## Three meanings of invertible

Over a finite field one can ask whether a map permutes the rational points, is injective over an algebraic closure, or has an inverse given by polynomials satisfying composition identities. For an étale self-map of affine space the last two tests agree. A collision over the algebraic closure would be defined over some finite extension. In the absence of any collision the étale map is universally injective. Indeed a nonempty complement of the diagonal in the fiber product would have a geometric point. It is then an [open immersion](#openrad). Its image cannot omit a divisor, by the [unit argument](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers). The two inverse coordinates in the plane extend over a finite missing set by cancellation of denominators. In any dimension the same argument uses codimension at least two. A geometric inverse descends over a finite field by uniqueness.

For odd $p$ the map $(x+x^p,y)$ permutes $\mathbb F_p^2$ and has determinant one. Over an algebraic closure $x+x^p$ has $p$ distinct zeros. A single finite field can miss exactly the distinction in question.

## Keeping the degree fixed while the prime grows

[Adjamagbo, §§3.1–3.9](#adjamod), compares the usual determinant condition with the extra requirement that $p$ not divide the function field degree. In dimension $n$ and degree at most $B$, the two tests agree when $p>B^n$ by Bézout on a general fiber. Theorem 3.8 treats a fixed dimension and degree bound. Theorem 3.9 states a test using prime fields with quantifiers over all dimensions and degree bounds.

For fixed $B\ge2$, the following are equivalent.

1. Every complex Keller pair of degree at most $B$ is invertible.
2. For all sufficiently large primes $p$, every Keller pair of degree at most $B$ over $\overline{\mathbb F}_p$ is invertible.
3. For all sufficiently large primes $p$, every such pair over $\mathbb F_p$ permutes $\mathbb F_p^2$.

Normalize a collision to $0,e_1$ as in the [number field argument](arithmetic.md#moving-a-collision). Use the universal tuple $T$ with zero constant term, identity linear part and coefficient variables up to degree $B$. The equations are

$$
\det DT=1,\qquad T(1,0)=0.
$$

If there is no complex solution, the ideal generated over $\mathbb Z$ by these equations contains a nonzero integer $a$ by clearing denominators in the Nullstellensatz. At every prime outside its divisors the system has no geometric solution. This proves the first implication. The second is immediate.

Conversely, a complex solution gives one over a number field. Write its coordinates as polynomials in an integral primitive element with finitely many denominators inverted. There are infinitely many primes where its minimal polynomial $g$ has a root in the prime field. To see this, suppose only the primes dividing $M$ occur as divisors of the nonzero values of $g$. For $g(c)\ne0$ the integer polynomial

$$
\frac{g(c+Mg(c)t)}{g(c)}
$$

is one modulo $M$ and is unbounded on integers, which is impossible. Exclude primes dividing the denominators and the discriminant. Reduction at any remaining root preserves the marked collision. This contradicts 3. In fact each simple root lifts to $\mathbb Z_p$, giving compatible solutions at every precision at each of these primes.

The two passages illustrate why fixed degree is powerful. The integer $a$ can depend on **all** the equations through degree $B$. The counterexample direction needs only **one** tuple. It produces no bound independent of the tuple's degree.

### A quantitative refinement

[Van Rijn, §1](#vanrijnlift), applies the [arithmetic Nullstellensatz of Krick, Pardo and Sombra](#kps) to precisely these collision equations. Put

$$
N=(B+1)(B+2)-6,\qquad S=B(2B-1)+1.
$$

There are $N$ variables and at most $S$ scalar equations, of coefficient degree at most two. The count is twice the number of monomials of degrees two through $B$, and the determinant contributes the nonconstant monomials through degree $2B-2$. Each coefficient in the system has absolute value at most $2B^2$ by differentiating monomials. If 1 holds one can take

$$
\begin{aligned}
\log |a| &\le 4N(N+1)2^N H,\\
H&=\log(2B^2)+\log S+2(N+7)\log(N+1).
\end{aligned}
$$

Every $p^n$ allowing a determinant-one pair of degree at most $B$ modulo $p^n$ with **nonautomorphic reduction** divides the same $a$. Pass to an unramified extension with residue field containing a collision. Lift one point arbitrarily and solve for the other point with the same image one digit at a time, using the invertible derivative. The difference is primitive, so the affine normalization works over this local ring. Evaluate the integer certificate on this solution modulo $p^n$ to see the divisibility. This gives a ceiling on precision **conditional on** 1. The proof of the converse in the preceding paragraph explains why failure of 1 is incompatible with any such ceiling.

## When the example varies with the prime

[Lang, §1](#langp), distinguishes a low-degree proposal, with each component of degree less than $p$, from the two-dimensional *separable Jacobian conjecture*, with function field degree prime to $p$. Separability of the field extension alone already follows from the Jacobian condition. The label *separable* in this conjecture includes the stronger divisibility requirement. Either proposed sufficient condition, if valid for all large primes, would have implied JC(2) by the preceding argument.

In characteristic two, [Huq-Kuruvilla, Theorem 1.2](#huq), gives a three-variable example of geometric degree three. [Mondello, Theorem 1.2](#mondello), exhibits the plane example using a preserved coordinate. [Borisov, Gabber and Vasiu, Theorem 28.6](../finite-maps/covers.md#bgv), give a family containing that plane example. For any prime $p$, set

$$
z=x+x^p y,\qquad
U=z+(xz)^p,\qquad V=y+(xz)^{p(p-1)}z.
$$

This is the specialization $\ell=m=r=j=1$, $s=q=p-1$, $\delta=-1$ in part (2.e), with $h(t,w)=tw$. The differentials are $dU=dz$ and $dV=dy+(xz)^{p(p-1)}dz$, so $J(U,V)=1$. Both $(0,-1)$ and $(1,-1)$ have $z=0$ and map to $(0,-1)$.

**Degree calculation.** The following elimination also checks specialization in [Q0078](../../cases/Q0078.md). Recover $y$ and $x$ from $z$ by

$$
\begin{aligned}
y&=V-(U-z)^{p-1}z,\\
xz^p&=U^p z+(z-U)V.
\end{aligned}
$$

Using $x^pz^p=U-z$ gives the equation in $w=z$

$$
(w-U)w^{p^2-p}+\big(U^p w+(w-U)V\big)^p=0.
$$

The map is dominant. Over $k(U,w)$ the equation in $V$ is irreducible since $-(w-U)w^{p^2-p}$ has order one at $w=U$ and cannot be a $p$-th power. Its coefficients are primitive over $k[U,w]$ since the constant term does not vanish identically at $w=U$. It is monic in $w$. Gauss's lemma gives irreducibility over $k(U,V)$. The derivative in $w$ is $w^{p^2-p}$, so the separable degree is $p^2-p+1$, prime to $p$. By part (2.e) the map over an algebraic closure is surjective for odd $p$. Thus noninjectivity persists even with surjectivity.

At $p=2$ the actual expansion is

$$
U=x+x^2y+x^4+x^6y^2,\qquad
V=y+x^5+x^6y+x^7y^2+x^8y^3.
$$

Example 28.8 of the cited v1 prints $x^6y^2$ in the second coordinate where the defining formula and Mondello give $x^7y^2$. The [exact expansion](../../tools/check_collision.py) shows that the difference adds $x^8y^2$ to the determinant in characteristic two. With either the characteristic-two example or the odd-prime family, the degree of $U$ is $p^2+2p$. These maps disprove the divisibility proposal. The [first lifting obstruction](lifting.md#the-first-obstruction) already separates the prime two from odd primes for this family. They do not test the low-degree proposal or contradict the theorem with fixed $B$.

## Which coefficient equations survive reduction?

[Maubach and Rauf, Definitions 3.1–3.3](#maubach), take a different approach. At fixed degree start with the ideal $I_{\mathbb Q,B}$ generated by the determinant equations in normalized coefficient variables $c$. Form

$$
J_{\mathbb Z,B}=\sqrt{I_{\mathbb Q,B}}\cap\mathbb Z[c].
$$

Reducing the elements of this ideal retains identities valid in characteristic zero, even those obtained by dividing out an integer before reduction. For instance $p c=0$ imposes no restriction after naive reduction, while its characteristic-zero consequence $c=0$ still does. The paper also formulates equations across degrees. A **strong Keller map** must satisfy the specified reduced equations. Lifting a map satisfying these equations to a Keller map in characteristic zero is a further conjecture in the paper, see Conjecture 5.4. Theorems involving that conjecture cannot import the lift automatically.

The reverse issue in Conjecture 5.3(2) is whether a determinant-one map over a ring must be invertible if its reduction modulo a maximal ideal is invertible. [Borisov, Gabber and Vasiu, Remark 26.8](../finite-maps/covers.md#bgv), point out the failure in positive characteristic. Already over $k[t]$ with $\mathop{\mathrm{char}}\nolimits k=p$ one can take $(x+tx^p,y)$. Its reduction at $t=0$ is the identity and its generic geometric degree is $p$. Even with a characteristic-zero ring there is a distinction between dimensions. Normalize the [three-variable collision](../foundations/scope.md#a-genuine-polynomial-collision-in-three-variables) to a map $G$ fixing zero with identity derivative there. Then $G(tX)/t$ has polynomial coefficients over $\mathbb C[t]$, determinant one and special fiber the identity, but specializing at $t=1$ precludes an inverse. These examples concern Conjecture 5.3(2), leaving the lifting question in Conjecture 5.4 separate.

There is a useful qualification to the printed Theorem 8.3. The map $(2x,y)$ is injective modulo every odd prime, and the determinant is a nonzero integer. Its inverse is not defined over $\mathbb Z$. Lemma 8.4 uses the determinant-one case, which survives this test and admits a direct proof. If an integral determinant-one map were noninvertible over $\mathbb C$, the same number field argument applied to the **points of a collision for that fixed map** would violate injectivity modulo infinitely many primes. One inverts a nonzero coordinate of the difference before specialization. Once a complex inverse exists, the degree recursion after translation gives integral coefficients. This proves the step used in that lemma. The statement concerns integral maps of the indicated dimension. Restriction of scalars can still change dimension.

## Sources

### OpenRad

The Stacks Project. [Theorem 41.14.1](https://stacks.math.columbia.edu/tag/025G), Tag 025G. Used for the open immersion step. The argument from absence of a geometric collision is given above.

### AdjaMod

Kossivi Adjamagbo. [On isomorphisms of factorial domains and the Jacobian conjecture in any characteristic](https://arxiv.org/abs/math/0608008v1). Preprint, v1 (2006), §3, especially Proposition 3.4, Theorems 3.8 and 3.9, pp. 7–10. The fixed plane collision proof above avoids transfer by ultraproducts.

### KPS

Teresa Krick, Luis Miguel Pardo and Martín Sombra. [Sharp estimates for the arithmetic Nullstellensatz](https://arxiv.org/abs/math/9911094v1). Preprint, v1 (1999), Theorem 1 on p. 2, with natural logarithms and the coefficient height convention immediately above it.

### VanRijnLift

Roy van Rijn, jacobian-research. [Compatible Witt lifts of odd-prime BGV plane maps cannot algebraize polynomially](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/mixed-characteristic-lifting/BGV_ODD_PRIME_LIFTING.md). Public research note, snapshot of 15 December 2026 UTC. §1 for the collision certificate and degree bounds, §§2 and 4 for first obstructions, §§6–7 for the radial construction and its limits. The computations on minimum degrees in §5 are outside the check. See also the [18 November version](https://github.com/royvanrijn/jacobian-research/blob/3bd9b80fef94863b1abf96335030dfc93c28b312/research/jacobian/mixed-characteristic-lifting/BGV_ODD_PRIME_LIFTING.md), §§6–7, and [26 November version](https://github.com/royvanrijn/jacobian-research/blob/575de51f349d337eea3e987e0eedede2f21840ff/research/jacobian/mixed-characteristic-lifting/BGV_ODD_PRIME_LIFTING.md), §1. Commit dates alone do not determine priority.

### LangP

Jeffrey Lang. [Characteristic p approaches to the Jacobian Conjecture](https://arxiv.org/abs/2310.15199v1). Preprint, v1 (2023), §1, Propositions 1.2 and 1.4–1.6 and the low-degree and separable formulations on pp. 2–3. [Journal record](https://doi.org/10.1016/j.jpaa.2024.107797). Numbering refers to the preprint.

### Huq

Irit Huq-Kuruvilla. [An Explicit Characteristic-2 Counterexample to the Separable Jacobian Conjecture](https://arxiv.org/abs/2607.20968v1). Preprint, v1 (2026), Theorem 1.2 on p. 1 in three variables.

### Mondello

Romy Mondello. [A Dimension-Two Counterexample to the Separable Jacobian Conjecture in Characteristic Two](https://arxiv.org/abs/2608.02634v1). Preprint, v1 (2026), Theorem 1.2 and the explanation of provenance on p. 2.

### Maubach

Stefan Maubach and Abdul Rauf. [A new formulation of the Jacobian Conjecture in characteristic p](https://doi.org/10.4064/cm6692-3-2016). Colloquium Mathematicum 146 (2017), 15–30. [Publisher PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/91655), Definitions 3.1–3.3, Conjectures 5.3–5.4, Lemma 7.8, Proposition 7.10, Theorem 8.3 and Lemma 8.4, pp. 18, 21, 25–28. Numbering refers to the printed edition.
