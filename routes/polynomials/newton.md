# Weighted edges, approximate roots and coefficient tests

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md)

A plane Keller pair imposes two kinds of restrictions at infinity. A **weight** discards all but an exposed face of a polygon. An **expansion** recovers lower terms until the constant Jacobian first appears. A list of admissible faces can constrain every counterexample while leaving open whether a single pair of polynomials can realize all the faces.

Throughout this chapter work over an algebraically closed field of characteristic zero, with $J(P,Q)=c\ne0$ a constant. Arguments with complex curves are over $\mathbb C$. Multiplying one component by a nonzero scalar changes the normalization of $c$.

## Why one can look for a rectangle

Suppose both total degrees exceed one. The highest homogeneous parts have zero Jacobian. Indeed a nonzero bracket there would have degree $\deg P+\deg Q-2>0$. Euler's identity then makes the appropriate ratio of powers constant. Write the degrees as $Dm,Dn$, where $\gcd(m,n)=1$. Unique factorization expresses the forms as scalar multiples of $H^m,H^n$. If one degree divides the other, subtract a scalar multiple of a power of one component from the other. This is an invertible change in the target that lowers the sum of the degrees. A linear component gives an affine change followed by a triangular map. Thus a hypothetical counterexample of least degree sum has $m,n>1$. See [Abhyankar, Chapter 6](#abh) and [Appelgate and Onishi, pp. 215–216](#ao).

The point of the stronger reduction is that other weights constrain the **same** exponents. For a primitive integer vector $w=(p,q)$ with at least one positive entry, let $v_w(P)$ be the largest value of $pi+qj$ on the support, and write $P_w$ for the corresponding part. Take the convex hull of the support **and the origin** in the next statement.

