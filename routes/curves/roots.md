# Constant units on a cyclic cover

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

Given a nonconstant irreducible $f\in\mathbb C[x,y]$, put

$$
X=\mathop{\mathrm{Spec}}\nolimits\mathbb C[x,y,s]/(s^r-f),\qquad r>1 .
$$

Every invertible regular function on $X$ is constant. This is the plane case over $\mathbb C$ of [Ford, Conjecture 2.9](generic.md#fordunits), established in the cited result of Ma Yicen and checked below by a special argument. It matters for a question about fields of definition. If the first component of a polynomial map is $P$, extracting a root of $P-c$ is a particular base change on its generic fiber. A regular function on the resulting curve with nowhere vanishing derivative can be compared with the relative form dual to $J(P,-)$ by taking a ratio. The ratio is a unit.

## The literature and the input needed here

* [Ford, §2](generic.md#fordunits) studies the unit group under the action of the covering group. Theorems 2.10 and 2.12 give constant units for prime degree and degree four, respectively, under the irreducibility hypothesis.
* [Ma Yicen, Theorem 15.2 and Corollaries 15.6–15.7](#maunits) give an affirmative answer for polynomial bases in characteristic zero in a December 2026 manuscript. The argument for the unit theorem is local to §15 and can be read separately from the author's claims about homology planes. The following is a check of the two-variable case needed here. We make no assessment of that manuscript as a whole.

For orientation, Theorem 15.2 assumes a smooth connected complex quasi-projective base $S$ of positive dimension with only constant units, $H^2(S,\mathbb C)=0$, and $\mathop{\mathrm{Pic}}\nolimits(S)[r]=0$. The divisor of the function under the radical must be smooth, connected, nonempty and reduced, with just one component. Corollary 15.6 removes the singular locus of an irreducible branch hypersurface in affine space, applies the theorem and restricts any unit to this dense open set. In the plane one removes only finitely many points. The connectedness condition has content. For $s^2=x^2-1$ the functions $x+s$ and $x-s$ are mutual inverses.

**From logarithmic forms to a curve.** In the nonreal character case Ma takes two complex linear combinations of logarithmic differentials of units. These combinations have opposite characters. Their wedge has trivial class since it is invariant and the quotient has zero second cohomology. [Dimca, Theorem 4.1](#dimlog) gives the degeneration that detects a logarithmic form in cohomology. [Proposition 4.5](#dimlog) relates maximal isotropic subspaces of dimension at least two to fibrations onto curves with at least two independent logarithmic one-forms. Distinct such spaces intersect trivially. The common eigenline makes the fibration equivariant by uniqueness. Nonzero residues then force at least two punctures on the curve.

## A verification for a polynomial in two variables

The following argument for [Q0074](../../cases/Q0074.md) uses the function field in place of the logarithmic fibration theorem in this special case. The subsequent branch count follows Ma. The constant-unit conclusion is credited to the source above.

**First obtain a curve.** The valuation of $f$ along its divisor gives irreducibility of the equation of $X$. The hypersurface is normal because its singularities are isolated. The cyclic group $G$ acts by $s\mapsto\zeta_r s$. The lattice of units modulo constants has finite rank, by the divisor map along a boundary on a smooth projective model. This is injective since a function with zero divisor on a projective model is constant. Units and their inverses pull back to regular functions on the resolution over $X$. The invariant part of the lattice is zero by taking norms to the plane.

Suppose the lattice is nonzero. Choose a rational irreducible subrepresentation and representatives $u_j$ for a basis of its intersection with the integral lattice. If it is the sign representation there is one unit and its field has transcendence degree one. Otherwise there are distinct nonreal inverse eigenvalues. Take eigenforms

$$
\alpha=\sum_j a_j\thinspace d\log u_j,\qquad
\beta=\sum_j\bar a_j\thinspace d\log u_j .
$$

Only the coefficients are conjugated. The forms are independent over $\mathbb C$ because residues record the boundary orders. Take the eigenvector over a cyclotomic field. Its Galois conjugates span the rational irreducible representation after scalar extension, so no rational row annihilates it. In particular its entries $a_j$ are linearly independent over $\mathbb Q$.

The wedge $\alpha\wedge\beta$ is invariant and comes from a rational two-form on the plane. If the latter has order $j$ at a divisor and an extension of that valuation has ramification index $e$, the pullback has order

$$
e(j+1)-1 .
$$

Write the base uniformizer as the $e$-th power of a uniformizer upstairs times a unit and choose a separating variable on the divisor. Characteristic zero gives the displayed order on differentiating. On the affine part the pullback is regular at every prime divisor. Over the line at infinity it has at worst a simple pole since it is a wedge of logarithmic differentials. The form downstairs is therefore regular on the affine plane with at worst a simple pole at infinity. Such a form is zero since $dx\wedge dy$ has order $-3$ at infinity.

Thus $\beta=h\alpha$ for a nonconstant rational function $h$, and closedness gives $dh\wedge\alpha=0$. Choose one component of the geometric generic fiber of $h$ and its smooth projective model. In the resulting function field over $\overline{\mathbb C(h)}$ the relative differential given by $\alpha$ is zero, since $\alpha$ is a rational multiple of $dh$. At each place its residue is $\sum_j a_j\mathop{\mathrm{ord}}\nolimits(u_j)$. Rational independence forces every order to vanish. Hence each $u_j$ is algebraic over $\mathbb C(h)$. The units chosen above generate a field of transcendence degree one in either character case.

**Take the quotient.** Normalize the affine curve with coordinate ring $\mathbb C[u_j^{\pm1}:j]$ in the relative algebraic closure of its field in $\mathbb C(X)$. Normality of $X$ makes all elements of the normalization regular there. The resulting map is equivariant since each translate of a unit is a constant times a monomial in the units. Its image is open in the smooth curve, by dominance and constructibility in dimension one. Restrict the target to the image $C$. This is an affine curve with at least two punctures since it has a nonconstant unit. The group acts nontrivially on $C$.

The quotient curve is dominated by the plane, hence rational by restriction to a general line and Lüroth's theorem. It has constant units by pullback to the plane, so it is an affine line. Write $g\in\mathbb C[x,y]$ for the resulting map from the plane. The field $\mathbb C(g)$ is relatively algebraically closed in $\mathbb C(x,y)$. Indeed an invariant element algebraic over the invariant subfield of $\mathbb C(C)$ belongs to $\mathbb C(C)$ by its relative algebraic closedness, and hence to that invariant subfield.

**Count the branches.** Let $d>1$ be the order of the effective group on $C$. The divisor $s=0$ is irreducible and fixed pointwise. Its image on $C$ lies in a finite fixed set, hence is one point, totally ramified over a value $b_0$ of the affine line. Any other finite branch value $b$ has a common ramification index $e>1$. The cover of the plane is étale over $g=b$, so every factor of $g-b$ has multiplicity divisible by $e$. This follows by comparing the two pullbacks of the divisor of the point $b$ on the quotient line. By unique factorization $g-b$ is a constant times an $e$-th power. This contradicts the relative algebraic closedness of $\mathbb C(g)$, since $g-b$ has order one at $b$ in that field.

The quotient is finite, so the punctures of $C$ are exactly the points over infinity. For their number $l\ge2$, Riemann–Hurwitz gives

$$
2g(C)-2=-2d+(d-1)+(d-l)=-1-l<-2 .
$$

The contradiction proves $\mathcal O(X)^\times=\mathbb C^\times$.

## Passing to the generic fiber

If $f=P-c$ and every $P-b$ is irreducible, all $s-a$ are prime in the ring of $X$. Their quotients have equation $P=c+a^r$. Every unit after localization by $\mathbb C[s]\setminus\lbrace0\rbrace$ therefore comes from $\mathbb C(s)^\times$. Repeatedly remove prime factors from a product equal to an element of the multiplicative set. This argument requires no factoriality of the cover. It does use all the fibers. For $P=xy$ and $c=1$, the polynomial $P-c$ is irreducible, yet $xy=1+s^r$ gives a nonconstant unit $x$ after localization. See [the extension to abelian fields](units.md#two-cases-in-which-units-stay-constant) for the application.

## Sources

### MaUnits

Ma Yicen. [Palka Negativity for Integral Homology Planes and Counterexamples in Rational Homology](https://hexagonmath.org/2612.01088v1). Hexagon preprint v1, posted 10 December 2026. [Section 15](https://hexagonmath.org/pdf/2612.01088v1#page=76), Lemma 15.1, Theorem 15.2, Remark 15.5 and Corollaries 15.6–15.7, pp. 76–79. We use only the constant-unit argument. The [disclosure](../../guides/README.md#preprint-disclosures) lists primarily AI-generated text and human understanding of some parts.

### DimLog

Alexandru Dimca. [Characteristic varieties and logarithmic differential 1-forms](https://arxiv.org/abs/0805.4377v3). Preprint, v3 (2008), Theorem 4.1, p. 8, definition of fibration and [Proposition 4.5](https://arxiv.org/pdf/0805.4377v3#page=10), pp. 10–11. The fibration in that statement is surjective with connected general fiber.
