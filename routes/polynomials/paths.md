# One path through a moving plane curve

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

A polynomial one-form on a smooth affine curve has a regular primitive if all its periods vanish. For $P\in\mathbb C[x,y]$ of degree at least two with finitely many affine critical points, continuation of one carefully chosen integral detects all periods on a general fiber. Its algebraicity characterizes rational solvability, and its finite poles determine the denominator needed for a polynomial solution.

This chapter gives the geometric argument of [Q0080](../../cases/Q0080.md), Lemma 406 through Corollary 409. The [arithmetic test](../arithmetic/coefficients.md) asks how many Taylor coefficients to read at one prime. Both arguments allow finitely many affine critical points.

## Choosing the endpoints

Let $P,H\in\mathbb C[x,y]$, $d=\deg P\ge2$, with the critical locus of $P$ finite. For $D=P_x\partial_y-P_y\partial_x$ and $C_t=\lbrace P=t\rbrace$, on every smooth fiber use

$$
\omega_H=H\frac{dy}{P_x}=-H\frac{dx}{P_y},
\qquad dR=(DR)\omega_1 .
\qquad\text{(1138)}
$$

The two expressions agree on the overlap. Make a general linear change of coordinates of determinant one, then choose a general line $x=c$. Here are the precise choices and the reason they work.

