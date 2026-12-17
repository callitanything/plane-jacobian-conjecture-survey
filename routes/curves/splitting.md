# When can a pencil split after pullback?

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Complement covers](../finite-maps/reduced.md) · [Gonality](pencils.md)

A plane Keller map pulls an irreducible equation back to a squarefree equation by [Jędrzejewicz, Theorem 5.1](../polynomials/exactness.md#jedrsquare). Could the pullback still split into several distinct components? For a primitive rational pencil that splits under Keller pullback, exactly two members, viewed in the affine plane, have multiplicity gcd greater than one. A separate test counts members with any repeated component and has different hypotheses. Neither test alone rules out splitting in general.

We work over $\mathbb C$. Write $w=A/D$ with relatively prime polynomials on the target plane $T$. Call $w$ **primitive** if it is nonconstant and $\mathbb C(w)$ is relatively algebraically closed in $\mathbb C(T)$. This gives a geometrically irreducible generic fiber, hence an irreducible general member off the finite base set. See [geometric irreducibility](#geomgeneric) and [passage to nearby fibers](#geomopen). Use the members $A-\lambda D=0$ and, at infinity, $D=0$.

## Three different tests

| Test | What is counted | What splitting would require |
| --- | --- | --- |
| [A repeated component](../../cases/Q0097.md) | Some component of the member has multiplicity greater than one | At least three parameter values, allowing the empty member at infinity for a polynomial |
| [A multiple fiber](../../cases/Q0098.md) | The gcd of **all** component multiplicities of a nonempty affine member exceeds one | Exactly two values for a split primitive pencil under a Keller pullback |
| [An exceptional curve](../../cases/Q0099.md) | A component over a finite base point on which the resolved pencil is nonconstant | A local divisibility for every such component |

The first row concerns a finite map with a dominant plane map into its étale locus and the pencil hypotheses in [Q0097](../../cases/Q0097.md). The second row uses the intermediate cover of a Keller map. The third adds a choice of weights. A member with multiplicities $2$ and $3$ contributes to the first count only.

## Why the two counts differ

For the first test let $w=h(v)$ on the cover, where $\mathbb C(v)$ is the relative algebraic closure of $\mathbb C(w)$ there. Write $b=\deg h>1$. In the rational case take $A,D$ algebraically independent. In the polynomial case take $D=1$. By the divisor argument of [Q0097, Lemma 556 and Corollary 557](../../cases/Q0097.md), each ramified point of $h$ over a nonempty member is seen along some divisor in the étale locus. Its index divides that component's multiplicity. Thus each branch value counts in the first test. A degree $b$ map of projective lines with only two branch values has one totally ramified point over each. Every component there would have multiplicity divisible by $b$. Moving these two values to zero and infinity would make $w$ a power, contrary to primitivity.

For the second test suppose a Keller map $F$ has

$$
w\circ F=H(v),\qquad \deg H=b>1.
$$

Here $v$ need not be primitive. Normalize $T$ in $\mathbb C(T)(v)$. The degree is $b$ by regularity of the extension over $\mathbb C(w)$. The branch curve must have a singularity at a finite base point by [Q0098, Theorem 563](../../cases/Q0098.md). In particular all affine members are nonempty. Write $m_\Gamma$ for the multiplicity of a component and $a_\lambda$ for their gcd at $\lambda$.

**The upper bound has a precedent.** A pencil on a simply connected surface with the admissibility assumptions of [Cogolludo-Agustín and Elduque](#cepencil) has at most two multiple fibers. To count on the affine plane, remove the finite base set. The remaining smooth surface is simply connected and the general fiber is connected. Give the base $\mathbb P^1$ the orbifold orders $a_\lambda$ wherever these exceed one. The meridians of the components map to powers divisible by the corresponding order. The [surjection onto the orbifold group](#cegeneric) forces this group to be trivial. With three or more marked values it would map onto a nontrivial triangle group by keeping three generators. With two it is cyclic of order the gcd of the two orders. This proves the upper bound and coprimality. Counting after taking projective closures can introduce a component at infinity and change a gcd.

**The lower bound uses the cover.** Let $e_c$ be the index of $H$ at $c$. A meridian around $\Gamma$ acts as the $m_\Gamma$-th power of the local permutation for $H$. It moves

$$
r_\Gamma=\sum_{\substack{H(c)=\lambda\\
e_c\nmid m_\Gamma}} e_c
$$

sheets. Use the sheet bound $\sum_\Gamma r_\Gamma\le b-1$ from [Q0089, Theorem 492](../../cases/Q0089.md). It applies to this intermediate cover, since $F$ is étale and lifts to the cover. Divide the ramified points into those in $I=\lbrace c:e_c>1,\ e_c\mid a_{H(c)}\rbrace$ and the remaining $j$ points. Each of the latter costs at least $e_c$ in the sum. They cannot all be absent, since a nontrivial finite connected cover of the plane cannot be unramified in codimension one. Riemann–Hurwitz gives

$$
\sum_{c\in I}(e_c-1)
\ge (2b-2)-(b-1-j)=b-1+j>b-1.
$$

A single value accounts for at most $b-1$. Hence at least two values have $a_\lambda>1$. This is the other half of [Q0098, Theorem 571](../../cases/Q0098.md). It is a restriction on the target pencil. No splitting example under a Keller map is known here.

## A second use of Riemann–Hurwitz

Resolve a finite base point and let $r$ be the nonconstant restriction of the pencil to one exceptional projective line. Write $d=\deg r$. In [Q0098, Theorem 568](../../cases/Q0098.md) the normalized components of $r(t)=H(v)$ are all rational. With $k$ components, [Ding and Zieve, Corollary 1.4](#dzrelative) gives

$$
2(d-k)=\sum_{a:e_a(r)>1}\ \sum_{H(c)=r(a)}
\big(e_a(r)-\gcd(e_a(r),e_c)\big).
$$

Indeed, the local equation of the product splits into $\gcd(e_a(r),e_c)$ branches. This accounts for the subtraction. The general formula allows components of positive genus. Their rationality and the constraint $k\ge2$ in this application are separate inputs from the resolution. The [weighted pullback](../../cases/Q0099.md) adds a Kummer extension to this one-variable picture. Use [Kummer theory](#kummer) only after checking power classes over the geometric generic fiber.

## The open sets matter

For a general connected fiber of a polynomial, [Neumann and Norbury, Theorem 2.2](transport.md#nnorev) recall Oka's infinite cyclic complement group. For the **projective closure** of an irreducible generic fiber of a degree $d$ pencil with at most one multiple fiber, [Cogolludo-Agustín and Elduque, Corollary 5.3](#cegeneric) give a cyclic group of order $d$. Neither computes the group on an arbitrary open set obtained by removing other branch components. [Q0097, Theorem 559](../../cases/Q0097.md) tests for a local topological product there.

## Sources

### GeomGeneric

The Stacks Project Authors. [Geometrically irreducible schemes](https://stacks.math.columbia.edu/tag/0364), Lemma 33.8.6. The criterion uses the separable algebraic closure at the generic point. Consulted 17 December 2026.

### GeomOpen

The Stacks Project Authors. [Irreducible components of fibres](https://stacks.math.columbia.edu/tag/0553), Lemmas 37.27.2 and 37.27.5. Base change and geometric irreducibility on a nonempty open subset for a finite type map over an irreducible base. Consulted 17 December 2026.

### CEPencil

J. I. Cogolludo-Agustín and Eva Elduque. [Quasi-projective varieties whose fundamental group is a free product of cyclic groups](https://arxiv.org/abs/2210.17282v4). Version 4 (2025), p. 5, Remark 2.2. Check the domain of the admissible rational map before identifying its fibers with affine members.

### CEGeneric

José I. Cogolludo-Agustín and Eva Elduque. [The fundamental group of the complement of a generic fiber-type curve](https://doi.org/10.1112/jlms.70547). Journal of the London Mathematical Society (2026), pp. 7–9, Remark 2.7, Lemma 2.8 and the discussion before Lemma 2.13, and p. 19, Corollary 5.3. The surjectivity in Remark 2.7 suffices for the upper bound here.

### DZRelative

Zhiguo Ding and Michael E. Zieve. [The relative Riemann–Hurwitz formula](https://arxiv.org/abs/2103.07921v1). Version 1 (2021), pp. 2–3, Theorem 1.1 and Corollary 1.4, formula (1.4.1), in the tame case.

### Kummer

The Stacks Project Authors. [Kummer extensions](https://stacks.math.columbia.edu/tag/09I6), §9.24, introduction and Lemma 9.24.1. A field containing the relevant roots of unity has a cyclic splitting extension obtained by adjoining a single root of the binomial under the separability assumptions. Consulted 17 December 2026.
