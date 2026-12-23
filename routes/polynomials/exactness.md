# Relative differentials and polynomial mates

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Evidence](../../guides/README.md#how-to-weigh-the-evidence)

Fix a nonconstant $P\in A=\mathbb C[x,y]$. One can ask whether $P$ has a rational mate, whether it has a polynomial mate, and whether **every** polynomial mate gives an automorphism. The distinction is visible on a single curve, at a disconnected fiber and at infinity, respectively. If every fiber of $P$ is irreducible, a rational mate can be converted into a polynomial mate. The first two are existence questions for a primitive. The last one is the Jacobian conjecture for this component.

## The form that measures time

Let $D_P=P_x\partial_y-P_y\partial_x$. Take differentials of $\mathbb C(x,y)$ over $K=\mathbb C(P)$. Elimination using $dP=0$ gives

$$
dR=D_P(R)\thinspace\omega,\qquad
\omega=\frac{dy}{P_x}=-\frac{dx}{P_y}.
$$

Use a presentation with nonzero denominator. [Heitmann, Lemma 2.1](#heit) gives the identity for polynomials. The quotient rule extends it to rational functions. Exactness of $\omega$ in the function field means precisely that $J(P,R)=1$ for some **rational** $R$. At a finite smooth point of a fiber one of the two presentations is regular. If $P$ has no critical points, choose $aP_x+bP_y=1$ in $A$. Then $\eta=a\thinspace dy-b\thinspace dx$ is a polynomial representative restricting to this form, with $\eta(D_P)=1$.

[Heitmann, Theorems 2.3–2.4](#heit) give more if **$P-\alpha$ is irreducible for every complex $\alpha$**. A rational primitive has no poles on the affine generic fiber, since differentiation of a pole raises its order. Clearing vertical denominators yields $G\in A$ with $D_PG=H(P)$ for a nonzero polynomial $H$. If $H(\alpha)=0$, the restriction of $G$ to the irreducible curve $P=\alpha$ is constant on a dense smooth open set. Subtract this constant and divide by $P-\alpha$. The new right side is $H(P)/(P-\alpha)$. Repetition gives a polynomial mate. Different constants on distinct components would obstruct this division.

Once a mate exists, any two normalized polynomial mates differ by an element of $\mathbb C[P]$. See [Makar-Limanov, pp. 9–10](#mlmate), who also describes recovery using polynomial parts of fractional powers and linear algebra. The uniqueness statement is modulo target shears. It provides no general existence assertion.

### What changed in the corrigendum

In applying [Heitmann's corrected Theorem 2.5](#heitcorr), fix $P$ with the all-fibers hypothesis above. Compare the following properties.

1. Every polynomial $Q$ satisfying $J(P,Q)=1$ gives $\mathbb C[P,Q]=A$.
2. If $\omega$ is exact, the smooth projective model of the generic fiber has genus zero.

The correction adds the irreducibility hypothesis to the equivalence. A reducible special fiber need not enlarge the field of constants of the generic curve. The earlier proof treated both implications as vacuous in that case. The author withdrew that argument and recorded that the other results of the paper do not rely on Theorem 2.5.

For the **universal problem**, [Kaliman, main theorem](#kalreduction) shows why the restricted case still suffices. After a polynomial automorphism of the **target** one can arrange that all fibers of the first component are irreducible. Take a smooth irreducible affine curve in the target and delete the exceptional set. If the inclusion of this punctured curve into the complement induces a surjection of fundamental groups, the covering over the punctured curve is connected by transitivity of monodromy. The proof builds families of such curves and uses smoothness of the fibers to pass to irreducibility. This operation can change $P$. It does not license an assertion about all fibers of a previously fixed $P$.

## What periods can detect

[One relative integral on a general line](paths.md) recovers all periods for a plane polynomial with finitely many affine critical points. Its [coefficient test](../arithmetic/coefficients.md) uses only a linear number of terms at each good prime.

For a dominant polynomial map $F:\mathbb C^n\to\mathbb C^q$, $n>q$, [Bonnet, Definitions 1.1–1.4](#bonnetrel) calls a polynomial one-form topologically relatively exact if all its periods vanish on each fiber over some nonempty open set of regular values with nonempty fibers. Algebraic relative exactness means

$$
\eta=dR+\sum_{i=1}^q a_i\thinspace dF_i
$$

with polynomial coefficients. The quotient of the former space by the latter is a torsion $\mathbb C[F]$-module by Proposition 1.2. One can multiply the form by some nonzero $H(F)$ to get the displayed expression. Whether $H$ can be a unit is a separate matter.

Theorem 1.5 gives vanishing for a primitive, quasi-fibered map in that paper's terminology. In particular the singular locus must have codimension at least two, disconnected fibers occur only over a set of codimension greater than one, and empty fibers only over a set of codimension greater than two. For a polynomial submersion to the line with connected fibers these conditions hold. In the weak version only a decomposition $dR+\eta_0$ with $\eta_0\wedge dF_1\wedge\cdots\wedge dF_q=0$ is asserted.

[Bustinduy, Giraldo and Muciño-Raymundo, Theorem 1](#bgrmates) take an analytic route for a submersion to $\mathbb C^{n-1}$. They require zero periods of the time form on all fibers, a codimension condition excluding divisorial reducible fibers and a fixed finite set at infinity completing the fibers in projective space. The last condition is automatic on the plane. Integration along the leaves gives a candidate. Holomorphic extension and growth on suitable lines give polynomiality. In dimension two their Example 1, $x-x^2y$, has zero periods and a reducible fiber. Their integrated candidate develops a pole. Example 2, $x-x^4y^4$, exhibits nonzero periods. Genus zero alone need not kill periods around punctures.

Even the meaning of a period test changes on **singular** fibers. For a reduced affine complex curve $C$, [Bonnet, Theorem 1.2](#bonnetcurve) gives

$$
\dim_{\mathbb C}\bigl(\Omega^1(C)/d\mathcal O(C)\bigr)
=\dim_{\mathbb C}H_1(C;\mathbb C)+\sum_{z\in C}\mu'(C,z).
$$

The local numbers are dimensions of formal local cohomology groups. The kernel of the period map accounts for the sum. These terms vanish at smooth points. [Q0081](../../cases/Q0081.md) concerns a different extension problem, one primitive in a parameter-dependent ring with a condition at infinity. Pointwise information on one curve does not give that conclusion.

## A comparison with independently prescribed genus and pole order

The following project example explains exactly what fails if the hypothesis in the corrigendum is dropped. It is [Q0028](../../cases/Q0028.md), Theorem 103. Choose integers $h\ge1$ and $d\ge2$ independently. Set

$$
\begin{aligned}
a&=2h+1,\qquad V=1+xy^2,\qquad U=yV,\\
C&=1+U^{a-1}+U^{d-2}V^2,\qquad P=UC,\\
R&=-\frac{1}{2dU^d}.
\end{aligned}
$$

Since $J(V,U)=y^2V$, we obtain $J(P,U)=2U^{d+1}$ and $J(P,R)=1$. Thus $P$ is a submersion wherever $U\ne0$. On $V=0$ one has $y\ne0$ and $P_x=y^3$. On $y=0$ one has $P_y=1$ for $d>2$ and $P_y=2$ for $d=2$. These are all the remaining points.

On $U\ne0$ the change of variables is invertible with $y=U/V$ and $x=(V-1)V^2/U^2$. A general fiber $P=z$ is an open part of

$$
V^2=\frac{z-U-U^a}{U^{d-1}}.
$$

There are $a$ simple nonzero roots of the numerator for general $z$. This proves geometric integrality. Exactly one of zero and infinity has odd order because $a$ is odd. The double cover has $a+1=2h+2$ branch points, hence genus $h$ by Riemann–Hurwitz.

One can measure the obstruction exactly,

$$
D_P(A)\cap\mathbb C[P]=P^d\mathbb C[P].
$$

Indeed if $D_PQ=H(P)$, the difference $Q-H(P)R$ is $b(P)$ for a rational function $b$. Here geometric integrality ensures that the constants of the relative function field are just $\mathbb C(P)$. The part $C=0$ of the zero fiber contains points with $U,V\ne0$, as is seen by solving $V^2=-(1+U^{a-1})/U^{d-2}$ for a general nonzero $U$. There $R$ is regular, so $b$ cannot have a pole at zero. On $y=0$, $P$ has order one and $R$ has pole order $d$. Polynomiality forces $z^d\mid H(z)$. Conversely $P^dR=-C^d/(2d)$ is polynomial. This proves both inclusions.

For this fixed $P$, property 1 above holds vacuously and property 2 fails. The example lies outside the corrected theorem. It does not give a polynomial Keller pair. The distinguishing features to compare against earlier examples are positive genus with no critical point, exactness on the generic curve and the annihilator of the particular class of $1$ with its independently chosen exponent.

In the terminology of derivations this is precisely the [plinth ideal](../operators/kernels.md#the-plinth-ideal-of-a-plane-hamiltonian). The absence of critical points gives $\ker D_P=\mathbb C[P]$ even without a polynomial mate.

The same $P$ admits polynomial mates modulo all sufficiently large primes. [The least possible degree](../arithmetic/reductions.md#a-prescribed-genus-and-denominator) detects the distinction between a rational and a polynomial primitive.

### A second obstruction to turning this example into a map

Could one start with $(P,R+b(P))$ and substitute rational functions for **both** inputs, so that the outputs $F,G$ are polynomial and $J(F,G)$ is a nonzero constant? For the family above the answer is negative even with arbitrary rational $b=A/B$ in lowest terms. By [Jędrzejewicz, Corollary 4.2](#jedrsquare), the pullback by a Keller map of every irreducible polynomial is squarefree. The theorem holds in all dimensions in characteristic zero. In this plane application, a repeated divisor would also force both target derivatives to vanish along its image by the chain rule. An étale map cannot send a curve into the finite singular locus of a reduced plane curve.

The target polynomial $B(s)t-A(s)$ is irreducible by primitivity. Its pullback is nonconstant and, with $Z$ the substituted value of $1/U$, satisfies

$$
B(F)G-A(F)=-\frac{B(F)}{2d}Z^d.
$$

At any prime factor of the left side, $B(F)$ is a unit by coprimality. Thus the order on the right is divisible by $d\ge2$ while on the left it is one. This is the obstruction in [Q0028](../../cases/Q0028.md), Proposition 104. It concerns input substitutions with the indicated choice of output functions.

## Three questions about the same module

Put $t=P$ and

$$
M_P=A/D_P(A)
\ \simeq\ \frac{\Omega^2_A}{dP\wedge dA}.
$$

The map sends $h$ to $h\thinspace dx\wedge dy$. Both sides are $\mathbb C[t]$-modules because $D_PP=0$. For a submersion this is also the relative first de Rham group. Wedge with $dP$ identifies $\Omega^1_A/A\thinspace dP$ with $\Omega^2_A$ by the unit-ideal condition on $P_x,P_y$. The relative two-forms vanish, and taking the quotient by exact forms gives the asserted identification.

**Rank over the base field.** For primitive $P$, [Friedland, Theorem (4.4)](#fri99) computes the dimension after passing to $\mathbb C(t)$ as the first Betti number of a general affine fiber. Restricting representatives of a cohomology basis gives one inequality. Solving when the periods vanish gives the other. The localization permits denominators in $P$. A matrix over this field can have poles at exceptional values.

**Torsion along one fiber.** Write $T_n=\ker((t-\alpha)^n:M_P\to M_P)$ and $T_0=0$. For connected generic fiber and a reduced fiber at $\alpha$ with $r>1$ connected components, [Bonnet and Dimca, §4](#bonnetdimca) compute the successive quotients of the relative first cohomology. In the submersion setting above they give $\dim(T_n/T_{n-1})=r-1$ for successive positive orders. The construction uses polynomial functions that distinguish components modulo high powers of their equations. It describes a whole family of torsion classes. By contrast [Q0028](../../cases/Q0028.md) computes the annihilator of **one specified class** $[1]$. The dimensions alone do not identify that class or its order. A vanishing class $[1]$ says that a polynomial mate exists. It says much less than $M_P=0$.

**Finite generation over the polynomial base.** For $P$ without critical points, [Friedland, Theorem 1 and Corollary 2](#fri01) give an implication with a stronger premise. If $M_P$ is finitely generated over $\mathbb C[t]$, the monodromy on first homology is trivial. If every fiber is also irreducible, $P$ is a coordinate. In the proof one writes the derivatives of finitely many generators under the Gauss–Manin connection as polynomial combinations. The resulting linear differential system has entire coefficients. Solutions with arbitrary initial data continue across all finite parameter values. The cohomology classes generated by them are invariant under monodromy.

**How fast the module grows (project argument, checked).** Let $J(P,Q)=1$ with $(P,Q)$ noninvertible, and let every fiber of $P$ be irreducible. Write $b$ for the first Betti number of a general fiber and $M_P^{\le m}$ for the image in $M_P$ of the polynomials of degree at most $m$. Then $M_P$ is torsion-free and not finitely generated over $\mathbb C[t]$, $b\ge1$, $\deg Q\ge3$ and

$$
\liminf_{m\to\infty}\frac{\dim_{\mathbb C}M_P^{\le m}}m\ \ge\ \frac b{\deg P}+\frac1{\deg Q-2}.
$$

First, if $(P-\alpha)h=D_P u$, then $u$ is constant on the smooth irreducible fiber at $\alpha$. Subtract that constant and divide by $P-\alpha$ to obtain a primitive of $h$. This proves torsion-freeness. If $b=0$, the general fiber is an affine line and [the Abhyankar–Moh–Suzuki theorem](../curves/fibers.md#suzuki) makes $P$ a coordinate, forcing invertibility.

The connection $\nabla=-D_Q$ on $M_P$ satisfies $\nabla(a(t)v)=a'(t)v+a(t)\nabla v$. Every finitely generated submodule stable under $\nabla$ is torsion. To see this, write the connection on a list of generators by a polynomial matrix. As in [Friedland, (1.5)–(1.7)](#fri01), the linear differential system gives horizontal combinations with entire coefficients in $P$ and arbitrary initial coefficients at any one value. In the quotient of entire functions by $D_P$ of entire functions, $\nabla$ is injective. Indeed, $D_Q u=D_P v$ makes the one-form with values $u,v$ on $D_P,D_Q$ closed and therefore exact on $\mathbb C^2$. Thus $u$ is in the image of $D_P$. Each horizontal combination is zero in this quotient. Varying the initial coefficients on every general fiber shows that each generator has zero periods there. By the generic fiber comparison in [Friedland, proof of Theorem (4.4)](#fri99), the generators vanish after localization. This proves the assertion and excludes finite generation of $M_P$.

Now $\nabla$ raises degree by at most $\deg Q-2$. If $\deg Q\le2$, the iterates of any one nonzero class would lie in a fixed finite-dimensional space. Their $\mathbb C[t]$-span would be a nonzero finitely generated stable submodule. Choose $b$ independent classes over $\mathbb C[t]$ with representatives of degree at most $M$ and let $U$ be their $\mathbb C[t]$-span. At every step $n\ge1$ their $n$-th iterates add at least one dimension over $\mathbb C$ modulo $U$ and the previous iterates. Otherwise the $\mathbb C[t]$-span through step $n-1$ would again be stable by the product rule. Counting the multiples in $U$ and these extra dimensions gives, for $m\ge M$,

$$
\dim_{\mathbb C}M_P^{\le m}\ge
b\left(1+\left\lfloor\frac{m-M}{\deg P}\right\rfloor\right)
+\left\lfloor\frac{m-M}{\deg Q-2}\right\rfloor .
$$

Choose an auxiliary first target component nonconstant on each boundary divisor and use the corresponding source coordinates of [Q0106](../../cases/Q0106.md), Theorem 635. The [independent powers](primitives.md#a-right-side-that-no-output-coordinate-integrates) of $x$ give another lower bound, $\dim M_P^{\le m}\ge m-\iota+1$, with the index $\iota$ defined there. Here degree is measured in the chosen source coordinates. If $x$ has degree $d$ in an earlier coordinate system, the same count there gives $\max(0,\lfloor m/d\rfloor-\iota+1)$. The independence holds for the original component $P$ as well, with no condition on its fibers. Both bounds are empty if every plane Keller map is invertible. They limit the growth only from below. A contradiction would need an upper bound that is smaller, and none is known here.

Here the result of [Kaliman](#kalreduction) gives a precise sufficient target. In the all-fibers-irreducible case prove finite generation of $M_P$ whenever $D_PQ=1$ for a polynomial $Q$. Then $P$ is a coordinate and $Q$ is affine linear in a complementary coordinate up to addition of a polynomial in $P$. Conversely in coordinate variables the derivation is a scalar multiple of a partial derivative, surjective in characteristic zero. The module is then zero. A proof of finite generation only after localization would leave this target open.

### The same difficulty at infinity

The right side in the definition of $M_P$ is the algebraic Brieskorn module in dimension two. [Dimca and Saito, Theorem 0.5 and Remark 3.3](#dsgm) describe its position relative to a regular extension of the Gauss–Manin system. Under the hypothesis of at most isolated singularities **including at infinity**, coherence of this module over the affine base is equivalent to cohomological tameness in the sense used there. This is a condition on vanishing cycles at infinity. No argument for tameness is supplied by the mere absence of affine critical points. Invoking coherence to exclude those cycles, then using their absence to prove finite generation, would be circular.

A second construction should be kept distinct. For any polynomial $f:\mathbb C^n\to\mathbb C$ and general fiber $F$, [Dimca and Saito, (0.1)–(0.3)](#dstwisted) compute

$$
H^{i+1}(\Omega^\bullet,d-df\wedge)\simeq\widetilde H^i(F;\mathbb C).
$$

The differential here is the twisted differential on the entire complex. Computing the cohomology of a general fiber still leaves the question of finite generation over the unlocalized base.

## What would change the outcome?

* **For a proof**, find a reason peculiar to a polynomial mate on the plane that supplies the missing global control. The local time coordinate is already present. The [image criterion](../operators/moments.md#ewz) and finite generation above give two precise ways to state the required conclusion.
* **For construction**, beginning with a rational primitive obliges one to remove poles on every component simultaneously. Matching periods on general fibers is insufficient. A genuine polynomial solution must also exhibit a failure of invertibility.
* **For existence**, use a family in which polynomial primitives can survive specialization together with an independent obstruction to an inverse. Annihilators of individual classes, even when computed exactly, control only one of those two requirements.

## Sources

### Heit

Raymond C. Heitmann. [On the Jacobian conjecture](https://doi.org/10.1016/0022-4049%2890%2990005-3). Journal of Pure and Applied Algebra 64 (1990), 35–72. §2, pp. 51–53, Lemma 2.1 and Theorems 2.3–2.5. Use the following corrigendum for 2.5. The genus-one computation in §3, pp. 70–72, concerns a particular candidate and the conditions for exactness on it.

### HeitCorr

Raymond C. Heitmann. [Corrigendum. On the Jacobian conjecture](https://doi.org/10.1016/0022-4049%2893%2990130-L). Journal of Pure and Applied Algebra 90 (1993), 199–200. Corrected Theorem 2.5, discussion of both implications and the role of Kaliman's reduction.

### KalReduction

S. Kaliman. [On the Jacobian conjecture](https://doi.org/10.1090/S0002-9939-1993-1106179-7). Proceedings of the American Mathematical Society 117 (1993), 45–51. Main theorem on p. 45, Lemmas 1–8 on pp. 46–50 and the application of Lemma 8 on p. 50. See the [two-parameter argument](../curves/generic.md#choosing-the-coordinates) for the distinction between a fixed direction and a generic line.

### MLMate

Leonid Makar-Limanov. [A Jacobian mate defines the Jacobian pair](https://archive.mpim-bonn.mpg.de/id/eprint/4771/1/mpim-preprint_2022-48.pdf). MPIM preprint 2022–48, final recovery argument and uniqueness modulo polynomials in one component, printed pp. 9–10.

### BonnetRel

Philippe Bonnet. [Relative exactness modulo a polynomial map and algebraic (ℂᵖ,+)-actions](https://arxiv.org/abs/math/0602223v1). arXiv version posted in 2006, pp. 1–2, Proposition 1.2 and Theorem 1.5, including the definitions of the fiber conditions. [Journal edition](https://doi.org/10.24033/bsmf.2447), 2003.

### BGRMates

Álvaro Bustinduy, Luis Giraldo and Jesús Muciño-Raymundo. [Jacobian mates for non-singular polynomial maps in Cⁿ with one-dimensional fibers](https://www.journalofsing.org/volume9/bustiunduy-giraldo-mucino-raymundo.pdf). Journal of Singularities 9 (2014). Theorem 1 and §1.1, pp. 29–30, §4, Examples 1–2 and Remark 6.

### BonnetCurve

Philippe Bonnet. [Cohomology of regular differential forms for affine curves](https://arxiv.org/abs/math/0602275v1). Version of 2006, Definition 1.1, Theorem 1.2 and the description of the period kernel, pp. 1–2. For localization on surfaces compare Proposition 1.3 and its discussion.

### BonnetDimca

Philippe Bonnet and Alexandru Dimca. [Relative differential forms and complex polynomials](https://doi.org/10.1016/S0007-4497%2800%2901055-1). Bulletin des Sciences Mathématiques 124 (2000), 557–571. §4, pp. 566–568, Proposition 11(i), the basis construction and Lemma 12. The [text extraction](https://www.academia.edu/80308791/Relative_differential_forms_and_complex_polynomials) loses some superscripts and inequality signs. Use the description of successive quotients and the basis, with the reduced-fiber hypothesis.

### Fri99

Shmuel Friedland. [Monodromy, differential equations and the Jacobian conjecture](https://doi.org/10.4064/ap-72-3-219-249). Annales Polonici Mathematici 72 (1999), 219–249. Theorem (1.6), p. 225, Proposition (2.9), p. 230, Theorem (2.11), pp. 231–232, Theorem (4.4), pp. 240–241, (4.6), p. 241 and Corollary (5.2), p. 242. For a [period equation](../elliptic/elliptic.md#where-the-period-equation-comes-from) compare Corollary (1.5), pp. 223–224, (3.9) and Proposition (3.10), pp. 235–236, and (5.12)–(5.15), pp. 245–246. Use care with (4.6). For $x+x^m y^n$ the stated range includes $m=1$, where $(0,y)$ with $y^n=-1$ is critical.

### Fri01

Shmuel Friedland. [Some finitely generated modules and cohomologies and the Jacobian conjecture](https://eudml.org/doc/280971). Annales Polonici Mathematici 76 (2001), 101–112. (0.1)–(0.4) on pp. 101–102, (1.2)–(1.7) on pp. 104–106, Theorem 1 and Corollaries 1–2 on pp. 105–106. The holomorphic versions have additional choices of domain. [DOI](https://doi.org/10.4064/ap76-1-10).

### DSGM

Alexandru Dimca and Morihiko Saito. [Algebraic Gauss-Manin Systems and Brieskorn Modules](https://arxiv.org/abs/math/9906129v2). Version of 1999, pp. 2–4, definition of the algebraic Brieskorn module, Theorems 0.3 and 0.5, Remark 3.3 on pp. 14–15. The reference there to Sabbah is an input.

### DSTwisted

Alexandru Dimca and Morihiko Saito. [On the cohomology of a general fiber of a polynomial map](https://www.numdam.org/item/CM_1993__85_3_299_0.pdf). Compositio Mathematica 85 (1993), 299–309. Introduction, equations (0.1)–(0.3), proof in §2.9 and comments on the earlier results in §2.10.

### JedrSquare

Piotr Jędrzejewicz. [A characterization of Keller maps](https://arxiv.org/abs/1109.2113v2). 2011 revision. Theorem 4.1, pp. 7–10, Corollary 4.2, p. 10, and Theorems 5.1 and 5.2, pp. 10–11, on the Jacobian and automorphism tests. In Theorem 4.1 a given irreducible factor of the Jacobian is detected by its square dividing some irreducible polynomial after substitution.