* The leading coefficient of $P$ in $y$ is a nonzero constant and $\deg_y P=d$. Every fiber is reduced, since a repeated factor gives a critical curve. The general fiber is irreducible. Indeed a nontrivial composition with a univariate polynomial of degree greater than one would also give a critical curve, so one can use the [generic fiber criterion](primitives.md#which-poles-can-be-subtracted).
* Shrink a nonempty Zariski open set $B$ of values $t$ so the fibers are smooth and irreducible with smooth completions and marked points at infinity varying smoothly. Resolve the base points of the projective pencil, then remove the images of singular fibers, vertical boundary components, intersections of boundary components and ramification of the horizontal boundary.
* The finite projection $x:C_t\to\mathbb A^1$ has degree $d$ and precisely one ramification point, of index two, over each finite branch value. To choose a direction, work first over the geometric generic point of the pencil. A general tangent line touches at a single point with contact two by [Kadets, §3](#kadets). Avoid directions of the finitely many exceptional affine tangent lines and the points of the curve at infinity. A constant direction can avoid this finite set even over the larger field. The discriminant $\Delta(X,t)=\mathop{\mathrm{disc}}\nolimits_y(P(X,y)-t)$ then has simple roots in $X$ on shrinking $B$ again.

Now let $V$ consist of $(X,t)$ with $t\in B$ and $\Delta(X,t)\ne0$, and $B_c=\lbrace t:(c,t)\in V\rbrace$. The product of $\Delta$ and the distinct excluded factors $t-a$ for $a\notin B$ is reduced. Indeed no fiber is nonreduced, so no $t-a$ divides the discriminant, since the projection is finite and generically separable on every component. The remaining factors are simple by general projection. The product is monic up to a scalar in $t$, since $P$ has constant leading coefficient in $y$ and $\deg_t\Delta=d-1$. Thus for general $c$, the $d-1$ critical points of $P(c,y)$ are simple and have distinct values, all in $B$.

The other consequence of monicity is a surjection

$$
\pi_1(B_c)\longrightarrow\pi_1(V).
\qquad\text{(1139)}
$$

See [Artal Bartolo and Cogolludo-Agustín, §3](#hypocycloids). Away from finitely many $X$ where roots collide, projection onto $X$ is a bundle of punctured planes. Any loop in $V$ can be perturbed into this bundle. A generator around an exceptional $X$ lifts to a loop contracting in $V$, by taking $t$ constant and larger in modulus than every root over the enclosed disc and joining back to the base point. Apply the homotopy sequence of the bundle.

At a critical point $y_0$ of the restriction, set $t_0=P(c,y_0)$. We have $P_x(c,y_0)\ne0$. Choose a local coordinate $u$ at $y_0$ with $u^2=P(c,y)-t_0$, and put $T=P(x,y)-t_0$. Write the inverse coordinates as $x=X(T,u),y=Y(u)$, reusing the letter $X$ for the inverse function. Define $w_H(T,u)=H(X,Y)X_TY'(u)=\sum w_{a,j}T^a u^j$. Since $X_T=1/P_x$, the short path on $C_t$ with $t=t_0+s^2$ gives

$$
I_H(s)=\int_{-s}^{s}w_H(s^2,u)\thinspace du
=2\sum_{a,b\ge0}w_{a,2b}\frac{s^{2a+2b+1}}{2b+1}.
\qquad\text{(1141)}
$$

The endpoints lie on $x=c$. Continue this odd series as a germ in $t$ from a nearby point of $B_c$.

## How one path picks up every cycle

**Theorem 407.** For any path between two distinct points on $C_t\cap\lbrace x=c\rbrace$, continuation along loops in $B_c$ can add any class of $L=H_1(C_t,\mathbb Z)$ while restoring the ordered endpoints. All ordered pairs of distinct endpoints can be reached.

Over $V$ the pair consisting of $C_t$ and its $d$ marked points above $X$ is locally trivial. On the smooth completion the points at infinity and these $d$ points give disjoint local sections. Lift vector fields along the sections, extend by a partition of unity and use properness to integrate. By (1139) we can therefore realize the actions obtained by **fixing** $t$ and varying $X$. This includes the following construction.

1. From $X=c$ take disjoint arcs, apart from their common start, to the finite branch values of $x$. On the $d$ vertices over $c$ draw an edge for each arc, joining the two lifts meeting at the ramification point. A meridian around the branch value exchanges the two vertices. Their trajectories are the two orientations of the edge up to homotopy in the full affine curve. All other trajectories contract. This is the local model $z\mapsto z^2$ on the ramifying part and a local isomorphism elsewhere.
2. The graph is connected and its cycles generate $L$. Perturb any loop in $C_t$ off the preimages of the branch values, express its projection in the meridians and lift back. Connectedness follows by the same argument for paths. The edge transpositions therefore generate $S_d$.
3. Choose a spanning tree. Orient a remaining edge from $i$ to $j$ and call the cycle obtained by returning along the tree $z_e$. Perform its meridian and then restore the permutation by tree transpositions. Tree paths are unique up to homotopy with fixed endpoints. The resulting pure motion adds the following tracks at the vertices.

$$
i\mapsto z_e,\qquad j\mapsto-z_e,\qquad k\mapsto0\quad(k\ne i,j).
\qquad\text{(1142)}
$$

Conjugating by a motion with any chosen permutation permutes the tracks, as the paths out and back cancel. The relative path gains the track of its terminal point minus that of its initial point. Absolute homology stays fixed while $t$ is fixed. When $d\ge3$ we may place $0$ at the initial point and $z_e$ at the terminal point. Products and inverses give every class.

**Why degree two is different.** The construction so far gives only $2L$. If the quadratic part has rank one, finiteness of the critical locus forces a nonzero linear term in the other variable, so $C_t$ is an affine line. In rank two use affine coordinates $P=vw+a$ and write the line as $Av+B'w=C$, with $AB'C\ne0$. Indeed a line through the node would have critical value $a$. Now let $t$ circle $a$. In the trivialization by $v\in\mathbb C^\ast$, just one root of $Av^2-Cv+B'(t-a)=0$ circles zero on a sufficiently small loop. The difference of the tracks is a generator. Joining this loop to the base point proves the assertion.

## Simultaneous paths and the integral lattice

For the fixed-curve motion the calculation works for any connected smooth affine curve with a finite degree $d$ map to the line having a single simple ramification over each finite branch value. The possible tracks of pure motions are precisely

$$
\lbrace(v_1,\ldots,v_d)\in L^d:\textstyle\sum_i v_i=0\rbrace.
$$

Each meridian contributes two opposite paths to the total. Conversely (1142) and conjugation supply all such tuples. For paths from $j$ to $j+1$ the simultaneous increments $s_j=v_{j+1}-v_j$ are therefore exactly those satisfying

$$
\sum_{j=1}^{d-1} j s_j\in dL .
$$

Indeed the sum on the left is $d v_d-\sum_i v_i$. This determines $v_d$ for zero sum, and then all the other tracks. The index in $L^{d-1}$ is $d^{\mathop{\mathrm{rank}}\nolimits L}$ since the coefficient of $s_1$ is one. The permutation part splits by the tree paths, which only depend on their endpoints. This identifies the action as a semidirect product. One can choose all the connecting paths in the tree to see the splitting, and the increments for a pure motion are independent of this choice.

**Comparison with a published line of work.** [Korotkin and Shramchenko, version 3](#hurwitzpaths), use adjacent paths in (3.13) and the same endpoint action in (4.1). For simple poles their Theorem 6 gives the same abstract free abelian rank. The stronger assertion in its proof, pp. 24–25, that the upper right block of (4.10) can be an arbitrary integer matrix is incompatible with the congruence when $L\ne0$. Already for $z\mapsto z+1/z$ on $\mathbb C^\ast$ the two tracks are opposite, so the single increment is even. The rows of the type $A_{d-1}$ Cartan matrix span a sublattice of index $d$ in $\mathbb Z^{d-1}$, as its determinant is $d$ by tridiagonal expansion. This calculation uses the integer entries of the matrix directly. The normalization of the vectors in the display on p. 25 lacks the factor two in the usual pairing of fundamental weights with coroots.

With $m$ distinct poles and genus $g$, the rank of $L$ is $2g+m-1$. The same argument gives rank $(2g+m-1)(d-1)$ for the pure increments. The exponent printed at the end of §4.2.2 of version 3 uses $m-1$ as the second factor. A check with $m=1$ is the projection to $y$ on $y^2=x^3-x$. The unique pole has order three. The two solutions of $3x^2=1$ give four distinct simple finite branch values of $y$. The pure increments have rank four. These comparisons concern the cited preprint and its action on relative homology. The corresponding passages in the journal version have not been checked.

## Algebraicity and finite poles

**Theorem 408.** The following conditions are equivalent.

* The continuations of $I_H$ have only finitely many germs at one base point of $B_c$.
* $I_H$ is algebraic over $\mathbb C(t)$.
* $DR=H$ for some $R\in\mathbb C(x,y)$.

For every polynomial $A$ one also has

$$
A(t)I_H\text{ integral over }\mathbb C[t]
\quad\Longleftrightarrow\quad
A(P)H\in D\mathbb C[x,y].
\qquad\text{(1143)}
$$

**From germs to a primitive.** Algebraicity implies finiteness. If there are only finitely many germs they give finitely many values throughout a small disc. Integrals vary holomorphically there by splitting the path into small pieces and using local primitives. Theorem 407 allows arbitrary integer multiples of every period to be added to any one value. Thus all the periods on each fiber in that disc vanish. Path integration now gives a single-valued primitive. The differential is meromorphic at infinity with zero residues, so the primitive extends meromorphically to the completion and is regular on the affine curve.

For $H\ne0$ put $h=\deg H$. On each such smooth fiber use [the interpolation bound (971)](../arithmetic/reductions.md#from-a-density-one-set-to-a-rational-solution) with $N=h+2(d-1)^2+d$. Its characteristic-zero proof needs smoothness only on the fiber in use. The system

$$
D R_z-H=(P-z)U_z,\qquad
\deg_{x,y}R_z\le N,\quad \deg_{x,y}U_z\le N+d+h
\qquad\text{(1144)}
$$

is consistent for infinitely many $z=t$, hence over $\mathbb C(z)$ by ranks. Substitute $z=P$ and use $DP=0$. The zero right side $H=0$ is immediate.

**From a rational primitive back to the line.** By [the pole calculation for Q0028](primitives.md#which-poles-can-be-subtracted) take $R=G/b(P)$ with $G$ polynomial and $b\ne0$. On a general fiber the integral is

$$
R(c,y_j)-R(c,y_i),\qquad P(c,y_i)=P(c,y_j)=t.
\qquad\text{(1145)}
$$

Thus it is algebraic and every ordered pair occurs. At a finite value $\alpha$ the negative powers of $P-\alpha$ in $R$ have constant coefficients on each connected component of the fiber. To see this, multiply by the largest pole power. The restriction is killed by $D$, hence constant on each irreducible component and equal at intersections. Subtract that term separately on each connected component and repeat, using reducedness of the fiber. Each irreducible factor of $P-\alpha$ has positive $y$-degree with constant leading coefficient, so the line meets every component. Even at a tangency, substitution in the regular part introduces no negative powers. The maximum of zero and the pole orders of (1145) above $\alpha$, normalized by $\mathop{\mathrm{ord}}\nolimits(t-\alpha)=1$, is therefore the integer measuring differences of principal parts on the components. Exactly those differences must be cleared to leave a polynomial primitive after subtraction of a function of $P$. This proves (1143), since integrality of an algebraic function is equivalent to absence of finite poles on all branches. For transcendental $I_H$ neither condition holds for nonzero $A$.

Compare [Bonnet, Proposition 1.2](exactness.md#bonnetrel), and [Bustinduy, Giraldo and Muciño-Raymundo, Theorem 1](exactness.md#bgrmates), for tests using periods. [Gavrilov and Pakovich, Theorem 4.1](#gavpak), relate rationality of a closed-cycle integral on a hyperelliptic family to constancy of certain zero-dimensional integrals. The role of (1139) here is to recover **every** period from the two endpoints.

## What the integral forgets

**Corollary 409.** The kernel is given by

$$
I_H=0\quad\Longleftrightarrow\quad
H=D((x-c)R),\qquad R\in\mathbb C[x,y].
\qquad\text{(1146)}
$$

Indeed (1143) first gives $H=DQ$ with $Q$ polynomial. As $Q(c,y_i)$ is independent of $i$, division of $Q(c,y)$ by $P(c,y)-t$ leaves a remainder in $\mathbb C[t]$. Subtract its value at $P$ to make $Q$ divisible by $x-c$. The converse follows by evaluating at the endpoints.

For $R\ne0$, the degree of this $H$ is exactly $d-1+\deg R$. The leading Jacobian cannot vanish. Otherwise the two leading forms $P_d$ and $xR_{\deg R}$ would have proportional powers by Euler's identity, whereas only the second is divisible by $x$. Consequently $H\mapsto I_H$ is injective in degrees at most $d-2$. This finite-dimensional fact supplies the [coefficient bound](../arithmetic/coefficients.md) used in the arithmetic test.

Finally a nonzero algebraic $I_H$ has exactly $d(d-1)$ conjugates. A nontrivial constant linear relation among the endpoint values with coefficient sum zero would, on swapping two unequal coefficients and subtracting, identify two values. Full symmetric monodromy would identify them all. Hence the ordered differences are distinct and form one orbit.

## Sources

### Kadets

Borys Kadets. [Sectional monodromy groups of projective curves](https://arxiv.org/abs/1809.07293v4). Version 4 (2020), §3, p. 6, on the Gauss map and generic tangency.

### Hypocycloids

E. Artal Bartolo and J. I. Cogolludo-Agustín. [On the topology of hypocycloids](https://arxiv.org/abs/1703.08308v1). Version 1 (2017), §3, p. 6. The degree in the monic variable can be less than the total degree.

### HurwitzPaths

D. Korotkin and V. Shramchenko. [Riemann-Hilbert problem for Hurwitz Frobenius manifolds: regular singularities](https://arxiv.org/abs/0909.0543v3). Version 3 submitted in 2013, equations (3.11)–(3.13), (4.1), Theorems 5–6 and §§4.2.1–4.2.2, pp. 12, 21–25. The [journal record](https://doi.org/10.1515/CRELLE.2011.084) is bibliographic here.

### GavPak

L. Gavrilov and F. Pakovich. [Moments on Riemann surfaces and hyperelliptic Abelian integrals](https://arxiv.org/abs/1107.3029v1). Version 1 (2011), equation (44), p. 17, Theorem 4.1, p. 18.
