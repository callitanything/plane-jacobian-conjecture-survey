# How large is the space of plane Keller maps?

[Survey](../../README.md) · [Statements and existence](../README.md#statements-and-existence) · [Notation](../../guides/README.md) · [Sources](#sources)

Could dimension alone force a counterexample? Put all maps of degree at most $d$ in coefficient space. If the determinant-one locus has larger dimension than its automorphism locus, the difference is nonempty. This is one of the suggestions in [Peretz, pp. 180–183](#peretzvar). There is also a proof strategy in the opposite direction. If the dimensions agree and the larger space is irreducible, closedness of the automorphism locus settles that degree bound. See [Bass, Connell and Wright, I, Corollary (1.6) and Remark (1.7)](scope.md#bcw).

The plane presents a difficulty for **both** arguments. [Furter](#furter) proves reducibility of the automorphism variety from degree bound four onwards. A calculation in [Q0122](../../cases/Q0122.md) gives equality of the two dimensions at every degree bound. We give the argument in detail below. It also bounds the dimension of the locus where a counterexample could still occur.

## The ambient space matters

Work over $\mathbb C$. For $d\ge2$ let

$$
\begin{aligned}
\mathcal J_d&=\lbrace F=(P,Q):\deg F\le d,\ J(P,Q)=1,\\
&\hspace{38mm} F(0)=0,\ DF(0)=I_2\rbrace,\\
\mathcal A_d&=\lbrace F\in\mathcal J_d:F\text{ is an automorphism}\rbrace,\\
\mathcal N_d&=\mathcal J_d\setminus\mathcal A_d.
\end{aligned}
$$

Write $\dim S$ for the dimension of the Zariski closure of $S$ in coefficient space, with $\dim\varnothing=-\infty$.

**Closedness.** For a plane automorphism of degree at most $d$, either inverse coordinate $G_i$ has degree at most $d$. Its zero locus is the image of a coordinate line, parametrized isomorphically by polynomials of degree at most $d$. A general affine line meets it with length $\deg G_i$, bounded by the degree of the equation pulled back to the parameter. For a normalized pair the coefficients of the formal inverse through degree $d$ depend polynomially on the input coefficients. Requiring this truncation to be a two-sided inverse gives finitely many equations. Hence $\mathcal A_d$ is closed. Compare [Peretz, Theorem 3.1](#peretzvar) and the [inverse degree criterion](../inversion/inversion.md).

**Components.** On each irreducible component either every map is invertible or a dense open subset consists of counterexamples. In arbitrary dimension [Xavier, Theorem 1.1](#xaviercomp) and [Jelonek, Lemma 2.1 and Theorem 2.2](#jelonekcomp) discuss this dichotomy without fixing the value or differential. Jelonek also gives a lower bound $n^2-1$ on the dimension of a component in that space, using composition with linear maps. The dichotomy follows directly from closedness. It gives no rule to decide which side a component occupies.

**Connectedness.** Every normalized pair lies on a polynomial path to the identity,

$$
F_t(X)=t^{-1}F(tX),\qquad F_0(X)=X.
$$

This works because a degree $j$ term gets multiplied by $t^{j-1}$. Every component contains the identity. Indeed choose a point belonging to it alone and take the closure of the path through that point, which is irreducible. If the point represents a counterexample, every $t\ne0$ on this path still represents one. The same deformation appears in [Borisov, Gabber and Vasiu, Proposition 26.7 and Corollary 26.9](../finite-maps/covers.md#bgv). See their Lemmas 26.3 and 26.10 for closed embeddings and closed bounds on geometric degree. Their Theorem 26.17 distinguishes smoothness of the determinant scheme from connectedness. In characteristic zero the scheme without normalization is singular when both dimension and degree bound exceed one.

**Which tangent space?** At the identity the linear term in the determinant is the divergence, as in [Borisov, Gabber and Vasiu, (42)](../finite-maps/covers.md#bgv). For the normalized equations an infinitesimal variation of degree $j\ge2$ with zero divergence comes from a homogeneous Hamiltonian of degree $j+1$. Indeed the corresponding closed polynomial one-form integrates by the Euler formula used below. The tangent space to these equations at the identity therefore has dimension

$$
\sum_{j=2}^d(j+2)=\frac{d^2+5d-6}{2}.
$$

This calculation retains the scheme structure and gives a large tangent space at one common point. The upper bound in Step 1 instead uses a point with two leading directions. Controlling the dimension of a possible smaller component requires an estimate away from the identity.

For limits of a **fixed rational map** under moving coordinates, see [the specialization criterion](../curves/specialization.md). Its restriction on branch curves is independent of this tangent calculation.

### The same equations over the dual numbers

[Furter, Proposition 2 and its corollary](#furterdual) uses the same normalization in the functor $J_{2,d}$. An infinitesimal example explains why one must specify the base ring in the inverse-degree argument. For $d\ge3$ and $\epsilon^2=0$ over $\mathbb C$, set

$$
F(x,y)=\big(x+\epsilon x^d,\ (1-d\epsilon x^{d-1})y+x^2\big).
$$

The determinant is $1$ and the inverse is

$$
\begin{aligned}
x&=u-\epsilon u^d,\\
y&=(1+d\epsilon u^{d-1})v-u^2-(d-2)\epsilon u^{d+1}.
\end{aligned}
$$

Thus over $\mathbb C[\epsilon]/(\epsilon^2)$ the inverse has degree $d+1$. The inverse test with degree bound $d$ for complex points above need not hold for families over a nonreduced base. In particular, if **every complex point** at this bound is invertible, the coefficient scheme cannot be reduced. The indicated coefficient of degree $d+1$ in the formal inverse would vanish on all closed points but has a nonzero value over the dual numbers. Furter states nonreducedness for $3\le d\le100$ using a result on bounded degrees. The example and the conditional inference suffice here. See also [Furter's later account, §§4.2–4.3](#furterhdr) for the convention allowing translations and arbitrary determinant-one linear parts.

### Density in the ambient space

[Pissolato, Lemma 3.8 and Theorem 3.9](#pissolato) works in the space of **all** polynomial tuples with prescribed component degree bounds $d_i\ge1$. On the dense open set in the proof, the homogeneous parts of degrees $d_i$ in the respective components have no common projective zero. For a tuple there, the equations of any fiber have no common point at infinity. Thus the map is proper, and a Keller map there must be an automorphism. In fact if some $d_i>1$, this open set misses the Keller locus. Bézout would give $\prod_i d_i$ points counted with multiplicity in a general fiber, whereas an automorphism has degree one on function fields. A dense open set in the ambient vector space can therefore say very little about a particular closed locus.

## A dimension bound in the plane

**Project result ([Q0122](../../cases/Q0122.md), Theorem 870).** With the normalization above and $d\ge2$,

$$
\dim\mathcal J_d=\dim\mathcal A_d=d,\qquad
\dim\mathcal N_d\le\lfloor 2d/3\rfloor.
$$

Every component of dimension $d$ consists of automorphisms. Two steps use plane geometry. The first restricts weighted leading forms. The second counts the parameters of a shear.

### Step 1. The tangent equation at a map with two directions

Take a pair of exact degree $d$. Suppose a nonzero top part, say $P_d$, has at least two distinct linear factors up to scalars. Let $e$ be the gcd of their multiplicities, including all factors, and $h=d/e$.

A first-order change $(a,b)$ has degrees at most $d$ and no constant or linear terms. Linearizing the determinant equation gives

$$
da\wedge dQ+dP\wedge db=0.
$$

The closed form $a\thinspace dQ-b\thinspace dP$ has a unique polynomial primitive $H$ vanishing at zero. Contract each homogeneous part with the Euler field and divide by its weight. Only degrees three through $2d$ occur in $H$. Since $J(P,Q)=1$,

$$
dH=a\thinspace dQ-b\thinspace dP,\qquad J(P,H)=a,\qquad J(Q,H)=b.
$$

This is an injection of the linearized solution space into polynomials. If $H$ has top degree $r$, then $d+r-2>d$ forces $J(P_d,H_r)=0$. Euler's identity gives $H_r^d/P_d^r$ constant. Thus $h$ divides $r$ and for fixed $r$ the possible leading forms lie on one line. Filter the solutions by the degree of $H$. Each allowed degree contributes at most one dimension, giving the upper bound

$$
\left\lfloor\frac{2d}{h}\right\rfloor-\left\lfloor\frac{2}{h}\right\rfloor.
$$

Step 2 will give $h\ge3$. Linearization bounds local dimension even if the defining equations cut out a nonreduced scheme.

### Step 2. The shape of a leading form

There are precedents for both ingredients of this step. [Oka, Theorem 3.2](#okaboundary) gives a rational Jacobian mate for the weighted initial form at an outside face or vertex. His §4.2 reduces a Newton diagram by triangular changes. For the dimension question we need to control both coordinates through a succession of such changes and count the parameters lost. [Step 3](#step-3-count-all-consecutive-shears-in-one-direction-together) explains why the count is made for a whole direction at once.

Temporarily allow any nonzero constant determinant $c$. Let $\deg P=m\ge2$. We need two facts.

* If $P_m$ has several distinct factors then, in linear coordinates, it equals $c_1 X^A Y^B$ with $A\ne B$ and $A,B\ge2$. No term has $X$-exponent greater than $A$ or $Y$-exponent greater than $B$.
* If $P_m=c_1X^m$, a shear $Y\mapsto Y+\lambda X^s$ with $2\le s\le m$ lowers the degree of $P$ and also that of $Q$, except when $Q$ is affine in $X$ alone, in which case it stays affine.

The proof uses the [weighted differential equation](../polynomials/newton.md#what-an-edge-can-forbid). For coprime positive weights $\rho,\sigma$, set $X=w^\rho z$, $Y=w^\sigma$ and write $P=w^R p(z)+\cdots$ in descending powers. There is a polynomial $H$ in $z$, unrelated to the primitive in Step 1, satisfying

$$
H'-\nu(p'/p)H=1,\qquad \nu=(\rho+\sigma)/R.
$$

Indeed set $T=P^{1/R}$ and expand $w$ as a Laurent series in $T$ over $\mathbb C(z,p^{1/R})$. From $dP\wedge dQ=c\thinspace dX\wedge dY$ one gets

$$
(\partial_zQ)_T=-\frac{c\sigma}{R}
\thinspace w^{\rho+\sigma-1}T^{1-R}\partial_T w.
$$

At $T^{\rho+\sigma-R}$ the coefficient gives, after division by a nonzero constant, $g'=p^{-\nu}$. The conjugate average of $p^\nu g$ is a rational solution. A finite pole of order $l>0$ would require $-l-\nu\mathop{\mathrm{ord}}\nolimits p=0$ there, impossible. The polynomial solution vanishes at every root of $p$. At a root of multiplicity $b$ the constant term in the equation excludes $\nu b=1$. If $\deg H>1$, comparing leading terms at infinity gives $\deg H=\nu\deg p$.

For ordinary degree use general coordinates with $\deg p=m$ and $\nu=2/m$. There are at most two roots. If two occur, equal multiplicities are excluded. After choosing their lines as coordinates, write $P_m=c_1 X^A Y^B$. If a term has $Y$-exponent greater than $B$, increase $\sigma/\rho$ from one until the first tie with the corner. Now $\sigma>\rho$, $\deg p=A$ and $R=\rho A+\sigma B$. The exponents in $p$ are congruent modulo $\sigma$, and at least two terms occur, so the nonzero roots include an orbit of size $\sigma$. Hence

$$
\sigma\le\deg H=\frac{(\rho+\sigma)A}{\rho A+\sigma B}
<1+\sigma/\rho.
$$

This forces $\rho=1$ and $\deg H=\sigma$. There is room for just one orbit of roots and no root at zero, so $p$ is proportional to $(z^\sigma-\gamma)^l$ with $\gamma\ne0$. Then $\nu l=1$, impossible. Interchanging the axes gives the other exponent bound.

If $B=1$, write $P=a(X)Y+b(X)$ with nonconstant $a$. In $\mathbb C(X)[P]$ the derivative of $Q$ at fixed $P$ equals $-c/a(X)$. Hence $Q=\psi(P)+r(X)$ with $\psi$ polynomial over $\mathbb C$ and $r$ rational. But $r=Q-\psi(P)$ is polynomial, so it cannot have derivative $-c/a(X)$. Similarly $A\ne1$. The two distinct positive multiplicities, divided by their gcd, sum to at least three as needed in Step 1.

It remains to consider $P_m=c_1 X^m$. Some term involves $Y$ by the determinant condition. At the first tie as above, $\deg p=m$ and $R=\rho m$, so $\deg H=1+\sigma/\rho$ forces $\rho=1$. Write $s=\sigma$. There is one nonzero orbit since $1+s<2s$. The top weighted form is

$$
c_1 X^j(X^s-\gamma Y)^l,\qquad \gamma\ne0,\quad l>0.
$$

In particular $s\le m$. Let $N$ be the highest weight of $Q$. If $m+N>1+s$, the two top weighted forms have zero Jacobian. Weighted Euler gives proportional powers, so the top of $Q$ has a pure $X^N$ term and a factor $X^s-\gamma Y$. Thus $\deg Q=N$. Substituting $Y+X^s/\gamma$ for $Y$ drops the ordinary degrees of both polynomials. Terms of lower weight have ordinary degree after substitution at most their weight. If $m+N\le1+s$, then $m=s$, $N=1$ and $Q$ is affine in $X$ alone. This proves both facts.

### Step 3. Count all consecutive shears in one direction together

If the part of degree $d$ is a pure power of a linear form $X$, keep this direction and repeat the preceding descent until the degree is one or the highest part is no longer a power of that same $X$. When both coordinates have the same degree greater than one, their top parts are proportional by the vanishing bracket. At degree one the normalized pair is the identity and the first row of the table applies. Combining the shears and reversing them gives

$$
F=F'\circ S,\qquad S(X,Y)=(X,Y+b(X)),\qquad
b\in X^2\mathbb C[X].
$$

Here $r=\deg F'<d$ and $s=\deg b\ge2$. Express $S$ back in the original coordinates. It fixes zero and has identity derivative, so $F'$ is still normalized. The combined polynomial cannot vanish because the degree dropped.

| Leading form after descent | Degree of the original pair | Additional parameters for fixed $F'$ |
| --- | --- | --- |
| Some nonzero part of degree $r$ is not divisible by $X$ | $d=sr$ | At most $s$ |
| Every part of degree $r$ is divisible by $X$ | $d\ge r+2(s-1)$ | At most $s-1$ |

For the first row, the $Y^r$ term after substitution supplies the degree $sr$ without cancellation. The line $X$ varies in a projective line. Choosing a complement on either of two affine charts leaves $s-1$ coefficients of $b$. Indeed replacing $X,Y$ by $aX,cY+eX$ only changes $b$ to $cb(X/a)$ in the new coordinates.

In the second row $X$ must be a factor of a fixed leading form, so its possible directions form a finite set. By the stopping rule and Step 2 a nonzero top part has the shape $c_1X^A(Y')^B$ for an independent $Y'$ with $A+B=r$ and $B\ge2$. The rectangular support bound in these coordinates makes the degree of this coordinate after substitution exactly $A+sB$. This gives the second row.

### Step 4. Induction on the degree bound

The degree-one space consists of the identity. A quadratic Keller map is injective by the [quadratic chord identity](scope.md#how-far-one-short-argument-goes). Here the inverse can also be read off directly. The bracket of the quadratic parts vanishes, so by homogeneity they span a line. Write $F=\mathrm{id}+vH_2$ with $v$ a constant vector and $H_2$ homogeneous quadratic. The linear part of the determinant condition gives $v\cdot\nabla H_2=0$. Hence $H_2$ is constant on lines parallel to $v$, and the inverse is $\mathrm{id}-vH_2$. A nonautomorphism must therefore have degree at least three.

Lower-degree points are covered by induction. At degree exactly $d$, Step 1 bounds the local dimension in the two-direction case by $\lfloor2d/3\rfloor$. For the rest, the rows in Step 3 have only finitely many possible $r,s$. For each choice the parameter sets are constructible. Degree, divisibility and normalization are coefficient conditions, and invertibility has the closed test above. Use projection to $F'$ and the bound on its fibers.

For all maps the first row gives $d$ parameters at most when $r=1$, and otherwise $r+s\le rs=d$. The second gives $r+s-1\le d$. For nonautomorphisms $F'$ is itself a nonautomorphism, so $r\ge3$. The extra dimensions fit in the increment of the bound because

$$
\frac{2r(s-1)}{3}\ge s\quad\text{in the first row},\qquad
\frac{2(d-r)}{3}\ge s-1\quad\text{in the second}.
$$

Finally take $F'=\mathrm{id}$ and $\deg b=d$. The direction is recovered from the top part and the coefficients are then unique on a chosen chart. These automorphisms supply the lower bound $d$. If a component of dimension $d$ contained a nonautomorphism, its open subset of nonautomorphisms would have dimension $d$, contradicting the upper bound. This completes the calculation.

## What changes with the normalization?

The map $(b,M,F)\mapsto b+MF$ gives a product decomposition whenever the indicated value $b$ and derivative $M$ are allowed to vary. Its inverse takes the value and the derivative at zero and normalizes by $M^{-1}$. The following dimensions hold for $d\ge2$. The last column measures the dimension of **either** the full Keller locus under those constraints **or** its automorphism locus.

| Value at zero | Derivative at zero | Determinant | Dimension |
| --- | --- | --- | --- |
| $0$ | $I_2$ | $1$ | $d$ |
| $0$ | In $\mathrm{SL}_2$ | $1$ | $d+3$ |
| $0$ | In $\mathrm{GL}_2$ | Any nonzero constant | $d+4$ |
| Arbitrary | In $\mathrm{SL}_2$ | $1$ | $d+5$ |
| Arbitrary | In $\mathrm{GL}_2$ | Any nonzero constant | $d+6$ |

[Furter, Propositions 10 and 11](#furter) gives $d+6$ for the full automorphism variety, and proves that it is reducible for $d\ge4$. Together with the calculation above this forces reducibility of $\mathcal J_d$ for every $d\ge4$. Otherwise its closed subset $\mathcal A_d$ of equal dimension would be the whole irreducible space, whereas the free normalization factors are irreducible and the full automorphism variety is reducible. It follows that any component containing a nonautomorphism has smaller dimension. Lower dimension gives no proof of emptiness.

[Peretz, Definitions 2.4–2.5](#peretzvar) fixes zero and requires determinant one. Thus the second row answers the plane part of the first question after Remark 8. There are two difficulties in using the subsequent text as a proof.

* Theorem 5.1 on p. 184 gives $d+4$ for automorphisms, while its proof explicitly lists both constraints of the second row. Starting with Furter's $d+6$ removes two dimensions for translation and one for the determinant. The row with $d+4$ has a different determinant convention.
* The proof of Theorem 4.1 on p. 183 uses equality of dimensions for an open stratum of exact degree $d$ and the ambient locus. A nonempty open subset of a reducible variety can miss every component of maximal dimension. The induction above gives an independent reason here. Lower degrees have strictly smaller dimension, and the shear family already has dimension $d$ in the normalized exact-degree stratum.

## Three other ways of measuring a family

**Linear subspaces.** [Bernal-González, Calderón-Moreno and Prado-Bassas, Theorem 2.1](#lineability), show that even allowing a nonzero scalar determinant, a complex vector space of maps all of whose nonzero members are Keller has dimension at most one. For independent $F,G$ the polynomial $\det(DF(0)+tDG(0))$ would have degree $n$ and a root. This does not constrain the dimension of a nonlinear family in the same way. Their Theorem 4.2 starts with a counterexample in dimension at least three. Adding polynomials in its last coordinates to its first coordinate preserves the collision by a target shear. Such a construction needs the first counterexample and lets the degree grow.

**Zero fibers.** [Enrich Lucas and Planas-Vilanova, Theorem 2.4](#baselocus), distinguish the number of rational points of $F^{-1}(0)$ from the number of maximal ideals in its coordinate ring and the dimension of that ring as a vector space. In characteristic zero these three numbers, in that order, are nondecreasing and bounded by the function field degree. Over an algebraically closed field each point contributes length one by étaleness. Their Theorem 8.2 uses irreducibility of the zero fiber for **every** Keller map in the given dimension. Translating a collision to zero explains why the universal statement suffices. A single map could have a singleton zero fiber and a larger fiber elsewhere. Compare the [zero fiber over a valuation ring](../arithmetic/arithmetic.md#finiteness-of-the-zero-fiber).

**Families with projective extensions.** [Mboya, Mboya and Kinyanjui, Theorem 8.2](#nambu), assume a smooth projective family with irreducible fibers containing the relative affine space and a simultaneous extension of the Keller maps to projective space. The nonautomorphism locus lies in the closed image of the support of the relative ramification divisor on the boundary. Equality does not follow. Proposition 9.2 uses the [three-variable example](scope.md#a-genuine-polynomial-collision-in-three-variables) with different scalings on source and target. For $s\ne0$ its noninjectivity persists. At $s=0$ one obtains $(z+4y^2,y,2x)$, an automorphism. Closedness of the image of a divisor and openness of the nonautomorphism locus concern different subsets.

## Sources

### OkaBoundary

Mutsuo Oka. [Note on boundary obstruction to Jacobian conjecture of two variables](https://math.ac.vn/uploads/files/0702123.pdf). Acta Mathematica Vietnamica 32 (2007), 123–139. Lemma 3.1, p. 126, Theorem 3.2, p. 127, §4.2, p. 129, Example 5.1 and the proof of Theorem 5.2, pp. 136–137. Compare the distinct question about a single component in [Cassou-Noguès, §4](../elliptic/models.md#okareply).

### PeretzVar

Ronen Peretz. [The Jacobian Variety](https://math.ac.vn/uploads/files/0702177.pdf). Acta Mathematica Vietnamica 32 (2007), 177–187, Definitions 2.4–2.5, Remark 8 and the questions following it, Theorem 3.1 and the dimension comparison, pp. 179–182. See also Theorems 4.1 and 5.1 on pp. 183–184 for the two qualifications above.

### Furter

Jean-Philippe Furter. [On the Variety of Automorphisms of the Affine Plane](https://doi.org/10.1006/jabr.1997.7054). Journal of Algebra 195 (1997), 604–623. [Author manuscript](https://www.math.u-bordeaux.fr/~jpfurter/onTheVarietyOfAutomorphismsOfTheAffinePlane.pdf#page=15), §6, pp. 15–19, especially the normalization by the determinant, Proposition 10 on p. 17 and Proposition 11 on p. 19.

### FurterDual

Jean-Philippe Furter. [On the degree of the inverse of an automorphism of the affine space](https://doi.org/10.1016/S0022-4049%2897%2900098-4). Journal of Pure and Applied Algebra 130 (1998), 277–292. [Author manuscript](https://www.math.u-bordeaux.fr/~jpfurter/onTheDegreeOfTheInverseOfAnAutomorphismOfTheAffineSpace.pdf#page=12), notation on p. 2, Proposition 2, the coefficient scheme and the corollary on pp. 12–13. The cited bounded-degree result is not an input here.

### FurterHDR

Jean-Philippe Furter. [Sur les automorphismes polynomiaux de l’espace affine](https://www.math.u-bordeaux.fr/~jpfurter/surLesAutomorphismesPolynomiauxDeLEspaceAffine.pdf#page=38). Habilitation, 2008, §§4.2–4.3, printed pp. 36–37, PDF pp. 38–39, Propositions 4.1 and 4.3.

### XavierComp

Frederico Xavier. [An organizing principle in the study of the Jacobian Conjecture](https://arxiv.org/abs/2606.22041v1). Preprint, v1 (2026), Theorem 1.1 and its constructibility and limit argument in §2, pp. 1–4.

### JelonekComp

Zbigniew Jelonek. [On mappings with Jacobian one](https://arxiv.org/abs/2607.20597v2). Preprint, v2 (25 October 2026), Lemma 2.1, Theorem 2.2 and Corollary 2.3, p. 2. The corollary has a dimension restriction and an irreducibility hypothesis.

### Pissolato

João Vítor Pissolato. [On the Density of Polynomial Mappings Satisfying the Jacobian Conjecture](https://arxiv.org/abs/2608.19069v1). Preprint, v1 (2026), Theorem 1.2 and Definitions 2.1–2.3, pp. 2–3, Lemma 3.1, Corollary 3.5, Lemma 3.8 and Theorem 3.9, pp. 3–7. The Bézout comparison above concerns the open set used in the proof.

### Lineability

L. Bernal-González, M. C. Calderón-Moreno and J. A. Prado-Bassas. [Counterexamples to the Jacobian Conjecture from the viewpoint of lineability](https://arxiv.org/abs/2611.03572v1). Preprint, v1 (2026), Theorem 2.1, Corollary 2.2 and Theorem 4.2 on pp. 4 and 8–9, over $\mathbb C$.

### BaseLocus

Bartomeu Enrich Lucas and Francesc Planas-Vilanova. [Around the base ideal and the base locus of a Keller map](https://arxiv.org/abs/2611.29705v1). Preprint, v1 (2026), Theorem 2.4 and Theorem 8.2, pp. 4–5 and 12–13. The term *base locus* here means the affine zero fiber.

### Nambu

Geoffrey Mboya, Stephen Mboya and Carringtone Kinyanjui. [Ramification divisors and twisted Nambu brackets of Keller maps](https://arxiv.org/abs/2611.34216v2). Preprint, v2 (27 November 2026), Theorems 6.1–6.2 and 8.2, Proposition 9.2 and Remark 9.3, pp. 7 and 13–15. The inclusion for families requires the relative extension hypotheses.
