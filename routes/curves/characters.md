# Missing characters on the generic curve

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

A finite group can force a differential to be exact by excluding its representation from cohomology. Under the stated irreducibility and residue hypotheses, this gives a polynomial Jacobian mate. If the relevant representation is a sum of one-dimensional representations, the first component is already a coordinate, so this case gives no counterexample. The group acts on a projective curve over a function field. No action on the whole affine plane is assumed, and the extension cut out by the prospective Keller map need not be Galois. Compare [symmetries of plane maps](../polynomials/symmetry.md).

## What the character formula counts

Let $C$ be a smooth projective curve over an algebraically closed field $k$ of characteristic zero, with a faithful action of a finite group $G$. Write $h=g(C/G)$ and choose inertia groups $I_j$ at the branch values. Use the left action on functions and differentials by pullback under the inverse. In $\mathcal H=H^1_{\rm dR}(C/k)$ the multiplicity of an irreducible representation $\rho$ is

$$
(2h-2)\dim\rho +2\thinspace\mathbf 1_{\rho=\mathbf 1}
+\sum_j(\dim\rho-\dim\rho^{I_j}).
\qquad\text{(1002)}
$$

[Broughton, (2.11)–(2.12)](#broughact) writes the character on first homology as a combination of the trivial, regular and coset permutation characters. Frobenius reciprocity gives (1002). In [Kopeliovich and Zemel, Proposition 7.1](#kzdiv), use the complexification of the **rational** representation. The action on just the holomorphic differentials has a different formula. The data descend to a finitely generated field that embeds in $\mathbb C$. Comparison with integral singular cohomology shows that the character is integer valued and dualizing preserves these multiplicities.

## Conditions for a construction

Take $P\in\mathbb C[x,y]$ with no critical points and **all** $P-c$ irreducible. Put $L=\mathbb C(P)$ and $k=\bar L$. Use $C$ for the smooth projective model of the generic fiber, extending scalars to $k$ for the group action. Define

$$
D=J(P,-),\qquad \omega(D)=1,\qquad
W=\langle g\omega:g\in G\rangle_k .
$$

Assume all residues of $\omega$ vanish and

$$
\mathop{\mathrm{Hom}}\nolimits_G(W,\mathcal H)=0 .
\qquad\text{(1001)}
$$

The map taking a differential of the second kind to its class is equivariant. Thus $\omega$ is exact. Descend a primitive from a finite extension by normalized trace, then [clear and remove the vertical poles](../polynomials/exactness.md#the-form-that-measures-time). This gives a polynomial $Q$ with $J(P,Q)=1$. Write $q=Q|_C$.

**[Q0072](../../cases/Q0072.md), Theorem 346.** Under these hypotheses, if $W$ is a sum of one-dimensional representations then $P$ is a coordinate. This includes every abelian $G$. More generally, if $P$ is a noncoordinate then $h=0$. Still assuming that $P$ is a noncoordinate, take any $G$-orbit $O$ meeting the poles of $q$ and let $b>0$ be the maximum pole order there. Then

* the order of the stabilizer does not divide $b$,
* at least two points of $O$ have pole order $b$,
* the leading polar coefficients of order $b$ on $O$ generate a representation containing an irreducible constituent of dimension at least two.

For $P=x$, $Q=y$ and $G$ trivial, (1001) holds since $\mathcal H=0$, yet none of the three restrictions holds at the unique simple pole. This explains the noncoordinate hypothesis in the second assertion.

Condition (1001) is sufficient for this construction. Exactness by itself gives a zero **class map**, allowing other equivariant maps from $W$ to $\mathcal H$. Thus a general Keller pair need not be covered by the argument.

## A constraint from units on the plane

Suppose $P$ is a noncoordinate. The pair just obtained cannot be invertible or even birational, since a reduced fraction in a birational inverse with a nonconstant denominator would force contraction of a curve. By [Q0029, Theorem 108](genus.md#statement-and-implications) the genus $g$ of $C$ is at least two and the poles $S$ of $q$ are all $L$-rational. Let $\mathcal K$ denote the canonical class.

**[Q0072](../../cases/Q0072.md), Lemma 344.** The map from the vector space on the poles is injective,

$$
k[S]\longrightarrow
(\mathop{\mathrm{Pic}}\nolimits(C_k)\otimes_{\mathbb Z}k)/k\mathcal K .
\qquad\text{(996)}
$$

It suffices to prove injectivity over $\mathbb Q$ before scalar extension. Clearing denominators and torsion, a relation would give

$$
\mathop{\mathrm{div}}\nolimits(f)=\sum_{a\in S}m_a a-n\mathop{\mathrm{div}}\nolimits(dq).
$$

The right side is defined over $L$. Taking a norm allows us to assume $f\in L(C)^\times$ after multiplying the relation by a positive integer. Since $dq$ has neither zeros nor poles on the affine fiber, $f$ is a unit there. But

$$
(\mathbb C[x,y]\otimes_{\mathbb C[P]}L)^\times=L^\times .
\qquad\text{(998)}
$$

Indeed, every irreducible factor made invertible by this localization divides some $P-c$, which is irreducible. Thus the displayed divisor is zero. Since $dq$ has poles and degree $2g-2>0$, it has a zero away from $S$. This gives $n=0$ and then all $m_a=0$.

In particular, for **any** finite group with rational quotient, no entire orbit lies in $S$. Each orbit sum is rationally proportional in the Picard group tensored with $\mathbb Q$ to a fiber of the quotient. Riemann–Hurwitz makes the canonical class proportional to the same fiber, with nonzero factor by degree.

**[Q0072](../../cases/Q0072.md), Corollary 345.** In the permutation module $k[GS]$ on the union of the orbits of $S$, project onto the isotypic components whose types occur in $\mathcal H$. The restriction of this projection to $k[S]$ is injective.

To see this, map each point $a$ to $(2g-2)a-\mathcal K$ in $\mathop{\mathrm{Pic}}\nolimits^0(C_k)$ and extend linearly after tensoring with $k$. This equivariant map is injective on $k[S]$ by (996). The sum $e_0$ of the central idempotents for types missing from $\mathcal H$ lies in $\mathbb Q[G]$ since the character of $\mathcal H$ is integer valued. After clearing denominators it acts by an endomorphism of the Jacobian with zero differential. Indeed $H^1(\mathcal O)$ is a quotient of $\mathcal H$. In characteristic zero the endomorphism is zero. Hence the missing types contribute nothing to the image.

## Proof of the restrictions on the orbits

If $h\ge2$, every irreducible occurs in (1002), contradicting (1001). If $h=1$, all inertia groups act trivially on $W$ by (1002). Their normal closure $N$ fixes $dq$, hence fixes $q$ since additive constants disappear by finite order. The curve $C_k/N$ is an unramified cover of the genus-one quotient and has genus one. Pull back a nowhere vanishing regular differential from it. Its zeros are exactly the ramification points of the intermediate map $C_k\to C_k/N$. Where $q$ is finite at such a point, $dq$ must vanish because $q$ descends. The ratio of the pulled-back form to $dq$ is therefore a unit on the generic affine curve after extension to $k$, with zeros at all poles of $q$. Take a norm from a finite field of definition. These zeros survive since the poles are $L$-rational, contradicting (998). Hence $h=0$.

For each indicated orbit $O$ take the order $b$ polar coefficient at every point, as an element of

$$
E=\bigoplus_{a\in O}\mathfrak m_a^{-b}/\mathfrak m_a^{1-b}.
\qquad\text{(1003)}
$$

Here $\mathfrak m_a$ is the maximal ideal of the local ring at $a$. Let $w\in E$ be the image of $q$. Its support is nonempty and contained in $S$. The coefficient map annihilates constants, and differentiation identifies the span of translates of $q$ modulo its constants with $W$. Thus $k[G]w$ is a quotient of $W$ and shares no irreducible type with $\mathcal H$. The point stabilizer $I$ is cyclic and acts faithfully on the tangent line by a character $\theta$. With our convention the module $E$ is induced from $\theta^b$.

1. If $|I|\mid b$, then $E$ identifies with $k[O]$ by compatible choices of basis on each line. Extend $w$ by zero to $GS$. Corollary 345 contradicts its support and its missing types.
2. If only one point had order $b$, the orbit of $w$ would span $E$. Take $I$ at this point. The quotient $C_k/I$ has positive genus, since otherwise that singleton orbit would violate Lemma 344. The point has full inertia for the quotient by $I$. Formula (1002) for $I$ now shows that the nontrivial $\theta^b$ occurs in $\mathcal H|_I$. Frobenius reciprocity contradicts the disjointness of types.
3. If only one-dimensional types occurred, write $w=\sum_\chi w_\chi$ and choose $w_\psi\ne0$. Each nonzero component is nonvanishing on all of $O$ by transitivity. Take the ratios in the individual lines to form a vector
   $w/w_\psi=\sum_\chi w_\chi/w_\psi\in k[O]$.
   Each occurring $\chi$ restricts to the same nontrivial $\theta^b$ on $I$. By (1002) each is nontrivial on inertia at exactly two branch values, one shared by all of them. Thus $\chi\psi^{-1}$ is nontrivial on inertia at most twice and is absent from $\mathcal H$, including when it is the trivial character. The ratio vector is nonzero, supported on $S$, and extends by zero to $GS$. Corollary 345 again gives a contradiction.

There is at least one pole. This proves the one-dimensional assertion and all the necessary conditions in Theorem 346. The argument uses the absence of affine zeros of $dq$ twice. A more general right side $J(P,Q)=H(x,y)$ can remove precisely that input.

## Sources

### BroughAct

S. Allen Broughton. [Simple group actions on hyperbolic Riemann surfaces of least area](https://doi.org/10.2140/pjm.1993.158.23). Pacific Journal of Mathematics 158 (1993). [Published text](https://msp.org/pjm/1993/158-1/pjm-v158-n1-p03-p.pdf#page=11), p. 32, (2.11)–(2.12), especially the coset permutation characters in (2.11).

### KZDiv

Yaacov Kopeliovich and Shaul Zemel. [On Spaces Associated with Invariant Divisors on Galois Covers of Riemann Surfaces and Their Applications](https://arxiv.org/abs/1609.02296v2). Preprint, v2 (2020). [Proposition 7.1](https://arxiv.org/pdf/1609.02296v2#page=38), p. 38, gives separate formulas for the analytic representation and the complexified rational representation.
