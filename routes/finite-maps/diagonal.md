# Differential operators and the class of the diagonal

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

Take $S=\mathbb C[x,y]$ and $T=\mathbb C[P,Q]$ with $F=(P,Q)$ and $J(P,Q)=1$. The quotient $S/T$ vanishes exactly when $F$ is invertible. Its flatness for the two transported partial derivatives is a necessary condition but does not alone force that quotient to vanish.

The collision test uses functions on the two-point space and the top cohomology of two complexes on the original plane. The bridge is an explicit determinant of divided differences. This chapter reconstructs the arguments of [Q0114](../../cases/Q0114.md) and [Q0115](../../cases/Q0115.md), including why a class survives passage to a field of rational parameters. The final step of proving vanishing for all plane Keller maps remains open here.

## Three rings acting on one quotient

The vector space $N=S/T$ is zero precisely when $F$ is invertible. Consider the commuting lifts of the target partial derivatives

$$
\partial_1=Q_y\partial_x-Q_x\partial_y,\qquad
\partial_2=-P_y\partial_x+P_x\partial_y .
$$

They commute since their commutator kills $P,Q$ and $dP,dQ$ form a basis. The following distinctions matter.

**Enveloping algebras.** Let $\mathfrak g\subseteq\mathfrak{gl}_2(\mathbb C)$ act by linear vector fields in the target variables. [Bass, Proposition 3.2 and Remarks 3.3](#bassdiff), give a way to prove $N=0$. For $\dim\mathfrak g>2$ every $f\in S$ is killed by a nonzero element of the universal enveloping algebra $U(\mathfrak g)$. Indeed operators of filtration degree at most $r$ have dimension growing as $r^{\dim\mathfrak g}$ by the Poincaré–Birkhoff–Witt theorem. Applied to $f$ they give polynomials of degree at most $\deg f+Cr$ in two variables, a space of dimension $O(r^2)$. Consequently $N$ is torsion. **Torsion-freeness over the same algebra would settle the question.**

Bass considers both the triangular Lie algebra and $\mathfrak{sl}_2$. Theorem 6.6 gives torsion-freeness for the commuting Euler operators $P\partial_1,Q\partial_2$ under his hypotheses in §6. Its proof uses arithmetic restrictions on power series support and a gap theorem. [Van den Essen](#eulerian) first translates to a general point. In this normalization both component polynomials are irreducible and the intersection of the powers of either component times $N$ is zero. The first nonvanishing coefficient in this filtration is tested by a one-variable Eulerian operator. This yields Corollary 4.2. These arguments with two Euler operators do not supply torsion-freeness for a three-dimensional Lie algebra.

**Weyl algebra.** [Bavula](../operators/operators.md#bavula) gives holonomicity for the polynomial module with the transported action. Generation by $1$ under that action would be enough, since applying it to $1$ produces just $T$. The choice of generator is crucial.

**Constant coefficients.** Put $R=\mathbb C[t,s]$, acting by $t=\partial_1$, $s=\partial_2$. The variables commute with one another. They need not commute with multiplication by $P,Q$. The following is a project result ([Q0114](../../cases/Q0114.md), Theorem 720).

> $N$ is flat over $R$ and $(t,s)N=N$.

In particular it is torsion-free over $R$. The argument by growth is now at equality of exponents. Even the two conclusions together allow nonzero modules such as $R[1/t]$. Finite generation over $R$ has not been established. Compare also [Friedland's finite generation assumption](../polynomials/exactness.md#three-questions-about-the-same-module) over a polynomial ring in one **base** variable.

### Height one and a noncharacteristic direction

We first prove that $B(\partial_1,\partial_2)g\in T$ with $0\ne B\in R$ and $g\in S$ implies $g\in T$. Suppose $B$ has degree $m>0$ with top part $B_m$. Away from the [nonproper value set](../curves/boundary.md#the-curve-seen-from-the-target), $F$ is a finite covering. Each branch of $g$ on the target satisfies the same constant-coefficient differential equation with polynomial right side.

By [Chau's exclusion of line components](../curves/fibers.md#chausimple), at a general smooth point of each excluded curve, with local equation $r=0$, we have $B_m(dr)\ne0$. Indeed a homogeneous polynomial in two variables vanishes on only finitely many directions. A component with constant tangent direction would be a line. Work in a small bidisc with coordinates $r,u$. Pulling back by $r=z^e$ for some $e$ kills the local permutation of the sheets. A monic algebraic equation for $g$ over the target field gives a power bound in $1/|r|$ by the root bound, after excluding the intersections with other denominator curves. Thus a branch has an expansion

$$
g=\sum_{j\ge j_0}a_j(u)r^{j/e}.
$$

Take the first nonzero term whose exponent $\nu$ is outside $\mathbb Z_{\ge0}$. The coefficient of $r^{\nu-m}$ in the differential equation on the left is

$$
B_m(dr)|_{r=0}\thinspace
\nu(\nu-1)\cdots(\nu-m+1)\thinspace a_{e\nu}(u).
$$

It is nonzero. Earlier terms are holomorphic and later terms cannot contribute at that exponent. This contradicts regularity of the right side. All branches therefore extend across the curve at these points.

There are only finitely many exceptional points left. Each neighborhood away from them admits all the local branches as holomorphic functions. Identical germs are identified by the identity theorem, so continuation is possible along every path in this open set. Simple connectivity makes it single-valued. Hartogs extension gives an entire algebraic function, hence a polynomial. For the last assertion multiply by the leading coefficient of a polynomial equation to get an integral function of polynomial growth, then use Cauchy estimates and cancel any denominator. Pullback gives $g\in T$.

### Closed points and the general fiber

For $\lambda=(a,b)$ let $K_\lambda(U)$ be the cochain complex

$$
\begin{aligned}
U&\longrightarrow U^2\longrightarrow U,\\
f&\longmapsto (L_1 f,L_2 f),\quad (u,v)\longmapsto L_1v-L_2u,\\
L_1&=\partial_1-a,\qquad L_2=\partial_2-b.
\end{aligned}
$$

At the origin the inclusion of $K_0(T)$ in $K_0(S)$ identifies their cohomology, just the constants in degree zero by polynomial de Rham exactness. Thus $K_0(N)$ is exact. Its top term gives $(t,s)N=N$.

For $\lambda\ne0$, one of the two shifted operators is invertible on $T$ by a finite geometric series on each polynomial. Thus $K_\lambda(T)$ is exact. On $S$ the complex has differential $d-dh\wedge$ for $h=aP+bQ$. By [Dimca and Saito, (0.1)–(0.3)](../polynomials/exactness.md#dstwisted), its degree-one group is reduced degree-zero cohomology of a general fiber. The general fiber is connected. In fact $dh$ never vanishes, so [primitive decomposition](../curves/fibers.md#kalhorizontal) cannot have a nontrivial outer polynomial, whose derivative would have a root. Consequently

$$
H^1 K_\lambda(N)=0,\qquad
\dim N/((t-a)N+(s-b)N)=b_1(h^{-1}(c))
\qquad\text{(1)}
$$

for $\lambda\ne0$ and general $c$. The second equality uses the same theorem in degree two.

This finishes the flatness proof. For height-one primes of $R$, the preceding differential equation gives vanishing of $\mathop{\mathrm{Tor}}\nolimits_1^R(R/\mathfrak p,N)$ because the prime is principal. For maximal ideals the same group is the middle cohomology just computed, by the Koszul resolution. The zero prime is immediate. A prime filtration gives the vanishing for every finitely generated first argument. Passing to filtered colimits gives flatness.

The dimensions in (1) are tightly constrained. For $m=\deg P<n=\deg Q$, let $k,l$ be the first Betti numbers of their respective general fibers and let $D$ be the field degree. [Chau, Theorem C](../curves/fibers.md#chau99), gives

$$
m(l+D-1)=n(k+D-1).
$$

Apply it also to $(P,aP+bQ)$ for $b\ne0$. The dimension in (1) is $l$ there, and $k$ on the punctured line $b=0$. If $D>1$ then $0<k<l$. Indeed $k=0$ would make a general $P$-fiber an affine line on which $Q$ has derivative nowhere zero, hence degree one. A **finitely generated** flat $R$-module could not have these rank changes. Here each closed fiber has finite dimension, which is a weaker assertion.

## Moving the two points together

Write $M=S\otimes_{\mathbb C}S=\mathbb C[z_1,z_2,w_1,w_2]$ and

$$
W=\binom{p}{q}=F(z)-F(w),\quad
D_i=\partial_i^z+\partial_i^w,\quad Z=\lbrace p=q=0\rbrace.
$$

The superscripts specify the point at which to lift the **target** derivative. We use full differences throughout, including in the curvature calculation. Both $p,q$ are killed by $D_i$. The fiber $Z$ is smooth, since $p,q$ and $T_1=P(w),T_2=Q(w)$ are étale coordinates. In particular $p,q$ are a regular sequence and $(p,q)$ is radical. The true diagonal $\Delta=\lbrace z=w\rbrace$ is a connected component, as the diagonal of a separated étale map is open and closed in the fiber product.

Denote by $H^j$ the cohomology of the complex $M\to M^2\to M$ with $D_i$ replacing $L_i$. For an $R$-module $U$ write $U^-$ for the sign change $(t,s)\mapsto(-t,-s)$. Then ([Q0114](../../cases/Q0114.md), Theorem 722)

$$
\begin{aligned}
H^0&=\mathbb C[p,q],\qquad H^1=0,\\
H^2&=M/(D_1M+D_2M)\simeq N\otimes_R N^- .
\end{aligned}
\qquad\text{(2)}
$$

To prove this use the two differences of the variables of $R\otimes_{\mathbb C}R$ in the Koszul resolution of the diagonal ring $R$. The resolution splits over the second factor. Tensoring there with $V$ gives a free resolution of $V$ over the first factor. Tensoring with $U$ and reversing degrees therefore computes $\mathop{\mathrm{Tor}}\nolimits_{2-j}^R(U,V)$ in cochain degree $j$. With $U=S$ and $V=S^-$ the two operators are exactly $D_i$.

Let $\mathfrak m=(t,s)$. Each element of $T$ is killed by a power of $\mathfrak m$, whereas $\mathfrak m^r N=N$ for all $r$. Thus $T\otimes_R N^-=0$, and the higher Tor groups for this pair vanish by flatness. The same is true with the roles reversed. Also $T\otimes_R T^-=0$ since $\mathfrak m T=T$. Apply the long exact sequences for $T\subseteq S$ to both factors. The ordinary tensor product reduces to $N\otimes_R N^-$. In positive Tor degrees it suffices to use $T,T^-$. For the latter the complex differentiates in the two coordinates $T_1,T_2$ at fixed $p,q$, giving just $\mathbb C[p,q]$ in degree zero. This proves (2). In particular $H^2$ is flat over $R$, with $t,s$ acting by $\partial_1^z,\partial_2^z$.

Compare [Adamus, Crespo and Hajto](covers.md#ach). They use the field of rational functions in the first factor and require a generation and isomorphism condition on joint constants. Computing $H^0$ in (2) does not verify that condition. Compare also the [fundamental matrix criterion](../operators/operators.md#bhaw), where the coefficients of a system must descend to the target field.

### What does a disconnected fiber contribute?

Write $\ell=(-q,p)$. Functions constant on each connected component of $Z$ give precisely the following subspace ([Q0114](../../cases/Q0114.md), Theorem 723).

$$
H_{\mathrm{dR}}^0(Z)/\mathbb C
\simeq \lbrace\gamma\in H^2:p\gamma=q\gamma=0\rbrace.
\qquad\text{(3)}
$$

Represent such a function by $a\in M$. The two $D_i$ span the tangent space to $Z$ at every point. Hence $D_i a$ vanishes there. Choose polynomial columns $u_i$ and then a scalar $c$ by

$$
D_i a=\ell u_i,\qquad D_1u_2-D_2u_1=cW.
\qquad\text{(4)}
$$

The second equality follows from commutation and $\ker\ell=MW$. The image of $a$ is $[c]$. Changing $u_i$ by a multiple of $W$ changes $c$ by a boundary. Changing $a$ by $\ell v$ adds $D_i v$ to $u_i$, with no change to $c$. Common constants map to zero.

If $[c]=0$, first correct the $u_i$ to have zero alternating derivative. By $H^1=0$ one has $u_i=D_i v$, so $a-\ell v$ lies in $\mathbb C[p,q]$. Its restriction to $Z$ is constant. Conversely if $p[c]=q[c]=0$, solve the second equation in (4) componentwise. The pair $(\ell u_1,\ell u_2)$ is closed. By $H^1=0$ again solve the first equation. This gives (3).

### A curvature with one scalar coefficient

Let $v=z-w$ be a column, $\ell_v=(-v_2,v_1)$ and $U=v\ell_v$. Write $Y_i$ for the coefficient column of $\partial_i$. The fields have divergence zero. Consequently one may choose polynomial matrices

$$
B_i=\int_0^1 DY_i(w+\lambda v)\thinspace d\lambda,\quad
\mathop{\mathrm{tr}}\nolimits B_i=0,\qquad D_i v=B_i v .
$$

The integral is termwise. This use of a segment is related to [discrete differentiation](#gonzalez) and [averaging a Jacobian](collisions.md#averaging-the-derivative). Here we also impose a compatibility condition.

**Theorem** ([Q0114](../../cases/Q0114.md), Theorem 724). For any traceless polynomial pair satisfying $D_i v=B_i v$,

$$
D_1B_2-D_2B_1-[B_1,B_2]=cU.
\qquad\text{(5)}
$$

The class $[c]$ corresponds under (3) to the indicator of $\Delta$. In particular $F$ is injective if and only if one can choose the pair so that the left side vanishes.

Indeed the left side kills $v$ and has trace zero. Coprimality of $v_1,v_2$ makes each row a multiple of $\ell_v$. Trace zero then forces the column of multipliers to be a multiple of $v$. This uses dimension two. Likewise the freedom in the choice is exactly $B_i\mapsto B_i+f_i U$. Since $D_i\ell_v=-\ell_v B_i$, we have $D_i U=[B_i,U]$. The change in $c$ is $D_1f_2-D_2f_1$.

Choose a polynomial matrix $A$ with $W=Av$. Differentiation gives columns $u_i$ with

$$
\nabla_i A:=D_i A+A B_i=u_i\ell_v .
$$

Write $a=\det A$. Since $\ell_v\mathop{\mathrm{adj}}\nolimits(A)=\ell$ and the $B_i$ have trace zero, $D_i a=\ell u_i$. Apply the commutator of the two right connections to $A$. The two expressions are

$$
(D_1u_2-D_2u_1)\ell_v=A(cU)=cW\ell_v .
$$

Cancel the row to obtain (4). At $v=0$, differentiation in $v$ gives $A=DF(w)$ there, so $a=1$. At any other point of $Z$ the matrix has a nonzero kernel vector, so $a=0$. Thus its class vanishes under (3) precisely when $Z=\Delta$. This proves the theorem. The segment formula gives an initial pair. It supplies no general way to remove its curvature.

## A determinant in two opposite twists

Return to the indeterminates $t,s$ and let $K=\mathbb C(t,s)$. Set $h=tP+sQ$ and $\phi=h(z)-h(w)=tp+sq$. For $H\in S$ define

$$
\begin{aligned}
\Delta_1 H&=\frac{H(z_1,z_2)-H(w_1,z_2)}{z_1-w_1},\\
\Delta_2 H&=\frac{H(w_1,z_2)-H(w_1,w_2)}{z_2-w_2}.
\end{aligned}
$$

Thus $\phi=v_1\psi_1+v_2\psi_2$ with $\psi_j=\Delta_j h$. Define

$$
\begin{aligned}
B_h&=\det\big((\partial_{z_i}+\partial_{w_i})\psi_j\big)_{i,j=1,2},\\
V(h)&=\frac{K[x,y]}
{(\partial_x-h_x)K[x,y]+(\partial_y-h_y)K[x,y]} .
\end{aligned}
\qquad\text{(6)}
$$

The derivatives in the determinant are now **ordinary input derivatives**. Its entries are $\Delta_j(\partial_{x_i}h)$ for $(x_1,x_2)=(x,y)$. This is the determinant in [Polishchuk and Vaintrob's diagonal Chern character](#pv), up to sign and conventions for variable order. There the setting is a formal isolated singularity and the formula uses the Jacobian algebra. Here the ideal $(h_x,h_y)$ is already the unit ideal by $J(P,Q)=1$. The denominator of $V(h)$ is instead a **sum of images of differential operators**.

**Theorem** ([Q0115](../../cases/Q0115.md), Theorem 733).

$$
F \text{ is injective }
\iff [B_h]=0\text{ in }V(h)\otimes_K V(-h).
\qquad\text{(7)}
$$

There is no assertion that a single numerical specialization of $t,s$ preserves the test.

### Comparing two four-forms

First keep $t,s$ polynomial and constant under differentiation. Top cohomology of $d-d\phi\wedge$ on the four input variables is naturally $H^2$ from (2). Indeed use the basis of differentials of $F(z),F(w)$, with the same ordered volume form as $z,w$. We quotient $M[t,s]$ by the sum of the images of

$$
\partial_1^z-t,\quad \partial_2^z-s,\quad
\partial_1^w+t,\quad \partial_2^w+s .
$$

The first two replace powers of $t,s$ by powers of $\partial_1^z,\partial_2^z$ on the coefficient. This reduction kills both images and is the identity on $M$, giving exactly $M$. The last two operators then give $D_1,D_2$.

To identify the class of the determinant, now allow differentiation in all six variables, with $\mathcal D=d-d\phi\wedge$. Use the columns in (4) as coefficients of a column of forms

$$
\binom{\alpha}{\beta}=u_1\thinspace dT_1+u_2\thinspace dT_2,\qquad
C=c\thinspace dT_1\wedge dT_2 .
$$

Write $d_{\rm rel}$ for differentiation at fixed $p,q$. Then

$$
d_{\rm rel}a=-q\alpha+p\beta,\qquad
d_{\rm rel}\alpha=p C,\qquad d_{\rm rel}\beta=q C.
$$

Choose $A$ from the divided differences of $P,Q$, so $W=Av$, $a=\det A$ and $\psi=A^{\mathsf t}(t,s)^{\mathsf t}$. Form

$$
\begin{aligned}
\Psi&=dp\wedge dq\wedge
(a\thinspace dt\wedge ds-\alpha\wedge dt-\beta\wedge ds-C),\\
\Lambda&=dv_1\wedge dv_2\wedge d\psi_1\wedge d\psi_2 .
\end{aligned}
$$

Both are $\mathcal D$-closed by the preceding identities and $d\phi=\sum_j(\psi_j\thinspace dv_j+v_j\thinspace d\psi_j)$. The coefficients of $dt\wedge ds$ differ by

$$
a(dv_1\wedge dv_2-dp\wedge dq).
$$

This has every coefficient in $(p,q)$. Off the true diagonal in $Z$ the factor $a$ vanishes. At points of the diagonal we have $dW=DF(w)\thinspace dv$ with determinant one. These are equalities in the **ambient cotangent spaces** at the points. Use reducedness of $Z$.

This much already proves $\Lambda-\Psi$ exact. To check it, split off the differential $\delta=d_{t,s}-(p\thinspace dt+q\thinspace ds)\wedge$. The indicated $dt\wedge ds$ term is $\delta$-exact using coefficients independent of $t,s$. Subtract the full $\mathcal D$ of that primitive. The next component, with one parameter differential, is $\delta$-closed. Its leading homogeneous part in $t,s$ is killed by exterior multiplication by $p\thinspace dt+q\thinspace ds$, so it is a multiple of that form by regularity of $p,q$. Subtract a $\delta$-boundary to decrease the degree and iterate. This constructs a primitive for the parameter degree one component. Again subtract its full $\mathcal D$-boundary. The remaining parameter degree zero term is $\delta$-closed and is zero by the same leading-degree test. Here parameter degree counts $dt,ds$.

Finally set $dt=ds=0$. In $\Lambda$, work in coordinates $v,w$ and differentiate in $w$ with $v$ fixed. The resulting coefficient is $B_h$. In $\Psi$ one gets $-c$ since $dp\wedge dq\wedge dT_1\wedge dT_2$ is the input volume form. Thus $[B_h]$ goes to $-[c]$. Any change of decomposition adds $(v_2 b,-v_1 b)$ to $\psi$. Interpolate linearly with a new parameter $r$. The resulting form $\Lambda_r+dr\wedge\Gamma_r$ is still closed for the extended differential, and $\phi$ is independent of $r$. Integrating $\partial_r\Lambda_r=\mathcal D\Gamma_r$ term by term proves independence of that choice.

By (2) a nonzero class remains nonzero after passing to $K$. Over that field the four-variable quotient is precisely the tensor product in (7), by separating the two sets of variables. Equations (3)–(5) now prove (7).

## Why three tempting simplifications fail

### Replacing the differential by multiplication

For a **projective morphism** to the affine line, [Sabbah](#sabbah) relates the hypercohomology dimensions for the twisted differential and a graded differential that for the structure sheaf amounts to wedging with $df$. A nonconstant polynomial on the affine plane has positive-dimensional affine fibers, so it does not have this projectivity. The absence of critical points makes the multiplication complex exact. For a general polynomial it is insufficient to force vanishing for the twisted differential. For example $f=y+y^2z$ on the affine plane has no critical points, and its general fiber is $\mathbb C^\times$. The corresponding top twisted cohomology has dimension one by [Dimca and Saito](../polynomials/exactness.md#dstwisted). This example makes no claim of nonvanishing for the special $h=tP+sQ$. Indeed for $F=(x,y)$ the quotient $V(h)$ is zero.

There is another comparison for a function linear along the fibers of an auxiliary vector bundle. [Dimca, Maaref, Sabbah and Saito](#dworkdm) use a section of the dual bundle. The direct image of a twisted complex is related to local cohomology supported on the zero set of the section, with a shift by the rank. The linear dependence $tp+sq$ on two auxiliary variables is of this type, with a sign change of the section for the negative twist. The explicit elimination above also compares representatives and keeps track of the sign in (7).

### Treating opposite twists as an automatic perfect pairing

For a smooth complex affine variety and regular $g$, [Hien and Roucairol](#hrperiods) pair cohomology of $d+dg\wedge$ with **rapid decay homology** by integration of $\omega e^g$. In the convention $d-df\wedge$ take $g=-f$. The decay condition is part of the theorem.

There is a particularly close comparison in [Fresán and Jossen](#expmot). In the proof of Proposition 4.9.1, the potential vanishes on the diagonal. A class with support there is mapped to ordinary relative cohomology and projected to a Künneth summand. The second variety and its relative boundary are chosen using a compactification. For example, with smooth $X$ and empty initial boundary, one removes the polar divisor on the compactification and takes the remaining boundary as a relative condition. This does not automatically pair two copies of the original affine plane with empty boundary.

The following restriction on pairings follows directly from (7) ([Q0115](../../cases/Q0115.md), Lemma 737). Let $b:V(h)\times V(-h)\to K$ be bilinear and let $\mu$ be its induced functional on $K[z,w]$. If for even one $j$ and one $n\ge1$ we have

$$
\mu((z_j-w_j)^n f)=0\qquad\text{for every } f\in K[z,w],
$$

then $b=0$. Indeed $I=\lbrace u:\mu(u K[z,w])=0\rbrace$ is an ideal and, for every input variable $X$,

$$
\mu((\partial_X u)m)=
\mu\big((\partial_X\phi)um-u\thinspace\partial_X m\big).
$$

Thus $I$ is stable under all partial derivatives. A nonzero polynomial of least degree in $I$ must be constant, so $I$ is the unit ideal. This rules out a nonzero pairing given by finite-order differentiation on the diagonal that descends for **every** choice of representatives.

### Inferring connectedness from low cohomology alone

Consider $g:\mathbb A^4\to\mathbb A^2$ given by

$$
p=x,\qquad q=y+y^2z+xw .
$$

On $x=0$ this is [the extension of Broughton's example in Maxim and Messina](#maxim), with a spare coordinate. The two partials $1+2yz,y^2$ never vanish together. The map is smooth and surjective. For $p\ne0$ the fiber is a plane. For $p=0$, $q\ne0$ it is $\mathbb C^\times\times\mathbb C$. Over zero it is the disjoint union of the plane $x=y=0$ and the surface $x=1+yz=0$. The polynomial $1+yz$ selects the plane.

Nevertheless $H^0=\mathbb C[p,q]$ and $H^1=0$ for the relative polynomial de Rham complex ([Q0115](../../cases/Q0115.md), Proposition 732). For the first statement invert $p$, use coordinates $p,q,y,z$, then remove powers of $p$ in denominators since $q\bmod p$ is transcendental over $\mathbb C$. For the second, a closed form $\eta$ has $p^k\eta=d_{\rm rel}u$ by the same localization, since relative one-forms are torsion-free. For $k>0$, reduce modulo $p$ and invert $y$. In the localized ring $\mathbb C[y,y^{-1},q,w]$, the relative constants are $\mathbb C[q]$. Thus $u\bmod p$ is a polynomial in $q\bmod p$ already before inverting $y$. Subtract it as a polynomial in $q$ from $u$ and divide by $p$. Iteration gives a primitive. Compare [Bonnet's Theorem 1.5](../polynomials/exactness.md#bonnetrel) for low-degree relative exactness.

The example has a disconnected fiber even with these first two cohomology groups. A difference $F(z)-F(w)$ has additional structure, and its special class in (7) remains to be controlled.

## Sources

### BassDiff

Hyman Bass. [Differential Structure of Étale Extensions of Polynomial Algebras](https://doi.org/10.1007/978-1-4612-3660-3_5). Commutative Algebra, MSRI Publications 15 (1989), 69–109. Introduction pp. 69–70, Proposition 3.2 and Remarks 3.3 pp. 77–78, §6 pp. 85–90 including Theorem 6.6. The plane situation has constant units and unirational fraction field. The filtration argument is reproduced above. The proof of the gap theorem is outside this check.

### Eulerian

Arno van den Essen. [Eulerian operators and the Jacobian conjecture](https://doi.org/10.1090/S0002-9939-1993-1129883-3). Proceedings of the American Mathematical Society 118 (1993), 373–378. Propositions 2.3 and 3.1, Theorem 4.1 and Corollary 4.2. The reduction by translation in §3 precedes the hypotheses of §4.

### Gonzalez

O. Gonzalez. [Time Integration and Discrete Hamiltonian Systems](https://doi.org/10.1007/BF02440162). Journal of Nonlinear Science 6 (1996), §3, p. 453, (3.2) and Definition 3.1. The comparison is to a discrete derivative identity.

### PV

Alexander Polishchuk and Arkady Vaintrob. [Chern characters and Hirzebruch-Riemann-Roch formula for matrix factorizations](https://arxiv.org/abs/1002.2116v3). Version 3, 22 May 2012. Section 2.4, (2.24)–(2.26), p. 23 and Proposition 4.1.1, p. 38, with the isolated singularity hypotheses of the introduction.

### Sabbah

Claude Sabbah. [On a twisted de Rham complex](https://perso.pages.math.cnrs.fr/users/claude.sabbah/articles/sabbah_twisted-derham1.pdf). Tohoku Mathematical Journal 51 (1999), 125–140. §§0.3–0.5, Theorem 1 and its specialization to the structure sheaf, pp. 125–126.

### DworkDM

Alexandru Dimca, Fayçal Maaref, Claude Sabbah and Morihiko Saito. [Dwork cohomology and algebraic D-modules](https://doi.org/10.1007/s002080000113). Mathematische Annalen 318 (2000), 107–125. Introduction, Theorem 0.2 and Corollary 0.3, pp. 107–109. The latter contains additional smoothness assumptions.

### HRPeriods

Marco Hien and Céline Roucairol. [Integral representations for solutions of exponential Gauss-Manin systems](https://doi.org/10.24033/bsmf.2564). Bulletin de la Société Mathématique de France 136 (2008), 505–532. Sections 2.1–2.2, Proposition 2.2 and (8), pp. 507–510, Theorem 2.7 on p. 514.

### ExpMot

Javier Fresán and Peter Jossen. [Exponential motives](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf). Author manuscript, 301-page copy dated 11 April 2024 in its PDF metadata. (1.1.1.1)–(1.1.1.2), Theorem 4.8.3, Proposition 4.9.1 and Definition 4.9.2, pp. 152–154. See also §7.1 and the comparison statement, Theorem 7.6.1, pp. 189–190 and 215–216. In this copy the proof of Corollary 7.6.2 used in that comparison breaks off on p. 215. The calculation in (1) uses Dimca and Saito directly.

### Maxim

Laurentiu Maxim and John Messina. [On the topology of fibers of complex polynomial maps](https://arxiv.org/abs/2608.04320v2). Version 2, 12 September 2026, Example 6.1, p. 25. Compare the restriction at $x=0$ with $n=2$ there.
