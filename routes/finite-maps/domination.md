# Replacing a dominant map from the plane by an étale map

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

For a smooth irreducible complex affine surface, the existence of a dominant map from the plane is equivalent to the existence of an étale map from the plane. A dominant morphism from the complex plane may contract curves. For a smooth affine target surface we can ask for **another** morphism, étale everywhere, possibly missing curves. This freedom is the link between [one reduced inverse image](reduced.md) and the Jacobian condition.

## Which multiplicity enters?

Write the fiber of a ruling by affine lines as $\rho^\ast p=\sum_i n_{pi}C_{pi}$. Three functions of this list have different uses.

* The greatest common divisor detects a multiple of a divisor.
* The minimum detects whether one can keep a component of multiplicity one.
* The maximum detects nonreducedness. This is what matters in [the bound using a two-form](lines.md#what-is-counted).

For example the list $(2,3)$ has greatest common divisor one and minimum two. The list $(1,3)$ has minimum one and still contributes to the count of nonreduced fibers.

[Miyanishi (1982)](#mireg) gives the ruling in §3.1. A fiber with minimum at least two is precisely his singular fiber of the second kind (§3.2). For an affine-line base his Theorem 3.3 already gives the numerical criterion for dominance and the construction by removing components, making a cyclic base change and finding an open plane. For a projective-line base Theorem 3.5 bounds the number of **multiple fibers** and lists triples of their **greatest common divisors**. Theorem 3.7 obtains dominance when all fibers of the second kind are single-component multiple fibers of the allowed types. For sufficiency one can first delete unwanted components, as below. For necessity the given dominant map need not avoid them.

There is also an explicit étale precedent. [Miyanishi (2007), Theorem 1.2 and the proof of Theorem 1.1](surfaces.md#misub), concern in particular the smooth case with **torsion divisor class group**. See also the [construction for smooth pseudo-planes](lines.md#milect), pp. 106–107, and [related hypotheses on surjectivity](surfaces.md#the-direction-of-the-map). Here the class group can have positive rank.

## The criterion

**Theorem 486 ([Q0089](../../cases/Q0089.md)).** For a smooth irreducible complex affine surface $S$ the following conditions are equivalent.

1. There is a dominant morphism $\mathbb A^2\to S$.
2. There is an étale morphism $\mathbb A^2\to S$.
3. There is a surjective morphism $\rho:S\to C$ with generic fiber $\mathbb A^1_{\mathbb C(C)}$ and the reduction of each closed fiber a finite disjoint union of affine lines, satisfying one of the conditions below. Set

$$
m_p=\min_i n_{pi},\qquad T=\lbrace p:m_p>1\rbrace.
\qquad\text{(1326)}
$$

| Base $C$ | Condition |
| --- | --- |
| $\mathbb A^1$ | At most one point of $T$ |
| $\mathbb P^1$ | At most two points of $T$, or three with sorted minima $(2,2,k)$ for $k\ge2$, $(2,3,3)$, $(2,3,4)$ or $(2,3,5)$ |

In 2 the extension of function fields can be taken Galois. Neither finiteness nor surjectivity of the morphism is required.

## The cost in ramification along one line

An étale morphism as in 2 is open and dominant. Conversely, dominance embeds the coordinate ring in a polynomial ring. Apply [Miyanishi, §3.1, Lemma and proof](#mireg) for the asserted ruling and shape of its fibers. The projection of a product open set extends to this ruling. No component of its complement can dominate the base, since a general affine line would then contain a proper open subset isomorphic to the affine line. This also gives the asserted generic fiber over the function field.

Restrict the composite with $\rho$ to a line on which it is nonconstant, and extend to $\bar h:\mathbb P^1\to\mathbb P^1$ of degree $l$. At a finite point over $p\in T$ the ramification index is a multiple of some $n_{pi}$. Indeed, through the image on $S$ there is just one component of the fiber. Its local equation raised to that power is a base parameter up to a unit.

For $C=\mathbb A^1$ the function is polynomial. Each $p\in T$ costs at least $l/2$ in ramification, out of $l-1$ in the finite part. For $C=\mathbb P^1$ there is just one point, the point at infinity of the source line, where we may lack this estimate. In counting distinct preimages over all $p\in T$, allow one extra point in total. Riemann–Hurwitz gives

$$
2l-2\ge l\sum_{p\in T}(1-1/m_p)-1,\qquad
\sum_{p\in T}(1-1/m_p)<2.
\qquad\text{(1327)}
$$

At most three minima occur. For three, the sum of their reciprocals exceeds one. Hence the smallest is two, the next is two or three and in the latter case the last is at most five.

## Killing the minima and keeping an open plane

Suppose 3 holds. Choose an open $C_0\subseteq C$ and a finite Galois cover $\beta:C'\to C_0$ with index $m_p$ at every point above $p$.

* In the first two cases use an affine line $C_0$ keeping at most one point of $T$. Take the identity or a power map centered at the retained point.
* For three exceptional points use a quotient of the projective line by the rotation group of a dihedron, tetrahedron, octahedron or icosahedron, respectively. For the dihedral group the maps are generated by $z\mapsto e^{2\pi i/k}z$ and $z\mapsto1/z$. The orbits of zero and infinity together, of $z^k=1$ and of $z^k=-1$ have stabilizers of orders $k,2,2$. For the regular solids the only axes pass through edge midpoints, face centers or vertices. The corresponding orders are two, the number of sides of a face and the number of faces at a vertex. The quotient is rational, and its three branch values can be placed by a linear fractional transformation.

Above each point of $C_0$ keep just one component of minimum multiplicity, giving an open $S_0$. Only finitely many fibers need attention since an isomorphism of generic fibers and its inverse spread out over a dense open. Form

$$
S'=\mathop{\mathrm{Norm}}\nolimits(S_0\times_{C_0} C').
\qquad\text{(1328)}
$$

There is only one component. The generic fiber is an affine line after base change, and flatness over the smooth curve follows before base change from torsion freeness, so there are no additional vertical components or nilpotents.

The finite map $S'\to S_0$ is étale. In local analytic coordinates, absorbing roots of units, the base parameter is $s^m$ on $S_0$ and $t^m$ on $C'$ with $m=m_p$. Normalization separates the branches $s=\zeta t$ for $\zeta^m=1$. Each maps locally isomorphically to $S_0$, and $t$ cuts out a reduced fiber. Here we use compatibility of normalization with analytification over $\mathbb C$. The inverse image of the old reduced line is its finite étale cover and, by the same local description, the disjoint union of the new fibers above $p$. Each therefore splits into disjoint affine lines.

Delete a base point if $C'=\mathbb P^1$. Keep one component of every remaining fiber. The resulting open $S''$ is affine. In fact $S_0$ is obtained from $S$ by removing curves, $S'$ is finite over $S_0$, and again only curves are removed from $S'$. Use [the affine complement theorem](reduced.md#brenopen) at both deletions. The surjection $S''\to\mathbb A^1$ is affine with all fibers affine lines. By [Dubouloz, Definition 1 and Proposition 3](lines.md#dubcylinder) it is a Zariski locally trivial affine-line bundle. The linear parts of the transition functions can be trivialized since $\mathop{\mathrm{Pic}}\nolimits(\mathbb A^1)=0$, then the translations since $H^1(\mathbb A^1,\mathcal O)=0$. Thus $S''\simeq\mathbb A^2$. Compose its open immersion with the finite étale map and $S_0\hookrightarrow S$. On function fields this adjoins a common transcendental variable to the Galois extension given by $\beta$.

Curves are deleted twice in this construction, but the final image is exactly $S_0$. Each retained line maps onto the corresponding old line. In the projective case deleting one point of $C'$ still leaves a point of every orbit because none of these rotation groups has a common fixed point. Already $S_0$ can omit curves of $S$. A requirement that the image omit only finitely many points would change the question.

## Sources

### MiReg

Masayoshi Miyanishi. [Regular subrings of a polynomial ring. II](https://doi.org/10.18910/8875). Osaka Journal of Mathematics 19 (1982), 901–921. [§§3.1–3.3, pp. 916–918](https://ir.library.osaka-u.ac.jp/repo/ouka/all/8875/ojm19_04_10.pdf#page=17), Theorem 3.5, pp. 918–919, and Theorem 3.7, pp. 920–921.