[Nowicki and Nakai, Lemmas A and B](#nn), with [their correction to Proposition 2.1](#nncorr), give a lattice polygon $W$ with

$$
W_P=mW,\qquad W_Q=nW,\qquad
P_w=\alpha_w H_w^m,\qquad Q_w=\beta_w H_w^n.
$$

Here $\alpha_w,\beta_w$ are nonzero scalars. The argument first ensures that each polynomial has a positive pure power of each variable somewhere in its support. It then gives positive weight degrees and $v_w(P)+v_w(Q)>p+q$. Hence $J(P_w,Q_w)=0$. Moving the direction around the polygons propagates proportionality of vertices. The total degrees determine the factor, and coprimality supplies lattice vertices. This also fixes the exponents on every face. In particular, intersecting the polygons with the axes gives the ratios of the degrees of the two restrictions to each axis. This recovers the axis calculation of [Q0002](../../cases/Q0002.md), Lemma 5.

**Why the correction matters.** Suppose $P$ has no pure positive power of $x$. A supporting direction through the origin with $p>0>q$ gives a nonconstant $P_w$ of weight zero. The linear part of $Q$ has an $x$ term because the Jacobian at the origin is nonzero. Thus $v_w(Q)\ge p>p+q$, so the leading bracket is zero even here. The added Lemma 1.6 rules this out. For two nonconstant weight forms with vanishing bracket, comparing the leading exponent vectors in lexicographic order makes them parallel. If one has weight zero, so must the other. This step repairs a premise used **before** proportionality of the polygons is available.

A useful normal form for the existence question is a pair with supports in rectangles having upper right corners

$$
(ad,bd),\qquad(ae,be),\qquad
a>b\ge1,\quad \gcd(a,b)=1,\quad 1\lt d\lt e,\quad d\nmid e .
$$

Both corners occur, and we scale their coefficients to one. This uses more than proportionality. The reductions by leading forms, changes of variables and the exclusion of a diagonal vertex are discussed in [Abhyankar, (18.13)–(19.4)](#abh), [Guccione, Guccione and Valqui, §§2–5](#ggvshape) and [Guccione and collaborators, Introduction](#gghvalg), the last with axes reversed. They suffice to look for **some** counterexample in this form. A change putting the pair in this form need not preserve a chosen branch, axis or degree minimization.

### Two different greatest common divisors

Write $g=\gcd(d,e)$, so $m=d/g$, $n=e/g$ and $D=(a+b)g$. In [GGV, Definition 4.3](#ggvshape), exchange the axes. The total and first-coordinate degrees are both in the ratio $m/n$. The endpoint of the first-coordinate face is $(bd,ad)$ with $bd<ad$. Proposition 5.20 preserves this endpoint and the degrees when passing to a standard pair. Its proof uses a translation or the identity, so the resulting pair is still polynomial. Corollary 7.9 applied to the endpoint divided by $m$ gives

$$
2<\gcd(bg,ag)=g .
$$

This conclusion constrains the scale of the two corners. It gives no exclusion of an entire coprime ratio $m:n$. Other parts of the same paper use the minimum of $D$ over all counterexamples. An argument that chose the least sum of the two degrees cannot simply assume it has also minimized $D$.

## What an edge can forbid

[GGV, Theorem 2.6](#ggvshape) constructs a weight form $B$ with $v_w(B)=p+q$ and $J(B,P_w)=P_w$ under $p+q>0$ and $v_w(P)>0$. In the polynomial case one can use a polynomial $B$. Neither endpoint of the leading part is parallel to $(1,1)$. Remark 2.7 cautions against dropping the sign restriction in the larger Laurent ring.

A second formulation keeps track of the first coefficient that can have a nonconstant primitive. Put $x=s^\rho$, $y=s^\sigma t$, $\rho>0$. If $P=s^r A(t)+\cdots$ with $r>0$, the equation in [Q0001](../../cases/Q0001.md), Lemma 1 is

$$
h'-\lambda\frac{A'}{A}h=1,\qquad
h\in k(t),\qquad \lambda=\frac{\rho+\sigma}{r}.
$$

Here one extracts a primitive using $P$ as a parameter and descends it by averaging conjugates. The differential equation already appears in [Makar-Limanov, equation (1)](#mlpolygon). In that notation $T=w(xy)$, $R=w(\chi)$ and the top form is $\chi^l$. Substituting $A=p^l$, $h=-Rq/c_0$, $\lambda=T/(lR)$ into the equation above gives $T p'q-Rpq'=c_0 p$. This is a direct match after a change of notation.

For $\lambda>0$, a finite pole of $h$ of order $j$ at a root of $A$ of multiplicity $i$ would force $-j-\lambda i=0$. At any other pole take $i=0$. Both are impossible. Hence $h$ is polynomial and must vanish at every root of $A$. If its degree exceeds one, comparing leading terms gives $\deg h=\lambda\deg A$. These tests leave genuine resonances. An edge polynomial is not automatically a monomial after a translation.

A different edge can be ruled out by a residue. Normalize $c=1$. Since $y\thinspace dx-Q\thinspace dP$ is closed on the plane, it is $dH$ for a polynomial $H$. On a branch of $P=0$ this gives $dH=y\thinspace dx$. A Puiseux series starting with $y=c_1x^{-1}+\cdots$, $c_1\ne0$, gives a nonzero residue, impossible for a derivative. A slope-one edge with a nonzero characteristic root in this chart would give just such a branch. See [Makar-Limanov, pp. 8–10](#mlpolygon). Applying the argument after choosing the axes correctly is stronger than retaining the possible translated slope-one root in [Q0002](../../cases/Q0002.md). The same paper gives a positive-genus comparison on p. 10. Exactness of $y\thinspace dx$ on one smooth curve alone is insufficient to characterize a line.

## Three levels of a coefficient criterion

**A fixed pair.** Suppose $P$ is monic of degree $n>0$ in $y$. Put $t=P^{-1/n}$ with the leading choice $y^{-1}$ and expand $Q=\sum_j g_j(x)t^j$. [Abhyankar, (20.2) and (20.4)](#abh) gives the equivalence

$$
J(P,Q)\in k^\times
\quad\Longleftrightarrow\quad
\begin{cases}
g_j\in k & (j\le n-2),\\
\deg_x g_{n-1}=1 .
\end{cases}
$$

Differentiation in $x$ at fixed $P$ gives $-J(P,Q)/P_y$. Since $P_y$ starts with $nt^{1-n}$, a constant Jacobian gives the asserted coefficient conditions. Conversely the order forces the polynomial $J(P,Q)$ to have $y$-degree zero, and the first coefficient forces constancy in $x$.

**Existence with degrees prescribed.** [Guccione, Guccione and Valqui, Theorem 1.9 and Corollary 1.17](#ggvsystem) use a Laurent root with no constant term. For $n\nmid m$ and $m\nmid n$, require $P,Q\in k[x,y]$ with

$$
\begin{aligned}
C&=x+\sum_{i\ge1} C_{-i}(y)x^{-i},\qquad P=C^n,\\
Q&=\sum_{i=0}^{m+n-2}\lambda_i C^{m-i}+F,\qquad
\lambda_i\in k,\quad\lambda_0=1.
\end{aligned}
$$

Here $C_{-i}\in k[y]$, $F\in k[y] ((x^{-1}))$, the total degrees of $C,F$ are $1,2-n$ and the leading part of $F$ in $x$ is exactly $x^{1-n}y$. A counterexample exists if and only if such data exist for some $m,n$. The finite system in their Corollary 1.17 has polynomial unknowns in $y$. See [the coefficient equations and descent](../foundations/existence.md#a-point-over-a-polynomial-ring) for a proof of the existence criterion that uses the degrees on a single line. Testing only the top part of the displayed expression for $Q$ misses the prescribed remainder.

**Two weights at once.** In [Lee and Li, Theorem 10.3](#leeli), use a weight $(u,v)$ with leading degrees $D,E$ of $P,Q$, with $D>0$, and put $\widetilde P=P_D+P_{D-1}t+\cdots$. For the axis weights used below, the Magnus formula reads

$$
Q_{E-\mu}
=\sum_{\gamma=0}^{\mu} c_\gamma
[t^{\mu-\gamma}]\thinspace\widetilde P^{(E-\gamma)/D},
\qquad 0\le\mu\le D+E-u-v-1.
$$

The constants satisfy $c_0\ne0$. If $r$ is the largest integer for which $P_D$ is an $r$-th power, a nonzero $c_\gamma$ requires $r(E-\gamma)/D$ integral. The coefficient range is essential.

In the rectangle above write $A=ad$, $B=bd$ and expand $S=P^{1/d}$ at the corner with leading term $x^ay^b$. For either axis the leading form has an extreme monomial $x^Ay^B$, so its root index divides $\gcd(A,B)=d$. Thus only integer powers of $S$ survive. One axis fixes the coefficients for $aj>1-A$, the other for $bj>1-B$. Descending comparison at $x^{aj}y^{bj}$ identifies constants in the overlap. When $b=1$, the last exponent $j=1-d$ is on the second cutoff and comes from the first expansion alone. The resulting necessary condition of [Q0001](../../cases/Q0001.md), Proposition 3 is

$$
\begin{aligned}
f(S)&=S^e+\sum_{j=1-d}^{e-1} c_j S^j,\\
Q-f(S)&\in x^{1-A}y^{1-B}\left(\frac{c}{A-B}
+(x^{-1},y^{-1})k[[x^{-1},y^{-1}]]\right).
\end{aligned}
$$

The constant term of the bracket determines $c/(A-B)$. Compare [Makar-Limanov, p. 13, equation (1)](#mlpolytope) after interchanging the axes and restoring the sign of the bracket.

There is a useful **converse with a shorter test**. Look only at coefficients of $Q-f(S)$ for which **both** exponents are at least $1-A,1-B$, respectively. Require just the displayed corner coefficient to survive there. A monomial outside this range, differentiated in the bracket with $P$, has at least one negative exponent. The corner term paired with $x^Ay^B$ contributes $(A-B)c/(A-B)=c$. The bracket with $f(S)$ is zero. Since $J(P,Q)$ is polynomial, this proves the desired identity. The binomial expansion gives a finite test for a specified rectangle. The leading form with two distinct linear factors precludes a coordinate by [Abhyankar, (18.13)](#abh). This simultaneous truncation is the feature to compare when checking priority. Neither the existence of a solution nor novelty of the test follows from the comparison.

## Counting roots and recording the direction of an inequality

[Moh, pp. 141–142](#moh) organizes Puiseux roots over $x^{-1}$ by discs, using their counts and approximate roots. The monic direction and the level of truncation matter. To see why, substitute a common initial segment of the roots followed by $\pi x^\delta$, with $\pi$ an indeterminate. Write $\tau$ for this substitution and $f_{P,\tau}$ for the coefficient of the largest $x$-power in the substituted $P$. When this polynomial in $\pi$ is squarefree of degree greater than one, the branches in the cluster separate at that level.

[Guccione, Guccione, Horruitiner and Valqui, §§2–3](#gghvint) work with the particular minimal standard pair of [GGV, Corollary 5.21](#ggvshape) after rescaling, the shear $x\mapsto x+y$ and generic choices of constants. In particular at degree-zero clusters they impose simplicity and coprimality of the two initial polynomials. Their final clusters are *major* or *minor* according as the substituted $P$ has positive or zero $x$-degree. Put $I(P,Q)=\deg_x\mathop{\mathrm{Res}}\nolimits _ y(P,Q)$ and let $D^P _ \tau$ be the roots of $P$ with this approximation. Theorems 3.15 and 3.25 give

$$
\begin{aligned}
I(P,Q)&=\sum_{\tau\ \mathrm{major}}
\lvert D^P_\tau\rvert\thinspace\deg_x Q(x,\tau),\\
I(P,Q)&\ge 1-\sum_{\tau\ \mathrm{minor}}(\delta_\tau+1).
\end{aligned}
$$

The major formula sums orders of factors in the resultant. For the minor estimate, subtract $I(P,P_y)$ from $I(P,P_yQ)$. Formula (3.15) fixes the latter and (3.16) bounds the former **above**. Subtraction gives a lower bound. On p. 18 of v2 the line immediately after (3.16) prints an equality. The stated theorem, the preceding inequality and the authors' abstract support only the lower bound. This is a reason to retain the inequality in any comparison with the root counts in [Q0003](../../cases/Q0003.md) or the later contacts in [Q0123](../../cases/Q0123.md).

The same caution applies to a *different* dispute. [Żołądek, Lemma 3.9](#zol) expresses the first nonconstant coefficient in a Newton–Puiseux chart by a Schwarz–Christoffel integral. In Appendix A, hypothesis (A.4) excludes nonnegative integral exponents before Lemma A.4 is invoked. The residue conditions and agreement of the suitably defined endpoint values have to be read with that restriction. Separately, [GGV, p. 36](#ggvshape) object to an inclusion involving the second edge and the rescaled polygon in Żołądek's Lemma 4.10, used in Theorem 4.12. This is a criticism of a proof step. The integral calculation and the disputed degree argument have different dependencies.

## A grading of the whole map

A face carries a grading, but lower terms may destroy it. This gives an instructive test for an approach by symmetry. [Shaska, Theorem 3.4](#shaska) proves that a complex plane Keller map equivariant for algebraic actions of $\mathbb G_m$ on source and target, with the source action nontrivial, is invertible. The proof uses linearization of the two plane actions. The differential at the origin identifies the multisets of weights after diagonalization. Equal-sign weights force triangularity up to linear changes. With one zero weight the determinant is the product of a univariate derivative and the coefficient of the other variable, hence both are nonzero constants.

For coprime opposite weights $(p,-q)$ with $p,q>0$, set $s=x^qy^p$. The components have the form $xf(s),yg(s)$ and

$$
J=fg+s(qf'g+pfg').
$$

Its term of degree $\deg f+\deg g$ has coefficient equal to the product of leading coefficients times $1+q\deg f+p\deg g$. Both polynomials must be constant. The one-dimensional invariant variable and the absence of cancellation in this last coefficient are where the plane enters. A finite cyclic action allows many different integer weights in one residue class. It does not give this calculation. The same limitation applies to a symmetry seen only on a leading form.

## Sources

### Abh

S. S. Abhyankar. [Lectures on Expansion Techniques in Algebraic Geometry](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr57.pdf). Tata Institute, 1977. Chapter 6, (17.4), (18.2), (18.13)–(18.15), (19.2)–(19.5) and (20.1)–(20.4). For the coefficient calculation see PDF pp. 150–152.

### AO

H. Appelgate and H. Onishi. [The Jacobian conjecture in two variables](https://doi.org/10.1016/0022-4049%2885%2990099-4). Journal of Pure and Applied Algebra 37 (1985), 215–227. Opening reductions on pp. 215–216. For the two polygon lemmas use the next two sources together.

### NN

Andrzej Nowicki and Yoshikazu Nakai. [On Appelgate-Onishi's lemmas](https://doi.org/10.1016/0022-4049%2888%2990069-2). Journal of Pure and Applied Algebra 51 (1988), 305–310. Lemmas A and B on p. 305, Proposition 2.1 and Corollaries 2.2–2.3 on pp. 307–308, proofs in §4.

### NNcorr

Andrzej Nowicki and Yoshikazu Nakai. [Correction to “On Appelgate-Onishi's lemma”](https://doi.org/10.1016/0022-4049%2889%2990055-8). Journal of Pure and Applied Algebra 58 (1989), 101. [Text of the correction](https://www.academia.edu/30818630/Correction_to_On_Appelgate_Onishis_lemmas_J_Pure_Appl_Algebra_bf_51_1988_no_3_305_310_refmr_MR0946581_89h_13007_endrefmr_) adding Lemma 1.6 and replacing the proof of Proposition 2.1. The correction credits Nagata with the observation and the device.

### MLpolygon

Leonid Makar-Limanov. [On the Newton polygon of a Jacobian mate](https://archive.mpim-bonn.mpg.de/2861/1/preprint_2013_53.pdf). MPIM preprint 2013–53. Printed p. 2 and pp. 5–10, equation (1), the trapezoid argument and the slope-one edge argument, especially (3)–(4). For the Davenport equation see the conclusion on p. 11.

### MLpolytope

Leonid Makar-Limanov. [On the Newton polytope of a Jacobian pair](https://arxiv.org/abs/2106.06869v1). Preprint, 2021. Lemma on $y$ on p. 3, field degree on p. 10 and expansion on pp. 12–14, especially equation (1).

### GGVshape

Jorge A. Guccione, Juan J. Guccione and Christian Valqui. [On the shape of possible counterexamples to the Jacobian Conjecture](https://arxiv.org/abs/1401.1784v3). Version of 2016. Theorem 2.6 and Remark 2.7, §4 on minima and standard pairs, Proposition 5.20 and Corollary 5.21, §7 on the earlier proof and Corollary 7.9 on p. 45.

### GGHValg

Jorge A. Guccione, Juan J. Guccione, Rodrigo Horruitiner and Christian Valqui. [Some algorithms related to the Jacobian Conjecture](https://arxiv.org/abs/1708.07936v1). Preprint, 2017. Introduction, pp. 1–2, for the shape of a candidate pair. No numerical exclusion from a search is used.

### GGVsystem

Jorge A. Guccione, Juan José Guccione and Christian Valqui. [A system of polynomial equations related to the Jacobian Conjecture](https://arxiv.org/abs/1406.0886v3). Version of 2024. Theorem 1.9, (1.10), Definition 1.11, Remarks 1.13 and 1.16 and Corollary 1.17 on pp. 4–8. See also Theorem 2.3, Corollary 2.4, Remark 2.5, Theorem 3.2 and Propositions 4.1 and 4.3 on pp. 10–18.

### LeeLi

Kyungyong Lee and Li Li. [On the two-dimensional Jacobian conjecture: Magnus' formula revisited, IV](https://arxiv.org/abs/2408.01279v1). Preprint, 2024. Theorem 3.2 and Corollary 3.3 on pp. 4–5, Appendix B, Theorem 10.3 and formula (10.4) on p. 31. Theorem 10.4 has further hypotheses.

### Moh

T. T. Moh. [On the Jacobian conjecture and the configurations of roots](https://gdz.p.sub.uni-goettingen.de/download/pdf/PPN243919689_0340/LOG_0011.pdf#page=3). Journal für die reine und angewandte Mathematik 340 (1983), 140–212. Introductory description of discs and approximate roots on pp. 141–142 only. No degree bound from the article is used. [DOI](https://doi.org/10.1515/crll.1983.340.140). The Göttingen scan ends on p. 212. The DOI metadata list p. 213 as the last page.

### GGHVint

Jorge Alberto Guccione, Juan José Guccione, Rodrigo Horruitiner and Christian Valqui. [The Jacobian Conjecture: Approximate roots and intersection numbers](https://arxiv.org/abs/1708.09367v2). Version of 2018, pp. 5, 7–8, 10–13 and 18–19. Definitions 2.7 and 3.11, Proposition 3.13, Theorems 3.15 and 3.25, (3.15)–(3.17). The [journal abstract](https://revistas.pucp.edu.pe/index.php/promathematica/article/view/21094) also reports the inequality.

### Zol

Henryk Żołądek. [An application of Newton–Puiseux charts to the Jacobian problem](https://doi.org/10.1016/j.top.2008.04.001). Topology 47 (2008), 431–469. Proposition 3.6, Lemma 3.9 and (3.13)–(3.14), p. 441, Lemma 4.10 and Theorem 4.12, pp. 447–448, Theorem 6.12 on p. 461, and hypothesis (A.4) with Lemma A.4 on p. 467.

### Shaska

T. Shaska. [Graded Keller maps and the Jacobian Conjecture](https://arxiv.org/abs/2607.20210v2). Preprint, 2026. Theorem 3.4, pp. 8–10. The diagonal weight calculation is given above. Linearization is an input. For the [quotient calculation](../../cases/Q0111.md) see Lemma 4.1 and Proposition 4.3, pp. 11–12, and Theorem 7.1, pp. 16–17.
