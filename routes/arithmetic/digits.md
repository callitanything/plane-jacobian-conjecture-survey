# Digit operators, traces and two multiplications

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

In characteristic $p$, a polynomial can be read one pair of digits in base $p$ at a time. The resulting operators on a fixed space of small polynomials can test two different properties of a plane Keller map.

* **Invertibility.** Traces of products recover the numbers of points in all fibers over finite fields, reduced modulo $p$. If all these counts are one modulo $p$, every fiber is nonempty. Equal cardinalities then give a bijection.
* **Finiteness.** A linear functional on a stable space must intertwine the individual operators **and** respect two multiplications. Keeping both ends of a product matters in this test.

The proofs below give the precise bounds in the project arguments of [Q0113](../../cases/Q0113.md), [Q0118](../../cases/Q0118.md) and [Q0121](../../cases/Q0121.md). Both tests work for an individual map in characteristic $p$. The application to JC(2) has a separate quantifier on the degree.

## Two sources of finite matrices

For a power series over a perfect field of characteristic $p$, the section operator of index $r$ takes $a_{pi+r}$ to $a_{pi+r}^{1/p}$ in position $i$, with multi-indices allowed. This is the operation behind [Christol's theorem in several variables](#abcsections). For a series $f$ satisfying a nonzero polynomial equation $A(t,f)=0$, Adamczewski, Bostan and Caruso find a section-invariant space containing $f$ in the fraction field of the power series ring. Its dimension is bounded by the number of nonnegative lattice points in

$$
\mathop{\mathrm{NP}}\nolimits(A)+(-1,0]^{n+1}
$$

for $n$ variables $t$. The Newton polytope includes the exponent of the unknown. Over a finite field the space is a finite set. The order of the operators for reading the sequence starting with the least significant digit will recur below.

For point counts, [Wan's affine formula](#wanzeta) uses the space spanned by monomials of degree at most $d$ divisible by the product of **all** variables. Over $\mathbb F_q$, let $\psi_q$ select the exponents divisible by $q$ and divide them by $q$. For a polynomial $H$ of degree $d$, the operator

$$
g\longmapsto\psi_q(H^{q-1}g)
$$

preserves the space. Its characteristic determinant gives a congruence modulo $p$ for the zeta function of the affine hypersurface. For any multiplier $h$, the coefficient of $x^u$ in $\psi_q(hx^u)$ is $[x^{(q-1)u}]h$. The positivity of the entries of $u$ is decisive. In [Katz and Nakayama's curve calculation](#katzu), a single positive exponent gives the **negative** of a sum over the affine line. Two positive exponents give a positive sign.

There is a related diagonal in [Liu and Wan's T-adic trace formula](#liuwant), with exponent $(q^k-1)u$ in a product of twisted series. Their sum ranges over the torus, with a factor $(q^k-1)^{-n}$. [Beukers and Vlasenko](#dworki) count the complement of a torus hypersurface with a completed Cartier operator. Passing to a quotient there gives a congruence. Changing the domain of summation, the coefficient ring or the operator requires a new argument. The next calculation stays in the prime field.

## Why the target monomials form a basis

Set $k=\mathbb F_p$, $B=k[x,y]$, $A=k[P,Q]\subset B$, with $J(P,Q)=1$. This makes $P,Q$ algebraically independent and the extension of fraction fields $E/K$ finite separable, with $E=\mathop{\mathrm{Frac}}\nolimits(B)$. Write

$$
\begin{aligned}
m&=\deg P,\quad n=\deg Q,\quad s=m+n-2,\\
N&=B_{\le s},\quad W=N/k,\quad h=\dim W=\binom{s+2}{2}-1 .
\end{aligned}
$$

For $q=p^r$ and $0\le i,j<q$ define

$$
\begin{aligned}
C_q(f)&=\sum_{a,b\ge0}
[x^{qa+q-1}y^{qb+q-1}]f\thinspace x^ay^b,\\
\Lambda^{(q)}_{ij}f&=C_q(P^{q-1-i}Q^{q-1-j}f).
\end{aligned}
$$

Multiplication by $xy$ identifies $N$ with the prime-field form of Wan's positive-exponent space of bound $m+n$. Indeed $xy\thinspace C_q(g)=\psi_q(xyg)$. The multiplier here depends on both indices.

**Expansion.** For every $f\in B$ one has, uniquely,

$$
\begin{aligned}
f&=\sum_{0\le i,j\lt q} P^iQ^j(\Lambda^{(q)}_{ij}f)^q,\\
q\deg\Lambda^{(q)}_{ij}f
&\le (q-1)s-mi-nj+\deg f .
\end{aligned}
\qquad\text{(1)}
$$

To see this, take the coefficient $T_q(f)$ of $x^{q-1}y^{q-1}$ over $B^q$ in the usual free basis. It is $C_q(f)^q$. First prove

$$
T_q(P^a Q^b)=\delta_{a,q-1}\delta_{b,q-1}\qquad(0\le a,b\lt q).
\qquad\text{(2)}
$$

For $q=p$, $T_p$ kills partial derivatives and hence all Jacobians, which are divergences. If $a<p-1$, use $J(P^{a+1}Q^b,Q)=(a+1)P^a Q^b$. If $b<p-1$, use the other coordinate. For the top entry specialize $x^p,y^p$ to the $p$-th powers of an arbitrary geometric point $c$. Translating by $c$ leaves the top coefficient unchanged. In the resulting ring with $\xi^p=\eta^p=0$ we can subtract $P(c),Q(c)$ from $P,Q$ by the lower entries just computed. In the product of the two $(p-1)$-st powers only the linear parts can contribute. Their contribution is $(\det DF(c))^{p-1}=1$ for $F=(P,Q)$. This follows on diagonal matrices, shears and the swap, which generate the linear group. Thus the top entry is one at every geometric specialization. For larger $q$, apply $C_p$ successively, using $C_p(g^p f)=g C_p(f)$ to read the low digits first. This proves (2).

The pairing $T_q(fg)$ has the same invertible permutation matrix in each of the two lists of monomials $x^a y^b$ and $P^a Q^b$ with $a,b<q$. In a product no exponent exceeds $2q-2$, so only the sum $q-1$ in each index can contribute, even after removing $q$-th powers. The square change-of-generators matrix therefore has determinant whose square is one and is invertible over $B^q$. Pairing with the complementary monomial gives (1). The bound follows by subtracting $2(q-1)$ before dividing the degree by $q$.

In particular $N$ is invariant. On constants the action is $\delta_{i0}\delta_{j0}$ times the identity. Write $M^{(q)}_{ij}$ for the induced operator on $W$ and omit the superscript for $q=p$. By uniqueness in (1),

$$
M^{(q)}_{ij}=M_{i_{r-1}j_{r-1}}\cdots M_{i_0j_0},
\qquad i=\sum_{\nu=0}^{r-1} i_\nu p^\nu ,
\qquad\text{(3)}
$$

where $j$ has the analogous digits. The rightmost matrix acts first.

## The trace test for an inverse

Put $\alpha=q-1-i$ and $\beta=q-1-j$, with $0^0=1$. Then in $\mathbb F_q$,

$$
\mathop{\mathrm{Tr}}\nolimits M^{(q)}_{ij}
=\sum_{a,b\in\mathbb F_q}
\left(P(a,b)^\alpha Q(a,b)^\beta-a^\alpha b^\beta\right).
\qquad\text{(4)}
$$

Indeed the diagonal of $\Lambda^{(q)}_{ij}$ at $x^u y^v$ in $N$ is

$$
[x^{(u+1)(q-1)}y^{(v+1)(q-1)}]P^\alpha Q^\beta .
$$

Since the multiplier has degree at most $(s+2)(q-1)$, the list includes every possible pair of positive multiples. On the affine line the sum of a power is $-1$ for a positive multiple of $q-1$ and zero otherwise, including for exponent zero. Thus the trace on $N$ is the first sum in (4). The constants contribute the second sum.

**Four equivalent tests** ([Q0118](../../cases/Q0118.md), Theorem 772).

1. $A=B$.
2. Every product of length $\max(1,h)$ of the one-digit matrices $M_{ij}$ is zero.
3. Every product of length from $1$ through $h^2$ has trace zero.
4. $F$ permutes $\mathbb F_{p^r}^2$ for every $r\ge1$.

If $A=B$, write a basis of $N$ as polynomials in $P,Q$. Once $q$ exceeds all their degrees, (1) has only constant coefficients. The sums of images of all products of length $r$ on $W$ form a descending chain starting at $W$. Each term is obtained from the previous one by taking the sum of its images under the one-digit operators. Equality persists, so eventual vanishing gives vanishing by length $h$. Conversely, condition 2 gives $x,y\in A$ by (1) when $s\ge1$. For $s=0$ the map is affine.

Condition 1 implies 4, and 4 gives 3 by (4). For the converse from 3 to 4 take the spans of all products of lengths $1$ through $t$, starting from zero at $t=0$. The next span is generated by the one-digit matrices and all their left products with the preceding span. Equality again persists, so dimension $h^2$ suffices to test trace zero at all lengths. For each $q$, monomials of degree less than $q$ in each variable span the functions on $\mathbb F_q^2$. Apply (4) to each point indicator. Every fiber has size $1\bmod p$, hence is nonempty. Source and target have the same finite cardinality. This argument works even for $p\le h$.

Finally, 4 gives injectivity over the algebraic closure as each pair of points lies in some finite extension. On a nonempty open set the map is finite étale of degree $[E:K]$. For instance choose $z=x+cy$ with $c\in A$ separating the embeddings of $E/K$. Each pair of embeddings excludes at most one value and $A$ is infinite. Invert denominators in its minimal polynomial and in the expressions of $x,y$ in $z$, and invert the discriminant. Thus $[E:K]=1$. A reduced inverse coordinate $R(P,Q)/S(P,Q)$ with nonconstant denominator would send the curve $S(P,Q)=0$ into the finite set $R=S=0$ in the target. An étale map has finite fibers here, so this is impossible. This proves 1.

### A one-digit test can miss a collision

Take $F=(x+x^p,y)$ with $p$ odd. On the prime field it acts as $(2x,y)$. Over $\mathbb F_{p^2}$ the first coordinate is the field trace to $\mathbb F_p$. Every nonempty fiber has size $p$, and (4) gives $\mathop{\mathrm{Tr}}\nolimits M^{(p^2)}_{00}=-1$. The minus sign in $x-x^p$ already produces a collision over the prime field.

The [exact check](../../tools/check_digits.py) uses $p=3$ and $\mathbb F_9=\mathbb F_3[\iota]$ with $\iota^2=-1$. It verifies reconstruction on a basis of $N$, the order in (3) and all 360 trace identities in these two lengths. Here $u=x+y^2$.

| Map | Image size over $\mathbb F_3$ | Image size over $\mathbb F_9$ | Nonzero traces in lengths 1 and 2 |
| --- | ---: | ---: | ---: |
| $(x,y)$ | 9 | 81 | 0, 0 |
| $(u,y+u^2)$ | 9 | 81 | 0, 0 |
| $(x+x^3,y)$ | 9 | 27 | 0, 1 |
| $(x-x^3,y)$ | 3 | 27 | 1, 1 |

## Keeping the ends of a product

The matrices in (3) act modulo constants. For the second test keep the constants. Define

$$
V_0=N,\qquad V_{t+1}=\sum_{i,j\lt p}\Lambda_{ij}V_t,\qquad
V=\bigcap_{t\ge0}V_t.
$$

This descending chain stabilizes and $k\subseteq V$. Every fixed $f\in B$ eventually has all its digit coefficients in $V$. First use (1) with $q>\deg f$ to get into $N$, then read enough additional digits. Within $V$, coefficients of any one fixed length span $V$ as the input ranges over $V$.

[The general theory of morphisms of F-finite modules](#katzman) provides a useful comparison. Katzman can choose generating morphisms adapted to a given morphism. Here the finite space $V$ is prescribed and we ask which maps on it extend. Consider

$$
\mathcal L=\lbrace\ell\in V^\ast:\ell\Lambda_{ij}
=\delta_{i0}\delta_{j0}\ell \text{ for every } i,j\lt p\rbrace.
$$

**Extension.** Restriction to $V$ identifies the $k$-linear maps $L:B\to A$ commuting with all the digit operators with $\mathcal L$. On $A$ the operators are the usual sections in the variables $P,Q$. For large enough $q$ for $f$, the inverse to restriction is

$$
L(f)=\sum_{i,j\lt q}P^iQ^j(\ell(\Lambda^{(q)}_{ij}f))^q .
\qquad\text{(5)}
$$

Reading one more digit has no effect on this expression. On every coefficient in $V$ only the new $(0,0)$ term survives under $\ell$, with the same value. This proves independence, linearity by using common lengths, and $L|_V=\ell$. Taking the low digit out first in (5) proves commutation with sections, which also gives $L(f^p)=L(f)^p$. Conversely for such an $L$, all sufficiently long sections of the images of a basis of $V$ are constants in $A$. The source coefficients at that length span $V$. Therefore $L(V)\subseteq k$ and expanding $L(f)$ forces (5). This is the scalar case of [Q0121](../../cases/Q0121.md), [Theorem 821](../operators/moments.md#comparison-with-the-project).

### Two carry terms

In one variable the section of a product involves a carry when two digits add up to the base or more. See [Chyzak and Dumas, (3)](#chyzak). Here multiplication by $P$ simply shifts the index until the last digit. Let $g_j=\Lambda^{(q)}_{q-1,j}f$, taking $q$ large for both $f$ and $Pf$. Then $g_j,Pg_j\in V$ since $Pg_j$ is the $(0,j)$ coefficient of $Pf$. Subtraction in (5) gives

$$
L(Pf)-P L(f)=\sum_{j\lt q} Q^j
\big(\ell(Pg_j)-P\ell(g_j)\big)^q .
\qquad\text{(6)}
$$

The left side has fixed degree in $P$ as $q$ grows. The powers $P^qQ^j$ on the right are distinct, and so all $\ell(g_j)$ vanish for large $q$. The difference belongs to $k[Q]$. In particular $\ell(g)=0$ whenever $g,Pg\in V$, by taking $f=g$. The condition still needed for the right side to vanish is on **the products** $Pg_j$. We get precisely

$$
L\text{ is }A\text{-linear}
\iff \ell(V\cap PV)=\ell(V\cap QV)=0 .
\qquad\text{(7)}
$$

Sufficiency uses (6) and its counterpart for $Q$. Necessity follows by evaluating $L(Pg)=P L(g)$ on $g,Pg\in V$, since both $L(g)$ and $L(Pg)$ are constants, and then interchanging the variables.

**Finiteness criterion** ([Q0121](../../cases/Q0121.md), Corollary 823). There exists a nonzero $\ell\in\mathcal L$ satisfying (7) if and only if $B$ is finite over $A$. In that case the space of solutions is one-dimensional.

For necessity use the [domain argument recorded by the dcposch/jc2 project](#domaindual). Localizing $B$ at the nonzero elements of $A$ gives $E$, since a finite-dimensional domain over $K$ is a field. Choose a $K$-basis $b_1,\ldots,b_d$ of $E$ in $B$. A nonzero $A$-linear $L$ embeds $B$ into $A^d$ by $f\mapsto (L(b_i f))_i$. For $f\ne0$ the $b_i f$ still form a basis and $L_K\ne0$. The ring $A$ is Noetherian.

Conversely for a finite extension the field trace $\tau=\mathop{\mathrm{Tr}}\nolimits_{E/K}$ sends $B$ into $A$ by integrality and normality. It is nonzero by separability and commutes with $p$-th powers. Applying it to (1) gives commutation with the sections. Every such $L$ extends uniquely as $\tau(c\thinspace\cdot)$ for some $c\in E$, so

$$
\tau((c-c^p) f^p)=0\qquad(f\in B).
$$

By (1) the $K$-span of $B^p$ is $E$. Nondegeneracy gives $c=c^p$, hence $c\in k$. Even when $\tau(1)=d=0$ in $k$, the trace is nonzero. The maps $(x\pm x^p,y)$ above are finite of degree $p$. This explains why the existence of the functional alone here gives less than inversion. Compare the [characteristic-zero trace argument](../finite-maps/trace.md#where-the-functional-must-be-defined).

### What the stable space generates

There is a module interpretation of the degree cutoff ([Q0118](../../cases/Q0118.md), Lemma 775). Write $AU^{[q]}$ for the $A$-span of the $q$-th powers from $U$. Then $AV$ is the least finitely generated $A$-submodule $U\subseteq B$ satisfying

$$
U\subseteq AU^{[p]},\qquad
B=\bigcup_{r\ge0}AU^{[p^r]}.
$$

Indeed (1) with inputs in $V$ gives the inclusion, and eventual entry into $V$ gives the union. Conversely the chain for any such $U$ is increasing, so some term contains $N$. Expanding its $A$-coefficients in $P^i Q^j$ over $A^q$ shows that every section of $N$ of that length lies in $U$. These sections span a space containing $V$. This explicitly computes the minimal root in this situation. Existence and uniqueness of minimal roots are general features of finitely generated unit modules on regular $F$-finite schemes [by Blickle](#blickle). Here (1) gives the required isomorphism $A\otimes_{A,\mathrm{Frob}}B\to B$ by $a\otimes b\mapsto ab^p$.

## What would suffice uniformly in the prime?

In each statement below quantify over **each fixed degree bound** $D$, all sufficiently large primes depending on $D$, and all pairs over $\mathbb F_p$ with $J=1$ and $m,n\le D$. Each statement separately is equivalent to JC(2).

1. All one-digit matrices on $W$ vanish.
2. All their traces vanish.
3. The space $\mathcal D=\lbrace\ell\in V^\ast:\ell\Lambda_{00}=\ell\rbrace$ has dimension one.
4. The operator $\Lambda_{00}$ on $V/k$ is nilpotent.

Under JC(2) the [fixed-degree reduction](modular.md#keeping-the-degree-fixed-while-the-prime-grows) gives polynomial inverses in this range. We can also require that their degrees be at most $D$. Indeed after affine normalization the [finite inverse gap](../inversion/inversion.md#a-finite-gap-and-two-ideals) consists of integral polynomial expressions in the coefficients. In characteristic zero they vanish on the Keller locus, so powers belong to its ideal after multiplying by nonzero integers. Exclude their prime divisors. Now $N$ has degree at most $sD$ in $P,Q$. For $p>sD$, (1) has constant coefficients on $N$, so $V=k$ and all four conclusions follow.

Conversely 1 implies 2 and (4) with $q=p$ turns 2 into the prime-field permutation test. For 4, a sufficiently high power of $\Lambda_{00}$ maps $V$ into constants and fixes constants. It is a projection onto them, giving 3. If JC(2) fails, the same fixed-degree reduction gives collisions over arbitrarily large prime fields. Translate an output to make a collision occur over $(0,0)$. Every rational point of this fiber gives a fixed evaluation by (1). They are independent on $V$ because one can interpolate on these points in $B$ and then apply a high power of $\Lambda_{00}$, retaining all the values. Thus 3 fails. This last argument uses the freedom to vary the marked target point.

The equivalences concern families. A single map may pass the one-digit trace test and fail in length two. The [tensor formulation](../inversion/tensors.md) raises a different issue. Remembering the two endpoints of a product retains more information, but a candidate functional still has to satisfy both equations in (7).

## A different bound on a product of curves

[Q0113](../../cases/Q0113.md#a-stronger-kernel-condition-and-two-point-geometry) also tests a kernel condition on inputs of degree at most $N$. Its geometric estimate involves an effective correspondence $W$ on $C\times C$ for a smooth projective curve of genus $g>0$. For comparison, [Milne, Corollary 1.6 and Example 1.7](#milneindex) give an intersection inequality on a product of curves and the defect of a graph.

Write $F_i$ for the two fiber classes and suppose $W$ is numerically equivalent to $b\Delta+rF_1+sF_2$, with fiber intersections $m,n$. For an irreducible component $T$ with fiber intersections $m_T,n_T>0$, the genus of its normalization is at least $g$ by either projection. In positive characteristic one first factors out the purely inseparable part via relative Frobenius, which preserves genus. Adjunction gives

$$
T^2\ge -(2g-2)(m_T+n_T-1)\ge -(2g-2)m_Tn_T.
$$

The same last bound holds for fibers. Distinct components have nonnegative mutual intersections. Summing with multiplicities gives $W^2\ge-(2g-2)mn$. On the other hand $\Delta^2=2-2g$ yields $W^2=2mn-2gb^2$. Hence $mn\ge b^2$. The comparison loses its force at $g=0$. In the application it also needs the **larger** input range of the kernel problem. A bound at that range need not hold for the smaller range produced by a commutator.

## What lifting and translation add

* [Deligne and Illusie](#dilift) explain how a lift of relative Frobenius on a smooth lift modulo $p^2$ gives a map on differentials after division by $p$. In [Q0118](../../cases/Q0118.md) the elementary lifting equations have a unique input correction once the output correction is prescribed. An extra low-degree or annihilation condition on this correction is the difficult part.
* Over an algebraically closed field of characteristic $p$, let $Q$ have coprime partial derivatives and set $\nabla=\partial_x^{p-1}\partial_y^{p-1}$. [Lang, Theorem 1.1 and Corollary 1.2](#langsurface) identify the divisor class group of $z^p=Q$ with the additive group of polynomials $b$ satisfying

$$
\nabla(Q^i b)=0\quad(0\le i\le p-2),\qquad
\nabla(Q^{p-1}b)=b^p.
$$

In particular $\deg b\le\deg Q-2$. To see the link with translation, write $C_p$ for top-digit extraction with $p$-th roots on coefficients, so $(C_p u)^p=\nabla u$. In characteristic $p$ one has $(Q-a)^{p-1}=\sum_{i=0}^{p-1}Q^i a^{p-1-i}$. Comparing coefficients in $C_p((Q-a)^{p-1}b)=b$ after taking $p$-th powers gives exactly Lang's equations. For a Keller pair $(P,Q)$, fixing $\mathop{\mathrm{Tr}}\nolimits_{k(x,y)/k(P,Q)}(b)$ in addition to these equations for all $a$ is a further condition. The class group description alone does not impose that trace.

## Choosing denominators

[Nakayama and Nishiyama](#nakaintegration) consider the integration ideal $(I+\sum_i\partial_iD)\cap D'$ of a holonomic left ideal in a Weyl algebra. Their algorithm recovers operators witnessing membership, with the derivatives on the **left** of the operators. In [Q0118](../../cases/Q0118.md), applying an expression of that form to one algebraic function introduces a further issue. Even when the desired identity can be achieved after localizing at every point, it need not be achievable by a single pair of polynomial-coefficient operators. The quadric example gives a functional detecting this gap. It does not require a claim that the cited algorithm applies over each localization.

## Counting boundary functionals

For [Q0121](../../cases/Q0121.md#two-projections-and-their-boundary-meaning) two kinds of external input should be separated.

1. [Couvreur, Definition 3.1 and Theorem 3.6](#couvreur) define two-residues using a weak point-curve pair and prove a change-of-variables statement. Theorems 6.1 and 6.3 on a smooth geometrically integral projective surface over an algebraically closed field sum over points on a fixed reduced irreducible projective curve and over curve germs through a fixed point, respectively. These sums explain a relation among the boundary functionals. Showing they exhaust the functionals requires a dimension calculation.
2. [A uniform conductor bound, Theorem 5.1](#wildbound) uses a negative definite intersection matrix on a resolution of the spectrum of a complete normal two-dimensional local ring. It bounds a conductor vector and forces a positive coefficient divisible by $p$ when the Swan divisor is nonzero. The case uses the same matrix bound in an argument about classes of order $p$ on an open part of a projective surface. It does not identify these two ambient spaces.

The degree bound in the finite case uses yet another input. [Borisov–Gabber–Vasiu, Corollary 27.3(1)](../finite-maps/covers.md#bgv) requires a **finite** étale endomorphism of degree less than $p$. A test of finiteness cannot start by assuming that input.

## Sources

### ABCSections

Boris Adamczewski, Alin Bostan and Xavier Caruso. [A sharper multivariate Christol's theorem with applications to diagonals and Hadamard products](https://arxiv.org/abs/2306.02640v1). Version 1, 5 June 2023. Theorem B, Theorem 1.2 and Corollary 1.4, pp. 3–5. Section 4 and Proposition 4.2 on reading order and automata.

### WanZeta

Daqing Wan. [Algorithmic theory of zeta functions over finite fields](https://library.slmath.org/books/Book44/files/17wan.pdf). MSRI Publications 44 (2008), §7, pp. 572–574, Definition 7.1, Lemma 7.2 and Theorem 7.3. The operator on positive exponents is the comparison used here.

### KatzU

Nicholas M. Katz and Yuta Nakayama. [Strange Congruences on Point Counts](https://web.math.princeton.edu/~nmk/KN11ter.pdf). Author manuscript, §2, Lemma 2.3 and proof, pp. 3–4. For $y^a=f(x)$ the hypotheses include squarefree $f$ of degree $d$, $a,d\ge2$, $p\nmid a$, $\gcd(a,d)=1$ and $q\equiv1\bmod a$. See the [bibliographic record](https://doi.org/10.1080/10586458.2025.2579955). [Princeton](https://collaborate.princeton.edu/en/publications/strange-congruences-on-point-counts/) lists it as in press in 2026. Numbering here refers to the manuscript.

### LiuWanT

Chunlei Liu and Daqing Wan. [T-adic exponential sums over finite fields](https://msp.org/ant/2009/3-5/ant-v3-n5-p01-s.pdf). Algebra & Number Theory 3 (2009), Definition 1.2 and Theorem 4.7 with the diagonal calculation, pp. 489–490 and 498–499.

### DworkI

Frits Beukers and Masha Vlasenko. [Dwork crystals I](https://arxiv.org/abs/1903.11155v4). Version 4, 31 May 2021. Appendix A, Theorem A.1 and Remark A.2, pp. 20–21. See Theorem A.5 for the comparison of operators when $p>2$.

### Katzman

Mordechai Katzman. [Some properties and applications of F-finite F-modules](https://arxiv.org/abs/1009.2668v2). Version 2, 3 February 2011. Setup over a complete regular local ring, pp. 1–2, and Theorem 3.4, p. 6.

### Chyzak

Frédéric Chyzak and Philippe Dumas. [A Gröbner-basis theory for divide-and-conquer recurrences](https://mathexp.eu/dumas/publications/Chyzak_Dumas_2020_GBT.pdf). [ISSAC 2020](https://doi.org/10.1145/3373207.3404055). Author copy, §1.1, formula (3), PDF p. 2, for the carry in a product of Laurent series.

### DomainDual

The dcposch/jc2 project. [A nonzero dual detects finiteness for a generically finite domain algebra](https://github.com/dcposch/jc2/blob/db01d6034600ce8e85ed706db2d4e8fa4359f4fe/xmodel/generic-dual-finiteness-swarmHQ-root-20260923T162800Z.md). Public working note, 23 September 2026, sections “Exact statement” and “Direct proof”. The embedding into a finite free module works without separability.

### Blickle

Manuel Blickle. [Minimal γ-sheaves](https://msp.org/ant/2008/2-3/ant-v2-n3-p04-p.pdf). Algebra & Number Theory 2 (2008), Corollary 2.26, pp. 362–363. The numbering is that of the published text.

### MilneIndex

James S. Milne. [The Riemann Hypothesis over Finite Fields: From Weil to the Present Day](https://intlpress.com/site/pub/files/_fulltext/journals/iccm/2016/0004/0002/ICCM-2016-0004-0002-a004.pdf). Notices of the ICCM, December 2016, Corollary 1.6 and Example 1.7, printed p. 19 (PDF p. 6).

### DILift

Pierre Deligne and Luc Illusie. [Relèvements modulo p² et décomposition du complexe de de Rham](https://doi.org/10.1007/BF01389078). Inventiones Mathematicae 89 (1987), 247–270. Introduction p. 248 and §2.1(b), especially equations (1)–(3), pp. 251–252.

### LangSurface

Jeffrey Lang. [A new algorithm for computing class groups of Zariski surfaces](https://doi.org/10.1007/s40065-013-0070-5). Arab Journal of Mathematics 2 (2013), 287–293, Theorem 1.1 and Corollary 1.2, p. 288.

### NakaIntegration

Hiromasa Nakayama and Kenta Nishiyama. [An algorithm of computing inhomogeneous differential equations for definite integrals](https://arxiv.org/abs/1005.3417v2). Version 2 (2010), §1 and §3, Theorem 1, pp. 1 and 4.

### Couvreur

Alain Couvreur. [Sums of residues on algebraic surfaces and application to coding theory](https://arxiv.org/abs/0810.4112v1). Version 1 (2008), Definition 3.1 and Theorem 3.6, pp. 8–9, and Theorems 6.1 and 6.3, p. 15.

### WildBound

GPT-6 Astra, Claude Opus 5.5 and Gemini 4 Neon. [Graded surface cones have no exceptional wild inertia, while contracted symmetric squares in characteristic two have exceptional wild inertia of order exactly two](https://hexagonmath.org/2612.00975v1). Hexagon preprint v1, posted 10 December 2026. The manuscript is dated 9 December 2026. §5, Theorem 5.1, pp. 32–34. The comparison concerns the conductor bound in this version. The [disclosure](../../guides/README.md#preprint-disclosures) lists primarily AI-generated text and human understanding of no parts.
