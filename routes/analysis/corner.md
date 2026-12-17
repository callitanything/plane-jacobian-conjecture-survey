# Lifting a coordinate disc from a product torus

[Survey](../../README.md) · [Global analysis](../README.md#global-analysis) · [Inversion](analytic.md) · [Finite maps](../finite-maps/covers.md)

A local inverse near a point of the distinguished boundary of a bidisc need not come with a radius of continuation. Two arguments give an entire coordinate disc under different hypotheses. They use different meanings of avoiding the boundary.

Let $D_1,D_2$ be closed plane discs of positive radii. Their product has faces $D_1\times\partial D_2$ and $\partial D_1\times D_2$. The corner $T=\partial D_1\times\partial D_2$ is a real torus. The coordinate disc in direction $i$ through a point of $T$ fills the corresponding circle, keeping the other coordinate fixed.

## The quantifiers

| Starting point | Hypothesis | Uniformity of the direction |
| --- | --- | --- |
| [Q0111, Proposition 672](../../cases/Q0111.md) | A complex polynomial map with determinant one has a **compact connected component** $L$ over $T$ | One direction works from every point of $L$. Other components are not assumed compact. |
| [Q0112, Theorem 673 and Corollary 674](../../cases/Q0112.md) | A finite surjection from a normal affine surface is étale off a finite disjoint union $E$ of closed affine lines. The **whole corner** misses the image of $E$. | For each connected component over the closed bidisc, a direction works from all its corner points, with the lifts avoiding $E$. |

In the setting of the second row a line can be unramified. Avoiding just the branch locus can therefore miss the obstruction. In either argument a coordinate circle lifts to a closed loop at each point of the relevant torus cover. The corresponding generator of $\pi_1(T)=\mathbb Z^2$ acts trivially on those sheets, so the monodromy on a connected component is cyclic.

## Which disc theorem?

[Buhovsky, Theorem 2](#buhovsky) gives a Maslov-index-two holomorphic disc through each prescribed boundary point of a monotone Lagrangian torus in standard symplectic Euclidean space, for a prescribed compatible almost complex structure. Both choices matter. [Cieliebak and Mohnke, Theorems 1.1–1.2](#cmcurves) give a smooth disc with area control for a closed Lagrangian in projective space admitting a nonpositively curved metric, and index two for a torus. These conclusions do not specify the same holomorphic disc.

In the first row one normalizes both target circles to radius one and takes the pullback Kähler potential near $L$. Compactness permits a smooth convex maximum with a large quadratic potential on an enclosing annulus. A compactly supported deformation identifies the resulting form with the standard one up to scale. This step permits transport of the **complex structure as well as the torus**. The area and index in [the winding calculation](../../cases/Q0111.md) determine the sum of the two windings. Holomorphicity makes each nonnegative. The two coordinate projections are therefore a disc automorphism and a constant in some order. To get a fixed direction on $L$ one still needs openness and closedness of the set admitting a lift in each direction.

## Which product theorem?

[Oka and Sakamoto](#okasakamoto) consider two affine plane curves of degrees $d_1,d_2$ with $d_1d_2$ distinct intersection points. The fundamental group of the complement of their union is the product of the two complement groups. Their deformation to two families of parallel lines suggests a grid of meridians.

A product group can act transitively with both factors moving **the same** sheets. Send both generators of $\mathbb Z^2$ to the transposition of two letters. This explains why commutation cannot by itself separate the faces. In [the finite-cover argument](../../cases/Q0112.md#transporting-the-sheets), sheet sets are defined by which lifts reach the removed lines, even at unramified points. At a grid intersection a small neighborhood of any one point upstairs meets at most one of the two kinds of removed discs. The two product paths to a point near that crossing give the same sheet in either order. Incidence with each kind of disc is preserved along its graph, so the two sheet sets are disjoint. Showing that the grid generates and that the connected component remains connected off the grid are separate parts of the argument.

## Nearby boundary conditions

* For a proper map **from the bidisc to the symmetrized bidisc**, [Edigarian, Theorem 2](#edigarian) gives a finite Blaschke product in each variable followed by symmetrization. Here the domain and target are both prescribed. The finite surface above need not have a bidisc as a component.
* A [distinguished variety](#aglerdist) in the open bidisc exits through the corner. Agler and McCarthy represent it by $\det(\Psi(z)-wI)=0$ for a rational matrix inner function $\Psi$. The second row requires a disjoint corner instead.
* [Agler, McCarthy and Stankus](#agleratoral) use the torus as a uniqueness set. In two variables their criterion for an atoral polynomial amounts to finiteness of the intersection of its zero set with the unit torus. Even one intersection spoils the whole-corner hypothesis.

These comparisons leave open the selection problem for a plane Keller map. A pointwise inverse near a chosen lift does not exhibit a compact component or exclude the other sheets over the corner.

## Sources

### Buhovsky

Lev Buhovsky. [The Maslov class of Lagrangian tori and quantum products in Floer cohomology](https://arxiv.org/abs/math/0608063v3). Version 3 (2009), Theorem 2, p. 2.

### CMCurves

Kai Cieliebak and Klaus Mohnke. [Punctured holomorphic curves and Lagrangian embeddings](https://arxiv.org/abs/1411.1870v2). Version 2 (2014), Theorems 1.1 and 1.2(b), pp. 1–2.

### OkaSakamoto

Mutsuo Oka and Koichi Sakamoto. [Product theorem of the fundamental group of a reducible curve](https://doi.org/10.2969/jmsj/03040599). Journal of the Mathematical Society of Japan 30 (1978), 599–602. Theorem in §1 and the deformation in §2, pp. 599–601.

### Edigarian

Armen Edigarian. [Proper holomorphic self-mappings of the symmetrized bidisc](https://www.impan.pl/shop/en/publication/transaction/download/product/85160). Annales Polonici Mathematici 84 (2004), 181–184. Theorem 2 and Lemma 4, pp. 181–183.

### AglerDist

Jim Agler and John E. McCarthy. [Distinguished Varieties](https://arxiv.org/abs/math/0504084v1). Version 1 (2005 deposit), Definition 0.1, (0.2), (1.6) and Theorem 1.12, pp. 1–2, 8–9.

### AglerAtoral

Jim Agler, John E. McCarthy and Mark Stankus. [Toral Algebraic Sets and Function Theory on Polydisks](https://arxiv.org/abs/math/0508331v1). Version 1 (2005 deposit), Definition 1.2 and Theorem 2.4, PDF pp. 5 and 9–10. For two variables see also p. 17.
