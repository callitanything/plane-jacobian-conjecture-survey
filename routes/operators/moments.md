# Moments, constant terms and images of operators

[Survey](../../README.md) · [Operators and moments](../README.md#operators-and-moments) · [Notation](../../guides/README.md) · [Sources](#sources)

Repeated differentiation expresses the coefficients of a formal inverse as tests on powers of a polynomial. Passing to scalar moments introduces more variables and requires a uniform bound. A second moment criterion works directly in two variables.

## Four different tests

For a complex algebra and a linear subspace $M$, consider the implication

$$
f^m\in M\quad(m\ge1)
\quad\Longrightarrow\quad
gf^m\in M\quad(m\gg0)\quad\text{for every fixed }g .
$$

A subspace with this property is a **Mathieu subspace**, also called a Mathieu–Zhao subspace. The cutoff may depend on both $f$ and $g$.

| Subspace | Force of the property | What to check first |
| --- | --- | --- |
| Image of a divergence-free derivation of $k[x,y]$ with a slice | For all such derivations, equivalent to JC(2) over $k$ | The image already contains $1$. [EWZ, §4](#ewz) |
| Kernel of evaluation by differentiation on $n$ pairs of variables | The special image conjecture, sufficient in all ranks together | Which differential operators occur? [DEZ, §2](#dez) |
| Kernel of expectation in $2n$ real Gaussian variables | Sufficient for the preceding property at rank $n$ | Translation and a countable union of closed sets. [DEZ, §3](#dez) |
| Kernel of Haar integration on representative functions | Mathieu's compact-group conjecture, a sufficient route through invariant theory | A torus and $\mathrm{SU}(2)$ give different answers. [Mathieu](#mathieu), [DvK](#dvk), [Long](#longsu) |

### A slice makes the first test exact

Let $k$ have characteristic zero and $D=p\partial_x+q\partial_y$ on $A=k[x,y]$. Assume $p_x+q_y=0$ and $Df=1$ for some $f\in A$. The second condition says that $f$ is a *slice*. Applying the defining property to $1^m$ shows that $\mathop{\mathrm{im}}\nolimits D$ is a Mathieu subspace exactly when $D$ is surjective.

[Van den Essen, Wright and Zhao, Lemma 2.2 and Theorem 4.3](#ewz) identify the universal assertion with JC(2). Integrate the closed form $-q\thinspace dx+p\thinspace dy$ to get $g$. Then $D(h)=J(h,g)$ and $J(f,g)=1$. In coordinates $f,g$ the operator is ordinary differentiation in $f$, which is surjective. In the other direction the authors use the local nilpotence theorem for surjective Jacobian derivations and the identification $\ker D=k[g]$. Local nilpotence and a slice give $A=(\ker D)[f]$. Thus the hard implication is the passage from **one** element in the image to **all** of $A$. For example, Theorem 3.1 of the same paper gives the Mathieu property for locally finite derivations. Applying it here would require local finiteness.

## From an inverse to a moment problem

Write $z=(z_1,\ldots,z_n)$ and introduce independent variables $\xi_1,\ldots,\xi_n$. For $H(z)$ with no constant or linear terms define

$$
F_t=z-tH,\qquad
p=\sum_{i=1}^n \xi_i H_i(z),\qquad
\Lambda=\sum_{i=1}^n\partial_{\xi_i}\partial_{z_i}.
$$

[Zhao, Propositions 4.2 and 4.5](#zhao) gives the following two tests in characteristic zero.

* $DH$ is nilpotent exactly when $\Lambda^m(p^m)=0$ for every positive $m$.
* Under this hypothesis the formal inverse of $F_t$ is polynomial in $z,t$ exactly when $\Lambda^m(p^{m+1})=0$ for all sufficiently large $m$.

The first test uses the Jacobian determinant of the formal inverse. In the second test the extra copy of $p$ leaves one $\xi$ after contraction. More precisely, under nilpotence the identity on p. 16 reads

$$
\left\langle\xi,F_t^{-1}(z)-z\right\rangle
=\sum_{m\ge0}\frac{t^{m+1}}{m!(m+1)!}\Lambda^m(p^{m+1}).
$$

This makes eventual vanishing exactly the required polynomiality. Theorem 4.6 equates the implication between these vanishing statements **in every rank** with the Jacobian conjecture in every dimension. It is important to keep both the quadratic operator and the linear dependence on $\xi$. Also, $\det DF_1=1$ need not give $\det(I-tDH)=1$ as an identity in $t$ for a general inhomogeneous $H$.

### Why the dimension doubles

[Derksen, van den Essen and Zhao, §§2–3](#dez) use two linear maps. For multi-indices $\alpha,\beta$ set

$$
E_n(\xi^\alpha z^\beta)=\partial_z^\alpha z^\beta,\qquad
L_n(f)=E_n(f)(0),\qquad
L_n(\xi^\alpha z^\beta)=\mathbf 1_{\alpha=\beta}\thinspace\alpha! .
$$

Their **special image conjecture** in rank $n$ asserts that $\ker E_n$ has the Mathieu property. To obtain this from an expectation, take $2n$ independent real standard Gaussians $X_j,Y_j$. Set $Z_j=(X_j+iY_j)/\sqrt 2$ and $W_j=(X_j-iY_j)/\sqrt 2$. Angular integration imposes equal exponents and radial integration supplies the factorial. Hence $L_n(f)=\mathbb E[f(W,Z)]$. The Gaussian moments conjecture in $2n$ variables, denoted by $\mathrm{GMC}(2n)$, would give the property for $\ker L_n$.

Suppose $E_n(f^m)=0$ for every $m\ge1$. At a point $a\in\mathbb C^n$, translate $z$ by $a$ before applying $L_n$. The scalar property gives $E_n(gf^m)(a)=0$ for all $m$ above a cutoff that may depend on $a$. To **remove the dependence on the point**, form the closed sets

$$
Z_r=\bigcap_{m\ge r} V\big(E_n(gf^m)\big).
$$

They cover $\mathbb C^n$. Over the uncountable field $\mathbb C$, one of them is all of affine space. This is the uniformity step in Proposition 3.1. In particular $\mathrm{GMC}(2)$ feeds the special image problem in rank **one**. Theorem 1.6 in the paper states an implication with all dimensions quantified on both sides.

### Two ways a stronger vanishing principle fails

**Scalar moments.** [Long's Gaussian preprint, §5](#longg) takes a third independent standard Gaussian $T$, a single pair $Z,W$ as above and

$$
p=(1+Z)\left(W-\tfrac12(2+Z)T^2\right).
$$

For any polynomial $A$ and $m\ge1$,

$$
\mathbb E[A(Z)p^m]=m!\thinspace[z^m]\thinspace A(z)(1+z)^{m-1}.
$$

Indeed, choosing $k$ copies of $T^2$ gives $\mathbb E[T^{2k}]=(2k)!/(2^k k!)$. The remaining $W^{m-k}$ extracts the coefficient of $z^{m-k}$ and supplies $(m-k)!$. After division by $m!$ the series multiplying $A(z)(1+z)^m$ is the binomial expansion of $(1+z(2+z))^{-1/2}=(1+z)^{-1}$, using the branch with constant term one. Terms beyond $k=m$ cannot affect the coefficient. Taking $A=1$ and $A=z$ gives zero and $m!$ respectively. This defeats the full scalar principle for every dimension at least three by adjoining unused variables. It leaves open what happens for the restricted polynomials required for inversion in the plane.

**Differential operators.** [Van den Essen, Theorem 3.1](#image) passes from the special image conjecture to generalized vanishing by taking $f=\Lambda(\xi)P(z)$ in $\ker E_n$ tests. Here $\Lambda(\partial)$ is an arbitrary constant-coefficient operator and the multiplier can be any $Q(z)$. [Dvorsky, Theorem 1.1 and Corollary 2.1](#dvorsky) gives a five-variable counterexample in a 2026 preprint. Put

$$
P=(t+c)(ad+bt),\qquad Q=c,\qquad
\Delta=\partial_a\partial_d-\partial_b\partial_c,\qquad
\Lambda=\partial_t\Delta .
$$

In the expansion of $\Delta^m$, a term with $k$ derivatives in $b$ must meet exactly $k$ copies of $bt$. Fewer give zero in $b$, more give zero in $a,d$. Summing the surviving terms gives

$$
\begin{aligned}
\Delta^m(P^m)&=(m!)^2c^m,\\
\Delta^m(cP^m)&=(m!)^2\big(c^{m+1}-tc^m+(-1)^m t^{m+1}\big).
\end{aligned}
$$

Applying $\partial_t^m$ kills the first expression and leaves $(-1)^m(m!)^2(m+1)!\thinspace t$ in the second for $m\ge2$. Thus the unrestricted multiplier test fails here. This operator has order three. Zhao's inverse test above has order two and a prescribed multiplier.

## What changes between a circle and a compact group?

For a Laurent polynomial $f$, write $\mathop{\mathrm{CT}}\nolimits f$ for its constant coefficient. It is the normalized integral over the compact torus. [Duistermaat and van der Kallen](#dvk) prove that if $\mathop{\mathrm{CT}}\nolimits(f^m)=0$ for every $m>0$, the origin lies outside the convex hull of the support. Thus an integral linear functional is strictly positive on that support. Multiplication by a fixed $g$ can shift weights down only by a fixed amount, so $\mathop{\mathrm{CT}}\nolimits(gf^m)=0$ eventually. In one variable the hard case has exponents of both signs. Their Theorem 2 studies the singularities of the generating function for constant terms by following the roots of $f(z)=1/t$.

**The invariant-theory route.** [Mathieu's Main Conjecture 1.1](#mathieu) asks for the analogous implication on every compact connected Lie group, with finite sums of matrix coefficients and normalized Haar measure. [Zwart, §§4.1–4.2](#zwart) explains how orthogonality turns mixed integrals into vanishing of specified representation components of large powers. Theorems 4.16 and 4.23 use this to attack inversion for maps with a homogeneous nonlinear part. There is a dimension issue worth preserving. Theorem 2.2 and Corollary 4.24 state, for fixed $N$, an implication from the property for $\mathrm{SU}(N)$ to JC($N$). The intermediate Conjecture 4.3 concerns homogeneous perturbations of the identity. The general reduction quoted in Theorem 4.4 uses stabilization. We use the all-ranks route here. The passage to arbitrary inhomogeneous maps at fixed $N$ has not been verified in this reading.

**When the two vectors agree.** [Franks and Walter, Theorem 1.1 and Proposition 5.11](#fw) treat an important subclass. Let $\rho$ be a finite-dimensional algebraic representation of a connected complex reductive group $G$ and choose an inner product invariant under a maximal compact subgroup $K$. Take $f(u)=\langle v,\rho(u)v\rangle$ and let $\Pi_m$ project orthogonally onto the invariant tensors in the corresponding tensor power. Normalized Haar integration gives

$$
\int_K f(u)^m\thinspace du=\Vert\Pi_m v^{\otimes m}\Vert^2,\qquad
\limsup_m\Vert\Pi_m v^{\otimes m}\Vert^{1/m}
=\inf_{g\in G}\Vert\rho(g)v\Vert.
$$

The second equality is their capacity formula. For the Mathieu implication take $v\ne0$. All positive moments zero forces $v$ into the null cone. In the proof of Proposition 5.11, zero then lies outside the moment polytope, so the highest weights that occur in the projections of $v^{\otimes m}$ have norm at least $\epsilon m$ for some $\epsilon>0$. A fixed finite sum of matrix coefficients has only finitely many types to pair with them, giving eventual vanishing by orthogonality. For $f(u)=\langle w,\rho(u)v\rangle$ with unrelated vectors the integral instead pairs two different projections. Its vanishing alone need not kill either one.

**The extra integral can erase the signal.** [Long, Theorem 2.1](#longsu) gives a short calculation with $x$ uniform on $[0,1]$ and $z$ on the circle. Put

$$
f=(1-z^{-1})(1-x+xz),\qquad
I(h)=\int_0^1\mathop{\mathrm{CT}}\nolimits_z h\thinspace dx .
$$

The beta integral cancels the binomial coefficient for each term of $(1-x+xz)^m$, giving $(1+z+\cdots+z^m)/(m+1)$ after integration. Consequently

$$
I(f^m)=0,\qquad I(z^{-1}f^m)=\frac{(-1)^{m-1}}{m+1}
\qquad(m\ge1).
$$

The first equality uses the entire alternating binomial sum. The second drops its last term. In Lemma 4.1 and Theorem 4.2 of the same preprint the Haar average on $\mathrm{SU}(2)$ gives the same pair of values for $F=(1+c)(ad+b)$ and $G=-c$, where $a,b,c,d$ are the matrix entries in row order. The integration substitution sends $c$ to $-z^{-1}$, $ad$ to $1-x$ and $b$ to $xz$. It preserves averages of polynomials by the monomial calculation in Lemma 4.1. These functions refute the sufficient hypothesis already on $\mathrm{SU}(2)$. This calculation supplies no collision for a plane Keller map. A [later preprint by Long, Theorem 1.1](#longcompact) reports a classification with the property holding precisely for tori. The broader classification is unnecessary for the example.

### Recovering a face from moments

The two-variable Gaussian problem illustrates a feature that may survive even when the all-ranks conjecture fails. [Wilson, Theorem 1](#wilson) reports that for independent standard real Gaussians $X,Y$, if a complex polynomial has all positive moments zero, then in the $Z,W$ coordinates all its monomials have $a-b>0$ or all have $a-b<0$, where the monomial is $Z^aW^b$. Thus any multiplier $Q$ is harmless for $m>\deg Q$.

The delicate part of the preprint is the recovery of an individual face from a sum over the whole support. The argument can be followed in four steps.

1. Lemma 4 specializes to algebraic coefficients **without changing the support**. If weights have both signs, Lemma 8 finds an exposed lower face meeting the diagonal. Let $ca+db$ have minimum $\lambda$ there, with $c+d>0$. Write $B$ for the denominator of $\lambda/(c+d)$.
2. For fixed $q$ a positive multiple of $B$, put $r=q\lambda/(c+d)$ and take moments of order $qp$ at large good primes $p$. Only exponent sums $(N,N)$ survive Gaussian integration. Terms entirely on the face give $(pr)!\mathop{\mathrm{CT}}\nolimits(R^{qp})$, with $R$ the Laurent polynomial formed from the face using exponent $a-b$. This projection is injective on the face since $c+d\ne0$.
3. In Lemma 7 the other terms have valuation at least $r+1$. Either a multinomial carry supplies an extra factor of $p$ beyond the one from $N!$, or every multiplicity is a multiple of $p$ and $N\ge p(r+1)$. The pure-face factorial has valuation $r$. Reduction modulo a prime above $p$ and Frobenius give $\mathop{\mathrm{CT}}\nolimits(R^q)=0$ modulo infinitely many primes, hence in characteristic zero.
4. Apply the Laurent polynomial theorem to $R^B$. Its support must be strictly on one side, contradicting the selected face. Once weights are weakly one-sided, the weight-zero terms form a polynomial in $ZW$. Section 6 invokes the one-variable factorial theorem to remove those terms.

This is a report of a proof in a preprint. Its arithmetic input is a family of **exact** scalar moment identities for all positive exponents. A finite list of identities or vanishing only on a particular progression would require a separate argument.

## Comparison with the project

* **[Q0062](../../cases/Q0062.md), Proposition 287, [(799)](../../cases/Q0062.md)–[(800)](../finite-maps/quotient.md#moving-the-endpoints).** For $r\ge1$, work in $\mathbb C[v,w]$ and put $T=vw^2$. If $P,Q$ belong to the subalgebra generated by $w$ and $v^j(T-1)$ for $0\le j\le r$, and $J_{v,w}(P,Q)=c v^{r-1}$ with $c\ne0$, then for every polynomial $H$ one must have

$$
[w^{2r-1}]\int_0^1 T^{r-1} H(P,Q)\thinspace dT=0,\qquad v=Tw^{-2}.
$$

Here the endpoint restrictions on $P,Q$ and exact differentiation produce the vanishing. The integral acts on the entire subalgebra generated by the two unknowns, with a specified weight and coefficient. Replacing it by the assertion about powers of an arbitrary Laurent polynomial loses these hypotheses.
* **[Q0121](../../cases/Q0121.md), Theorem 821 and following results.** A proposed projection commuting with the digit operators there must also respect multiplication by each of the two target coordinates. A carry in Wilson's calculation only has to separate the valuation of one scalar contribution. This is a common tactic with distinct requirements.
* **[Q0122, Theorem 909](kernels.md#lie-derivatives-of-the-area-form).** For a polynomial vector field $X$ with a slice on the complex plane the project studies $D(h)=X(h)+h\mathop{\mathrm{div}}\nolimits X$. Killing $1$ by an iterate of $D$ is a statement about the Lie derivative of the area form. The image criterion above starts with a divergence-free derivation and asks for surjectivity on all polynomials. The quantifiers and even the operator change.

## Sources

### EWZ

Arno van den Essen, David Wright and Wenhua Zhao. [Images of Locally Finite Derivations of Polynomial Algebras in Two Variables](https://arxiv.org/abs/1004.0521v2). Published in 2011. Checked v2 (2010), pp. 2, 4, 7–8, Definition 2.1, Lemma 2.2, Theorem 3.1 and §4. The proof's local nilpotence and kernel inputs are cited there.

### Zhao

Wenhua Zhao. [New Proofs for the Abhyankar-Gurjar Inversion Formula and the Equivalence of the Jacobian Conjecture and the Vanishing Conjecture](https://arxiv.org/abs/0907.3991v2). Published in 2011. Checked v2 (2010), pp. 2, 14–17, especially Propositions 4.2, 4.5 and Theorem 4.6.

### Image

Arno van den Essen. [The Amazing Image Conjecture](https://arxiv.org/abs/1006.5801v1). Exposition, v1 (2010), pp. 6–9, in particular Theorem 3.1 and the specialization defining IC($n$).

### DEZ

Harm Derksen, Arno van den Essen and Wenhua Zhao. [The Gaussian Moments Conjecture and the Jacobian Conjecture](https://arxiv.org/abs/1506.05192v1). Published in 2017. Checked v1 (2015), pp. 1–5, Theorems 1.6 and 2.7, Propositions 3.1 and 3.2.

### Mathieu

Olivier Mathieu. [Some Conjectures About Invariant Theory and their Applications](https://smf.emath.fr/publications/some-conjectures-about-invariant-theory-and-their-applications). Séminaires et Congrès 2 (1997), 263–279. Checked the [publisher's sample](https://smf.emath.fr/sites/default/files/2018-11/smf_sem-cong_2_263-279__sample.pdf), introduction, §1, Main Conjecture 1.1 and Corollary 1.7. For the inversion argument we consulted Zwart.

### Zwart

Kevin Zwart. [Mathieu's approach to the Jacobian Conjecture](https://arxiv.org/abs/2511.16561v2). Exposition, v2 (2025), pp. 2, 34, 39–44. Compare Theorem 2.2 and Corollary 4.24 with Conjecture 4.3 and Theorems 4.4, 4.16, 4.23.

### DvK

J. J. Duistermaat and Wilberd van der Kallen. [Constant terms in powers of a Laurent polynomial](https://webspace.science.uu.nl/~kalle101/powers.pdf). Indagationes Mathematicae 9 (1998), 221–231, §§1–3, especially pp. 222–224 and Theorem 2.

### LongG

Christopher D. Long. [Small Counterexamples to the Gaussian Moments Conjecture](https://arxiv.org/abs/2607.18186v1). Preprint, v1 (2026), pp. 2, 4–6, equations (3)–(5) and (10)–(12), Theorem 5.1.

### LongSU

Christopher D. Long. [Counterexamples to the xz-Conjecture and the Mathieu Conjecture for SU(2)](https://arxiv.org/abs/2607.19012v1). Preprint, v1 (2026), pp. 3–4 and 6–7, Theorem 2.1, Lemma 4.1 and Theorem 4.2.

### LongCompact

Christopher D. Long. [The Mathieu Property for Compact Connected Lie Groups](https://arxiv.org/abs/2609.16178v1). Preprint, v1 (2026), p. 2, Theorem 1.1. Statement only.

### Dvorsky

Alexander Dvorsky. [An Explicit Five-Variable Counterexample to the Generalized Vanishing Conjecture](https://arxiv.org/abs/2608.07338v1). Preprint, v1 (2026), pp. 2–5, §1, Theorem 1.1 and Corollary 2.1.

### Wilson

Michael Wilson. [A face-isolation proof of the two-variable Gaussian Moments Conjecture](https://arxiv.org/abs/2607.23887v1). Preprint, v1 (2026), Theorem 1 and §§3–7, especially Lemmas 4, 7 and 8. The auxiliary factorial theorem is used as cited in §6.

### FW

Cole Franks and Michael Walter. [Minimal length in an orbit closure as a semiclassical limit](https://arxiv.org/abs/2004.14872v2). Preprint, v2 (2022), pp. 1–3, Theorem 1.1 and (1.3), and p. 18, §5.4, (5.8) and Proposition 5.11. The capacity formula and the moment polytope interpretation are cited inputs.
