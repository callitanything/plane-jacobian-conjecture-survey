# What would establish existence without writing down a map?

[Survey](../../README.md) · [Statements and existence](../README.md#statements-and-existence) · [Notation](../../guides/README.md) · [Sources](#sources)

A disproof of JC(2) need not give the coefficients of a counterexample. For instance, one could show that a certain ideal over $\mathbb C$ is proper. A solution of the same complex coefficient equations over a field extension would do as well. In a different formulation the unknowns are polynomials in a parameter. There a solution over the algebraic closure of the parameter field can be insufficient.

The following tests are over $\mathbb C$. In each row the object in the middle column would suffice for a disproof, for some choice of the indicated integers.

| Test | Sufficient evidence | An easier condition |
| --- | --- | --- |
| [Collision](#a-point-of-the-collision-scheme) | A proper ideal for one degree bound $d$ | A rank-four solution of the linear equations |
| [Two extensions](#two-extensions-of-one-curve) | Nonuniqueness for fixed Laurent data, with a regular chart for each extension | Two formal solutions or two different initial curves |
| [Inverse degrees](#bounded-input-and-unbounded-inverse) | Plane automorphisms of determinant one and degree $\le d$ over varying finite-dimensional $\mathbb C$-algebras with unbounded inverse degrees | Unbounded degrees if the determinant may be any unit |
| [Laurent root](#a-point-over-a-polynomial-ring) | A point over $\mathbb C[y]$ for one set of constants and two incomparable degrees | A point after ramified base change |
| [Retracts](#one-polynomial-and-its-mate) | A test polynomial admitting a Jacobian mate | A test polynomial with no critical points |

## A point of the collision scheme

Fix $a=(0,0)$ and $b=(1,0)$. Let $S_d$ be the affine space of pairs $(U,V)$ of degree at most $d$ with both values zero at $a,b$ and derivative the identity at $a$. Let $r_i$ be all coefficients of $J(U,V)-1$. A collision can always be put in this form by translating, changing input basis, then applying the inverse of the derivative at the first point on the output side. Conversely the marked inputs are distinct by definition. By [injectivity over the complex numbers](scope.md#equivalent-endpoints-over-the-complex-numbers) and the Nullstellensatz, JC(2) fails exactly when
$(r_i)\ne(1)$ in $\mathbb C[S_d]$ for some $d\ge 2$.

One can exchange these quadratic equations for another collection. Use the [alternating map](../inversion/tensors.md#when-a-tensor-must-be-simple)

$$
\begin{aligned}
V_d&=\lbrace u\in\mathbb C[x,y]_{\le d}: u(a)=u(b)\rbrace/\mathbb C,\\
B_d&\colon\bigwedge^2 V_d\longrightarrow\mathbb C[x,y]_{\le 2d-2},\\
B_d(u\wedge v)&=J(u,v).
\end{aligned}
$$

Put $E_d=B_d^{-1}(1)$ and let $p_i(\xi)$ be the coordinates of $\xi\wedge\xi$. The vanishing of all $p_i$ on a given nonzero two-vector means that it has rank two. Indeed in a skew normal form every two distinct blocks give an independent four-vector with coefficient twice the product of the two block coefficients. Thus the ideal $(p_i)$ in $\mathbb C[E_d]$ is proper exactly in the same case as $(r_i)$. For $d\ge3$ there is always a point of rank four in $E_d$, by [(2158)](../inversion/tensors.md#when-a-tensor-must-be-simple) in the linked calculation.

**Where a projection argument works.** In [the proof of Theorem 3.1](#wall), Wall writes the Jacobian of a pencil of binary quartics as projection of an exterior product onto the seven-dimensional summand. In [Proposition 4.8](#wronski), Crooks and Milson obtain a surjective map with finite fibers for Wronskians of univariate polynomial subspaces. The center of their projection misses the Grassmannian. In the present problem the center meets it. For $f=x(x-1)$ and $k=xf$, we have $0\ne f\wedge k\in\ker B_d$ for every $d\ge3$. A projective dimension count can detect points where the **entire** Jacobian vanishes.

### Degree needed to prove emptiness

Theorems 809 and 811 of [Q0119](../../cases/Q0119.md) give two lower bounds. For $d\ge3$, any indicated identities in the respective affine coordinate rings must satisfy

$$
\begin{aligned}
1=\sum_i u_i p_i\ \text{on } E_d
&\quad\Longrightarrow\quad \max_i\deg u_i\ge d-2,\\
1=\sum_i v_i r_i\ \text{on } S_d
&\quad\Longrightarrow\quad \max_i\deg_V v_i\ge d-1.
\end{aligned}
$$

Degrees here count **coefficients** of the unknown objects. For the second bound use affine coordinates on the second factor alone, since the two sets of linear conditions on $S_d$ separate.

Put $h=6x-1$. The one-variable equation $z-12z^2=u$ determines $z(u)\in u\mathbb C[[u]]$ recursively with initial coefficient one. Then

$$
\begin{aligned}
J_{x,v}(f+4v,k+hv)&=1-24v,\\
P=f+4z(ty),\qquad Q&=k+hz(ty),\\
J_{x,y}(P,Q)&=t .
\end{aligned}
$$

The last line follows by differentiation of the defining equation of $z$. The coefficients through $t^{d-1}$ have total degree at most $d$ in $x,y$ and vanish at $a,b$.

* **Exterior product.** Form $P\wedge Q$ modulo $t^d$ and take the representative $R(t)$ of $t$-degree below $d$. Then $B_dR=t$ exactly, since both sides have degree below $d$. Also $R\wedge R=0$ modulo $t^d$. Hence $\xi=R/t$ is in $E_d$ over $\mathbb C((t))$. Its coordinates have poles of order at most one and all $p_i(\xi)$ have order at least $d-2$. A smaller coefficient degree would give a sum of positive order.
* **Pairs.** Truncate $P,Q$ separately at the same order to get $P_\ast,Q_\ast$. Their derivative at $a$ has rows $(-1,4t)$ and $(0,-t)$. Put $U=-P_\ast-4Q_\ast$ and $V=-Q_\ast/t$. This gives a point of $S_d$ over the Laurent field. Only $V$ has a pole, of order one, while each $r_i$ vanishes to order at least $d-1$. The same argument gives the second bound.

There is also a homogeneous formulation. On $W_d=B_d^{-1}(\mathbb C\cdot1)$ write $B_d\xi=\ell(\xi)\cdot1$. If $\ell^m\in(p_i)$ for a positive integer $m$, substitution of $R$ gives $t^d\mid t^m$, hence $m\ge d$. For $m\ge2$ such membership is equivalent to a certificate on $E_d$ of coefficient degree at most $m-2$. Take the part of degree $m$ and restrict to $\ell=1$ in one direction, homogenize by $\ell^{m-2}u_i(\xi/\ell)$ in the other.

The arcs used here go to infinity in coefficient space as their residuals go to zero. Compare the growth exponent in [Jelonek, p. 472](#loja) and the [arithmetic bounds on certificates](../arithmetic/modular.md#a-quantitative-refinement). The lower bounds apply to these particular equations and measure the cost of a certificate **if one exists**. Neither bound proves that the ideal is proper.

## Two extensions of one curve

The [surface chapter](../finite-maps/surfaces.md#comparing-the-images) gives a self-map of a surface and a surjection from the plane to a surface. A direct construction would go back from a surface to the plane. There is also a way to prove the existence of a return map without choosing its coefficients.

Fix $m\ge2$, $u\ge m$, $v\ge1$. Start with an immersed Laurent curve

$$
A(X)=\sum_{j=-u}^v A_jX^j,\qquad
A_j\in\mathbb C^2,\qquad A_{-u},A_1,A_v\ne0
$$

where $A'(X)\ne0$ on $\mathbb C^\times$. Seek an extension

$$
F(X,z)=\sum_{j=-u}^v X^jB_j(z),\qquad
B_j\in\mathbb C[z]^2,\quad B_j(0)=A_j,\quad
\det(XF_X,F_z)=X^{1-m}.
$$

Call $\beta$ a **regular center** here if the pair $G_\beta(X,t)=F(X,\beta+X^mt)$ is polynomial. This is the chart condition called a regular value in [Q0123](../../cases/Q0123.md#a-fixed-laurent-curve-and-the-valuation-test). It is equivalent to requiring each $B_{-i}$ to vanish at $\beta$ to order at least $\lceil i/m\rceil$. Indeed the coefficient of each power of $t$ separates the powers of $X$ belonging to distinct $j$.

**One extension, two centers.** If $\beta\ne\gamma$ are both regular, each of $G_\beta,G_\gamma$ has Jacobian one by the chain rule. On $X\ne0$,

$$
G_\gamma(X,t)=G_\beta\bigl(X,t+(\gamma-\beta)X^{-m}\bigr).
$$

A polynomial inverse of $G_\beta$ would make $G_\beta^{-1}\circ G_\gamma$ polynomial, contradicting the pole of its second coordinate along $X=0$. This is the transition between two charts on $X^mY=(z-\beta)(z-\gamma)$. In particular it suffices to find **any** one such $F$.

**Two extensions, one center each.** By [Q0123, Corollary 932](../../cases/Q0123.md#degree-counts-and-plane-embeddings), the following are equivalent for the fixed input above.

1. There exists one polynomial extension in $z$ with at least two regular centers.
2. There exist two distinct extensions, each with at least one regular center.
3. The degrees in $z$ of extensions with at least one regular center are unbounded.

For the implication from 1 to 3, zero cannot be regular since $A_{-u}\ne0$. Set $a=1-z/(m\beta)$ and $b=\beta(1-a^m)$. The new extension $F(aX,b)$ is polynomial in $z$ by regularity at $\beta$, and preserves the initial curve. The derivative $b'=a^{m-1}$ compensates for the factor $a^{1-m}$ in the determinant. The $m$ roots of $b=\gamma$ are distinct, with $a\ne0$, so all are regular centers. The degree of the top coefficient changes from $l$ to $v+ml$. Iterate. Clearly 3 implies 2.

For the converse, suppose one regular center is possible but two are impossible. The [classification in Q0123, Theorem 927](../../cases/Q0123.md#a-fixed-laurent-curve-and-the-valuation-test) then gives $U=\varnothing$ and a singleton $T_\ast$ in its notation. In particular $1\in E_c$ for every finite $c$. By Lemmas 928–929 the only possible second ramification index is $m$, allowed precisely for $c\in T_\ast$. All finite branching of the parameter polynomial $h$ is therefore confined to that one value. A polynomial of degree $n>1$ with just one finite branch value has a single point over that value, since the finite ramification contributions sum to $n-1$. This leaves no unramified preimage for a regular center. Thus $h$ is linear. The marking $h(0)=0$ and the scale equation $\lambda^{m-1}=h'L(h)$ with $\lambda(0)=1$ determine $h$ and $\lambda$ uniquely. Here $L(T)dT$ is the fixed differential from the classification. This gives uniqueness of the extension, proving 2 implies 1 under the cited theorem.

The quantifier on $A$ is the critical one. One can vary formal solutions by reparametrization. A family whose initial curve varies can also give just one polynomial extension for each member. Neither establishes 2. The [zero wedges in the dimension count](../../cases/Q0123.md#linear-sections-and-two-axes) illustrate how an expected dimension can be attained without the required object. There is no converse here deriving such a Laurent curve from an arbitrary plane counterexample.

## Bounded input and unbounded inverse

JC in dimension $n$ is equivalent to a uniform bound on inverse degrees. In [Theorem 1](#derksen), Derksen gives a short proof of the implication from the bound to JC, previously proved by Bass. The other direction is due to Bass, Connell and Wright. Let $A$ vary over finite-dimensional commutative $\mathbb C$-algebras with identity, and let $F$ vary over polynomial **automorphisms** in $n$ variables over $A$ with determinant one and degree at most $d$. Is there a bound $C(n,d)$ on $\deg F^{-1}$ independent of $A$?

* If JC holds in dimension $n$, the [universal coefficient argument](../inversion/inversion.md#a-finite-gap-and-two-ideals) gives an inverse in the universal coefficient ring modulo the Jacobian equations. A map over $A$ can be normalized by translation and an invertible linear map over $A$. Specialization gives a common bound.
* Conversely, take a complex Keller map normalized to $F(0)=0$, $DF(0)=I$, with formal inverse $G=\sum_{j\ge1}G_j$ in homogeneous parts. For each $a\ge1$ use $A=\mathbb C[t]/(t^a)$. The expressions

$$
F_t=t^{-1}F(tX),\qquad G_t=\sum_{j=1}^a t^{j-1}G_j
$$

are polynomials after cancellation before reduction. They are mutual inverses modulo $t^a$ and $\det DF_t=1$. For $a>C(n,d)$ the uniform bound forces $t^{a-1}G_a=0$ over $A$, hence $G_a=0$ over $\mathbb C$.

Thus for $n=2$ it would suffice to prove the existence of such automorphisms with unbounded inverse degrees at one fixed input bound. Even a sequence over these particular truncated rings would suffice. The [two truncations used to bound certificate degrees](#degree-needed-to-prove-emptiness) have increasing input bounds, and their exterior products are centered at a point with zero Jacobian. The [dimension bound on ordinary complex points](parameters.md#a-dimension-bound-in-the-plane) also leaves open the behavior over rings with nilpotents.

**Why exactly one?** Over $A=\mathbb C[t]/(t^a)$ the map $(x+tx^2,y)$ has unit determinant $1+2tx$. Its inverse has first component

$$
\sum_{j=1}^a(-t)^{j-1}c_{j-1}x^j,\qquad
c_0=1,\quad c_n=\sum_{i=0}^{n-1}c_i c_{n-1-i}.
$$

Substitution verifies the recursion. All the $c_i$ are positive, so the degree is $a$. Thus allowing a nonconstant unit makes unbounded inverse degree possible even for a perturbation of one coordinate by a single quadratic term.

## A point over a polynomial ring

Use the [Laurent normalization of Guccione, Guccione and Valqui](../polynomials/newton.md#ggvsystem) (GGV). Take positive integers $n,m$ with neither dividing the other. Set $M=m+n-2$, choose constants $\lambda_0=1,\lambda_1,\ldots,\lambda_M$ and write

$$
C=x+\sum_{j\ge1}c_j(y)x^{-j},\qquad
L(T)=\sum_{i=0}^M\lambda_iT^{m-i}.
$$

The coefficient equations (GGV, (1.10)) are

$$
\begin{aligned}
[x^{-j}]C^n&=0 &&(1\le j\le m-1),\\
[x^{-j}]L(C)&=0 &&(1\le j\le n-2),\\
[x^{1-n}]L(C)&=-y .
\end{aligned}
$$

The $M$ unknowns $c_1,\ldots,c_M$ must be in $\mathbb C[y]$. By GGV, Theorem 1.9 and Remark 1.13, a plane counterexample gives data of this kind. Here is why the converse for **existence** works.

1. At $[x^{-m}]C^n$ the new coefficient $c_{M+1}$ occurs with multiplier $n$. Continue recursively to kill the entire negative part of $C^n$. The new coefficients no longer change the displayed equations.
2. Take $P=C^n$ and $Q$ the polynomial part of $L(C)$. Write $Q=L(C)+R$, where $R=yx^{1-n}+O(x^{-n})$. Then $J(P,Q)=J(P,R)$. The leading term in $P_xR_y$ is $n$, and $P_yR_x$ has negative $x$-degree. Since the Jacobian is polynomial, it equals $n$.
3. Restrict an alleged polynomial inverse to the image of $y=0$. It would give $\mathbb C[P(x,0),Q(x,0)]=\mathbb C[x]$. The two degrees in $x$ are $n,m$, contrary to [Abhyankar and Moh](../curves/fibers.md#amline).

GGV, Corollary 1.17, is stated with prescribed degrees. In using the total degrees in Theorem 1.9 we keep its requirements $\deg C=1$ and $\deg R=2-n$. Remark 1.16 propagates the bounds $\deg_y c_j\le j+1$ once imposed on the initial segment. Step 3 needs only the $x$-degrees and makes no automatic inference about the total degrees of an arbitrary solution.

### Why finiteness leaves an existence question

For fixed constants there are only finitely many such polynomial solutions. Here is the tangent argument behind GGV, Theorem 2.3 and Corollary 2.4, specialized to the required points. Work over $\overline{\mathbb C(y)}$ on the affine variety of the $M$ equations, holding $y$ fixed. At a point arising from $\mathbb C[y]$, let $U=\sum_{j=1}^M u_j x^{-j}$ be a tangent vector. There are polynomials $A,B$ in $x$ with

$$
\begin{aligned}
nC^{n-1}U&=A+O(x^{-m}),&\deg_x A&\le n-2,\\
L'(C)U&=B+O(x^{-n}),&\deg_x B&\le m-2 .
\end{aligned}
$$

Multiply the second equality by $P_x$, the first by $Q_x$, and subtract. The left side reduces to $-R_x nC^{n-1}U$, of negative degree. So $P_xB=Q_xA$. But $P_x,Q_x$ are coprime by Step 2. In the Bézout identity of Remark 2.5 use $Q_y/n$ and $-P_y/n$ in this normalization. The degree bounds imply $A=B=0$. Thus $U=O(x^{1-m-n})$ and $U=0$. Each of the required points is isolated, so finite type gives finiteness. This argument needs no smoothness statement about the other geometric points.

In [Q0018](../../cases/Q0018.md) the varying last coefficient gives a **curve** before fixing the parameter. Its reconstruction also has to pass a branch test and a field-degree test. Counting isolated choices above a generic parameter, finding a polynomial section, and recovering a plane from a rational quotient are three different tasks.

### A system that does have solutions

Take $\lambda_i=0$ for $i>0$. Replace $y$ on the right side of the last equation, with its sign retained, by a nonzero multiple of $Y^{m+n-1}$. The resulting problem can be solved systematically.

**Univariate input.** Prescribe $n$ roots of multiplicity $m$ for one polynomial and $m$ roots of multiplicity $n$ for another. Write $N=mn$ and $\delta=\gcd(m,n)$. [Zannier's Theorem 1 and (6) in §4](#dz) give the minimum degree of their difference over $\mathbb C$ as

$$
\max\lbrace N-N/\delta,\thinspace N-n-m+1\rbrace=N-n-m+1.
$$

Indeed $n/\delta,m/\delta$ are both at least two, so $N/\delta\ge n+m-1$. The leading coefficients agree. Scale both polynomials to be monic and translate the variable to center the first. Thus they are $p^m,q^n$ with $p,q$ monic of degrees $n,m$, and for some $\mu\ne0$,

$$
p^m-q^n=n\mu x^{N-m-n+1}+\text{lower terms}.
$$

The degree condition has a combinatorial interpretation. In the [correspondence of Pakovich and Zvonkin](#dztrees) the equivalence classes of these extremal pairs correspond to weighted bicolored plane trees. The two lists of root multiplicities specify the sums of incident edge weights at the black and white vertices. This counts a univariate object up to a common affine change of variable and common scaling.

**Return to two variables.** Put $c=p^{1/n}=x+O(x^{-1})$. Factoring the difference $(c^m)^n-q^n$ gives $c^m-q=\mu x^{1-n}+O(x^{-n})$. Differentiating $p^m/q^n$ at infinity and using polynomiality gives

$$
mp'q-npq'=n\mu(1-m-n).
$$

Indeed the derivative has leading term $n\mu(1-m-n)x^{-m-n}$, and its factor $p^{m-1}/q^{n+1}$ starts with $x^{-m-n}$. Homogenize with $P=Y^n p(x/Y)$ and $Q=Y^m q(x/Y)$. Then for $C=Yc(x/Y)$,

$$
\begin{aligned}
Q-C^m&=-\mu Y^{m+n-1}x^{1-n}+O(x^{-n}),\\
J_{x,Y}(P,Q)&=n\mu(1-m-n)Y^{m+n-2}.
\end{aligned}
$$

GGV, Propositions 4.1 and 4.3, use this construction. We assign the sign of $\mu$ to $c^m-q$ as in the proof on p. 16. In Definition 1.11 the remainder is **added** to $C^m$ to obtain $Q$, so the corresponding parameter there is $-\mu Y^{m+n-1}$. Rescaling the variable in the univariate pair adjusts the nonzero constant.

One could set $y=-\mu Y^{m+n-1}$. This would restore the required derivative after changing variables. It gives coefficients in a ramified extension of $\mathbb C[y]$. To descend, every coefficient would have to be invariant under $Y\mapsto\zeta Y$ for all $\zeta^{m+n-1}=1$. GGV, Theorem 3.2, gives the homogeneous form $c_j=\gamma_j Y^{j+1}$ for this system after scaling. Invariance would kill the first $M-1$ coefficients. Then $[x^{1-m}]C^n=n c_M$ forces the last to vanish, which contradicts the final equation.

**Elimination in restricted systems.** For the same restriction on the constants, Valqui and Solorzano give in [Theorem 3.5](#vsgrob) a lexicographic Gröbner basis for $n=2$, $m=2r+1$, $r\ge1$. Its last equation is $\mu_r c_1^{r+1}+y=0$ with $\mu_r\ne0$. For $n=3$ and $m>3$ prime to $3$, Valqui and Ramírez give in [Proposition 3.1](#vrgrob) a basis for the **first** $m-1$ equations and then analyze the last two separately. Their solutions all lie in $\mathbb C[y^{1/(m+2)}]$. A particular solution can lie in a smaller ring, as in Proposition 4.2. Both calculations exhibit the descent issue. A conclusion about arbitrary constants $\lambda_i$ would need a further argument.

## One polynomial and its mate

Write $A=\mathbb C[x,y]$ and take a nonconstant $P$. All endomorphisms in this section are $\mathbb C$-algebra endomorphisms. The subring $\mathbb C[P]$ is a **retract** if an endomorphism of $A$ onto it fixes its elements. This means precisely that $P(a(t),b(t))=t$ for polynomials $a,b$, by writing the images of $x,y$ as $a(P),b(P)$. See [Shpilrain and Yu, Theorem 1.1 and Corollary 1.2](#syret), and [van den Essen, Lemma 2.2](#noret).

Suppose $P$ has a polynomial Jacobian mate $Q$. The following are equivalent.

1. $\mathbb C[P]$ is a retract.
2. $P$ is a coordinate.
3. $(P,Q)$ is a polynomial automorphism.

For the decisive step, a section is an embedding of the line since $\mathbb C[a,b]=\mathbb C[t]$. It can be straightened by [Abhyankar and Moh](../curves/fibers.md#amline). The pair in the new coordinates is Keller and injective along the straightened line, so [Gwoździewicz](../curves/fibers.md#oneline) applies. An automorphism supplies a section by setting its second output to zero. The equivalence with 2 follows by using $P$ as first coordinate. Compare the Newton polygon proof in [Shpilrain and Yu, Theorem 1.3](#syret).

**A different witness to failure.** A *test polynomial* is a polynomial fixed only by automorphisms among endomorphisms of $A$. By [Shpilrain and Yu, Theorem 1](#sytest), this is equivalent to lying in no proper retract. Every proper retract containing a nonconstant element has the form $\mathbb C[r]$ by [Gong and Yu, Lemma 2.3](#gong), which credits earlier work of Costa and of Shpilrain and Yu. If $P=H(r)$ and $J(P,Q)=1$, then $H'(r)$ is a unit, hence $H$ is linear. Consequently, a plane counterexample exists if and only if **some test polynomial has a Jacobian mate**.

**Two separating examples.** A unimodular gradient means $(P_x,P_y)=(1)$. A mate implies this. Conjecture R in the 1997 [Shpilrain–Yu version](#syret) asks for a retract from the gradient condition alone.

* $P=x+x^2y$ has a unimodular gradient and the section $(t,0)$. Its zero fiber is reducible, which rules out a coordinate and hence a mate.
* [Van den Essen's Proposition 2.1](#noret) disproves Conjecture R. Put $w=x(1+xy)$ and $P=x+w^2$. Where $P_y=2wx^2=0$ we have $w=0$ and $P_x=1$. If $a$ is constant then $P(a,b)-a$ is a square. If $\deg a>0$, the square of $a(1+ab)$ has larger degree than $a$, including when $b=0$. In neither case is $P(a,b)=t$ possible. This $P$ is a test polynomial, by the same chain rule argument using its unimodular gradient. It has no Jacobian mate. Indeed on $x=0$ the putative mate would have constant nonzero derivative in $y$, giving injectivity on a line and hence invertibility, whereas $P=0$ is reducible.

For both examples the line test uses the **pair**. The second shows how far a construction can proceed while the exactness required for a [polynomial mate](../polynomials/exactness.md) still fails.

**Other quantifiers.** In [Theorems 1.1–1.4](#gong), Gong and Yu extend the test criterion in two variables to arbitrary fields of characteristic zero and study preservation of the entire orbit of a nonconstant element under automorphisms. In [Theorem 1.3](#liret), Li considers an endomorphism sending **each coordinate** to a generator of some proper retract. The automorphism conclusion is stated without a Keller assumption. Neither preservation property is provided just by having a unimodular gradient.

## Sources

### Wall

C. T. C. Wall. [Pencils of binary quartics](https://www.numdam.org/item/RSMUP_1998__99__197_0/). Rendiconti del Seminario Matematico della Università di Padova 99 (1998), 197–217. Proof of Theorem 3.1, p. 209, exterior square and projection.

### Wronski

Peter Crooks and Robert Milson. [On Projective Equivalence of Univariate Polynomial Subspaces](https://doi.org/10.3842/SIGMA.2009.107). SIGMA 5 (2009), 107. §4.1, Proposition 4.8 and proof, p. 14.

### Loja

Zbigniew Jelonek. [On the Łojasiewicz exponent](https://doi.org/10.14492/hokmj/1285766366). Hokkaido Mathematical Journal 35 (2006), 471–485. Definition at infinity, p. 472, and Theorem 4.6, p. 477.

### Derksen

Harm Derksen. [Inverse degrees and the Jacobian conjecture](https://doi.org/10.1080/00927879408825103). Communications in Algebra 22 (1994), 4793–4794. Conjectures 1–2 and Theorem 1. The paper attributes the two implications to Bass–Connell–Wright and Bass.

### DZ

Umberto Zannier. [On Davenport's bound for the degree of f³ − g² and Riemann's Existence Theorem](https://doi.org/10.4064/aa-71-2-107-137). Acta Arithmetica 71 (1995), 107–137. §4, (6) and Theorem 1, pp. 113–114. See also §5, p. 119, for the [cubes and squares case](../elliptic/deficit.md#separating-two-differences-of-powers).

### DZTrees

Fedor Pakovich and Alexander K. Zvonkin. [Davenport–Zannier polynomials over ℚ](https://doi.org/10.1142/S1793042118500562). International Journal of Number Theory 14 (2018), 925–974. For equivalence and trees see §1, Definition 1.2 and Proposition 1.4, pp. 926–927. For Jacobi polynomials see §5.3, Proposition 5.2 and (5.12)–(5.14), pp. 942–943. For the [constant differential expression](../elliptic/deficit.md#separating-two-differences-of-powers) see §6.3, (6.11)–(6.12), p. 952.

### VSGrob

Christian Valqui and Marco Solorzano. [The Groebner basis of a polynomial system](https://arxiv.org/abs/1409.6390v1). Version of 2014. §2, pp. 2–3, Proposition 3.3, Corollary 3.4 and Theorem 3.5, pp. 7–8.

### VRGrob

Christian Valqui and Valeria Ramírez. [The Groebner basis and solution set of a polynomial system related to the Jacobian conjecture](https://doi.org/10.18800/promathematica.202401.003). Pro Mathematica 33 (65), issue year 2024, posted in 2025. [Journal PDF](https://revistas.pucp.edu.pe/index.php/promathematica/article/download/32277/28097/130908), pp. 50–67. Theorem 2.1, (3.1), Proposition 3.1 and §4 through p. 65. The author order and pagination follow the PDF.

### SYRet

Vladimir Shpilrain and Jie-Tai Yu. [Polynomial Retracts and the Jacobian Conjecture](https://arxiv.org/abs/math/9701210v1). Version of 1997. Theorems 1.1 and 1.3, Corollary 1.2 and Conjecture R, pp. 2–3, 5 and 7–8.

### NoRet

Arno van den Essen. [A counterexample to a conjecture of Shpilrain and Yu](https://www.math.ru.nl/onderzoek/reports/reports96.html). Nijmegen, report [9639](https://www.math.ru.nl/onderzoek/reports/rep1996/rep9639.ps.gz), December 1996. §2, Proposition 2.1 and Lemma 2.2, p. 2. Reference [2] there identifies a 1996 preprint.

### SYTest

Vladimir Shpilrain and Jie-Tai Yu. [Test polynomials, retracts, and the Jacobian conjecture](https://arxiv.org/abs/math/0405179v1). Version of 2004. §1 and Theorems 1–2, pp. 1–2. Proofs through pp. 5–6.

### Gong

Sheng-Jun Gong and Jie-Tai Yu. [Test elements, retracts and automorphic orbits](https://arxiv.org/abs/0807.1142v1). Version of 2008. Theorems 1.1–1.4, Lemma 2.3 and the proof of Theorem 1.1, pp. 1–4 and 6–7.

### LiRet

Yun-Chang Li. [Coordinates, retracts and automorphisms](https://arxiv.org/abs/1206.5085v1). Version of 2012. Theorem 1.3, Corollary 1.4, Example 1.2 and §2, pp. 2–6. The statement used for comparison concerns the commutative ring.
