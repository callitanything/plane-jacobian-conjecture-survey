# Boundary charts and the symmetries of a single component

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

Suppose we have chosen one polynomial $P$ with no affine critical points, all of whose fibers are irreducible. We would like to find a second polynomial $Q$ with $dP\wedge dQ=dx\wedge dy$. The normalized graph of **just $P$** allows a criterion involving finitely many holomorphic problems. A local symmetry test is decisive at boundary multiplicity two. Multiplicity three already allows solutions with no nontrivial finite symmetry fixing the boundary pointwise.

## The chart determined by P

Work over $\mathbb C$. Take $Y$ to be the normalization of the closure of the graph of $P$ in $\mathbb P^2\times\mathbb A^1$. Its projection to the value $t$ is proper. Its reduced boundary $D=Y\setminus\mathbb A^2$ is finite over the base and consists of disjoint affine lines, by [Vistoli, Theorem 1](#vistoli), and [Jelonek and Tibăr, Lemma 2.4](#jeltibar). Use general determinant-one linear coordinates with $\deg_y P=\deg P$ and constant leading coefficient. Write $\Omega=dx\wedge dy$.

**[Q0082](../../cases/Q0082.md), Lemma 417.** For a boundary component $E$ put $m=-\mathop{\mathrm{ord}}\nolimits_E x>0$ and $e=1+\mathop{\mathrm{ord}}\nolimits_E\Omega$. At each point of $E$ the pair has a smooth cyclic cover of the germ, unramified off the center, with coordinates

$$
\begin{aligned}
x&=v^{-m},\qquad y=B(v)+v^{m+e}u,\\
\Omega&=m v^{e-1}du\wedge dv,\qquad p=P(x,y)\in\mathbb C[u,v].
\end{aligned}
\qquad\text{(1165)}
$$

Here $B$ is a finite Laurent polynomial and $p(u,0)$ is nonconstant. For the degree $a$ of the cover and the local degree $r_0$ of $P|_E$ we have

$$
a\mid m,\qquad \gcd(a,e)=1,\qquad
r=\mathop{\mathrm{ord}}\nolimits_{u=0}(p(u,0)-p(0,0))=a r_0 .
\qquad\text{(1166)}
$$

**Why the cover is smooth.** The affine chart with projective coordinates $[1:y/x:1/x]$ contains the whole boundary. On its inverse image the function $z=1/x$ defines an affine-line fibration, trivial for $z\ne0$. Its order along $E$ is $m$. Pull back by $z=v^m$ and normalize. The open part over $v\ne0$ is irreducible and dense by flat base change. At a general point of $E$ extracting the root of a unit shows that the new fiber has multiplicity one above $E$ and the map is locally an isomorphism. By [Gurjar and Miyanishi, Lemma 2.2(2)–(3)](../curves/conics.md#gmaone), the components in this normal affine surface are disjoint affine lines, with no singularity on a component of multiplicity one. Thus $v$ is a coordinate above $E$. The same fiber assertions are reproduced in [Jelonek and Tibăr, Theorem 2.2(b)–(c)](#jeltibar).

The original normal chart is the cyclic quotient. The stabilizer at the chosen lift has order $a\mid m$ and acts faithfully on the normal line. Its action on the boundary germ is faithful too, since otherwise a general point would have nontrivial stabilizer. Linearize by averaging local coordinates against the inverse differentials. Both characters are faithful, giving freeness off the center and boundary degree $a$. Invariance of the pulled-back form gives the tangent multiplier as the normal multiplier to power $-e$. This proves (1166).

The form $\Omega/v^{e-1}$ has no divisorial zeros or poles on the smooth cover. Thus it is a unit times a volume form even at the center. For a complementary coordinate $w$, differentiating $y$ with respect to $w$ gives $v^{m+e}$ times a unit. As $y/x$ is regular, $y$ has a finite principal part. Just as in [the first moving coefficient calculation](../finite-maps/pullbacks.md#the-first-moving-coefficient), all terms before $v^{m+e}$ are constant in $w$. Absorb them and a possible translation into $B$. Then $(y-B)/v^{m+e}$ is the required coordinate $u$. The substitution into $P$ gives a regular Laurent polynomial, so its negative powers vanish.

## When local solutions suffice

**Theorem 418.** A polynomial mate exists precisely under the following conditions.

* No component has $e=0$. On each component with $e<0$, the surface is smooth along the component and $P|_E:E\to\mathbb A^1$ is an isomorphism.
* On each component with $e>0$, at every point where $dp(0)=0$ in (1165), there exists a holomorphic germ $q$ with

$$
dp\wedge dq=\Omega .
\qquad\text{(1167)}
$$

The choices at different points are independent.

The points to test belong to the finite set of ramification points on the boundary and singularities of $Y$ there.

**Necessity.** Given $Q$, normalize $\mathbb A^1_t\times\mathbb P^1_Q$ in the source field, obtaining $Z$. Over finite $Q$ we have the [finite normalization of the pair](../curves/boundary.md#lost-sheets-at-a-singular-value). Its boundary lines map to nonproper value curves. On each, $t$ is nonconstant since [Chau, Theorem 4](../curves/fibers.md#chausimple), excludes a line as a component. Thus this part of the boundary is finite over $t$, as is the part over $Q=\infty$. Both $Z$ and $Y$ are proper over $t$ with finite boundary over the base. Close the diagonal of the source plane in the fiber product. Both projections are proper birational and are isomorphisms over the plane by separatedness. Outside the plane the fibers are finite, so normality identifies both surfaces.

At a general point over finite $Q$, $e$ is the positive ramification index. Pull back $Q$ for (1167). Over a small disc about any finite $t$, take $|Q|$ sufficiently large to miss the nonproper values using finiteness over $t$. Each connected part of the resulting finite unramified cover is a product with a punctured disc, mapping by $(t,v)\mapsto(t,v^{-n})$. Filling in $v=0$ gives the normalization there. Thus $e=-n$, and each such boundary line is an unramified connected finite cover of the affine line, hence maps isomorphically.

**Sufficiency.** If $dp\ne0$ and $e>0$, complete $p$ to coordinates and integrate in the other coordinate. Solutions on the cover can be averaged to descend as holomorphic germs. On the adjacent open part of each fiber this makes the time form $-dx/P_y=dy/P_x$ exact. For a component with $e<0$ the two local coordinates are the base parameter and a transverse parameter by the first hypothesis.

Apply [the localization of cycles](local.md#which-cycles-matter) at a finite exceptional value. Choose disjoint neighborhoods of the boundary points there. For $e>0$ one may choose invariant small balls in the smooth cover with boundary transverse to the central curve, by regular values of squared distance for an invariant metric. The transverse boundary misses the boundary divisor on the central fiber and transversality persists after shrinking the base disc. For $e<0$ use a product. Properness gives a compact remainder and the collars and remainder are bundles over the disc. Relative Mayer–Vietoris therefore localizes the boundary image in [(1157)](local.md#which-cycles-matter) to the neighborhoods with $D$ removed. Products with punctured discs contribute zero. The other periods vanish by local exactness. The periods of each kernel in [(1157)](local.md#which-cycles-matter) vanish as germs near its exceptional value. Continue those zero germs back to a common general fiber. Thus all general periods vanish. Apply [the interpolation for a rational primitive](paths.md#algebraicity-and-finite-poles) and [remove principal parts](primitives.md#which-poles-can-be-subtracted) by irreducibility of every fiber. Degree one is immediate.

A noncoordinate $P$ satisfying this test would give a counterexample. Conversely in a counterexample one can first [change polynomial coordinates on the target](../curves/generic.md#the-field-and-the-two-parameters) to obtain the required irreducible fibers and rescale the mate. A coordinate first component forces invertibility by triangularity.

## Realizing a symmetry by a deck transformation

The next statements concern holomorphic germs only. Use

$$
D_0=\lbrace v=0\rbrace,\qquad p(0)=0,\qquad r=\mathop{\mathrm{ord}}\nolimits_u p(u,0)<\infty,
$$

$$
dp(0)=0,\qquad \Omega=v^{e-1}A(u,v)\thinspace du\wedge dv,\quad A(0)\ne0,\quad e\ge1.
\qquad\text{(1168)}
$$

Let $G(p)$ consist of germs of biholomorphisms preserving $p$ and fixing $D_0$ pointwise. Let $\lambda$ denote their multiplier on the normal line at the origin.

**Theorem 419.** Suppose (1167) has a holomorphic solution with $q(0)=0$. The pair is finite of local degree $n$ and $p$ has an isolated critical point of Milnor number $\mu$. Then

$$
n=(e-1)r+1-\mu,\qquad n\ge e .
\qquad\text{(1169)}
$$

For each $g\in G(p)$ there is a unique $h\in H=\lbrace h\in G(p):q\circ h=q\rbrace$ with the same differential at zero. In particular

$$
H\xrightarrow{\ \lambda\ }\lambda(G(p)) \text{ is an isomorphism},
\qquad |\lambda(G(p))|\mid\gcd(n,e).
\qquad\text{(1170)}
$$

The input $g$ need not preserve $\Omega$ or $q$ and can have infinite order.

**Local degree.** A common zero curve of $p,q$ would lie in $D_0$ by the Jacobian and contradict $r<\infty$. A critical curve of $p$ is excluded for the same reason. At a general point of $D_0$, $p,v$ are coordinates and the first transverse variation of $q$ with $p$ fixed has degree $e$, giving $n\ge e$. The degree identity is the discriminant formula of [Bondil, Lemma 4.1](#bondil) with the critical divisor counted with multiplicities. Directly, differentiate $p$ on each parametrized branch of $p_u=0$ to get $i(p_u,p)=i(p_u,p_v)+i(p_u,v)=\mu+r-1$. Count branch multiplicities. No such branch divides $v$ or $p$, since $p_u(u,0)\not\equiv0$ and a common branch with $p$ would also divide $p_v$. On $p=0$, use $J(p,q)=p_u\thinspace dq/dv$ along each branch. Thus

$$
(e-1)r=i(p,J(p,q))=i(p,p_u)+i(p,q)-i(p,v)=\mu+n-1.
$$

**The deformation.** Set $R=q\circ g-q$. This vanishes on $D_0$, and $J(p,R)$ is divisible by $v^{e-1}$. If $R$ starts in order $k$ in $v$, the coefficient at order $k-1$ of the Jacobian is the leading coefficient times $k p_u(u,0)$. Hence $R=v^e B$. Now

$$
J(p,R)/v^{e-1}=e p_u B+vJ(p,B).
\qquad\text{(1171)}
$$

At zero the right side vanishes. The left side is $(\lambda(g)^e-1)A(0)$ there, so $\lambda(g)^e=1$. Put $q_t=q+tR$. It follows that $A_t=J(p,q_t)/v^{e-1}$ is a unit on a common neighborhood for $0\le t\le1$. Use the flow $\phi_t$ of

$$
-\frac{vB}{A_t}\big(-p_v\partial_u+p_u\partial_v\big).
\qquad\text{(1172)}
$$

The vector field has order at least two at the origin, so the flow exists as germs through time one, fixes $D_0$ pointwise and has identity differential. It satisfies $p\circ\phi_t=p$ and $q_t\circ\phi_t=q$. Thus $h=g\circ\phi_1$ works. Compare the homotopy for forms with a simple zero in [Kourliouros, Lemma 2.3 and Proposition 2.4](#martinet). Here divisibility by $v^e$ and the common nonzero value of $A_t$ control the flow through the whole interval.

**Uniqueness.** The group $H$ acts faithfully over the fraction field of $\mathbb C\lbrace p,q\rbrace$ on the fraction field of $\mathbb C\lbrace u,v\rbrace$, an extension of degree $n$. The fixed field theorem gives $|H|\mid n$. If $\lambda(h)=1$, its differential is unipotent and of finite order, hence trivial. Finite group linearization gives $h=1$. This proves (1170).

## Boundary multiplicity two

**Corollary 420.** In (1168) suppose $p$ has an isolated critical point. If a faithful cyclic group of order $s>1$ fixes $D_0$ pointwise and preserves $p$, let $\bar p$ be the function on the quotient. Then

$$
\mu=(s-1)(r-1)+s\mu(\bar p).
\qquad\text{(1173)}
$$

If the action also preserves $\Omega$, then $s\mid e$, and $\mu(\bar p)=0$ suffices for (1167). Indeed after linearizing, the action is $(U,V)\mapsto(U,\zeta V)$ for a primitive $s$-th root $\zeta$. Write $W=V^s$. Intersecting $p_U$ with $V^{s-1}\bar p_W(U,V^s)$ gives (1173), since the finite flat pullback multiplies intersections by $s$. Invariance of the form gives, with $C$ a unit,

$$
\Omega=V^{e-1}C(U,V^s)dU\wedge dV
=\frac1s W^{e/s-1}C(U,W)dU\wedge dW .
$$

Integrate in coordinates containing $\bar p$ and pull back. Conversely if an action preserving $p$ alone has smooth quotient function and (1167) is solvable, (1170) supplies an action of the same order preserving both $p$ and $\Omega$. Its quotient function is smooth by (1173).

For $r=2$ the action preserving $p$ with smooth quotient function exists automatically. Solve $p_u=0$ for $u=u_0(v)$ and complete the square. Absorbing a unit into $v$ gives $p=U^2+V^s$, where $s=\mu+1\ge2$. The action rotating $V$ has smooth quotient function. Thus solvability is **equivalent** to a faithful cyclic action of order $\mu+1$ fixing $D_0$ pointwise and preserving both $p$ and $\Omega$. Necessarily $s\mid e$ and $n=2e-s$.

A cover (1165) with $a>1$, $r=2$ cannot admit such a solution. Indeed $a=2$ and the two stabilizer eigenvalues are $-1$. Linearize the stabilizer before completing the square. The critical section $u_0(v)$ is odd, so its critical value is even, forcing $s$ even. But $e$ is odd by (1166).

The numerical divisibility alone is insufficient. With $p=u^2+v^2$, $e=2$, take $\Omega=v(1+v)du\wedge dv$. The homogeneous quadratic part of $J(p,q)=2(uq_v-vq_u)$ belongs to the span of $u^2-v^2,uv$, which excludes $v^2$. For $\Omega=v\thinspace du\wedge dv$ the solution $q=-u/2$ works.

## Two limits of the symmetry test

**Proposition 421.** For $r=3$ there are solutions with trivial normal multiplier group for infinitely many $e$. Use [Orevkov, Theorems 1 and 2(I)(b)](../curves/germs.md#orevkovgerms), taking

$$
M=6j+5,\quad j\ge0,\qquad k_1=k_2=1,\qquad l_1=2,\quad l_2=M-1.
$$

Then $m_1=d_1=M$, $m_2=d_2=3$. In Theorem 1 the partitions are three copies of $M$ and $M$ copies of three. The common divisor is one and the sum of lengths minus one is $M+2\le3M$. The two homogeneous coordinates $xG_1,yG_2$ of degrees $3,M$ in Theorem 2 have restrictions $t^3,t^M$ on $x=y=t$. Orevkov's covering theorem gives finiteness. By homogeneity any nonzero point over zero would give a line in the fiber. The Jacobian is a nonzero multiple of $(x-y)^{M+1}$. Taking $x=y$ as boundary gives $r=3$, $n=3M$ and $e=M+2$. Since $\gcd(n,e)=1$, (1170) forces the multiplier group to be trivial. This example is a local cover. Its realization as a chart of a critical-point-free polynomial on the plane is open here.

**Proposition 422.** In (1165) a finite-order symmetry $\sigma$ preserving $p,\Omega$ and fixing the boundary pointwise is the identity if $d(x\circ\sigma)\wedge dx=0$.

Off the boundary, $x,y$ are local coordinates. On an open set the two conditions give

$$
x'=f(x),\qquad y'=y/f'(x)+b(x),\qquad P(x',y')=P(x,y).
$$

Comparing the top power of $y$ gives $f'(x)^d=1$ for $d=\deg_y P$, so $f(x)=cx+c_0$. The next power gives a polynomial $b$. This triangular automorphism has finite order, since the identities of meromorphic germs can be iterated. If $c\ne1$ it has a fixed point with eigenvalues $c,c^{-1}$, neither equal to one. Invariance would force $dP=0$ there. If $c=1$ finite order gives $c_0=b=0$. Thus $x,y$ are fixed. Since $x=v^{-m}$, this transformation is a deck transformation of the base change defining the chart. The stabilizer acts faithfully on its boundary, hence the transformation is trivial.

A nonidentity element in the action preserving both $p$ and $\Omega$ in Corollary 420 therefore cannot just rotate the original $v$ in (1165). The rotation obtained by completing the square may preserve $p$ alone. Theorem 419 preserves its differential when passing to a deck transformation. What happens in an abstract boundary germ and what happens in a chart compatible with a plane projection are different questions.

## Sources

### Vistoli

Angelo Vistoli. [On the minimal compactification of a polynomial in two variables](https://arxiv.org/abs/math/9904035v3). Version 3 (1999), §3, Theorem 1, p. 2. The PDF title includes “normal” after “minimal”.

### JelTibar

Zbigniew Jelonek and Mihai Tibăr. [Bifurcation locus and branches at infinity of a polynomial f: ℂ² → ℂ](https://arxiv.org/abs/1401.6544v1). Version 1 (2014), Theorem 2.2 and Lemma 2.4, pp. 2–3, including the assertion on singular points.

### Bondil

Romain Bondil. [General elements of an m-primary ideal on a normal surface singularity](https://arxiv.org/abs/math/0304040v1). Version 1 (2003), Lemma 4.1, equation (4), p. 7. The formula uses the divisorial discriminant.

### Martinet

Konstantinos Kourliouros. [Singularities of Functions on the Martinet Plane, Constrained Hamiltonian Systems and Singular Lagrangians](https://arxiv.org/abs/1311.3641v1). Version 1 (2013), pp. 6–7, Lemma 2.3 and Proposition 2.4.
