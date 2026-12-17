# Four points on a line and two nodal curves

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

For every complex plane Keller pair, the induced maps on the fundamental groups of the Chebyshev complement and a general fiber are surjective. The argument compares moved sheets around the nodes. Fix odd $n\ge3$, with $T_n(\cos\theta)=\cos n\theta$. Write

$$
\begin{aligned}
h&=w^2-T_n(u),\qquad D_\epsilon=\lbrace h=-\epsilon\rbrace,\quad\epsilon=\pm1,\\
M&=\mathbb C^2\setminus(D_+\cup D_-).
\end{aligned}
\qquad\text{(1305)}
$$

Each $T_n(u)-\epsilon$ has a simple root at $\epsilon$ and $(n-1)/2$ double roots at interior extrema. Thus each curve is irreducible and has that many ordinary nodes. The two curves are disjoint in the plane.

**Prior comparison.** The [SuperMind manuscript](cylinder.md#smpencil), Propositions 3.5–3.6, studies primitivity after pullback and gives this Chebyshev family. Proposition 4.2 presents the group in the cubic case. Lemma 6.5 uses four disjoint sets of letters in that case, and Theorem 6.8 excludes a Keller map of degree greater than one whose **whole reduced nonproperness set** is the specified cubic pair. The argument in [Q0088](../../cases/Q0088.md) allows extra nonproper values and studies the branch locus of an intermediate cover. The argument below is independent of the proof of Theorem 6.8.

For a generalization of the count in Lemma 478 to singular branches and one reduced pullback, see [Theorem 492](../finite-maps/support.md).

## The statement on two different fundamental groups

**Theorem 477.** For every complex plane Keller pair $F$ and every such $n$, both maps of topological fundamental groups are onto, the second for general $c$.

$$
\begin{aligned}
F_\ast:\pi_1(F^{-1}M)&\longrightarrow\pi_1(M),\\
F_\ast:\pi_1(\lbrace h(F)=c\rbrace)&\longrightarrow\pi_1(\lbrace h=c\rbrace) .
\end{aligned}
\qquad\text{(1306)}
$$

In particular the branch locus of a [nontrivial intermediate normalization](../curves/stabilizers.md) cannot be contained in $D_+\cup D_-$. The map of completed general curves cannot factor through a finite map of degree at least two from a connected smooth projective curve to the target curve with branching allowed only over infinity. The latter is why the affine groups in (1306) matter.

For $n=3$ set $u=2U-1$, $w=4\sqrt2\thinspace W$. This gives

$$
h=1-2e,\qquad e=16U(U-3/4)^2-16W^2 .
\qquad\text{(1307)}
$$

Thus the multiplication maps $[m]$, $|m|>1$, of the [fixed elliptic target](elliptic.md) cannot intervene, even without assuming preimages of the nodes. Compare the [weaker Jacobian hypothesis](division.md) for the homology question.

## A bound from the whole plane

**Lemma 478.** Let $V=\mathbb C^2\setminus D$ for a reduced curve $D$, and let a transitive permutation representation of $\pi_1(V)$ on $b$ letters have a letter fixed by $F_\ast\pi_1(F^{-1}V)$. Denote by $r_j$ the number of letters moved by a positive meridian around a general point of the component $D_j$. Then

$$
\sum_j r_j\le b-1 .
\qquad\text{(1308)}
$$

At a node the two local branch meridians, transported by one common path, have disjoint supports.

To see this let $\Gamma$ be the nonproperness set and put $U=V\setminus\Gamma$. The original $d$-sheeted cover there is connected. The map $\pi_1(U)\to\pi_1(V)$ is onto by perturbing loops. A point stabilizer for the $d$ letters fixes the chosen letter among the $b$, with compatible base points. Thus there is an equivariant quotient with blocks of size $d/b$. Every letter over a moving block moves.

If $D_j$ is not a component of $\Gamma$, its general meridian acts trivially. Otherwise every affine preimage gives a fixed sheet, so the number moved upstairs is at most the generic deficit $T_j$. The [total defect formula](../curves/boundary.md#lost-sheets-at-a-singular-value), compared there with [Orevkov, Lemma 4.2](../curves/boundary.md#orevthree), gives $(d/b)\sum r_j\le\sum T_j\le d-1$. Integrality proves (1308).

Near a node separate the germs of the finite normalization above a small neighborhood. In each germ at most one of the two branches can be a branch value. In the plane the map is étale. Outside the plane only one smooth boundary germ passes through each point by [Borisov, Gabber and Vasiu, Corollary 11.8(4)](../finite-maps/covers.md#bgv), and its image has only one branch there from that germ. Choose the local meridians also avoiding other nonproper values. In each group of sheets belonging to one germ at least one permutation is trivial. They therefore have disjoint supports. A block moved downstairs has every one of its letters moved upstairs, so disjointness survives passage to the quotient.

## The four-point argument

**Lemma 479.** In any transitive representation of $\pi_1(M)$ of degree $b>1$ with the disjoint-support property at every node,

$$
2r_+\ge b,\qquad 2r_-\ge b .
\qquad\text{(1309)}
$$

In fact equality holds for both by disjointness at a node of each curve.

Fix $\epsilon$. Among the roots of $T_n(u)=0$ take $u_0$ nearest the endpoint $\epsilon$. Write $v=T_n(u)$ and use $w=0$ as base point on the vertical line over $u_0$. The four points are labeled by the images of the positive meridians taken along radial paths,

$$
w^2=v-\epsilon\quad(S_1,S_2),\qquad
w^2=v+\epsilon\quad(R_1,R_2).
\qquad\text{(1310)}
$$

At $v=0$ one pair lies on each of the real and imaginary axes. These meridians generate the image of the whole group. Before restoring the vertical lines over $T_n(u)=\pm1$ there is a bundle of four-punctured lines, by moving the four points in small discs. Loops generating the base group can be lifted using a section over each small disc about an excluded base value and the same path out and back. These lifts become null after restoring the lines. The bundle sequence and surjectivity on restoring divisors give generation.

Along the real segment from zero to $\epsilon$ the chosen root moves to the simple endpoint. The two $S$ meridians become meridians of one smooth branch in a small ball, with the same orientation. Hence

$$
S_1=S_2 .
\qquad\text{(1311)}
$$

Moving toward $-\epsilon$ instead gives the first interior extremum. The $R$ pair there belongs to separate branches of a node. Compare [Cohen and Suciu, Example 4.5](#braidlocal), on the half twist at tangency and the full twist at a node.

Now in the $v$ plane approach $-\epsilon$, make a small turn around it and return to zero along the same segment. The lift in $u$ changes to the adjacent root since this extremum has multiplicity two. Approaching $\epsilon$ from there leads to the **second interior extremum**, present even for $n=3$. The radial $S$ meridians at this end, compared back with the original pair, have images of the form

$$
S'_i=G_i S_i G_i^{-1},\qquad G_i\in\langle R_1,R_2\rangle .
\qquad\text{(1312)}
$$

Here the subgroup containing the conjugators is essential. The base point stays at $w=0$. On the straight segments the radii can move continuously with the four points. On the small circle only the $R$ pair turns about zero in a small central disc. Rotate the disc by half a turn near these points, fixing its center and tapering the angle to zero near its boundary. Each $S$ point moves in its own separate disc along a contractible loop. The change in the approach paths to the $S$ points is therefore confined to the central disc. Path differences inside it are words in the two $R$ meridians. The inverse comparison also preserves this subgroup.

If $2r_{-\epsilon}<b$, some letter is fixed by both $R$ meridians. On this letter the property of being moved is unchanged by the conjugations (1312). By (1311), either both $S'_i$ move it or neither does. At the second extremum disjointness excludes the first possibility. Thus all four generators fix the letter, contradicting transitivity. Apply this with both signs. Compare [Eyral and Oka, §6.1](#eyraloka), where the Chebyshev construction involves a single irreducible nodal curve.

## Back to the affine fiber

The index of $F_\ast\pi_1(F^{-1}M)$ is at most $d$ by the cover over $U$. Apply Lemma 478 to the action on its cosets. For $b>1$ the two bounds (1308) and (1309) conflict. Thus the first map in (1306) is onto. If an intermediate normalization were étale over $M$, the pair would lift to it since elements integral over the target are polynomial after pullback by normality. The resulting connected cover of $M$ must have degree one.

**Lemma 480.** More generally let $H=h(F)$ for a polynomial $h$ and polynomial pair $F$. Suppose $h$ is a bundle with connected fibers over a cofinite open $B$ of the affine line. Suppose $H$ has connected smooth general fiber and has a submersion point above every value in $B$. Then for general $c$,

$$
[\pi_1(h^{-1}B):F_\ast\pi_1(H^{-1}B)]
=[\pi_1(h^{-1}c):F_\ast\pi_1(H^{-1}c)] .
\qquad\text{(1313)}
$$

Remove a further finite set from $B$ to make both maps bundles over $B'$. Resolve the pencil with normal crossings boundary, avoiding singular values, vertical boundary images, intersections and branch values of horizontal components. The proper submersion can be trivialized respecting the marked boundary by lifting vector fields tangent to it. In $G'=\pi_1(h^{-1}B')$ put $L'=F_\ast\pi_1(H^{-1}B')$ and $P=\pi_1(h^{-1}c)$. The base has zero second homotopy group. The two bundle sequences give

$$
G'=PL'=L'P,\qquad P\cap L'=F_\ast\pi_1(H^{-1}c).
\qquad\text{(1314)}
$$

The kernel when restoring the additional fibers of $h$ is normally generated by their meridians. Indeed in the bundle over a small disc we are filling in the center in a product, so van Kampen gives this assertion. Each meridian has a representative in $L'$ using the image of a local section through a submersion point of $H$ and a path to that section upstairs. It commutes with $P$ because the section extends over the disc in the product. Since $G'=L'P$, its whole conjugacy class lies in $L'$. Restoring the additional fibers upstairs is surjective on fundamental groups. Thus the index is unchanged, proving (1313).

Here connectedness matters. With $h=uw$, $F=(x^m,y^m)$ and $B=\mathbb C^\ast$ for $m>1$, the total map is the power map on a two-dimensional torus and has index $m^2$. Each of the $m$ components over $c$ is a one-dimensional torus and maps with index $m$.

For (1305) take $B=\mathbb C\setminus\lbrace-1,1\rbrace$. In $w^2=T_n(u)+c$ all finite roots are simple over $B$. At infinity $t=1/u$, $W'=wt^{(n+1)/2}$ give $(W')^2=t(2^{n-1}+O(t))$. The compactified family is smooth with one marked section there. The critical set of $H$ is $F^{-1}(\mathop{\mathrm{Crit}}\nolimits h)$, finite by étaleness. This gives submersion points and [connected general fiber](recovery.md#why-a-general-target-change-suffices). Lemma 480 proves the second surjectivity. Finally any proposed intermediate curve cover unramified off infinity would restrict to a connected finite unramified cover of the affine target curve, through which the affine map would factor. This proves Theorem 477.

## Sources

### BraidLocal

Daniel C. Cohen and Alexander I. Suciu. [The Braid Monodromy of Plane Algebraic Curves and Hyperplane Arrangements](https://arxiv.org/abs/alg-geom/9608001v1). Version 1 (1996), §4, especially Example 4.5, p. 11.

### EyralOka

Christophe Eyral and Mutsuo Oka. [On the fundamental groups of non-generic ℝ-join-type curves](https://arxiv.org/abs/1307.4837v1). Version 1 (2013), Theorem 1.3, p. 4, and §6.1, pp. 19–20.
