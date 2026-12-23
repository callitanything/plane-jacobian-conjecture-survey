# Composing Keller maps

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Evidence](../../guides/README.md#how-to-weigh-the-evidence) · [Sources](#sources)

A composite of two Keller maps is again a Keller map. If one noninvertible example exists, composition produces infinitely many. The curves of nonproper values record the order of the factors. This order forces any two factorizations of one plane map to be comparable, which fails for known étale maps on other surfaces.

If JC(2) is true, every plane Keller map is an automorphism, and most statements below are empty. They constrain hypothetical counterexamples and produce none. For each we say what it gives for automorphisms and which known maps violate it outside its hypotheses. The [table of controls](#controls) collects the answers.

Work over $\mathbb C$ and write composites from right to left. In $B=EK$ the **inner** map $K$ acts first and $E$ is the **outer** map.

## Units, primes and degrees

The Keller maps of the plane form a monoid. Its invertible elements are the polynomial automorphisms. A noninvertible Keller map is **prime** if it is not a composite of two noninvertible ones. Restricting to Keller factors loses nothing. If a composite $EK$ of polynomial maps has constant nonzero determinant, the chain rule and dominance of $K$ make both determinants constant.

**Existence of prime factorizations ([Peretz, Proposition 4.2 and Theorem 4.5, p. 8](../polynomials/arcs.md#petcomp)).** Every Keller map $F$ has the form

$$
F=A_0P_1\cdots P_k,\qquad k\ge0,
$$

with $A_0$ an automorphism and all $P_i$ prime. The decisive formula is multiplicativity of the geometric degree, $N(EK)=N(E)N(K)$. Since $N(F)=1$ [only for automorphisms](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers), each proper splitting lowers the degree and the process stops. For an automorphism $k=0$.

Peretz works with a normalized class that is [not closed under composition](../polynomials/arcs.md#what-the-literature-gives). The argument uses only the two facts just quoted and applies to all Keller maps.

Prime means indecomposable by **polynomial** maps. A prime map might still factor with a [rational inner map](pullbacks.md#a-map-that-factors-only-rationally).

## Nonproper values of a composite

Let $S_F$ be the set of nonproper values, and let $\Sigma(F)$ be the finite set of its irreducible components. For a Keller map $S_F$ is empty exactly when $F$ is an automorphism, since a [proper Keller map is one](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers).

**Union formula ([Peretz, Proposition 2.2, p. 5](../polynomials/arcs.md#petcomp)).** For Keller maps $E,K$,

$$
S_{EK}=S_E\cup E(S_K).
$$

Peretz proves it for his normalized class by lifting an asymptotic tract of $E$ through $K$. Coordinate changes on the three planes extend it to all Keller maps. The formula can also be checked with sequences.

* Let $s_n\to\infty$ and $EK(s_n)\to p$. If a subsequence of $K(s_n)$ converges to $q$, then $q\in S_K$ and $p=E(q)$. Otherwise $K(s_n)\to\infty$ and $p\in S_E$. Conversely, $q\in S_K$ gives $E(q)\in S_{EK}$.
* Let $w_n\to\infty$ and $E(w_n)\to p$. The image of $K$ is dense, so a small change of $w_n$ gives $w_n=K(s_n)$. Continuity of $K$ forces $s_n\to\infty$. Hence $S_E\subseteq S_{EK}$.

The formula does not say whether a curve of $E(S_K)$ can already lie in $S_E$.

### Coordinates that separate the stages

**Shape of a component.** By [Chau, Theorem 1 and Corollary 2, pp. 203–204](../curves/boundary.md#chau04), in suitable coordinates the components of $S_F$ have polynomial parametrizations whose two degrees are in one common ratio. The [chapter on the boundary](../curves/boundary.md#leading-terms-and-one-point-at-infinity) gives the formula and a correction to a printed coefficient. Each component is singular by [Chau, Theorem 4.4, pp. 304–305](../curves/fibers.md#chau99).

**Normal form (project argument, checked).** For each noninvertible Keller map $F$ there are automorphisms $L,R$ such that $LFR=(P,Q)$ has determinant one and the following shape. There are integers $a>b>0$ and $n_1>n_2>1$ with $n_2\nmid n_1$. The monomials

$$
x^{an_1}y^{bn_1}\ \text{ in }P,\qquad x^{an_2}y^{bn_2}\ \text{ in }Q
$$

are the unique highest terms for every weight $(p,q)$ with $p>0$ and $p+q>0$. Equivalently, for each corner $(A,B)$ above, the exponents $(i,j)$ in the corresponding component satisfy $j\le B$ and $i-j\le A-B$. Indeed $pi+qj=p(i-j)+(p+q)j$. In particular, if polynomials $X,Y$ in one variable have positive degrees $p,q$, then

$$
\deg P(X,Y)=n_1(ap+bq),\qquad \deg Q(X,Y)=n_2(ap+bq).
$$

We call this choice of coordinates **normalized**. The trapezoid matters. Requiring only positive $p,q$ would allow arbitrary translations of $y$, although the line $y=0$ has a special role [below](#what-stabilizes-along-a-tower).

*Why it works for each map.* Apply [Makar-Limanov, pp. 2 and 6–8](../polynomials/newton.md#mlpolygon), to the first component, exchanging the axes. The minimization of the product of the two partial degrees there uses only changes of source coordinates for this one map. A zero partial degree would give an automorphism. The first corner $(A,B)$ has $A>B>0$. In ordinary degree the second leading form is a monomial on the same ray, since its bracket with the first vanishes. For any generic weight in the indicated cone the first corner has weight $Ap+Bq>p+q$, and the second component has positive weight from its known monomial. The two highest exponents must again be proportional, or their bracket would have positive weight. On this ray the ordinary highest monomial still wins. Taking limits gives both support inequalities. If one total degree divides the other, subtract the appropriate multiple of a power of the smaller component. Keep the unchanged component first and repeat. The degree sum decreases, and a linear component would make the map invertible. Finally order the components and rescale.

*Which exponents to use.* Take the gcd $g$ of the total degrees of nonconstant elements of $\mathbb C[P,Q]$ whose highest homogeneous part is a single monomial up to a scalar on the first corner ray. Choose $(a,b)$ on that ray with $a+b=g$. This is integral because every such exponent is an integer multiple of the primitive ray vector. In particular $n_1=\deg P/g$ and $n_2=\deg Q/g$. This choice need not give the primitive vector.

### The two parts are disjoint and ordered

Fix a polynomial coordinate $U$ on the final target. For a curve $C$ let $d_U(C)$ be the degree of $U$ on a parametrization of the normalization of $C$.

**Order of the stages (project argument, checked).** For every factorization $B=EK$ into Keller maps,

$$
\begin{gathered}
\Sigma(EK)=\Sigma(E)\ \sqcup\ E(\Sigma(K)),\\
d_U(C)\lt d_U(C')\qquad\text{for }C\in\Sigma(E),\ C'\in E(\Sigma(K)).
\end{gathered}
$$

The coordinate $U$ does not depend on the factorization. So the sets $\Sigma(E)$ for **all** factorizations of $B$ are initial segments of one list, ordered by $d_U$.

*Decisive step.* If $E$ or $K$ is an automorphism, one of the two sets is empty. Otherwise let $E$ be normalized with data $a,b,n_1,n_2$, after moving automorphisms into $K$ and the target.

1. A curve $C\in\Sigma(E)$ has normalization degrees $(n_1m,n_2m)$ for a positive rational $m$ by the ratio above. A general linear source change gives the full degrees in the second variable as required there, without changing $S_E$. We need only $m\le a$. In the normalized coordinates eliminate $y$ between $P-u$ and $Q-v$ by the resultant. The coefficients of $y^i$ have output weights at most $n_1-i/b$ and $n_2-i/b$ for weights $(n_1,n_2)$ on $u,v$. Each determinant term uses $bn_2$ coefficients of the first polynomial and $bn_1$ of the second, with indices summing to $b^2 n_1n_2$. Thus the weight is at most $bn_1n_2$. Eliminating $x$ gives $an_1n_2$ instead. These nonzero resultants give equations for the two inputs. Off their leading coefficients both inputs are integral, so the equation of $C$ divides one of those coefficients. Its degree in $u$ is $n_2m$ by projection onto $v$, hence its weight is at least $n_1n_2m$. This gives the bound.
2. A curve in $\Sigma(K)$ has positive normalization degrees $p,q$ in the input coordinates of $E$. Otherwise it would be a coordinate line, contrary to singularity.
3. The restriction of $E$ to such a curve is birational onto its image. On the normalizations it is a locally injective polynomial in one variable, hence linear. The image has degrees $(n_1m',n_2m')$ with

$$
m'=ap+bq>a\ge m .
$$

For another target coordinate $U$, use the Jung–van der Kulk decomposition into alternating nonlinear triangular changes between affine maps. After the first affine map the two weights are $n_1,n_2$ in some order or both $n_1$, with one highest monomial in each coordinate. In the first nonlinear addition there is no tie since $n_2\nmid n_1$. The changed coordinate now has strictly larger weight. Each subsequent addition raises the smaller weight above the larger one. Thus even after the final affine map each coordinate has a single highest monomial. Its weight multiplies every $m$ and $m'$ by the same positive number.

Step 1 bounds **all** curves of $\Sigma(E)$ at once. It uses the normal form on the whole plane. The conclusion $m\lt m'$ is what fails in the [example below](#an-example-by-hand).

**Counting stages (project argument, checked).** A composite of $s$ noninvertible Keller maps, with any automorphisms between them, has at least $s$ components in its nonproper set. Curves from different stages have different final images. For the iterates of one map,

$$
\Sigma(F^{s+1})=\Sigma(F^s)\ \sqcup\ F^s(\Sigma(F)),
$$

so for noninvertible $F$ the number of components increases at every step. Two curves from the **same** stage may still acquire the same image. [Peretz, Proposition 2.3 and pp. 5–6](../polynomials/arcs.md#petcomp), obtains the increase for iterates of a nonsurjective map. The order above removes that hypothesis.

## Comparing two factorizations

Let $B=EK$ and view the function fields as

$$
k=\mathbb C(u,v)\ \subseteq\ M=K^\ast\mathbb C(\mathbb A^2)\ \subseteq\ D=\mathbb C(x,y),
$$

where $M$ belongs to the intermediate plane. For a field $k\subseteq H\subseteq D$ let $\mathcal B(H/k)$ be the set of curves in the target plane over which $H/k$ is ramified.

**The outer curves determine the field (project argument, checked).** The field $M$ is the largest intermediate field $H$ with $\mathcal B(H/k)\subseteq\Sigma(E)$. More precisely,

$$
\mathcal B(H/k)\cap E(\Sigma(K))=\varnothing\quad\Longrightarrow\quad H\subseteq M .
$$

*Decisive step.* Normalize the intermediate plane in the composite field $MH$. Over a curve outside $\Sigma(K)$ this cover is unramified because $D/M$ is. Over a curve in $\Sigma(K)$ it is unramified because the normalization in $H$ is finite étale near the generic point of the image. Pull back by $E$ and take the component corresponding to the field factor $MH$ of $M\otimes_k H$. This component is normal and finite étale there. So the cover is finite étale outside finitely many points. A plane minus finitely many points is simply connected. Hence $MH=M$. Since $\mathcal B(M/k)\subseteq\Sigma(E)$ by étaleness and finiteness off $S_E$, the first sentence follows from the implication because $\Sigma(E)$ and $E(\Sigma(K))$ are disjoint.

**Factorizations are comparable (project argument, checked).** Suppose $B=E_1K_1=E_2K_2$ for Keller maps. After exchanging the indices if necessary, there is a unique Keller map $A$ with

$$
K_1=AK_2,\qquad E_2=E_1A .
$$

It is an automorphism exactly when $\Sigma(E_1)=\Sigma(E_2)$.

*Decisive steps.* The order of the stages gives $\Sigma(E_1)\subseteq\Sigma(E_2)$ or the reverse. Let $M_i$ be the intermediate field of $E_iK_i$. The previous result gives $M_1\subseteq M_2$, which supplies a **rational** map $A$ with $K_1=AK_2$. If $A$ had a pole along a curve, that curve would pull back under $K_2$ to a nonempty curve, and each component would dominate the pole curve by quasi-finiteness. Thus no coprime numerator could cancel the pole. So $A$ is polynomial, and the chain rule makes it Keller. Dominance of $K_2$ gives uniqueness and $E_2=E_1A$. Equality of the two sets gives both field inclusions and hence polynomial inverses. Conversely an automorphism $A$ gives equal sets.

For automorphisms take $A=K_1K_2^{-1}$. In a [2014 preprint, pp. 2 and 18](#petfractal), Peretz asks whether two inner factors admitting a common composite must be comparable by postcomposition within his class. The quotient here is a Keller map. We do not impose his degree normalization on it. Even the identity fails that normalization.

**Ordered uniqueness (project argument, checked).** Let $F_1\cdots F_s=G_1\cdots G_r$ with all factors prime. Then $r=s$, and there are unique automorphisms $A_i$ with

$$
A_0=A_s=1,\qquad G_i=A_{i-1}^{-1}F_iA_i\quad(1\le i\le s).
$$

Apply comparability at the first cut, retaining **both** identities. Primality makes the intervening map a unit. Inverting it if the comparison runs the other way gives $G_1=F_1A_1$ and $F_2\cdots F_s=A_1G_2\cdots G_r$. Repeat with the tails. A nonempty product of primes cannot equal a unit, and at each cut the two tails determine the intervening automorphism by dominance. This proves ordered uniqueness and additivity of the number of prime factors.

The automorphisms $A_i$ cannot be omitted, since $F_1F_2=(F_1A)(A^{-1}F_2)$ for every automorphism $A$.

In Remark 11.6, p. 42, of [the same preprint](#petfractal) Peretz raises unique factorization "where uniqueness includes the order of the factors" as something that would suffice for his purpose. Theorem 14.14 of that preprint claims that the sets of composites with different prime outer factors are disjoint, and the paper claims a proof of JC(2). We do not use these claims. The argument above uses only the union formula, the order of the stages and the topology of the plane.

## An example by hand

The surface $S=\lbrace x^2y=z^2-1\rbrace$ is smooth and simply connected. [Dubouloz and Palka, Example 4.3, pp. 20–21](surfaces.md#dpal), give its étale endomorphisms

$$
\eta_d(x,y,z)=\big(x\thinspace U_{d-1}(z),\ y,\ T_d(z)\big),\qquad d\ge1,
$$

with Chebyshev polynomials, $T_d^2-1=(z^2-1)U_{d-1}^2$. The degree is $d$. [Another chapter](surfaces.md#a-cubic-calculation) checks that they are étale and nonproper for $d\ge2$.

**They commute.** Put $z=\cos\theta$. From $T_d(T_e(z))=\cos(de\theta)=T_{de}(z)$ and $U_{e-1}(z)U_{d-1}(T_e(z))=U_{de-1}(z)$ we get

$$
\eta_d\eta_e=\eta_{de}=\eta_e\eta_d .
$$

**Two incomparable factorizations.** In particular

$$
\eta_{15}=\eta_3\eta_5=\eta_5\eta_3 .
$$

If one of $\eta_3,\eta_5$ were the other composed on the inside with an étale endomorphism, one of the degrees $3,5$ would divide the other. So factorizations on $S$ need not be comparable.

**Which step fails?** Compute the nonproper values of $\eta_3$. We have

$$
T_3-1=(z-1)(2z+1)^2,\qquad U_2=4z^2-1 .
$$

Take the target point $(x',0,1)$ with $x'\ne0$. A preimage has $y=0$, and the equation of $S$ then forces $z=\pm1$. Since $T_3(\pm1)=\pm1$, only $z=1$ is possible, and it gives the single preimage $x=x'/3$. Two of the three sheets are lost. They belong to the double root $z=-\tfrac12$: as $y'\to0$ with $x'$ fixed, $U_2(z)\to0$ on them and $x=x'/U_2(z)\to\infty$. The same happens at $z'=-1$. For $\eta_5$ the argument is the same, with $T_5-1=(z-1)(4z^2+2z-1)^2$ and $U_4=(4z^2+2z-1)(4z^2-2z-1)$. Four of the five sheets are lost. At $(0,y',\pm1)$ with $y'\ne0$ each double root of $T_d=\pm1$ gives two preimages, from $x^2y'=z^2-1$. So no sheet is lost there, nor at any point with $z'\ne\pm1$. So

$$
\Sigma(\eta_3)=\Sigma(\eta_5)=\lbrace C_+,C_-\rbrace,\qquad C_\pm=\lbrace y=0,\ z=\pm1\rbrace .
$$

By the same values of $T_3$, the map $\eta_3$ sends each $C_\pm$ to itself. The union formula reads

$$
\Sigma(\eta_{15})=\lbrace C_+,C_-\rbrace\ \cup\ \eta_3\big(\lbrace C_+,C_-\rbrace\big)=\lbrace C_+,C_-\rbrace .
$$

It holds, but the two parts coincide. On the plane the inequality $m'=ap+bq>a\ge m$ excludes exactly this. Simple connectivity does not separate the two cases, because $S$ minus finitely many points is also simply connected. The largest field unramified outside $\Sigma(\eta_3)$ is now the whole field of degree fifteen, instead of the intermediate field.

**General polynomial maps of the plane.** The map $(x^2,y^3)$ has the factorizations

$$
(x^2,y^3)=(x^2,y)\circ(x,y^3)=(x,y^3)\circ(x^2,y).
$$

The outer factors have degrees two and three, so neither is the other composed with a polynomial map. Here the domain is the plane, and the Keller condition is what fails. The Jacobian of the composite is $6xy^2$. All three maps are proper, so $\Sigma$ is empty for each of them. The two intermediate fields are ramified over $u=0$ and over $v=0$, and $\Sigma$ does not see these curves. For a Keller map every curve in the target over which the intermediate field is ramified lies in $\Sigma(E)$, since $E$ itself has no ramification.

## A second monomial for comparing inputs

The leading parts of $P,Q$ give only one degree ratio. For the rest of the chapter we also need a polynomial $T(u,v)$ whose pullback has a corner off their common ray.

**Degree calculation (project argument, checked).** Set $G_0=u,G_1=v$, and write

$$
w_i=\deg G_i(P,Q),\quad d_i=\gcd(w_0,\ldots,w_i),\quad
e_i=d_{i-1}/d_i,\quad s_i=\sum_{j=1}^i(e_j-1)w_j .
$$

Use $e_i$ for $i\ge1$ and $s_0=0$. While the leading form is dependent on that of $P$, cancel it by setting

$$
G_{i+1}=G_i^{e_i}-c_i\prod_{j\lt i}G_j^{b_j},
\qquad e_iw_i=\sum_{j\lt i}b_jw_j,\qquad
b_0\ge0,\quad 0\le b_j\lt e_j\ (1\le j\lt i).
$$

Indeed the bounded digits give all multiples of $d_{i-1}$ modulo $w_0$ once each, by reducing successively modulo $d_{i-2},d_{i-3},\ldots,w_0$. A negative $b_0$ would give at most $s_{i-1}-w_0$. Inductively $G_i$ is monic of degree in $v$ $w_0/d_{i-1}$ and

$$
s_{i-1}=\deg(\partial_vG_i)(P,Q)
=\deg J(P,G_i(P,Q))\le w_0+w_i-2.
$$

This gives $b_0\ge0$. The leading forms are powers of the same monomial up to scalars, so cancellation is possible. The subtracted product has smaller degree in $v$ than $G_i$ by the digit bounds. In the derivative of the new expression only the first term attains $s_i$, since $s_{j-1}-w_j$ increases strictly by $e_jw_j-w_{j+1}>0$ at each completed step. This proves the induction. The gcd stabilizes, after which each subtraction lowers the positive degree. Thus we reach a first independent $T=G_l$, where the bracket inequality is an equality.

The earlier digit products (arbitrary power of $u$) times $T^j$ for $j\ge0$ form a basis. Without $u$ they are monic of every degree in $v$ exactly once, and after substitution their leading forms are independent by the distinct digit weights and independence of the last form. A monomial on the ray is algebraic over the field generated by the first leading form, so its basis expansion in top degree uses no positive power of the last form. Hence $d_{l-1}=g$ as defined above. Write $H=x^ay^b$ and $r=(s_{l-1}-w_0)/g$. Then $r\ge1$ since $w_l=rg+2>0$, $g\ge3$ and $s_{l-1}-w_0$ cannot be zero (the maximal digit sum differs modulo $w_0$ from the zero digits since $e_1>1$). The last bracket has leading part proportional to $H^{s_{l-1}/g}$, since the derivative has degree in $v$ below that of $T$. It follows that the leading form of $T(P,Q)$ is proportional to

$$
x^{ra+1}y^{rb+1}.
$$

Indeed each monomial off the ray gives a distinct term in the bracket with $H^{n_1}$, and no monomial on the ray can have degree $rg+2$ since the primitive ray vector has degree at least three.

These leading monomials are also corners for the same trapezoids. For weights $(p,q)$ in the cone put $z=ap+bq>p+q$. Induct on $i$. The derivative uses only earlier basis products, so its weight after substitution is at most $s_{i-1}z/g$. If a term beat the predicted corner, perturb to a unique winner. It must be off the ray by ordinary degree. Its bracket with $P$ would then exceed this derivative bound. Indeed the earlier dependent steps have $w_0+w_i-s_{i-1}\ge g$ and the last predicted weight is $rz+p+q$. This contradiction proves the claim. Thus the basis products have distinct corners

$$
(ak,bk)+j(ra+1,rb+1),\qquad
k=\sum_{i\lt l}b_i w_i/g .
$$

Every corner of maximal positive weight in a sum survives, since the other terms in each product have strictly smaller weight.

## Symmetry and cancellation

Composition on the right by a dominant map can be cancelled. For left cancellation one must exclude $EG=EH$ with $G\ne H$.

**Lifting (project argument, checked).** Let $E$ be a plane Keller map, $L$ an automorphism of the target, and $G,H:\mathbb A^m\to\mathbb A^2$ dominant polynomial maps, $m\ge2$. If

$$
E\circ G=L\circ E\circ H,
$$

there is a unique automorphism $R$ of the source plane with $E\circ R=L\circ E$ and $G=R\circ H$. For $L=1$ this gives

$$
E\circ G=E\circ H\quad\Longrightarrow\quad G=H .
$$

*Decisive steps.* For an automorphism $E$ take $R=E^{-1}LE$. Otherwise normalize $E$. Write $H=(X,Y)$, $G=(X',Y')$ and $p=\deg X$, $q=\deg Y$, $z=ap+bq$. Use primes for the corresponding data of $G$. The degree calculation for automorphisms above shows $z'\ge z$ and, by the inverse, equality. Thus $L=(\alpha u+D(v),\gamma v+\delta)$ with $n_2\deg D<n_1$ and $\alpha\gamma\ne0$.

For output weights $(n_1,n_2)$ the polynomial $T$ has weight $n_1n_2$ and is monic in $v$ of degree $n_1$. Indeed in the subtraction algorithm each $G_i$ for $i\ge1$ has weight $n_2\deg_v G_i$. The ratios of evaluated degree to this predicted weight start at $g$ and strictly decrease. Thus in each subtraction the earlier factors, including $u$ with ratio $g$, need at most the weight of the power being replaced. Monicity gives equality. Consequently $T\circ L=\theta T+B$ with $\theta$ constant and $B$ a sum of earlier digit products. After $EH$ those products have distinct degrees $kz$. The two terminal degrees $rz+p+q$ and $rz+p'+q'$ lie strictly between $rz$ and $(r+1)z$. Hence $\theta\ne0$, only $k\le r$ occur in $B$, and $p+q=p'+q'$. This gives $p=p'$ and $q=q'$.

Divide the equations for $P$ and $T(P,Q)$ by their corner terms at $(X,Y)$. The powers of $(X'/X,Y'/Y)$ with exponent rows $(an_1,bn_1)$ and $(ra+1,rb+1)$ are nonzero constants up to terms of degree at most $-\min(p,q)$, using numerator degree minus denominator degree. The rows have determinant $n_1(a-b)$. Taking integral combinations and factoring the resulting powers at their simple roots gives the same estimate for each ratio minus a constant. Hence the coordinate of smaller degree in $G$ is affine in its counterpart in $H$.

Either input coordinate together with the outputs generates the source field. Indeed restriction of $E$ to a general coordinate line is birational onto its image by the normalization argument above. Thus $G=R H$ for a rational map $R$ and $ER=LE$ by dominance. If the first coordinate was the smaller, the constant Jacobian forces $R=(\lambda x+\beta,\mu y+r_0(x))$. The reduced denominator of $r_0$ evaluated at $X$ is a unit by the one-variable Bézout identity, hence constant. This gives a triangular automorphism. Interchange the coordinates for the other case. Uniqueness for $ER=LE$ alone follows from the next calculation.

[Peretz, Proposition 3.3, p. 7](../polynomials/arcs.md#petcomp), proves for his class that if $EG=EH$ and $G\ne H$, then $G$ and $H$ differ at **every** point. His Corollary 7.4, p. 21, states left cancellation. We did not check the proof of that corollary.

**Finite symmetry (project argument, checked).** For a noninvertible $E$ the target automorphisms $L$ that admit a lift $R$ form a finite cyclic group. In normalized coordinates

$$
R(x,y)=\big(z_E+\lambda(x-z_E),\ \mu y\big),\qquad
\lbrace\lambda,\mu\rbrace=\lbrace\tau^{n_1},\tau^{n_2}\rbrace,\qquad \tau=\lambda^a\mu^b,
$$

where $z_E=-e_{A-1,B}/(A e_{A,B})$ for $(A,B)=(an_1,bn_1)$ and $e_{ij}$ the coefficient of $x^iy^j$ in $P$. Indeed the degree comparison for $G=R$, $H$ the identity, gives a diagonal affine map. The coefficients at $(A-1,B)$ and $(A,B-1)$ in $P\circ R=\alpha P+D(Q)$ fix the translations. In particular $e_{A,B-1}=0$ by the trapezoid condition, so the second translation vanishes. Comparing the two corners gives $\alpha=\tau^{n_1}$ and $\gamma=\tau^{n_2}$. All lifts fix $(z_E,0)$. There $DE$ conjugates $DR$ to $DL$ at the image point, giving the unordered pair above. Substitution gives

$$
\tau^{an_1+bn_2-1}=1\qquad\text{or}\qquad\tau^{an_2+bn_1-1}=1 .
$$

In particular a lift of the identity is the identity, so lifts are unique. This proves left cancellation. The assignment $L\mapsto\tau$ is an injective homomorphism with finite image in $\mathbb C^\times$, hence the group is cyclic.

For an automorphism every $L$ lifts, so the group is infinite. It is also infinite on $S$. The action $(x,y,z)\mapsto(\lambda x,\lambda^{-2}y,z)$ of $\mathbb C^\times$ commutes with every $\eta_d$. So no plane counterexample can have a continuous family of symmetries like the known maps on $S$.

**Locally finite derivations (project argument, checked).** For a noninvertible Keller map $F$, the only locally finite $\mathbb C$-linear derivation of $\mathbb C[x,y]$ preserving the subring $\mathbb C[F_1,F_2]$ is zero. Its exponentials would otherwise give infinitely many lifts.

**Commuting maps (project argument, checked).** Let $W$ be a noninvertible Keller map. The Keller maps commuting with $W$ are exactly

$$
V^jc,\qquad j\ge0,\quad c\in D_W,
$$

for one noninvertible $V$ and the finite cyclic group $D_W$ of automorphisms commuting with $W$. The expression is unique. Consequently any two commuting noninvertible Keller maps $X,Y$ have a common iterate, $X^i=Y^j$ with $i,j>0$.

Let $\ell$ count prime factors and choose $V$ commuting with $W$ of smallest positive length. If $X,Y$ commute with $W$, choose $n$ so that $\ell(W^n)$ dominates both lengths. Compare the cuts of $XW^n=W^nX$. Additivity of length makes $X$ an outer factor of $W^n$, and likewise for $Y$. Comparing these two cuts when $\ell(X)\le\ell(Y)$ gives $Y=XZ$. Cancel $X$ in $XZW=XWZ$. Repeated division by $V$ proves the formula and cancellation gives uniqueness. The units in the centralizer lift through $W$, so form a finite cyclic group. Finally, for commuting nonunits compare $X^{\ell(Y)},Y^{\ell(X)}$ in the centralizer of $X$. The quotient is a unit commuting with $X$, so raising to its order makes the powers equal. On $S$ the maps $\eta_2,\eta_3$ commute, but $2^i\ne3^j$ for $i,j>0$.

## Common functions of two maps

For $F=(F_1,F_2)$ put $R_F=\mathbb C[F_1,F_2]$ with fraction field $K_F$. For Keller maps, $R_G\subseteq R_F$ holds exactly when $G=EF$ for a Keller map $E$. The inclusion expresses $G_1,G_2$ as polynomials in $F_1,F_2$, and the chain rule gives the determinant.

**From rational to polynomial functions (project argument, checked).** For any two Keller maps $F,G$,

$$
K_F\cap K_G=\mathop{\mathrm{Frac}}\nolimits(R_F\cap R_G).
$$

A fraction in lowest terms in the outputs of $F$ [stays in lowest terms](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers) after substitution. Comparing the two reduced forms makes numerators and denominators proportional.

Two algebraically independent common polynomials exist exactly when every orbit of the following relation is finite. Move from a point to any other point with the same value of $F$, or with the same value of $G$, and repeat. The general orbit then has $[\mathbb C(x,y):K_F\cap K_G]$ points, and no orbit is larger. If $F$ is an automorphism, the orbits are the fibers of $G$. For polynomials in one variable, compare [common composites](intersection.md).

*Why exceptional orbits are bounded.* The starting points from which at least $j$ distinct points are reachable form a Zariski open set. Paths of length at most $j-1$ suffice. Each step is étale over its starting point by base change, and imposing distinct endpoints is open. Thus every complex orbit is bounded by the generic size. If that size is infinite, countably many dense opens intersect by the Baire theorem over $\mathbb C$.

In an algebraic closure of $\mathbb C(x,y)$ the generic orbit is the orbit of $(x,y)$ under the group generated by the automorphisms fixing $K_F$ and those fixing $K_G$. Indeed conjugation transports either kind of move to each new point. The fixed field is $M=K_F\cap K_G$ in characteristic zero. For a finite orbit the product of $T-u-sv$ over its points $(u,v)$ has coefficients in $M[s]$. Thus $x,y$ are algebraic over $M$ and every conjugate pair occurs by unique factorization. Conversely two independent common polynomials make the field extension finite. The fraction field identity gives the equivalence.

**A shear removes all common functions (project argument, checked).** Let $E$ be a normalized noninvertible Keller map and $A_h(x,y)=(x,y+h(x))$ with $h$ a nonconstant polynomial. Then

$$
K_E\cap K_{EA_h}=\mathbb C .
$$

*Decisive step.* By the previous result it suffices to consider polynomials. Give $x,y$ weights $1,e$ with $e=\deg h$. The [basis corners](#a-second-monomial-for-comparing-inputs) restrict the highest part of every nonconstant element of $R_E$ to monomials $x^iy^j$ with

$$
l\le\frac ij\le u,\qquad l=\frac{ra+1}{rb+1},\quad u=\frac ab,
$$

where $r\ge1$ is the integer in the corner $(ra+1,rb+1)$. Indeed every maximal corner is a nonnegative combination of that vector and $(a,b)$. Here $u\lt2l$, because $a(rb+1)\lt2b(ra+1)$ is the same as $rab+2b-a>0$. Suppose a common polynomial has weight $n>0$. Setting $x=1$ in the highest parts gives polynomials $\beta(y),\gamma(y)$ with $\beta(y)=\gamma(y+\delta)$, where $\delta\ne0$ is the leading coefficient of $h$. The bounds on $i/j$ force $\beta$ to vanish at $0$ and at $-\delta$, each to order at least $n/(u+e)$. But

$$
\frac{2n}{u+e}>\frac{n}{l+e}\ge\deg\beta ,
$$

a contradiction.

So $E$ and $EA_h$ have the same geometric degree and the same nonproper set, but no nonconstant function in common. For an automorphism $E$ the intersection is $\mathbb C(x,y)$.

## What stabilizes along a tower

Start with a noninvertible Keller map $K$ and compose on the outside with arbitrary Keller maps,

$$
K_0=K,\qquad K_i=J_iK_{i-1}\quad(i\ge1).
$$

After $s$ noninvertible outer steps there are at least $s+1$ nonproper curves. This counts distinct stages. Mergers within a stage prevent us from inferring strict growth at each step from that count alone. Other data can change only finitely often, with a bound that depends on $K$ alone.

**Images of parallel lines (project argument, checked).** Choose a polynomial coordinate $x$ on the source. For **generic** $t$, write the reduced equation $W$ of $K(\lbrace x=t\rbrace)$ in target coordinates $u,v$, monic in $v$. Let $\mathcal A(K;x)\subseteq\mathbb C(t)$ be the algebra generated by its coefficients. Separately, record which pairs of actual lines have equal image curves, including exceptional parameters where the degree drops. Composition can only shrink the algebra and enlarge the set of pairs. The number of steps at which either changes, for **at least one** coordinate $x$, is at most

$$
\lvert\mathcal E\rvert-\lvert\rho(\mathcal E)\rvert .
$$

Here is how to form the finite set $\mathcal E$. Use normalized coordinates $X,Y$ for $K=(P,Q)$. For each of the two projections $X,Y$, specialize $W$ on the normalization of the affine curve of its coefficients. This means using the points of the smooth projective model of $\mathop{\mathrm{Frac}}\nolimits\mathcal A$ where **all** coefficients are regular. Include every component of each specialized divisor that is reducible, has multiplicity, or has a normalization map whose derivative vanishes somewhere. These tests fail only at finitely many points since the generic image has an immersive, birational polynomial parametrization. Also include the actual images of $X=t$ for

$$
t\in\Delta_K=\lbrace t:\deg_Y P(t,Y)<\deg_Y P(X,Y)\rbrace .
$$

This last rule includes degree drops over poles. Count each curve just once. For a polynomial target coordinate $U$ put

$$
\rho_K(C)=\frac{d_U(C)}{\min_A\deg(U\circ K\circ A)}
$$

with $A$ running over source automorphisms, and write $\rho(\mathcal E)$ for the set of values. The denominator in normalized coordinates is $(a+b)$ times the weight of $U$ by the corner calculation, with the minimum attained for linear inputs.

*Proof outline.* We use the [coefficient curve](../polynomials/base.md) and its [test on a general level](../polynomials/base.md#a-differential-that-detects-missing-charts). First we explain why the fields and the finite part of the base agree, then how to recognize the points that can merge.

* Write $U(w),V(w)$ for the two outputs on a general line with parameter $w$, and $N,M$ for their degrees, $h=\gcd(N,M)$. The top part of $W$ for weights $(N,M)$ is $(v^{N/h}-c u^{M/h})^h$ with $c$ a nonzero constant. Multiply the conjugate second values over the first. If $A(t),B(t)$ are the leading coefficients of $U,V$, the Jacobian identity gives $NAB'-MA'B=0$ at degree $N+M-1$ in $w$. Thus $B^{N/h}/A^{M/h}$ is constant. Here $w$ completes $t$ to a polynomial coordinate system. Both degrees are positive in any output coordinates, since an output depending on $t$ alone would make the Keller map triangular and invertible. For a normalized outer map $J=(G,F)$ take the characteristic polynomial of multiplication by $F$ modulo $W$ over $\mathcal A[G]$. This module is free of rank the weight of $G$. Indeed the two leading forms of $W,G$ are coprime since the second is a monomial. A homogeneous basis modulo the two forms lifts to a free basis by weighted division, and the complete intersection Hilbert series gives that rank. The characteristic polynomial is the new monic equation by birationality. This proves inclusion and commutes with specialization. For output automorphisms it suffices to treat generators. Substituting the inverse of a shear fixing $u$ preserves monicity in $v$. Exchanging the two outputs requires rescaling by the nonzero constant coefficient of $u^M$ just computed. Affine scalings also require only constants. These operations generate all output automorphisms, and their inverses give equality.
* **The field.** The parametrization on a general line is immersive and birational. Over the algebraic closure of the parameter field it is the normalization of its image. Two parametrizations of this kind differ by an affine change of $w$. Centering the first output and setting the first available linear coefficient to one as in the [construction of the coefficient curve](../polynomials/base.md) removes this freedom. Consequently the field of the coefficients of $W$ is the field of the normalized pair. Indeed $W$ is obtained by elimination, and every automorphism of the algebraic closure fixing its coefficients fixes the normalized pair. The ground field has characteristic zero.

  After composition the inclusion is birational. Otherwise two distinct general image curves would acquire the same image. Both input coordinates in the normal form of the outer map vary on these curves, by the calculation of degrees for polynomial coordinates. The rotation argument below permits only finitely many such pairs. Its proof for two varying coordinates does not use the coefficient algebra.

* **Finiteness.** Use the original line parameter $w$ and the notation of [finite values on the base](../polynomials/base.md#finite-values-of-a-function-on-the-base), writing $T_\ast$ for the coefficient at exponent $1-N$ to distinguish it from the terminal polynomial. If $f,g$ are the leading coefficients of the outputs, then $Mg\thinspace df=Nf\thinspace dg$ by the constant Jacobian. Hence their leading roots $f^{1/N},g^{1/M}$ differ by a nonzero constant factor. This common root up to constants survives an elementary shear since one coordinate stays fixed. It also survives normalized outer composition by the unique highest monomial. Thus the identity $\beta=-N\ell\thinspace dT_\ast$, with $\ell=f^{1/N}$, shows that the new $T_\ast$ is an affine function of the old one with constant coefficients and nonzero slope. Here $\beta$ changes by the constant Jacobian of the outer map.

  On a general level $U=S$ the values of $V$ are the roots of the monic $W(S,v)$. They are integral exactly when all coefficients of $W$ are integral, since $S$ is indeterminate. By the level test this holds exactly where $T_\ast$ has no pole. Thus the two affine coefficient curves have the same open normalization, obtained by deleting the same poles from the common projective model. The coordinate ring of this open curve is finite over either ring by finiteness of normalization, so the intermediate inclusion is finite.

* **Specialization.** On a general level, the [disks of roots](../polynomials/base.md#a-differential-that-detects-missing-charts) give polynomial parametrizations of the specialized components. In a disk translate by the common truncation and rescale by its depth. Both outputs become integral because their values on a level root are integral and its rescaled residue is transcendental. The first reduction has degree the size of the disk. Its contribution to the monic equation is the product over these roots, hence its image equation raised to the degree of the parametrization. This accounts for every component.

  If the divisor is reduced and irreducible there is just one disk and its parametrization is birational. In the centered monic variable $z=\ell(w-w_0)$ all differences of level roots are then integral since the disk depth is nonnegative. Their sum is zero, so the roots themselves are integral. This gives integrality of the first polynomial $A(z)$, and of the second $C(z)$ by taking the polynomial part of its expansion in $A^{1/N}$.

* **Smooth points.** Suppose in addition that the reduced normalization is immersive. Its centered monic parametrization is unique up to a root of unity of order dividing $N$. Choose this rotation consistently for two branches with the same specialized equation. Then $T_\ast$ has the same limiting value $T_0$ since it is recovered by expansion at infinity. The identity $A_{T_\ast}C_z-C_{T_\ast}A_z=-N$ determines the derivatives regularly near this pair. Solve for $A_{T_\ast}$ modulo $A_z$, using coprimality of the two reduced derivatives and $\deg_z A_{T_\ast}\le N-2$, then divide to get $C_{T_\ast}$. This determines unique formal coefficient series in $T_\ast-T_0$, also after substitution of a ramified parameter by the chain rule and formal uniqueness. Thus all rational expressions in the coefficients of $W$ have the same orders on both branches up to a common scale. Their valuation rings agree, giving a single point on the normalization. On $A=S$ the speed of each simple value of $C$ is $N/A_z\ne0$, so some coefficient of $W$ has a nonzero linear term in $T_\ast-T_0$. Thus the order of $T_\ast-T_0$ is an integer in the normalized valuation, even if a root extension was used. It divides every order in the field, so equals one. This coefficient supplies a local parameter, proving smoothness.

* **Detecting a loss.** A specialized divisor pushes forward component by component with multiplicities, since its components have polynomial parametrizations and each maps birationally. Distinct images retain even the tangent information. If $W+\epsilon D$ with $\epsilon^2=0$ has unchanged image equation, pulling back gives $(W+\epsilon D)(Q_0+\epsilon Q_1)$ independent of $\epsilon$. Étaleness and the multiplicities give $\gcd(W,Q_0)=1$ when no components merge. Thus $W$ divides $D$, impossible for a nonzero variation of lower $v$-degree. Reduced irreducibility and immersivity are preserved and reflected, by positivity of multiplicities, birationality on each component and étaleness. Thus only exceptional divisors can fail to be separated. If no two of their components merge, neither points nor tangent vectors are lost. For a finite inclusion these two tests imply equality by Nakayama's lemma, first on the maximal ideals and then on the quotient of the local rings.
* Only $X,Y$ up to affine reparametrization require this test. For other projections both $X,Y$ vary on every line with constant nonzero leading coefficients. There are no degree drops, and the coefficient algebra is the full polynomial ring in the parameter. To see the field step, a nontrivial coefficient cover would ramify at a finite parameter by Riemann–Hurwitz. A plane chart there requires the vanishing order of the leading coefficient of the first output to exceed the transverse degree, by the centered chart test and the formula for $dT$. Indeed a finite value admits only index one, and a pole makes the normalized order $-\mathop{\mathrm{ord}}\nolimits(dT/dX)>1$ in the chart. The ratio is zero for these projections, and $b/a<1$ for $Y$ at zero. Thus the cover is trivial also for $Y$. At full degree the actual line image is the reduced immersive specialization. Equality of two such images is equality on the coefficient cover, unchanged by composition. Full degree and a degree drop cannot mix, since projection degrees relative to the general line are preserved. Only $Y=0$ drops for the horizontal projection, leaving just pairs in $\Delta_K$ to test for changes.
* The components in the specializations have projection degrees in the same ratio as the general image, by the top part of $W$. Actual line images have that ratio too by the degree calculation below. The no-tie argument and substitution of the corners therefore multiply numerator and denominator of $\rho$ by the same factor on changing $U$ or composing on the outside. Hence $\mathcal E(JK)=J(\mathcal E(K))$ and the set of ratios stays fixed. Each change merges at least two curves and decreases their number. This proves the bound.

The bound counts steps. It does not say how late the last one occurs, since automorphisms can be inserted. We know no example of a change under a Keller map.

**Polynomial curves with equal images (project argument, checked).** Let $K$ be normalized and let $C\ne C'$ be curves with polynomial parametrizations and $K(C)=K(C')$. Suppose neither coordinate is constant on $C$. Then $C'=R_\lambda(C)$ for

$$
R_\lambda(x,y)=\big(z_K+\lambda(x-z_K),\ \lambda^{-1}y\big),\qquad \lambda^{a-b}=1,\ \lambda\ne1 .
$$

There are only finitely many such pairs. The curve $C$ is a component of the set where $K\circ R_\lambda=K$. This set is not the whole plane, because $R_\lambda$ fixes $(z_K,0)$, where $DK$ is invertible. The remaining pairs of polynomial curves consist of vertical lines, or of the line $y=0$ and a vertical line.

*How the cases separate.* For normalization degrees $(n_1m,n_2m)$ after $K$, the scale is $a\deg X+b\deg Y\ge a+b$ when both inputs vary. It is $a$ for a nonzero horizontal line, at most $b$ for a vertical line and strictly below $a-b$ for $Y=0$. Here the ratio follows also from [proportionality of Newton polygons](../polynomials/newton.md#why-one-can-look-for-a-rectangle), after choosing a translated axis. The trapezoid gives the bounds, with strictness on $Y=0$ because no second monomial of $P$ can have the maximal signed weight $i-j$. Indeed on $P=0$ the form $Y\thinspace dX$ is exact, since $Y\thinspace dX-Q\thinspace dP$ is a closed polynomial form. A second term on that face gives a nonzero root after $X=1/t$, $Y=zt$ at $t=0$, clearing powers of $t$. A branch through that root would give a nonzero residue of $-z\thinspace dt/t$. Distinct horizontal lines have distinct images by the projection test above.

*Why the rotation is exact.* Match the parametrizations by the common normalization of the image. The comparison using $P,T(P,Q)$ works with pole orders at a single missing point, even on a curve of positive genus. Every nonconstant regular function has a pole there. Write $X',Y'$ for the partner, $\lambda,\mu$ for the leading ratios. For each earlier basis generator of index $k=w_i/g$, equality of leading terms gives $(\lambda^a\mu^b)^k=1$. These indices have gcd one. The terminal term now gives $\lambda\mu=1$.

To control lower terms set $u=1/X$, $v=1/(XY)$. By the trapezoid bounds the equations for $P$ and $T(P,Q)$, divided by their corners, solve for the ratios as power series $F,G$ in $u,v$ with constants $\lambda,\mu$. The exponent determinant above makes the linearization invertible. Differentiate the equations in the two free variables **before** restricting to the curve. On the curve the Jacobian of $(XF,YG)$ is one, since the factors $(\partial_v T)(P,Q)$ in the chain rule agree and have nonzero leading term. Here $\partial_v T$ means differentiation in the second output variable. Thus on the branch

$$
(F-uF_u-vF_v)(G-vG_v)-vF_v(uG_u+vG_v)=1 .
$$

Since $v$ vanishes faster than $u$, the pure linear coefficient of $G$ is zero. The corresponding coefficient in $P$ then gives $F=\lambda+(1-\lambda)z_K u+O(u^2,v)$. Consequently $X'-\lambda X-(1-\lambda)z_K$ is regular and vanishes at infinity, hence zero. The remaining pure powers of $u$ in $F$ therefore sum to $O(v)$ on the branch, as do their logarithmic derivatives by their first nonzero order. The Jacobian identity gives $G=\mu+O(v)$ there. Now $Y'-\mu Y$ vanishes for the same reason.

On $x\ne0$ the map $(x^2/2,y/x)$ is unchanged under $(x,y)\mapsto(-x,-y)$. This is $R_{-1}$ with center $0$, and its fixed point is missing from the domain. There every curve has the same image as its reflection.

**Curves in the self fiber product (project argument, checked).** Consider pairs of distinct points with $K_i(p)=K_i(q)$. They form a smooth surface that can gain components as $i$ grows. The number of steps at which it gains a curve **with one place at infinity** is at most

$$
\Omega(s_K)+\lvert\Delta_K\rvert .
$$

Here $s_K$ is the order of the finite cyclic group of target automorphisms $L$ of determinant one with $\deg(h\circ L\circ K)=\deg(h\circ K)$ for all polynomials $h$. The function $\Omega$ counts prime factors with multiplicity. The finite set $\Delta_K$ consists of the values $t$ for which $\deg_yP(t,y)$ is smaller than $\deg_yP(x,y)$, with $K=(P,Q)$ normalized.

*Counting the steps.* Here one place means that the normalization lacks just one point of its smooth projective completion. Write $t_i=a_i-b_i$ for the normalized data of $K_i$. The same source coordinates work throughout. Indeed a change of intermediate coordinates has a unique highest term for each coordinate, so substituting into the next normalized pair gives trapezoids on the same ray. Because the output rings decrease, their ray gcds increase under divisibility. Thus $t_{i-1}\mid t_i$.

For a new curve with all four coordinates varying, the preceding rotation argument for $K_i$ gives leading ratios $\lambda,\mu$ with $\lambda^{t_i}=1$ and $\mu=\lambda^{-1}$. Apply it also to the outer map after $K$. The two intermediate pairs have varying entries by the no-tie calculation. Thus $K(q)=L K(p)$ for a conjugate of a rotation, of determinant one. The rotation comparison for $K_i$ gives the same ordered pole degrees at $p,q$, hence also for $K(p),K(q)$ by the corner formula. The no-tie calculation in the [cancellation argument](#symmetry-and-cancellation) now forces $L$ to be triangular. The earlier digit products of index $k$ have leading multiplier $(\lambda^{t_0})^k$. Indeed the generators used with positive digits have second output degree below $n_1$ even after triangular substitution by $L$, so expand in earlier products alone. Their distinct pole orders determine the leading index. For the terminal term use $T\circ L=\theta T+B$ as in the cancellation argument. Write $d_X,d_Y$ for the two pole orders and $z=ad_X+bd_Y$. An earlier product of index $k>r$ in $B$ would give a pole of order at least $(r+1)z>rz+d_X+d_Y$, impossible since the earlier orders are distinct. Thus the leading term comes from $\theta T$ with $\theta\ne0$. Since the basis corners are distinct, $L$ preserves every pullback degree.

For clarity, the determinant-one group defining $s_K$ acts faithfully by these multipliers. Its elements are triangular by the weight calculation. Each earlier generator used in the basis retains its index and leading monomial, because its second output degree stays below $n_1$ and the pullback degree determines its index. On the earlier products the multipliers are powers $\eta^k$ of a single scalar, since products of equal leading index agree up to a scalar and lower terms, and the indices generate $\mathbb Z$. In particular $\eta^{n_1+n_2}=1$. If $\eta=1$, an element has form $(u+D(v),v+c)$. Its iterates are polynomial in the iteration parameter, giving a one-parameter action with infinitesimal generator $B(v)\partial_u+c\partial_v$. It preserves the degree filtration by polynomial interpolation. But after pullback the two derivatives of $T$ have degrees $(r+n_2)g$ and $(r+n_1)g$ by bracketing with $Q$ and $P$. A nonzero combination as above exceeds $rg+2$ since no tie is possible. This forces the generator, hence the action, to be trivial. Thus the group embeds in the roots of unity.

In particular $(\lambda^{t_0})^{s_K}=1$. Applying the same comparison with $K_{i-1}$ gives $\lambda^{t_{i-1}}\ne1$, since otherwise the two points already agreed there. Hence the order of $\lambda$ divides $t_0 d_i$ but not $t_0 d_{i-1}$, where

$$
d_i=\gcd(s_K,t_i/t_0).
$$

The divisors $d_i$ thus grow strictly at these steps, at most $\Omega(s_K)$ times.

If one coordinate is constant, one projection lands on a line. On the normalization this projection is finite because the varying coordinate has just one pole. It is locally injective on each branch because the projection of the surface is étale. Thus this is an unramified cover of an affine line, hence an isomorphism. Both projected curves now have polynomial parametrizations. The degree comparison for lines leaves only vertical lines or $Y=0$ (a line paired with itself gives only the diagonal by birationality). Each ordered identified pair contributes just one curve by matching normalizations. Among the nonempty set of vertical degree drops there are at most $\lvert\Delta_K\rvert-1$ mergers. The first identification of the horizontal axis with a vertical line can cost one more. Any further partner requires another vertical merger.

If infinitely many $J_i$ are noninvertible, the geometric degree keeps growing and new components appear infinitely often. After finitely many steps none of the new ones contains a curve with one place at infinity. On $x\ne0$ this fails for the iterates of $(x^2/2,y/x)$. Every step adds components containing vertical lines.

## Controls

The torus $(\mathbb C^\times)^2$ with monomial maps behaves like the column for $E_n$ in the first five rows. On $x\ne0$ put $E_n(x,y)=(x^n/n,\ yx^{1-n})$. These are finite étale of degree $n$ with determinant one, and $E_2$ is the map used above.

| Statement | Plane automorphisms | $E_n$ on $x\ne0$ | $\eta_d$ on $S$ | $(x^2,y^3)$ |
| --- | --- | --- | --- | --- |
| Union formula | Empty sets | Empty sets | Holds | Empty sets |
| Disjoint and ordered stages | Empty sets | Empty sets | Fails | Empty sets |
| Comparable factorizations | Holds trivially | Fails | Fails | Fails |
| Finite group of lifted symmetries | Fails | Fails | Fails | Fails |
| Common iterate of commuting maps | Fails | Fails | Fails | Fails |
| No common function after a shear | Fails | Fails | Not defined | Fails |
| Finitely many steps with new one-place curves | No such pairs | Fails | Not checked | Fails |

The entries that are not explained above come from short calculations.

* **Factorizations on $x\ne0$.** One has $E_2E_3=\Delta E_3E_2$ with $\Delta=(\tfrac43u,\tfrac34v)$. So $E_2E_3$ has the outer factors $E_2$ and $\Delta E_3$, of degrees two and three.
* **Lifted symmetries.** Independent scalings of $x$ and $y$ induce scalings of the outputs of $E_n$ and of $(x^2,y^3)$.
* **Commuting maps.** The translations $(x+1,y)$ and $(x,y+1)$, the maps $(x^n,yx^{1-n})$ for $n=2,3$, and the maps $(x^2,y)$ and $(x,y^3)$ give commuting pairs without a common iterate.
* **Shears.** The first output of $E_n$ or of $(x^2,y^3)$ is unchanged by $A_h$.
* **Towers.** Iterates of $(x^2,y^3)$ acquire pairs of points related by new diagonal scalings. Each family contains lines.

Comparability alone does not exclude a noninvertible Keller map. We know no way to force two incomparable factorizations of one plane Keller map.

## Sources

### PetFractal

Ronen Peretz. [Fractals and the two dimensional Jacobian Conjecture](https://arxiv.org/abs/1408.2378v5). Preprint, version 5, 19 October 2015. The remark after Proposition 4.13, p. 18, Remark 11.6, p. 42, and Theorem 14.14, pp. 58–59. The paper claims a proof of JC(2) on p. 1. Only the passages cited here were compared, and none of its later claims is used.
