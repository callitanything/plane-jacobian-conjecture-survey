# Transporting loops from a curve to a disc at infinity

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

A family of curves can carry the fundamental group of a plane curve complement. Under the stated hypotheses, its generators split between a finite portion of the curve and a small disc at infinity. This can force a disc loop to move a prescribed sheet of a finite cover. The conclusion uses the cover action, which can lose information in a quotient where local groups have abelian image.

## A restriction at infinity and a correction

[Orevkov, Theorem A](#orevfg), considers an affine plane curve with only nodes at finite distance and a negativity condition at infinity. In suitable linear coordinates no two distinct roots of the projection approach each other with difference tending to zero at infinity. He obtains generators of the complement group indexed by the components, with commutation for intersecting components. His 2003 addition on p. 2 **withdraws the proposed reduction of the Jacobian conjecture** following that theorem. The retraction concerns the reduction. One cannot cite it as an application of Theorem A to a hypothetical counterexample.

[Neumann and Norbury, Definitions 1–2 and Theorem 1](#nnorev), take the quotient by the normal closure of the images of the commutator subgroups of the local complement groups at singularities. Their invariance result concerns deformations preserving local component counts and giving a proper isotopy away from singularities, including control of the link at infinity. To use this quotient for a cover one must check that the local commutators actually act trivially. Even [disjoint supports for different branches](../finite-maps/support.md) do not make the action within a singular branch abelian.

## Where a normal image comes from

For a dominant morphism between smooth connected complex varieties, [Nori, Lemma 1.5(A)–(C)](#norifib), gives a bundle over a dense open and finite index for the image of the fundamental group. Part C gives the exact sequence

$$
\pi_1(F_b)\longrightarrow\pi_1(E)\longrightarrow\pi_1(B)\longrightarrow1
$$

when the general fiber is connected and, outside a subset of codimension at least two in the base, each fiber has a smooth point as specified there. Compare [Shimada, Proposition 1.1](#shimzvk), in the smooth irreducible quasi-projective setting. The general fiber is assumed irreducible, and over each point outside the stated subset some point of the fiber must be smooth for the map. This does not require all these fibers to be irreducible. The distinction matters for a parameter at which a whole fiber can disappear.

**[Q0090](../../cases/Q0090.md), Lemma 495.** Take a reduced curve $D\subset\mathbb C^2_{u,v}$ without vertical components, $V=\mathbb C^2\setminus D$, and

$$
\gamma_s(t)=(p(t),q(t)+sR(t)),\qquad
p,q,R\in\mathbb C[t],\quad \deg p>0,\quad R\ne0.
$$

For each component of $D$ assume at least one root $\beta$ in the algebraic closure of $\mathbb C(t)$ over $u=p(t)$ satisfies

$$
(\beta-q(t))/R(t)\notin\mathbb C .
\qquad\text{(1343)}
$$

Then for all but finitely many $s$, the punctured parameter line $\gamma_s^{-1}(V)$ maps onto $\pi_1(V)$ on fundamental groups.

Indeed, take $E=\lbrace(t,s):\gamma_s(t)\in V\rbrace$. Holding general $t$ fixed gives an isomorphism onto a general vertical slice of $V$. That slice surjects on fundamental groups by Nori's sequence for $V\to\mathbb A^1_u$ since every fiber is nonempty and smooth. For $E\to\mathbb A^1_s$ first remove finitely many parameters to obtain a bundle with connected fiber. The general fiber image is normal in the bundle group. Restoring the deleted fibers is surjective on fundamental groups, by moving loops. Thus the image in $\pi_1(V)$ is normal even if a special fiber was empty. For each chosen root, the curve $s=(\beta-q)/R$ dominates the parameter line. At a general point it is transverse to the fiber and $R(t)p'(t)\ne0$, so one meridian of each component belongs to the image. These normally generate by spanning loops with transverse discs in the plane.

When $R=1$, projection degree at least two for every component suffices. If all roots for a component were translates by constants of one root, an automorphism over $\mathbb C(u)$ sending it to a distinct conjugate would produce infinitely many translates by iteration.

## Splitting the generators

Retain (1343) through Corollary 497.

**Theorem 496.** Choose $\epsilon>0$ small, then $M$ large, $|t_\ast|=M$, and finally $s_\ast$ sufficiently small and general. With basepoint $\gamma_{s_\ast}(t_\ast)$ one can generate $\pi_1(V)$ by the images of the finite part $|t|\le M$ of the punctured parameter line and the disc complement

$$
\lbrace u=p(t_\ast),\ |v-q(t_\ast)|<\epsilon |R(t_\ast)|\rbrace\setminus D .
\qquad\text{(1344)}
$$

The holes come precisely from roots with $\beta-q=o(R)$, including an identically central root. Indeed choose $\epsilon$ below all finite nonzero limiting absolute values of the ratios, using Puiseux series at infinity. For $|t|\ge M$ the punctures in $|s|<\epsilon$ move without collisions or crossing its boundary. For small enough nonzero $s_\ast$ the entire circle $|t|=M$ avoids the punctures at $s_\ast$. The outer part lies in this punctured-disc bundle over the outer annulus. Its group is generated by the disc group and the lift at $s_\ast$ of one turn around the annulus. The latter already belongs to the finite part. Apply Lemma 495.

**Corollary 497.** Suppose $R=1$ and $\gamma_0$ lifts to the étale locus of the finite normalization of a connected cover of $V$ of degree greater than one. Even if the curve runs along the branch values, the lift extends to small $s$ on the fixed compact disc by finitely many compatible local inverses. Hence the finite generators fix its sheet. Transitivity forces a disc loop to move that sheet. If the center is a puncture, its small meridian fixes the sheet. There must therefore be an actual branch value distinct from the center at distance $o(1)$.

For instance take $p=t,q=0,R=1$ and the double cover $w^2=uv-1$ with $D$ its branch curve. The lift at $s=0$ can use $w=i$. There is only one branch value on $u=t$, namely $1/t$, and it approaches the center. By contrast $w^2=v-1$ has the same lift and its only branch value stays at distance one. This violates (1343).

## When one must preserve several sheets at once

For a hypothetical plane Keller counterexample take $D$ to be the nonproperness set and choose a general linear projection. Fix one boundary line of the [finite normalization](../finite-maps/covers.md#bgv) and its image component with normalization $(a(z),b(z))$. Write $z=h(t)$ for the induced polynomial map of lines. At each normalization point $c$ of a **singular local branch**, write $u=a(c)+\xi^{m_c}$, $v=B_c(\xi)$ with $m_c>1$, and put

$$
\begin{aligned}
\ell_c&=\max_{\zeta^{m_c}=1,\ \zeta\ne1}
\mathop{\mathrm{ord}}\nolimits_\xi\bigl(B_c(\xi)-B_c(\zeta\xi)\bigr),\\
L&=\sum_c\ell_c,\qquad R_0(z)=\prod_c(z-c)^{\ell_c}.
\end{aligned}
\qquad\text{(1345)}
$$

Use $p=a\circ h$, $q=b\circ h$, $R=R_0\circ h$. A meeting of smooth local branches contributes zero. The next argument proves [Lemma 498 and Theorem 499](../../cases/Q0090.md).

1. The image components are singular and of degree at least three by [Chau, Theorem 4](fibers.md#chausimple) and normalization by a line. For a general projection $a$ is not a translated and rescaled pure power. Its derivative varies in a pencil which cannot consist of powers of linear polynomials of degree at least two.
2. If (1343) failed on some component, all its roots would be $b+\lambda_i R_0$ with constant $\lambda_i$ in $\mathbb C(z)$. Their mean lies in $\mathbb C(a)$. Subtract this mean to see that $R_0$ and $b$ lie in the splitting field over $\mathbb C(a)$, which is therefore $\mathbb C(z)$ since $(a,b)$ is a normalization. The Galois group scales $R_0$ faithfully. It is cyclic and fixes the unique pole of $a$, forcing the excluded pure power after affine changes.
3. At a large chosen $t_\ast$ select the $e$ sheets converging to the given boundary point, where $e$ is its generic ramification index. They form a nonempty proper subset. There is also an affine preimage over a general point of the component since its equation pulls back to a nonconstant polynomial and the map is quasi-finite. Each finite germ at a boundary point has branch values on at most one local branch. Along smooth branch germs take the entire cyclic set of sheets, even near a vertical tangency. Along a singular branch, the distance to another conjugate of that **same branch** is bounded below by a positive constant times $|h(t)-c|^{\ell_c}$. The weight thus lets one transport the chosen set for uniformly small nonzero $s$ around the puncture. The central meridian preserves the set, so the transport is independent of the radial path. Compactness on the rest of $|t|\le M$ gives uniformity there.
4. The finite generators preserve this set. Transitivity again forces a loop in (1344) carrying a sheet outside it. A meridian about a different actual branch value must do so. In particular, among finite branch values on $u=a(z)$,

$$
\min_{\beta\ne b(z)}|\beta-b(z)|=o(|z|^L).
\qquad\text{(1346)}
$$

This controls each selected group, including a single sheet when $e=1$. It is weak when $L$ is large. With only smooth local branches $L=0$, bringing root separation at infinity back into the argument. [The radii of inverse discs](thresholds.md) address a related question in coordinates adapted to the leading terms. A change of projection between these tests needs justification.

## Sources

### OrevFG

S. Yu. Orevkov. [The fundamental group of the complement of a plane algebraic curve](https://doi.org/10.1070/SM1990v065n01ABEH001310). Russian original 1988, English translation in Mathematics of the USSR-Sbornik 65 (1990), 267–277. [Author's English text](https://www.math.univ-toulouse.fr/~orevkov/fg.pdf), Theorem A, p. 1, 2003 addition and §1 on p. 2.

### NNOrev

Walter D. Neumann and Paul Norbury. [The Orevkov invariant of an affine plane curve](https://arxiv.org/abs/math/0110286v1). Version 1 (2001), Definitions 1–2 and Theorem 1, pp. 1–2, and Theorem 2.2 with its proof on pp. 3–4, credited there to Oka. [Journal record](https://doi.org/10.1090/S0002-9947-02-03094-5).

### NoriFib

Madhav V. Nori. [Zariski's conjecture and related problems](https://doi.org/10.24033/asens.1450). Annales scientifiques de l'École Normale Supérieure, série 4, 16 (1983), 305–344. [Lemma 1.5, p. 311](https://www.numdam.org/article/ASENS_1983_4_16_2_305_0.pdf#page=8).

### ShimZVK

Ichiro Shimada. [On the Zariski-van Kampen Theorem](https://doi.org/10.4153/CJM-2003-006-2). Canadian Journal of Mathematics 55 (2003), 133–156. [Proposition 1.1, p. 133](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7731F429B763DACFDC47AFDD79A45D9C/S0008414X0003340Xa.pdf/on_the_zariskivan_kampen_theorem.pdf#page=1).
