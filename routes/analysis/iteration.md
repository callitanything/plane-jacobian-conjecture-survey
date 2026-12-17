# Wreath products after a change of coordinates

[Survey](../../README.md) · [Global analysis](../README.md#global-analysis) · [Notation](../../guides/README.md) · [Sources](#sources)

If a noninvertible complex plane Keller pair exists, suitable independent coordinate changes make the monodromy of every iterate the full iterated wreath product of its one-step group. A permutation group acting on an iterated fiber respects the tree of preimages. Respecting the tree gives a wreath product **upper** bound. For a single composite of covers of curves, [König and Neftin, §2.5](#knblocks), describe both the surjection to the group acting on blocks and the projection from a block stabilizer to its internal action. Those two surjections alone leave open how independently the blocks move.

For example, with the same group $M$ acting on the children of each parent, the subgroup acting identically across all parents can realize every one-parent permutation, though always simultaneously. To obtain the full product it helps to find a loop affecting just one parent.

[Kadets, Theorem 3.1](#kaditer), gives a criterion in one variable for even-degree polynomials under an alternating or symmetric one-step Galois group assumption. It uses the appearance at each stage of new values of odd multiplicity among the forward images of the roots of the derivative. A plane Keller map has no critical points. Here the role of the moving exceptional set is played by the **nonproper values**.

## The entire one-step group in a single block

**Proposition 461 ([Q0086](../../cases/Q0086.md)).** Suppose a noninvertible complex plane Keller pair exists. Make the independent changes of source and target of [Lemma 423](escape.md#choosing-the-map-to-iterate), and iterate the resulting $G$ of geometric degree $N$. Let $\Gamma$ denote its nonproper set and $M\le S_N$ its monodromy over $\mathbb C^2\setminus\Gamma$. The monodromy of $G^n$ on a general fiber is the full iterated wreath product

$$
M_1=M,\qquad M_n=M^{N^{n-1}}\rtimes M_{n-1}.
\qquad\text{(1278)}
$$

The same group is obtained using just loops in the punctured chart disc of [Lemma 424](escape.md#why-a-single-disc-sees-the-whole-cover). This asserts equality with the product formed from $M$. It imposes no assumption that $M=S_N$.

Put

$$
B_n=\bigcup_{0\le j\lt n}G^j\Gamma,\qquad
U_n=\mathbb C^2\setminus B_n .
$$

Each $G^j$ is proper on $\Gamma$, birational on each component onto its image, and different component and time pairs have distinct images as curves. For fixed $j$ this follows by going out on the ends. Sufficiently distant preimages on $\Gamma$ lie in the invariant injectivity region $T$ of [Lemma 423](escape.md#choosing-the-map-to-iterate). Equal images at different times would give a point of $\Gamma\cap G(V)$ there, impossible. Equal images at the same time have the same source in $T$.

Over $U_n$ the map $G^n$ is a cover with $N^n$ sheets. Label the children of each parent, meaning a preimage under $G^{n-1}$, using paths from a common base point in the complement of $\Gamma$. With these labels transport from one block to another acts on the children by an element of $M$. This gives the inclusion inductively, and projection onto the earlier levels is onto by perturbing loops in $U_{n-1}$ to avoid the extra curve.

For $n\ge2$ take a general point $p$ of a component of $\Gamma$. The value $G^{n-1}p$ is in $U_{n-1}$. In its neighborhood the parents are distinct holomorphic branches. Only the parent through $p$ meets $\Gamma$. Hence a meridian of the new curve near $G^{n-1}p$ fixes every parent and acts inside just one block by a one-step meridian. Moving back to the base point leaves this permutation specified up to a conjugation in $M$ and the choice of parent.

By transitivity move these permutations, one per component, to a single parent. Its stabilizer maps onto $M$ on its children. Indeed the parent space $(G^{n-1})^{-1}U_n$ is a dense open subset of $\mathbb C^2\setminus\Gamma$. Perturb any one-step loop into this space, then map it down by $G^{n-1}$. The resulting base loop fixes that parent and induces the desired permutation. Thus the action contains the conjugates in $M$ of all the chosen meridians, supported in the single block. The [disc argument of Lemma 451](../finite-maps/monodromy.md#separating-the-branch-curves) gives normal generation, and meridians of general points on one component are conjugate by paths along its smooth part. We obtain all of $M$ there. Conjugating to each parent gives the entire direct product, proving equality. The disc assertion follows from [(1183)](escape.md#why-a-single-disc-sees-the-whole-cover).

The changes of inputs and outputs preserve invertibility but can change the dynamics. The conclusion concerns this modified map. As with [a twelve-point pullback](../finite-maps/monodromy.md), the group calculation by itself gives no contradiction.

## Sources

### KNBlocks

Joachim König and Danny Neftin. [Reducible Fibers of Polynomial Maps](https://arxiv.org/abs/2001.03630v3). Version 3 (2022), §2.5, p. 8, assertions (1) and (2) immediately before Lemma 2.8.

### KadIter

Borys Kadets. [Large arboreal Galois representations](https://arxiv.org/abs/1802.09074v3). Version 3 (2020), Theorem 3.1, p. 7. The base value in that theorem is an indeterminate.
