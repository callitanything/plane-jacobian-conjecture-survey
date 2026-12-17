# Which matrix identities force a polynomial inverse?

[Survey](../../README.md) · [Inversion and tensors](../README.md#inversion-and-tensors) · [Notation](../../guides/README.md) · [Sources](#sources)

Write $F=X+H$ in characteristic zero, with $H$ of order at least two. Nilpotence at independent inputs gives a common triangular form and a polynomial inverse, while ordinary nilpotence alone has a different cancellation structure. When $H$ is homogeneous of degree $d\ge2$, the Keller condition is precisely nilpotence of $DH$. Indeed,

$$
\det DF(tX)=\det(I+t^{d-1}DH(X)).
$$

If the left side is constant it is one, so all the nonleading coefficients of the characteristic polynomial of $DH$ vanish. Conversely nilpotence makes the determinant one. With several nonlinear degrees this argument no longer separates the minors by size.

There are three useful distinctions. A product at one input can vanish because of a cancellation between paths. A product at **independent** inputs detects a common triangular form. A condition on rows of a fixed coefficient matrix or their Gram matrix can have yet another meaning. The [reductions to special forms](inversion.md#cubic-homogeneous-and-power-linear-maps) generally increase the number of variables.

## Independent inputs and a common flag

Put $M(X)=DH(X)=\sum_\alpha A_\alpha X^\alpha$. Let $p$ be the least positive integer such that

$$
M(X^{(1)})\cdots M(X^{(p)})=0
$$

in independent variables, if it exists. This is the **strong nilpotency index**. Equating coefficients gives $A_{\alpha_1}\cdots A_{\alpha_p}=0$ separately for every ordered list. By contrast, $M(X)^p=0$ gives a sum over lists with the same total multi-index.

For the flag in [van den Essen and Hubbers, Theorem 1.6](#ehstrong), set $V_0=k^n$ and $V_{j+1}=\sum_\alpha A_\alpha V_j$. These subspaces descend to $V_p=0$, strictly until zero, since any equality persists. Hence $p\le n$. In a basis respecting the flag, all the $A_\alpha$ are strictly block triangular. A linear conjugation changes $M$ to $T^{-1}M(TX)T$, which has the same triangular pattern in the new coordinates. Conversely a strictly triangular derivative in fixed coordinates gives the independent product identity of length $n$.

In coordinates ordered by the quotients $V_j/V_{j+1}$, each block of $H$ now depends only on preceding blocks. Indeed all partial derivatives in the other variables vanish. Thus one solves for the input block by block, beginning with a translation. The degree of the inverse is bounded by

$$
\deg F^{-1}\le (\deg F)^{p-1}.
$$

This is [Johnston's Theorem 1](#johnston). In the [tree expansion](inversion.md#what-the-tree-weights-mean) his proof chooses a leaf of depth at least $p$ by a fixed ordering of labels and sums over the internal colors on the last $p$ edges leading to it. The off-path branches fix a separate multi-index at every level. The independent product identity cancels this class. A nonzero weight requires at most $\deg F$ children at each vertex. Thus contributing trees of height at most $p-1$ have at most $(\deg F)^{p-1}$ leaves. An identity summing over the **total** multi-index does not justify this cancellation with off-path branches fixed.

**A difference between editions.** The [published hypotheses](#ehstrong) include characteristic zero. In the [shorter author copy](#ehshort) the field is arbitrary. The passage from derivative to dependence on earlier variables in Lemma 1.5 needs care. Over $\mathbb F_p$ the perturbation $H=(-x^p,0)$ has zero derivative but $X+H$ has collisions. The matrix flag argument still works there.

### Where an ordinary power cancels

For the example of [van den Essen, Theorem 2.1](#edegree), take five variables and put

$$
H=(3x_4^2x_2-2x_3x_4x_5,\ x_4^2x_5,\ x_4^3,\ x_5^3,\ 0).
$$

Every path of three derivative entries must run from row one via index two or three and then index four to column five. The sum of the first two steps is

$$
(3x_4^2)(2x_4x_5)+(-2x_4x_5)(3x_4^2)=0.
$$

Thus $M^3=0$, while $(M^2)_{35}=9x_4^2x_5^2\ne0$. Independent inputs break the cancellation. Choose $(x_4,x_5)=(1,0),(1,1),(0,1)$ successively. The $(1,5)$ entry of the product is $18$. Every product of length four vanishes by the pattern of entries, so $p=4$. For the inverse at $y$, set $t=y_4-y_5^3$. Back substitution gives

$$
x_1=y_1-3t^2y_2+2t y_5 y_3+t^4 y_5.
$$

The inverse has degree $13$, exceeding the proposed bound $3^{3-1}=9$ based on the ordinary index. This map is triangular.

### Even sums of derivatives can miss the flag

[De Bondt and Yan, Theorems 2.3 and 5.1](#dystruct) distinguish triangularization from tests on sums of derivative matrices and from limits on the number of powers used to represent $H$. In their equation (10), set $a=x_1^{d-1}$ and $b=x_2^{d-1}$ for $d\ge2$. Take

$$
H=(0,0,bx_4,ax_3-bx_5,ax_4).
$$

The first two rows of $DH$ vanish. Its bottom right block is

$$
C(a,b)=\begin{pmatrix}0&b&0\\
a&0&-b\\
0&a&0\end{pmatrix}.
$$

All linear combinations of such blocks still have this shape and satisfy $C^3=0$. Thus every nonempty finite sum of derivative matrices of $F$ is invertible. Yet $C(0,1)C(1,0)=\mathop{\mathrm{diag}}\nolimits(1,-1,0)$, so alternating two inputs gives nonzero products of arbitrary even length. This separates the [sum test](../finite-maps/collisions.md#guosum) from the common flag. The flag gives an inverse by successive substitution. The sum test can instead exclude a pair with equal values.

In the notation of that paper, existence of a representation

$$
H=\sum_{i=1}^s b_i(c_i^T X)^{d_i},\qquad
c_j^T b_i=0\quad(i\ge j)
$$

with unrestricted $s$ and $1\le d_i\le\deg F$ characterizes the existence of a linear conjugacy making $DH$ strictly triangular when $H(0)=0$. The definition of linear triangularizability on p. 2 alone allows a nonzero diagonal. For instance $H=(x_1^2,0)$ is triangular and has nonnilpotent derivative. Asking for $n-1$ terms, or requiring independent $b_i$ as well, imposes additional conditions. In the unrestricted direction a product of the rank-one matrices $b_i c_i^T$ needs strictly decreasing indices along a nonzero path. In the converse direction write each triangular coordinate as a sum of powers of linear forms in earlier variables and order the groups of terms by coordinate.

## Rows of a cubic power-linear map

Let $A$ be a complex $n\times n$ matrix of rank $r$, $f_i=(AX) _ i$, $H_i=f_i^3$. Over the rational function field the rank of $DH=3\mathop{\mathrm{diag}}\nolimits(f_i^2)A$ is exactly $r$, since a zero factor corresponds to a zero row. The rank of $DF$ is $n$ for any Keller map. Write $m _ I=\det A _ {I,I}$. The determinant condition separates into

$$
\sum_{|I|=k}m_I\prod_{i\in I}f_i^2=0
\qquad(1\le k\le r).
$$

Assume these Keller equations hold throughout the row argument. [Drużkowski, Theorem 2.1](#druz93) proves tameness for $r<3$ or $n-r<3$. Tame means generated by affine maps and elementary shears. The proof uses permutations and dependencies among rows, including a separate analysis of corank two. For example, if every nonempty principal minor vanishes then a permutation makes $A$ strictly triangular. A shortest directed cycle in the nonzero pattern would have no additional edges on its vertices, since any such edge gives a shorter cycle. Its principal determinant would be nonzero. In the displayed sum the squared products may themselves be dependent, so the vanishing of individual minors requires justification.

**A degeneracy conclusion.** In [Chen, Theorem 1.3](#chenrows), $3\le n\le 2r$ forces some $r$ rows to be dependent. For the endpoint $n=2r$, factor $A=UV$ with $U$ of size $n\times r$ and $V$ of size $r\times n$, both of rank $r$. Write $D_I$ for the maximal minors of $U$ and $E_I$ for those of $V$, so $m_I=D_I E_I$ for $|I|=r$. Suppose all $D_I\ne0$. In particular $r<n$, since otherwise the top term in the determinant cannot vanish.

* For $n<2r$ fix $I$ of size $r$. Set the forms indexed by $I^c$ to zero. These are fewer than $r$ independent equations. No remaining form vanishes identically there, by row independence. The equation at $k=r$ now forces $m_I=0$. This for every $I$ contradicts full rank of $V$.
* For $n=2r$, use $z=VX$ as free variables and $g_i=(Uz) _ i$. The coefficient vector $(m_I)$ of a relation among $\prod _ {i\in I}g _ i^2$ is nonzero. The rigidity statement of Theorem 1.6 gives a common $\lambda\ne0$ with

$$
m_I=\lambda(-1)^{1+\sum_{i\in I}i}D_I D_{I^c}^3.
$$

To see the source of rigidity, normalize the rows outside one $I$ to the identity and write the remaining block as $B=(b_{ij})$. Let $u$ be the coefficient of the term for $I$, and $u_i$ the coefficient after replacing row $i$ by the coordinate row $j$, with $j$ fixed. Only these terms contribute to $z_j^{2r}$ or $z_j^{2r-1}z_k$ for $k\ne j$. Divide by $\prod_i b_{ij}^2$ and put $w_i=u_i/b_{ij}^2$. The first coefficient gives $u+\sum_i w_i=0$. After using it, the others give $\sum_i w_i b_{ik}/b_{ij}=0$ for $k\ne j$. Hence

$$
w_i=-u b_{ij}(B^{-1})_{ji},\qquad
u_i=-u b_{ij}^3(B^{-1})_{ji}.
$$

Expansion by cofactors gives the ratios of the signed complementary minor products above, and single replacements connect all subsets of size $r$.

Consequently the $E_I$ are signed cubes of complementary minors times the same scalar. In the three-term Plücker relation choose four indices and two complementary blocks of size $r-2$ from the rest. For one block $T$ write

$$
a=D_{12T}D_{34T},\quad b=D_{13T}D_{24T},\quad
c=D_{14T}D_{23T}.
$$

Use the first four indices as $1,2,3,4$. The relation for $D$ is $a-b+c=0$. The relation for $E$ with the other block gives $a^3-b^3+c^3=0$, since the signs in each paired product agree. Substituting $b=a+c$ gives $3abc=0$, a contradiction. This yields a row dependency. To deduce an inverse by the preceding methods one would still have to obtain a suitable flag, decomposition or other sufficient condition.

## A Gram matrix and its graph

Let a complex polynomial $f$ have nilpotent Hessian. Then $\Delta f=0$ for $\Delta=\sum_i\partial_i^2$. For $f$ homogeneous of degree $d\ge2$, [Zhao, Theorem 5.2](#zhn) and [van den Essen and Willems, Corollary 2.2](#ewgraph) give an expression

$$
f(X)=\sum_{i=1}^s (\alpha_i^T X)^d,\qquad \alpha_i^T\alpha_i=0.
$$

The pairing is bilinear over $\mathbb C$. With $U$ having columns $\alpha_i$, set $B=U^TU$ and $D=\mathop{\mathrm{diag}}\nolimits((\alpha_i^T X)^{d-2})$. The Hessian is $d(d-1)UDU^T$. Cyclic permutation in a trace gives

$$
\mathop{\mathrm{tr}}\nolimits((\mathop{\mathrm{Hess}}\nolimits f)^m)
=[d(d-1)]^m\mathop{\mathrm{tr}}\nolimits((DB)^m).
$$

No independence of the summands is needed for this identity. Put an edge between $i$ and $j$ when $B_{ij}\ne0$. The right side sums products on closed walks. Zero sum allows cancellation. If there are no edges, every form $\alpha_i^T X$ is fixed by $X\mapsto X+\nabla f$, and subtraction of the gradient is the inverse.

For a reduced list of nonzero, pairwise nonproportional isotropic vectors and $d\ge4$, [Theorem 1.2](#ewgraph) gives no edges if the span has dimension $1,2,s$ or $s-1$ and the Hessian is nilpotent. For span dimension $s-2$ and a connected graph, it gives $d=4$ and a complete bipartite graph $K_{4,s-4}$ under the same nilpotence condition. The theorem also gives invertibility in these cases. These assertions use much more than one trace.

### Why the rank of the pairing appears

Suppose $f(X)=g(U^T X)$ with **independent** columns of $U$ and $\mathop{\mathrm{rank}}\nolimits(U^TU)=r$. Change the basis of their span and adjust $g$ so that $U^TU=\mathop{\mathrm{diag}}\nolimits(I_r,0)$. Complete $y=U^T X$ to linear coordinates. The map $X+\nabla f(X)$ acts on them by

$$
y\longmapsto y+\mathop{\mathrm{diag}}\nolimits(I_r,0)\nabla g(y).
$$

The remaining coordinates undergo translations depending on $y$. The nontrivial block in $y$ is a gradient perturbation in $r$ variables over the polynomial ring in the passive coordinates. Its perturbation has nilpotent derivative if $\mathop{\mathrm{Hess}}\nolimits f$ is nilpotent, by the block triangular form and the surjectivity of $U^T$. This explains [Theorem 1.3 and §3.2](#ewgraph), which give invertibility for $r\le4$. The field input is [de Bondt and van den Essen, Theorem 5.1](#nilsym) on symmetric nilpotent derivatives in four variables. It allows inhomogeneous terms. For the block here one may extend the field of fractions of the parameter ring to an algebraic closure and add identity coordinates up to four. Subtract the value at zero in the active variables. The linear part has determinant one, so the unique formal inverse has coefficients in the parameter ring. Its polynomiality after field extension therefore descends. A [constant determinant of the full Hessian](hessian.md) alone would give a different problem.

## A collision that survives the cubic reduction

The all-dimensions quantifier can be tested with small exact computations. We reconstruct the example of [de Bondt, pp. 26–28](inversion.md#econ). The [verification program](../../tools/check_cubic.py) uses the two twelve-variable inputs, the initial extended map and the output change $E$ printed on p. 26. Applying $E$ gives $F=X+Q+C$ with $Q$ quadratic homogeneous and $C$ cubic homogeneous supported on the first five coordinates. Direct expansion gives $\det DF=1$ and both inputs map to $e_2$.

Let $\iota$ insert five coordinates into the first five positions of a twelve-vector. Write $C=\iota c$. Retain a variable $w$ and adjoin $z\in\mathbb C^5$. The homogeneous perturbation of the identity in eighteen variables is

$$
H(X,z,w)=\big(w Q(X)-w^2\iota z,\ c(X),\ 0\big).
$$

Deleting the last coordinate and setting $w=1$ gives the intermediate seventeen-variable perturbation. For both versions the last identity block in $z$ yields a Schur complement. After expanding along the last row when $w$ is a variable,

$$
\begin{aligned}
\det(I+tDH)
&=\det(I+tw\thinspace DQ(X)+t^2w^2\thinspace DC(X))\\
&=\det DF(twX)=1 .
\end{aligned}
$$

At $w=1$ take $z=-c(X)$. The first output becomes $F(X)$ and the second vanishes, so the lifted collision persists. The program also expands the final Jacobian determinant directly. The two inputs in eighteen variables have the following blocks.

$$
\begin{aligned}
X&=(0,1,-8,0,-1,0,0,-1,0,0,0,0),\\
z&=(0,0,0,0,-1),\quad w=1,\\
X'&=(-1,1,4,-1,-1,-1,4,-1,-1,-1,-1,0),\\
z'&=(-5,12,0,-4,-1),\quad w'=1 .
\end{aligned}
$$

The common output is $(e_2,0,1)$. The calculation checks the displayed construction using exact integer polynomial arithmetic. No assertion about optimal dimension is needed.

The [exact index calculation](shuffling.md#a-collision-and-a-family-of-automorphisms) for this perturbation gives seventeen. This fixes the length of a path for which the proposed eventual tree cancellation fails.

### Two different Laplacian tests

For a polynomial $P$ of order at least two, [Zhao, Theorem 4.3](#zhn) characterizes Hessian nilpotence by $\Delta^m P^m=0$ for $1\le m\le n$, equivalently for all $m\ge1$. Here $n$ is the number of variables. For a Hessian-nilpotent $P$ of order at least two, the inverse of $X-t\nabla P$ is $X+t\nabla Q_t$ with

$$
Q_t=\sum_{m\ge0}
\frac{t^m}{2^m m!(m+1)!}\thinspace\Delta^m P^{m+1}
$$

by [Theorem 3.4](#zhn). If $P$ is quartic homogeneous, the summands without $t^m$ are homogeneous of degree $2m+4$ or zero. Eventual vanishing in the second test would therefore give a polynomial inverse at $t=1$.

To see the failure of that implication from the first test in general dimension, take the eighteen-variable $H$ above. For $x,y$ each of length eighteen set $u=x+iy$, $v=-iy$, and put $P=-v^T H(u)$. In the coordinates $(u,v)$ the map $\mathrm{id}-\nabla_{x,y}P$ has the form

$$
(u,v)\longmapsto
\big(u+H(u),\ (I+DH(u)^T)v-H(u)\big).
$$

This is the [symmetric reduction](inversion.md#symred). The derivative of the perturbation has nilpotent diagonal blocks $DH$ and $DH^T$. Thus $P$ is a homogeneous quartic with nilpotent Hessian. At each of the two colliding $u$ choose $v=(I+DH(u)^T)^{-1}H(u)$ to make the second output zero. Hence in **thirty-six variables** the diagonal identities $\Delta^m P^m=0$ all hold, while $\Delta^m P^{m+1}$ cannot vanish eventually. The last assertion follows by the inverse formula, without extrapolating from finitely many coefficients. This explains the dimension in [de Bondt, §4.7](inversion.md#econ). A plane result would need a reason to retain two variables under the hypotheses actually used.

## Sources

### EHStrong

Arno van den Essen and Engelbert Hubbers. [Polynomial Maps With Strongly Nilpotent Jacobian Matrix and the Jacobian Conjecture](https://doi.org/10.1016/0024-3795%2895%2900095-X). Linear Algebra and its Applications 247 (1996), 121–132. [Published text](https://www.cs.ru.nl/E.Hubbers/pubs/Polynomial-maps-with-strongly-nilpotent-Jacobian-m_1996_Linear-Algebra-and-i.pdf), pp. 122–125, opening of §1, Definition 1.1, Lemma 1.5, Theorem 1.6, Corollary 1.7 and §2.

### EHShort

Arno van den Essen and Engelbert Hubbers. [Polynomial maps with strongly nilpotent Jacobian matrix and the Jacobian Conjecture](https://www.cs.ru.nl/E.Hubbers/pubs/strnil.pdf). Nine-page author copy of the paper above, pp. 2–4. The field convention at the beginning of §1 differs. The date of this copy was not established.

### Johnston

Samuel G. G. Johnston. [A degree bound for strongly nilpotent polynomial automorphisms](https://arxiv.org/abs/2110.12462v4). Preprint, v4 (2022), pp. 1–4, Theorems 1–2, and pp. 7–9, Lemma 1 and the partition at (14). The tree argument uses a perturbation of order at least two.

### EDegree

Arno van den Essen. [A counterexample to a conjecture of Drużkowski and Rusek](https://doi.org/10.4064/ap-62-2-173-176). Annales Polonici Mathematici 62 (1995), 173–176. Theorem 2.1 and the inverse on p. 174.

### DYStruct

Michiel de Bondt and Dan Yan. [Triangularization properties of power linear maps and the Structural Conjecture](https://arxiv.org/abs/1302.6930v3). Preprint, v3 (2014), pp. 2–6, Proposition 2.1 and Theorem 2.3, and pp. 15–16, Theorem 5.1, example (10).

### Druz93

Ludwik M. Drużkowski. [The Jacobian conjecture in case of rank or corank less than three](https://doi.org/10.1016/0022-4049%2893%2990140-O). Journal of Pure and Applied Algebra 85 (1993), 233–244. Lemma 1.2 and Theorem 2.1, pp. 235–243, particularly Case IV starting on p. 239. The case analysis has not been independently reproduced in full.

### ChenRows

Li Chen. [Pluckerians twisted with linear forms and Druzkowski maps](https://arxiv.org/abs/2407.07911v6). Preprint, v6 (2026), title as in the arXiv record. The PDF heading has singular *map*. Definitions 1.1–1.2, Theorems 1.3 and 1.6, §§2.1–2.2, pp. 1–11, especially (2.7)–(2.15) and (2.18)–(2.26).

### EWGraph

Arno van den Essen and Roel Willems. [Graphs and the Jacobian conjecture](https://doi.org/10.1016/j.jpaa.2007.06.016). Journal of Pure and Applied Algebra 212 (2008), 578–598. [Published statements](https://www.sciencedirect.com/science/article/pii/S0022404907001582), Theorems 1.2–1.3. Compared the [text of §§2 and 3.2](https://www.academia.edu/16008540/Graphs_and_the_Jacobian_conjecture), Corollary 2.2, Proposition 2.3, Theorem 3.12 and Lemma 3.13. The classification of connected graphs is used as reported.

### ZHN

Wenhua Zhao. [Hessian Nilpotent Polynomials and the Jacobian Conjecture](https://arxiv.org/abs/math/0409534v2). Preprint, v2 (2004), p. 7, the deformed inversion pair, p. 12, Theorem 3.4, (3.8)–(3.9), p. 16, Theorem 4.3, p. 20, Theorem 5.2, pp. 30–32, Conjectures 7.1 and 7.3 and Proposition 7.4.

### NilSym

Michiel de Bondt and Arno van den Essen. [Nilpotent symmetric Jacobian matrices and the Jacobian Conjecture II](https://doi.org/10.1016/j.jpaa.2004.08.030). Journal of Pure and Applied Algebra 196 (2005), 135–148. Compared the [article text](https://www.academia.edu/16008534/Nilpotent_symmetric_Jacobian_matrices_and_the_Jacobian_conjecture), field convention in §1 and Theorem 5.1, p. 144. This uses the statement, without a full verification of Propositions 3.2 and 5.2.
