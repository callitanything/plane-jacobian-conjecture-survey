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

## How large must a counterexample be

The bounds in this section concern the **degrees of the two polynomials**. The number $N$ of points in a general fiber is a different quantity. The automorphism $(x+y^d,y)$ has degree $d$ and $N=1$. Lower bounds for $N$ are in [the table of low geometric degrees](../curves/boundary.md#jaswal).

A first bound needs only the greatest common divisor. Start with any counterexample. While one degree divides the other, subtract a multiple of a power of one component from the other, as at the start of this chapter. This never raises the larger degree. It ends at a counterexample with degrees $mg$ and $ng$, $\gcd(m,n)=1$ and $m,n\ge2$. Heitmann's theorem, reproved in [GGV, §6](#ggvshape), gives $g\ge16$ for every counterexample. The larger of $m,n$ is at least three. Hence the original counterexample already has a component of degree at least $48$. The stronger bounds exclude individual shapes of the Newton polygon.

| Claim about $D=\max(\deg P,\deg Q)$ for a counterexample | Kind of evidence |
| --- | --- |
| $D>100$ | Journal article by [Moh](#moh), 1983. [Guccione and collaborators, pp. 1–2](#gghvdeg), note that it gives a detailed proof only for the smallest case, which has degree 64. |
| $D>104$ | [Nguyen, Theorem 3.6](#nguyendeg), with a journal version. The proof assumes Moh's bound. It also uses a theorem of Żołądek on greatest common divisors, discussed below. |
| $D\ge125$, or the degrees are 72 and 108 | [Guccione and collaborators, Theorem 2.1](#gghvdeg), a preprint of 2022. |
| $D\ge125$ | Two computer calculations, by [Helali](#helalideg) and by [Suzuki](#suzukideg). Both start from the reduction in the 2022 preprint. |
| $D>404$ | A [public Lean development](#leandeg) of 22 December 2026. We found no independent replay. |

**The step to 104.** Moh's bound leaves the degrees 101 to 104. For 102 and 104 Nguyen needs to exclude the greatest common divisors 34 and 26, each twice a prime. In case 4 of Theorem 3.6 the preprint gives $84$ twice where the third positive multiple of $26$ below $104$ is $78$. Indeed $\gcd(84,104)=4$ and $\gcd(78,104)=26$. A separate issue concerns the input, a theorem of Żołądek from 2008. [GGV, p. 2 and p. 36](#ggvshape), object to a lemma on which that theorem relies. Their own Corollary 7.9 excludes twice a prime only for the **smallest** greatest common divisor among all counterexamples. That is not a statement about a pair of prescribed degrees. We have not settled whether the step can be repaired.

**The step to 125.** The 2022 preprint lists ten shapes with $D\lt125$. It takes five as excluded in earlier work, excludes four more, and leaves one shape for the degrees 72 and 108. Helali and Suzuki report exact calculations that exclude it. Helali's description states that the bound 125 remains conditional on the correctness and completeness of the published reduction and on its faithful transcription. We did not run either calculation.

**The claim through 404.** The formal statement is short enough to compare with the conjecture. Let $K$ be a field of characteristic zero and let $P,Q\in K[x,y]$ have total degrees at most $404$. If $P_xQ_y-P_yQ_x$ is a nonzero constant, then the substitution homomorphism $K[x,y]\to K[x,y]$ with $x\mapsto P$, $y\mapsto Q$ is bijective. The development also derives the two polynomial identities of a two-sided inverse. This is JC(2) with a bound on the degree. The README reports that the finite lists of shapes are proved complete inside Lean and that only the three standard axioms occur. If an independent build confirms this, the bound does not depend on the 2022 reduction. We read the definitions and the final statements, and built nothing. See [how to read such a claim](../../guides/README.md#claimed-proofs-and-formal-proofs).

### A family excluded by residues

Most exclusions compare finitely many coefficients. The following argument of [Niedbala Giraudin](#residuefam) treats infinitely many pairs of degrees at once. It is a preprint whose author states that specialists have not examined it.

Let $m\ge2$ and $n=2m-1$. The family consists of standard pairs in the sense of [GGV, Definition 4.3](#ggvshape) with degrees $25m,25n$ and $J(P,Q)=\kappa\ne0$. In [Standing data 1.1](#residuefam) the starting triple is $((5,20),(1,0),(5,-1))$, and the next edge direction of $P$ counterclockwise from $(1,0)$ satisfies $(-1,1)\lt\mathrm{Succ}_P(1,0)\lt(-1,0)$. See [GGV, Definitions 3.4 and 6.2](#ggvshape). Lemma 3.1 uses this direction constraint. Put $t=xy^5$ and rescale as in (D1). On the edge with weight $5i-j$ the leading forms are $x^mh(t)^m$ and $\mu x^nh(t)^n$. Here $\mu\ne0$, the polynomial $h$ is monic of degree four, $h(0)\ne0$, and $h$ has a root of multiplicity exactly two. The proof rests on three facts from the preprint.

1. **The left side of the polygon (Lemma 3.1).** For some polynomial $g$ the substitution $x=zv^4+g(v)$, $y=v^{-1}$ turns $P,Q$ into polynomials $\widehat P,\widehat Q$ in $z,v$ whose bracket is $-\kappa v^2$.
2. **The right side (Corollary 4.2 and Lemma 4.3).** Let $\Gamma$ be a general fiber of $\widehat P$, completed to a smooth projective curve. At its places at infinity $y$ vanishes. A pole of $\widehat Q$ can occur only over a double root $c$ of $h$. If there is one, exactly two places lie over $c$. At them $y$ has orders $n$ and $1$, $\widehat Q$ has poles of orders $n$ and $1$, and $y\widehat Q$ takes the values $-G_c/n$ and $G_c$ with $G_c\ne0$. Moreover $G_c^3=C/U_c$, where $U_c$ is the coefficient of $(t-c)^2$ in $th(t)$ at $c$ and $C\ne0$ does not depend on $c$.
3. **Two double roots (Lemma 5.1).** If $h=(t-c_1)^2(t-c_2)^2$ with $c_1\ne c_2$, then $c_1^2-3c_1c_2+c_2^2=0$.

Consider the form $\omega=y^2\widehat Q\thinspace d\widehat Q$ on $\Gamma$. On the fiber

$$
d\widehat Q=-\kappa v^2\thinspace\frac{dv}{\widehat P_z},
$$

so the factor $v^2$ cancels $y^2=v^{-2}$ at the points with $v=0$. A general fiber has $\widehat P_z\ne0$ there. Thus $\omega$ is regular at all finite points, and also at each place at infinity where $\widehat Q$ is regular. At the remaining places write $\omega=(y\widehat Q)^2\thinspace d\widehat Q/\widehat Q$. A pole of order $r$ of $\widehat Q$ contributes the residue $-r$ of $d\widehat Q/\widehat Q$. The residue theorem gives

$$
0=\sum_c\left(-n\thinspace\frac{G_c^2}{n^2}-G_c^2\right)
=-\frac{2m}{2m-1}\sum_cG_c^2 .
$$

The sum runs over the double roots at which $\widehat Q$ has a pole. There are at most two.

* **None.** Then $\widehat Q$ is constant on each component of $\Gamma$, although $dP$ and $dQ$ are independent at every point of the plane.
* **One.** Then $G_c^2=0$, contrary to $G_c\ne0$.
* **Two.** Now $G_{c_1}^2=-G_{c_2}^2$. Cubing and using fact 2 gives $U_{c_1}^2=-U_{c_2}^2$. Since $U_{c_i}=c_i(c_1-c_2)^2$, this says $c_1^2+c_2^2=0$. Fact 3 then gives $c_1c_2=0$, contrary to $h(0)\ne0$.

Fact 3 comes from a differential equation. After removing constant multiples of powers of $P^{1/m}$ from $Q$, the first remaining coefficient yields a rational solution $\psi$ of $5u\psi'-4u'\psi=u$ with $u=th(t)$. Comparing leading terms at poles shows that $\psi$ is a polynomial. The same comparison at the roots of $u$ gives $\psi(0)=0$, $\psi'(0)=1$, $\psi(c_i)=0$, $\psi'(c_i)=-1/3$. The degree is at most four, so $\psi=t(t-c_1)(t-c_2)(\alpha t+\beta)$. The three derivatives determine $\alpha,\beta$ and leave exactly the condition on $c_1,c_2$.

We checked the residue calculation and the derivation of fact 3 from the differential equation. We did not check facts 1 and 2 or the classification that produces the family. The conclusion covers one shape. Another shape with degrees 50 and 75, for example, lies outside it.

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

Jorge A. Guccione, Juan J. Guccione and Christian Valqui. [On the shape of possible counterexamples to the Jacobian Conjecture](https://arxiv.org/abs/1401.1784v3). Version of 2016. Theorem 2.6 and Remark 2.7, Definition 3.4 on successors, §4 on minima and standard pairs, Proposition 5.20 and Corollary 5.21, Definition 6.2 on starting triples, §6 on the bound for the greatest common divisor, §7 on the earlier proof and Corollary 7.9 on p. 45.

### GGHValg

Jorge A. Guccione, Juan J. Guccione, Rodrigo Horruitiner and Christian Valqui. [Some algorithms related to the Jacobian Conjecture](https://arxiv.org/abs/1708.07936v1). Preprint, 2017. Introduction, pp. 1–2, for the shape of a candidate pair. No numerical exclusion from a search is used.

### GGVsystem

Jorge A. Guccione, Juan José Guccione and Christian Valqui. [A system of polynomial equations related to the Jacobian Conjecture](https://arxiv.org/abs/1406.0886v3). Version of 2024. Theorem 1.9, (1.10), Definition 1.11, Remarks 1.13 and 1.16 and Corollary 1.17 on pp. 4–8. See also Theorem 2.3, Corollary 2.4, Remark 2.5, Theorem 3.2 and Propositions 4.1 and 4.3 on pp. 10–18.

### LeeLi

Kyungyong Lee and Li Li. [On the two-dimensional Jacobian conjecture: Magnus' formula revisited, IV](https://arxiv.org/abs/2408.01279v1). Preprint, 2024. Theorem 3.2 and Corollary 3.3 on pp. 4–5, Appendix B, Theorem 10.3 and formula (10.4) on p. 31. Theorem 10.4 has further hypotheses.

### Moh

T. T. Moh. [On the Jacobian conjecture and the configurations of roots](https://gdz.p.sub.uni-goettingen.de/download/pdf/PPN243919689_0340/LOG_0011.pdf#page=3). Journal für die reine und angewandte Mathematik 340 (1983), 140–212. Introductory description of discs and approximate roots on pp. 141–142 only. The [degree bound](#how-large-must-a-counterexample-be) is quoted from the later papers named there. Its proof was not read. [DOI](https://doi.org/10.1515/crll.1983.340.140). The Göttingen scan ends on p. 212. The DOI metadata list p. 213 as the last page.

### GGHVdeg

Jorge A. Guccione, Juan J. Guccione, Rodrigo Horruitiner and Christian Valqui. [Increasing the degree of a possible counterexample to the Jacobian Conjecture from 100 to 108](https://arxiv.org/abs/2204.14178v1). Preprint, 2022. Introduction, Theorem 2.1, the table on p. 3 and §3, pp. 1–5. The calculations in §§4–6 were not checked.

### NguyenDeg

Nguyen Thi Bich Thuy. [Some classes satisfying the 2-dimensional Jacobian conjecture and a proof of the complex conjecture until degree 104](https://arxiv.org/abs/1902.05923v5). Version 5 (2025), §3, pp. 10–12, Theorems 3.1–3.6. The arXiv page names a [journal version](https://doi.org/10.2989/16073606.2025.2482655) in Quaestiones Mathematicae 48 (2025), which was not compared.

### HelaliDeg

Billel Helali. [Exact Computer-Assisted Exclusion of the (72,108) Frontier in the Two-Dimensional Jacobian Problem](https://doi.org/10.5281/zenodo.21479814). Zenodo, version 1.0.1, 21 July 2026. Only the depositor's description was read. No code was run.

### SuzukiDeg

Eiki Suzuki. [Exclusion of the (8,28) Newton-Polygon Case in the Plane Jacobian Conjecture](https://doi.org/10.5281/zenodo.21483635). Zenodo, version 1.1.4, 22 July 2026. Only the depositor's description was read. No code was run.

### LeanDeg

Siqi Liu. [A Lean proof of the Jacobian conjecture in two variables through degree 404](https://github.com/siqiliu-tsinghua/jc2/tree/330c2d843f7b4c6dbb2273a6e330c236340a276d). Public repository, revision of 22 December 2026. README, `J2/Basic.lean` with the definitions `Keller`, `IsAuto` and `JC₂`, `J2/Field404.lean` with `jc2_le_404_field`, and the restatement in `Checks/Field404.lean`. The README states that the project was completed with the assistance of an AI system. The proof files were not read and nothing was built.

### ResidueFam

David Niedbala Giraudin. [A residue obstruction for the whole family F2 in the plane Jacobian problem](https://hexagonmath.org/2611.00685v1). Hexagon preprint v1, dated 19 November 2026. Read in full, 5 pages. The [scope section](https://hexagonmath.org/pdf/2611.00685v1) says that the argument was checked only by the author with AI assistance.

### GGHVint

Jorge Alberto Guccione, Juan José Guccione, Rodrigo Horruitiner and Christian Valqui. [The Jacobian Conjecture: Approximate roots and intersection numbers](https://arxiv.org/abs/1708.09367v2). Version of 2018, pp. 5, 7–8, 10–13 and 18–19. Definitions 2.7 and 3.11, Proposition 3.13, Theorems 3.15 and 3.25, (3.15)–(3.17). The [journal abstract](https://revistas.pucp.edu.pe/index.php/promathematica/article/view/21094) also reports the inequality.

### Zol

Henryk Żołądek. [An application of Newton–Puiseux charts to the Jacobian problem](https://doi.org/10.1016/j.top.2008.04.001). Topology 47 (2008), 431–469. Proposition 3.6, Lemma 3.9 and (3.13)–(3.14), p. 441, Lemma 4.10 and Theorem 4.12, pp. 447–448, Theorem 6.12 on p. 461, and hypothesis (A.4) with Lemma A.4 on p. 467.

### Shaska

T. Shaska. [Graded Keller maps and the Jacobian Conjecture](https://arxiv.org/abs/2607.20210v2). Preprint, 2026. Theorem 3.4, pp. 8–10. The diagonal weight calculation is given above. Linearization is an input. For the [quotient calculation](../../cases/Q0111.md) see Lemma 4.1 and Proposition 4.3, pp. 11–12, and Theorem 7.1, pp. 16–17.
