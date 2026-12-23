# How large is the space of plane Keller maps?

[Survey](../../README.md) · [Statements and existence](../README.md#statements-and-existence) · [Notation](../../guides/README.md) · [Sources](#sources)

Could dimension alone force a counterexample? Put all maps of degree at most $d$ in coefficient space. If the determinant-one locus has larger dimension than its automorphism locus, the difference is nonempty. This is one of the suggestions in [Peretz, pp. 180–183](#peretzvar). There is also a proof strategy in the opposite direction. If the dimensions agree and the larger space is irreducible, closedness of the automorphism locus settles that degree bound. See [Bass, Connell and Wright, I, Corollary (1.6) and Remark (1.7)](scope.md#bcw).

The plane presents a difficulty for **both** arguments. [Furter](#furter) proves reducibility of the automorphism variety from degree bound four onwards. A calculation in [Q0122](../../cases/Q0122.md), also given in [Adachi, Theorem 1.1](#kellerdim), gives equality of the two dimensions at every degree bound $d$. It also bounds the dimension of the locus where a counterexample could still occur. In the normalization below this first bound is $\lfloor2d/3\rfloor$. A [later preprint](#kellerbounds) lowers it to $\lfloor d/4\rfloor+2$ and shows that every irreducible component of that locus has dimension at least $6$. We give the first argument in detail and the decisive steps of the second.

Both are preprints. See the [note on preprint disclosures](../../guides/README.md#preprint-disclosures). Both bounds concern a set that is **not known to be nonempty**.

## The ambient space matters

Work over $\mathbb C$. For $d\ge2$ let

$$
\begin{aligned}
\mathcal J_d&=\lbrace F=(P,Q):\deg F\le d,\ J(P,Q)=1,\\
&\hspace{38mm} F(0)=0,\ DF(0)=I_2\rbrace,\\
\mathcal A_d&=\lbrace F\in\mathcal J_d:F\text{ is an automorphism}\rbrace,\\
\mathcal N_d&=\mathcal J_d\setminus\mathcal A_d.
\end{aligned}
$$

Write $\dim S$ for the dimension of the Zariski closure of $S$ in coefficient space, with $\dim\varnothing=-\infty$.

**Comparison with the two preprints.** They write $J_d^0$ and $G_d^0$ for the spaces $\mathcal J_d$ and $\mathcal A_d$ used here. Their $J_d$ and $G_d$, without the superscript, impose determinant one but leave $F(0)$ and $DF(0)$ free. This adds [two parameters for the value and three for the linear part](#what-changes-with-the-normalization), so every dimension there is larger by five. For example, their bounds $\lfloor d/4\rfloor+7$ and $11$ are $\lfloor d/4\rfloor+2$ and $6$ in this chapter.

**Closedness.** For a plane automorphism of degree at most $d$, either inverse coordinate $G_i$ has degree at most $d$. Its zero locus is the image of a coordinate line, parametrized isomorphically by polynomials of degree at most $d$. A general affine line meets it with length $\deg G_i$, bounded by the degree of the equation pulled back to the parameter. For a normalized pair the coefficients of the formal inverse through degree $d$ depend polynomially on the input coefficients. Requiring this truncation to be a two-sided inverse gives finitely many equations. Hence $\mathcal A_d$ is closed. In every dimension this is [Bass, Connell and Wright, I, Corollary (1.6), p. 294](scope.md#bcw). Later proofs are in [Peretz, Theorem 3.1](#peretzvar), [Jelonek, Lemma 2.1](#jelonekcomp) and [Xavier, §2](#xaviercomp). Compare the [inverse degree criterion](../inversion/inversion.md).

**Components.** On each irreducible component either every map is invertible or a dense open subset consists of counterexamples. In arbitrary dimension [Xavier, Theorem 1.1](#xaviercomp) and [Jelonek, Lemma 2.1 and Theorem 2.2](#jelonekcomp) discuss this dichotomy without fixing the value or differential. Jelonek also gives a lower bound $n^2-1$ on the dimension of a component in that space, by composing on the source with linear maps of determinant one. For $n=2$ this is $3$. Composing on the target instead, with translations and linear maps of determinant one, gives $5$ at once. These five parameters are the ones removed by our normalization. For a component containing a nonautomorphism, [affine changes of the source](#affine-symmetries-and-a-lower-bound) contribute six more, so its dimension is at least $11$ in that space and at least $6$ in $\mathcal J_d$. The dichotomy follows directly from closedness. It gives no rule to decide which side a component occupies.

**Connectedness.** Every normalized pair lies on a polynomial path to the identity,

$$
F_t(X)=t^{-1}F(tX),\qquad F_0(X)=X.
$$

This works because a degree $j$ term gets multiplied by $t^{j-1}$. Every component contains the identity. Indeed choose a point belonging to it alone and take the closure of the path through that point, which is irreducible. If the point represents a counterexample, every $t\ne0$ on this path still represents one. The same deformation appears in [Borisov, Gabber and Vasiu, Proposition 26.7 and Corollary 26.9](../finite-maps/covers.md#bgv). See their Lemmas 26.3 and 26.10 for closed embeddings and closed bounds on geometric degree. Their Theorem 26.17 distinguishes smoothness of the determinant scheme from connectedness. In characteristic zero the scheme without normalization is singular when both dimension and degree bound exceed one.

**Which tangent space?** At the identity the linear term in the determinant is the divergence, as in [Borisov, Gabber and Vasiu, (42)](../finite-maps/covers.md#bgv). For the normalized equations an infinitesimal variation of degree $j\ge2$ with zero divergence comes from a homogeneous Hamiltonian of degree $j+1$. Indeed the corresponding closed polynomial one-form integrates by the Euler formula used below. The tangent space to these equations at the identity therefore has dimension

$$
\sum_{j=2}^d(j+2)=\frac{d^2+5d-6}{2}.
$$

This calculation retains the scheme structure and gives a large tangent space at one common point. The upper bound in Step 1 instead uses a point with two leading directions. Controlling the dimension of a possible smaller component requires an estimate away from the identity.

For limits of a **fixed rational map** under moving coordinates, see [the specialization criterion](../curves/specialization.md). Its restriction on branch curves is independent of this tangent calculation.

### The same equations over the dual numbers

[Furter, Proposition 2 and its corollary](#furterdual) uses the same normalization in the functor $J_{2,d}$. An infinitesimal example explains why one must specify the base ring in the inverse-degree argument. For $d\ge3$ and $\epsilon^2=0$ over $\mathbb C$, set

$$
F(x,y)=\big(x+\epsilon x^d,\ (1-d\epsilon x^{d-1})y+x^2\big).
$$

The determinant is $1$ and the inverse is

$$
\begin{aligned}
x&=u-\epsilon u^d,\\
y&=(1+d\epsilon u^{d-1})v-u^2-(d-2)\epsilon u^{d+1}.
\end{aligned}
$$

Thus over $\mathbb C[\epsilon]/(\epsilon^2)$ the inverse has degree $d+1$. The inverse test with degree bound $d$ for complex points above need not hold for families over a nonreduced base. In particular, if **every complex point** at this bound is invertible, the coefficient scheme cannot be reduced. The indicated coefficient of degree $d+1$ in the formal inverse would vanish on all closed points but has a nonzero value over the dual numbers. Furter states nonreducedness for $3\le d\le100$ using a result on bounded degrees. The example and the conditional inference suffice here. See also [Furter's later account, §§4.2–4.3](#furterhdr) for the convention allowing translations and arbitrary determinant-one linear parts.

### Density in the ambient space

[Pissolato, Lemma 3.8 and Theorem 3.9](#pissolato) works in the space of **all** polynomial tuples with prescribed component degree bounds $d_i\ge1$. On the dense open set in the proof, the homogeneous parts of degrees $d_i$ in the respective components have no common projective zero. For a tuple there, the equations of any fiber have no common point at infinity. Thus the map is proper, and a Keller map there must be an automorphism. In fact if some $d_i>1$, this open set misses the Keller locus. Bézout would give $\prod_i d_i$ points counted with multiplicity in a general fiber, whereas an automorphism has degree one on function fields. A dense open set in the ambient vector space can therefore say very little about a particular closed locus.

## A dimension bound in the plane

**Project result, first bound ([Q0122](../../cases/Q0122.md), Theorem 870).** Compare [Adachi, Theorem 1.1](#kellerdim). With the normalization above and $d\ge2$,

$$
\dim\mathcal J_d=\dim\mathcal A_d=d,\qquad
\dim\mathcal N_d\le\lfloor 2d/3\rfloor.
$$

Every component of dimension $d$ consists of automorphisms. Steps 1–4 prove these statements. The equality is unchanged. The bound on $\mathcal N_d$ is superseded for $d\ge6$ by [the bound from the first Newton edge](#the-first-newton-edge-and-a-smaller-upper-bound), whose proof builds on the same steps.

Two steps use plane geometry. The first restricts weighted leading forms. The second counts the parameters of a shear.

### Step 1. The tangent equation at a map with two directions

Take a pair of exact degree $d$. Suppose a nonzero top part, say $P_d$, has at least two distinct linear factors up to scalars. Let $g$ be the gcd of their multiplicities, including all factors, and $h=d/g$.

A first-order change $(a,b)$ has degrees at most $d$ and no constant or linear terms. Linearizing the determinant equation gives

$$
da\wedge dQ+dP\wedge db=0.
$$

The closed form $a\thinspace dQ-b\thinspace dP$ has a unique polynomial primitive $H$ vanishing at zero. Contract each homogeneous part with the Euler field and divide by its weight. Only degrees three through $2d$ occur in $H$. Since $J(P,Q)=1$,

$$
dH=a\thinspace dQ-b\thinspace dP,\qquad J(P,H)=a,\qquad J(Q,H)=b.
$$

This is an injection of the linearized solution space into polynomials. If $H$ has top degree $r$, then $d+r-2>d$ forces $J(P_d,H_r)=0$. Euler's identity gives $H_r^d/P_d^r$ constant. Thus $h$ divides $r$ and for fixed $r$ the possible leading forms lie on one line. Filter the solutions by the degree of $H$. Each allowed degree contributes at most one dimension, giving the upper bound

$$
\left\lfloor\frac{2d}{h}\right\rfloor-\left\lfloor\frac{2}{h}\right\rfloor.
$$

Step 2 will give $h\ge3$. Linearization bounds local dimension even if the defining equations cut out a nonreduced scheme.

### Step 2. The shape of a leading form

There are precedents for the ingredients of this step. [Abhyankar, (18.13) and (18.15)](../polynomials/newton.md#abh), shows that a leading form has at most two distinct linear factors. His (19.2)–(19.3) lower the degree of one polynomial by a triangular change. [Oka, Theorem 3.2](#okaboundary) gives a rational Jacobian mate for the weighted initial form at an outside face or vertex. His §4.2 reduces a Newton diagram by triangular changes. For the dimension question we need to control both coordinates through a succession of such changes and count the parameters lost. [Step 3](#step-3-count-all-consecutive-shears-in-one-direction-together) explains why the count is made for a whole direction at once.

Temporarily allow any nonzero constant determinant $c$. Let $\deg P=m\ge2$. We need two facts.

* If $P_m$ has several distinct factors then, in linear coordinates, it equals $c_1 X^A Y^B$ with $A\ne B$ and $A,B\ge2$. No term has $X$-exponent greater than $A$ or $Y$-exponent greater than $B$.
* If $P_m=c_1X^m$, a shear $Y\mapsto Y+\lambda X^s$ with $2\le s\le m$ lowers the degree of $P$ and also that of $Q$, except when $Q$ is affine in $X$ alone, in which case it stays affine.

The proof uses the [weighted differential equation](../polynomials/newton.md#what-an-edge-can-forbid). For coprime positive weights $\rho,\sigma$, set $X=w^\rho z$, $Y=w^\sigma$ and write $P=w^R p(z)+\cdots$ in descending powers. There is a polynomial $U$ in $z$ satisfying

$$
U'-\nu(p'/p)U=1,\qquad \nu=(\rho+\sigma)/R.
$$

Indeed set $T=P^{1/R}$ and expand $w$ as a Laurent series in $T$ over $\mathbb C(z,p^{1/R})$. From $dP\wedge dQ=c\thinspace dX\wedge dY$ one gets

$$
(\partial_zQ)_T=-\frac{c\sigma}{R}
\thinspace w^{\rho+\sigma-1}T^{1-R}\partial_T w.
$$

At $T^{\rho+\sigma-R}$ the coefficient gives, after division by a nonzero constant, $q'=p^{-\nu}$. The conjugate average of $p^\nu q$ is a rational solution. A finite pole of order $l>0$ would require $-l-\nu\mathop{\mathrm{ord}}\nolimits p=0$ there, impossible. The polynomial solution vanishes at every root of $p$. At a root of multiplicity $b$ the constant term in the equation excludes $\nu b=1$. If $\deg U>1$, comparing leading terms at infinity gives $\deg U=\nu\deg p$.

For ordinary degree use general coordinates with $\deg p=m$ and $\nu=2/m$. There are at most two roots. If two occur, equal multiplicities are excluded. After choosing their lines as coordinates, write $P_m=c_1 X^A Y^B$. If a term has $Y$-exponent greater than $B$, increase $\sigma/\rho$ from one until the first tie with the corner. Now $\sigma>\rho$, $\deg p=A$ and $R=\rho A+\sigma B$. The exponents in $p$ are congruent modulo $\sigma$, and at least two terms occur, so the nonzero roots include an orbit of size $\sigma$. Hence

$$
\sigma\le\deg U=\frac{(\rho+\sigma)A}{\rho A+\sigma B}
<1+\sigma/\rho.
$$

This forces $\rho=1$ and $\deg U=\sigma$. There is room for just one orbit of roots and no root at zero, so $p$ is proportional to $(z^\sigma-\gamma)^l$ with $\gamma\ne0$. Then $\nu l=1$, impossible. Interchanging the axes gives the other exponent bound.

If $B=1$, write $P=a(X)Y+b(X)$ with nonconstant $a$. In $\mathbb C(X)[P]$ the derivative of $Q$ at fixed $P$ equals $-c/a(X)$. Hence $Q=\psi(P)+r(X)$ with $\psi$ polynomial over $\mathbb C$ and $r$ rational. But $r=Q-\psi(P)$ is polynomial, so it cannot have derivative $-c/a(X)$. Similarly $A\ne1$. The two distinct positive multiplicities, divided by their gcd, sum to at least three as needed in Step 1.

It remains to consider $P_m=c_1 X^m$. Some term involves $Y$ by the determinant condition. At the first tie as above, $\deg p=m$ and $R=\rho m$, so $\deg U=1+\sigma/\rho$ forces $\rho=1$. Write $s=\sigma$. There is one nonzero orbit since $1+s<2s$. The top weighted form is

$$
c_1 X^j(X^s-\gamma Y)^l,\qquad \gamma\ne0,\quad l>0.
$$

In particular $s\le m$. Let $N$ be the highest weight of $Q$. If $m+N>1+s$, the two top weighted forms have zero Jacobian. Weighted Euler gives proportional powers, so the top of $Q$ has a pure $X^N$ term and a factor $X^s-\gamma Y$. Thus $\deg Q=N$. Substituting $Y+X^s/\gamma$ for $Y$ drops the ordinary degrees of both polynomials. Terms of lower weight have ordinary degree after substitution at most their weight. If $m+N\le1+s$, then $m=s$, $N=1$ and $Q$ is affine in $X$ alone. This proves both facts.

### Step 3. Count all consecutive shears in one direction together

If the part of degree $d$ is a pure power of a linear form $X$, keep this direction and repeat the preceding descent until the degree is one or the highest part is no longer a power of that same $X$. When both coordinates have the same degree greater than one, their top parts are proportional by the vanishing bracket. At degree one the normalized pair is the identity and the first row of the table applies. Combining the shears and reversing them gives

$$
F=F'\circ S,\qquad S(X,Y)=(X,Y+b(X)),\qquad
b\in X^2\mathbb C[X].
$$

Here $r=\deg F'<d$ and $s=\deg b\ge2$. Express $S$ back in the original coordinates. It fixes zero and has identity derivative, so $F'$ is still normalized. The combined polynomial cannot vanish because the degree dropped.

| Leading form after descent | Degree of the original pair | Additional parameters for fixed $F'$ |
| --- | --- | --- |
| Some nonzero part of degree $r$ is not divisible by $X$ | $d=sr$ | At most $s$ |
| Every part of degree $r$ is divisible by $X$ | $d\ge r+2(s-1)$ | At most $s-1$ |

For the first row, the $Y^r$ term after substitution supplies the degree $sr$ without cancellation. The line $X$ varies in a projective line. Choosing a complement on either of two affine charts leaves $s-1$ coefficients of $b$. Indeed replacing $X,Y$ by $aX,cY+eX$ only changes $b$ to $cb(X/a)$ in the new coordinates.

In the second row $X$ must be a factor of a fixed leading form, so its possible directions form a finite set. By the stopping rule and Step 2 a nonzero top part has the shape $c_1X^A(Y')^B$ for an independent $Y'$ with $A+B=r$ and $B\ge2$. The rectangular support bound in these coordinates makes the degree of this coordinate after substitution exactly $A+sB$. This gives the second row.

### Step 4. Induction on the degree bound

The degree-one space consists of the identity. A quadratic Keller map is injective by the [quadratic chord identity](scope.md#how-far-one-short-argument-goes). Here the inverse can also be read off directly. The bracket of the quadratic parts vanishes, so by homogeneity they span a line. Write $F=\mathrm{id}+vH_2$ with $v$ a constant vector and $H_2$ homogeneous quadratic. The linear part of the determinant condition gives $v\cdot\nabla H_2=0$. Hence $H_2$ is constant on lines parallel to $v$, and the inverse is $\mathrm{id}-vH_2$. A nonautomorphism must therefore have degree at least three, which is enough for this induction. More is true. Repeating the descent of Step 2 in whatever direction occurs must end at a nonautomorphism with two directions. Its two multiplicities are distinct and at least two, so the degree is at least five. [The first Newton edge](#why-the-index-is-at-least-two) raises this to twelve.

Lower-degree points are covered by induction. At degree exactly $d$, Step 1 bounds the local dimension in the two-direction case by $\lfloor2d/3\rfloor$. For the rest, the rows in Step 3 have only finitely many possible $r,s$. For each choice the parameter sets are constructible. Degree, divisibility and normalization are coefficient conditions, and invertibility has the closed test above. Use projection to $F'$ and the bound on its fibers.

For all maps the first row gives $d$ parameters at most when $r=1$, and otherwise $r+s\le rs=d$. The second gives $r+s-1\le d$. For nonautomorphisms $F'$ is itself a nonautomorphism, so $r\ge3$. The extra dimensions fit in the increment of the bound because

$$
\frac{2r(s-1)}{3}\ge s\quad\text{in the first row},\qquad
\frac{2(d-r)}{3}\ge s-1\quad\text{in the second}.
$$

Finally take $F'=\mathrm{id}$ and $\deg b=d$. The direction is recovered from the top part and the coefficients are then unique on a chosen chart. These automorphisms supply the lower bound $d$. If a component of dimension $d$ contained a nonautomorphism, its open subset of nonautomorphisms would have dimension $d$, contradicting the upper bound. This completes the calculation.

## The first Newton edge and a smaller upper bound

**Upper bound ([Adachi, Theorem 1.1](#kellerbounds)).** For every $d\ge2$,

$$
\dim\mathcal N_d\le\lfloor d/4\rfloor+2.
$$

Equivalently, every irreducible component of $\mathcal J_d$ containing a nonautomorphism has at most this dimension. The bound is smaller than $\lfloor2d/3\rfloor$ exactly for $d\ge6$.

Step 1 allowed a potential $H$ to have any degree $hk$ with $1\le k\le2g$. The new input is a second restriction on $k$. It comes from an edge of the Newton polygon next to the corner given by the leading form. Except in the induction at the end, this section concerns maps with two directions. An automorphism of degree at least two has only one direction, and no Keller map with two directions is known.

### Normal form and the first edge

Let $F$ have exact degree $d$ and two directions. From here on $a,b$ are exponents. They are unrelated to the tangent vector $(a,b)$ in Step 1. If necessary replace $(P,Q)$ by $(Q,-P)$. Then subtract a multiple of the first component from the second and change the source coordinates linearly with determinant one. Steps 1 and 2 give

$$
\begin{gathered}
P_d=c_1(x^ay^b)^g,\qquad Q_{hj}=c_2(x^ay^b)^j,\qquad \deg Q=hj,\\
1\le a\lt b,\quad \gcd(a,b)=1,\quad h=a+b,\quad d=hg,\quad 1\le j\lt g,
\end{gathered}
$$

with $c_1c_2\ne0$. The supports of $P$ and $Q$ lie in the rectangles with upper right corners $(ag,bg)$ and $(aj,bj)$. The [normal form in the Newton chapter](../polynomials/newton.md#why-one-can-look-for-a-rectangle) has $a>b$ and $\deg P\lt\deg Q$. Exchange both the axes and the components to compare. The case $j\mid g$, excluded there by a reduction, is allowed here.

Give $x^iy^k$ the weight $\rho i+\sigma k$ for coprime integers $\rho>0\ge\sigma$. Start at $(\rho,\sigma)=(1,0)$ and let $p_0(y)$ be the coefficient of $x^{ag}$ in $P$. Write $q_0(y)$ for the coefficient of $x^{aj}$ in $Q$. The coefficient of $x^{a(g+j)-1}$ in the bracket vanishes, so $gp_0q_0'-jp_0'q_0=0$. Hence $q_0^g$ is proportional to $p_0^j$.

* If $p_0$ has at least two distinct roots, keep the weight $(1,0)$.
* Otherwise translate $y$ so that $p_0$ is a multiple of $y^{bg}$. The same translation makes $q_0$ a multiple of $y^{bj}$. Increase $-\sigma/\rho$ from zero until a second term of $P$ or $Q$ has the same weight as its corner. This happens before $-\sigma/\rho$ reaches $a/b$. Indeed $P(x,0)$ and $Q(x,0)$ are not both constant, since otherwise $J(P,Q)$ would vanish on $y=0$. A term $x^i$ of $P$ with $i\ge1$ reaches the weight of the corner at the ratio $(ag-i)/(bg)\lt a/b$, and similarly for $Q$.

The edge of $P$ selected in this way is its **first edge**. Put $\omega=\rho a+\sigma b>0$ and let $P_w,Q_w$ be the parts of largest weight, which is $g\omega$ and $j\omega$. Since the weights are positive and $\sigma\le0$, the variable $x$ divides both forms. Their bracket is then divisible by $x$. It cannot be the constant $1$, so it vanishes. As in Step 1, $P_w^j$ and $Q_w^g$ are proportional.

Let the **index** $L$ be the least $i\ge1$ for which $P_w^i$ is a $g$-th power up to a scalar. By unique factorization, $P_w^i$ has this property exactly when $L\mid i$. Hence

$$
P_w=c\thinspace E^{g/L},\qquad L\mid g,\quad L\mid j .
$$

The polynomial $E$ has the term $x^{aL}y^{bL}$ and at least one further term. All further terms have exponents $(aL+n\sigma,\ bL-n\rho)$ with $n\ge1$. In particular $\rho\le bL$.

### Why the index is at least two

Put $p(z)=P_w(1,z)$ and $\nu=(\rho+\sigma)/(g\omega)$. The equation of Step 2,

$$
U'-\nu(p'/p)U=1,
$$

again has a polynomial solution. [Makar-Limanov, equation (1)](../polynomials/newton.md#mlpolygon), has it in equivalent form, and [the Newton chapter](../polynomials/newton.md#what-an-edge-can-forbid) compares notations. [Adachi, Lemma 2.2](#kellerbounds), proves it for $\sigma\le0$ without fractional powers. As before, $U$ vanishes at every root of $p$, and $\deg U=\nu\deg p$ if $p$ has two distinct roots. There is one more consequence.

**A residue test.** If a polynomial $f$ has at least two distinct roots, then $\nu p'/p\ne f'/f$. Otherwise the equation says $(U/f)'=1/f$. A simple root of $f$ would give $1/f$ a nonzero residue, so all roots are multiple. The poles of $U/f$ then have total order $\deg f$ minus the number of distinct roots, at most $\deg f-2$. At infinity $U/f$ minus a constant vanishes to order $\deg f-1$. A nonconstant rational function has as many zeros as poles, a contradiction.

**The case of negative σ.** The exponents of $p$ are congruent modulo $\rho$. Here $\rho>-\sigma\ge1$, so a nonzero root produces $\rho\ge2$ distinct ones. Averaging $\zeta^{-1}U(\zeta z)$ over the $\rho$-th roots of unity $\zeta$ gives a solution of the same degree with exponents congruent to $1$ modulo $\rho$. Therefore

$$
\deg U=\frac{b(\rho+\sigma)}{\omega}\equiv1\pmod\rho .
$$

Since $b(\rho+\sigma)=\omega+\rho(b-a)$, it follows that $\omega\mid b-a$. The companion identity $a(\rho+\sigma)=\omega-\sigma(b-a)$ and $\gcd(a,b)=1$ then give $\omega\mid\rho+\sigma$. With the integers $\mu=(b-a)/\omega$ and $\tau=(\rho+\sigma)/\omega$,

$$
a\tau=1-\sigma\mu,\qquad b\tau=1+\rho\mu .
$$

If $L\mid\tau$, then $f=E(1,z)^{\tau/L}$ satisfies $\nu p'/p=f'/f$, which the residue test excludes. So $L\nmid\tau$, and in particular $L\ge2$.

**The case of weight (1, 0).** Now $\deg U=b/a$ is an integer, so $a=1$ and $\nu=1/g$. If $L=1$, then $f=E(1,z)$ violates the residue test. Again $L\ge2$.

Since $L$ divides both $g$ and $j\lt g$, we get $g\ge2L\ge4$ and $d=hg\ge12$. By descent every nonautomorphism has degree at least twelve.

**What was known.** [Makar-Limanov and Trakhtenberg, pp. 8–11](#mltmate), write the leading edge as a proper power and give the slope and divisibility calculation for a descending edge, $\sigma\lt0$. Their $\delta$ and $l_0$ play the roles of $L$ and $\tau$. [Guccione, Guccione and Valqui, Proposition 5.14 and Theorem 7.6](../polynomials/newton.md#ggvshape), give related restrictions on regular corners of their $(m,n)$-pairs. For example Proposition 5.14 assumes the leading bracket vanishes and its factor count exceeds one. A comparison requires identifying the relevant corner after the change of axes and checking the pair hypotheses. The argument above includes $j\mid g$ and uses the edge equation directly. Much stronger degree restrictions are also known. The last paper reproves Heitmann's theorem that $\gcd(\deg P,\deg Q)\ge16$ for every counterexample. [Furter, §6, p. 15](#furter), quotes Moh's theorem for all degrees through $100$. Later claims and their status are compared under [the degree of a counterexample](../polynomials/newton.md#how-large-must-a-counterexample-be). The bound twelve is used here only because it follows from the same calculation.

### Which potential degrees remain

Fix $a,b,g,j$ as above. The maps in $\mathcal J_d$ of exact degree $d$ with these data form a constructible set, a **stratum**. There are finitely many strata for each $d$. Let $Z$ be an irreducible locally closed subset of a stratum, and take $\rho,\sigma,\omega,L$ from its generic point.

**Claim ([Proposition 3.3](#kellerbounds)).**

$$
\begin{aligned}
\dim Z&\le\big\lvert\lbrace k:1\le k\le2g,\ L\mid k\ \text{or}\ k\omega\le\rho+\sigma\rbrace\big\rvert\\
&\le\frac{2g}{L}+(b-a)(L-1).
\end{aligned}
$$

A tangent direction at the generic point is a derivation $\xi$ of the function field of $Z$, extended to a finite extension containing the normalizing coordinates. Over the extension field the space of such derivations has dimension $\dim Z$ by separability. A derivation killing the coefficients of the generic $F$ is zero, since those coefficients generate the function field before extension. Step 1 attaches to it a potential $H$ of degree $hk$, with one possible leading form up to scalar for each $k$. Only the first component $P=F_i\circ\phi$ is used here, with $\phi$ the varying affine source change of determinant one. The chain rule adds a vector field $(D\phi)^{-1}\xi\phi$. Its linear part has trace $\xi(\det D\phi)/\det D\phi=0$, so the field is $(B_y,-B_x)$ for a polynomial $B$ of degree at most two. Thus $K=H\circ\phi+B$ has leading form transported by $D\phi$, a multiple of $(x^ay^b)^k$ since $hk\ge3$, and

$$
\xi P=J(P,K).
$$

The decisive observation is that $\xi$ acts on coefficients only, so **no new monomial can appear in** $\xi P$. Its weight is therefore at most $g\omega$. On the other hand $K$ contains $x^{ak}y^{bk}$, of weight $k\omega$. Suppose $k\omega>\rho+\sigma$. If the bracket of $P_w$ with the top weighted form $K_w$ were nonzero, $J(P,K)$ would have a term of weight at least

$$
g\omega+k\omega-(\rho+\sigma)>g\omega .
$$

So this bracket vanishes. Powers of $K_w$ and $P_w$ are proportional, and comparing ordinary degrees shows that $K_w$ has weight exactly $k\omega$. Thus $K_w^g$ is proportional to $P_w^k$. By the definition of the index, $L\mid k$.

For the second inequality, there are $2g/L$ multiples of $L$. The remaining $k$ are at most $(\rho+\sigma)/\omega$. From $\rho\le bL$ and $\omega\ge1$,

$$
\frac{\rho+\sigma}{\omega}=\frac{(b-a)\rho}{b\omega}+\frac1b\le(b-a)L+\frac1b .
$$

For $\sigma\lt0$ this estimate is on p. 11 of [Makar-Limanov and Trakhtenberg](#mltmate). At most $(b-a)(L-1)$ integers up to $(b-a)L$ are not multiples of $L$. These small $k$ are only counted. The argument does not exclude them.

### Two cases that need another reduction

**When $j$ divides $g$.** Then $P_d$ is a multiple of $Q_{hj}^{g/j}$. Subtract $\lambda Q^{g/j}$ from $P$ to cancel the degree $d$ terms. Conjugate this target shear back by the target linear change and apply it to $F$ in the original coordinates, obtaining $\Gamma$. It preserves normalization since $g/j\ge2$. The linear form $\pi$ on the target giving the lower-degree component stays fixed, so $\deg(\pi\circ\Gamma)=e=hj$. There are two cases.

* If $\deg\Gamma=e$, then $e\le d/2$. Recovery needs at most the direction of $\pi$ and one shear coefficient.
* If $d_1=\deg\Gamma>e$, the unique direction of linear forms lowering the degree of $\Gamma$ recovers $\pi$ up to scalar. The leading bracket with an independent component vanishes. In the normalizing axes the multiplicity of the first linear factor in that component's leading form is $ajd_1/e=ad_1/h$. As $\gcd(a,h)=1$, this gives $h\mid d_1$ and $d_1\le d-h$. Only the shear coefficient is needed.

For fixed $h\ge3$ and $d>h$, the nonautomorphisms in all strata with $j\mid g$ therefore have dimension at most

$$
\max\big(\dim\mathcal N_{d-h}+1,\ \dim\mathcal N_{\lfloor d/2\rfloor}+2\big).
$$

This is [Proposition 4.1](#kellerbounds).

**When $h=3$ and $L=2$.** Here $(a,b)=(1,2)$. If $\sigma\le-1$, then $\rho=\omega-2\sigma\le4$ gives $\sigma=-1$. The two relations become $\tau=1+\mu$ and $2\tau=1+\rho\mu$, so $(\rho-2)\mu=1$ and $\tau=2$. This contradicts $L\nmid\tau$. The weight is therefore $(1,0)$ and $\deg U=2$. Hence $p_0$ has exactly two roots, and index two forces

$$
p_0=c\thinspace(y-y_1)^{g/2}(y-y_2)^{3g/2},\qquad y_1\ne y_2 .
$$

Move $y_2$ to zero, write $y_0=y_1-y_2$ and repeat the construction from $(g,3g/2)$, with $(2,3)$ and $g/2$ in place of $(a,b)$ and $g$. The second weight $(\rho,\sigma)$ has $\sigma\lt0$ and $-\sigma/\rho\lt2/3$. For index one only $(2,-1)$ and $(3,-1)$ remain by $\rho\le3$. In the first case $p$ is proportional to $(z^3+cz)^{g/2}$ with $c\ne0$ and the exponent $\nu$ times the multiplicity at zero equals one, impossible in the edge equation at a root of $U$. In the second case $p$ is proportional to $(z^3+c)^{g/2}$, while $U$ has degree two and must vanish at three distinct roots. Thus the second index $L_2\ge2$ divides $g/2$ and $j/2$, and $g\ge4L_2$.

For $k\ge2$ the first edge gives $\deg_x K=k$ and $([x^k]K)^g$ proportional to $p_0^k$. Thus $k$ is even and $[x^k]K$ is proportional to $(y-y_0)^{k/2}y^{3k/2}$. In particular $(k,3k/2)$ occurs. Write $\omega_2=2\rho+3\sigma$ and let $W$ be the largest second weight in $K$. If $(k/2)\omega_2>\rho+\sigma$, then $W\ge(k/2)\omega_2$ and the same bracket argument gives proportional powers of the second leading forms. Now compare degrees in **$x$**. The second leading form of $P$ has degree $g$ in $x$, so

$$
 gW\le k(g/2)\omega_2 .
$$

Hence $W=(k/2)\omega_2$, and $L_2\mid k/2$. For the other even $k$ the estimate above with $b-a=1$ gives $k\le2L_2$. The surviving values are $k=1$, even $k\lt2L_2$, and multiples of $2L_2$ up to $2g$. Counting them gives [Proposition 4.2, pp. 13–16](#kellerbounds),

$$
\dim Z\le L_2+\frac g{L_2}\le\frac g2+2=\frac d6+2 .
$$

### Induction for the smaller bound

This replaces the estimate for nonautomorphisms in Step 4. Assume $\dim\mathcal N_m\le\lfloor m/4\rfloor+2$ for $m\lt d$. The case $m=1$ is empty.

**Two directions.** Every nonempty stratum has $d\ge12$, $L\ge2$ and $g/L\ge2$. If $j\nmid g$, then even $g/L\ge3$. Indeed $g=2L$ together with $L\mid j\lt g$ would give $j=L$, a divisor of $g$. Use $b-a\le h-2$ in the third row.

| Strata | Input | Bound, at most $d/4+2$ in each row |
| --- | --- | --- |
| $h\ge4$, $j\mid g$ | Target shear and induction | $\max(\lfloor(d-h)/4\rfloor+3,\ \lfloor d/8\rfloor+4)$ |
| $h\ge8$, $j\nmid g$ | All $k\le2g$ | $2g=2d/h$ |
| $4\le h\le7$, $j\nmid g$ | $g/L\ge3$ | $2g/L+(h-2)(L-1)$ |
| $h=3$, $L\ge3$ | $b-a=1$ | $2g/L+L-1$ |
| $h=3$, $L=2$ | Second edge | $d/6+2$ |

For the third and fourth rows subtract $d/4=hL(g/L)/4$. The difference does not increase with $g/L$, so it suffices to test $g/L=3$ and $g/L=2$ respectively. This gives $8-h+L(h/4-2)\le4-h/2$ and $3-L/2$, both at most two.

**One direction.** Write $F=F'\circ S$ as in Step 3. The map $F'$ is a nonautomorphism of degree $r$, so $r\ge12$. By induction it is enough that the parameters of $S$ number at most $(d-r)/4$. In the first row of the table in Step 3,

$$
\frac{d-r}{4}=\frac{r(s-1)}4\ge3(s-1)\ge s .
$$

In the second row $d-r\ge(s-1)B$, where $B$ is a multiplicity in a leading form of $F'$ with two directions. It is a multiple of the integer $g$ belonging to $F'$, so $B\ge4$ and $(d-r)/4\ge s-1$. This completes the induction.

**Where the argument stops.** The integers $L$ and $2L_2$ divide $g$ and $j$. The two divisibility conditions therefore never exclude a $k$ divisible by $\gcd(g,j)$. The resulting bound is linear in $d$ and does not show that $\mathcal N_d$ is empty.

## Affine symmetries and a lower bound

**Lower bound ([Adachi, Theorem 1.1](#kellerbounds)).** Every irreducible component of $\mathcal J_d$ containing a nonautomorphism has dimension at least $6$. The bound is for components. It does not apply to a smaller family inside one.

The group $\mathrm{Aff}_2$ of invertible affine maps of the source has dimension six. The idea is to move a nonautomorphism by this group and show that only finitely many elements fix it. For $\alpha\in\mathrm{Aff}_2$ and $F\in\mathcal J_d$ put

$$
\alpha\cdot F=\mathrm{norm}(F\circ\alpha^{-1}),\qquad
\mathrm{norm}(G)=DG(0)^{-1}(G-G(0)).
$$

This is an algebraic action on $\mathcal J_d$ that preserves the degree and invertibility. To find its infinitesimal stabilizer, take $\alpha=\mathrm{id}+\epsilon V$ with $\epsilon^2=0$ and an affine vector field $V$. Let $W$ consist of the terms of degree at most one in $DF\cdot V$. Then

$$
\alpha\cdot F=F+\epsilon\thinspace(W\circ F-DF\cdot V).
$$

The Lie algebra of the stabilizer therefore consists of affine $V$ with $DF\cdot V=W\circ F$. The next statement shows that it is zero for nonautomorphisms. An algebraic group with zero Lie algebra is finite.

**Symmetries ([Adachi, Theorem 1.2](#kellerbounds)).** Let $F$ be a Keller map of $\mathbb C^2$, $V$ a nonzero **affine** vector field on the source and $W$ a polynomial vector field on the target. If $DF\cdot V=W\circ F$, then $F$ is an automorphism.

*Decisive step.* View $V$ as a derivation of $\mathbb C[x,y]$. By hypothesis it preserves $R=F^\ast\mathbb C[u,v]$. Take its additive Jordan decomposition on the span of $1,x,y$. Both parts kill $1$. Extend them as derivations $V_s,V_n$ of the polynomial ring. They commute, and on every space of bounded degree the first is semisimple by products of eigenvectors, the second nilpotent by Leibniz's rule. By uniqueness they give the Jordan decomposition there, so both are polynomials in the restricted $V$ and preserve the intersection with $R$.

* **If $V_n\ne0$**, it induces a nonzero locally nilpotent derivation of $\mathbb C[u,v]$. Indeed $V_n(F)=DF\thinspace V_n$ cannot vanish since $DF$ is invertible. By Rentschler's theorem, for which we use [Miyanishi's lectures, Corollary 1.2.6, p. 11](../finite-maps/lines.md#milect), the kernels on the target and the source are $\mathbb C[\psi]$ and $\mathbb C[\vartheta]$ for coordinates $\psi,\vartheta$ of the two planes. Since $F^\ast\psi$ lies in the second kernel, $F^\ast\psi=f(\vartheta)$. Complete $\psi,\vartheta$ to coordinate systems $(\psi,\psi_2)$ and $(\vartheta,\vartheta_2)$. The constant Jacobian is $f'(\vartheta)$ times $\partial(F^\ast\psi_2)/\partial\vartheta_2$. Both factors are constant, so $f$ has degree one and $F$ is triangular in these coordinates.
* **If $V_n=0$**, choose affine coordinates in which $V$ multiplies $x,y$ by $\kappa_1,\kappa_2$, not both zero. A homomorphism from $\mathbb Z\kappa_1+\mathbb Z\kappa_2$ to $\mathbb Z$ that does not kill both numbers turns the eigenspaces of $V$ into an integer grading. The subalgebra $R$ is graded. This gives actions $\theta,\eta$ of the multiplicative group on source and target, with $\theta$ nontrivial and $F\circ\theta_t=\eta_t\circ F$. Then [Shaska, Theorem 3.4](../polynomials/newton.md#shaska), shows that $F$ is an automorphism. That theorem is taken from a preprint and uses Gutwirth's linearization theorem.

**Conclusion.** For $F\in\mathcal N_d$ the stabilizer is finite and the orbit has dimension six. The connected group $\mathrm{Aff}_2$ maps each irreducible component of the open subset $\mathcal N_d\subset\mathcal J_d$ to itself. So each of these components contains a six-dimensional orbit.

**Related results and limits.** [Dubouloz and Palka, Theorem A, p. 2](../finite-maps/surfaces.md#dpal), prove an equivariant Jacobian conjecture for $\mathbb Q$-homology planes of negative Kodaira dimension with an effective action of an infinite algebraic group, except for certain pseudo-planes. The plane is not one of the exceptions. They use the **same** action on source and target. In Theorem 1.2 the two sides may differ, and $W$ need not come from an algebraic group. The proof needs $V$ to be affine in order to work in finite-dimensional spaces. The lower bound says nothing about components consisting of automorphisms.

The analogue in dimension three fails. In the [three-variable example](scope.md#a-genuine-polynomial-collision-in-three-variables), give $x,y,z$ the weights $1,-1,-2$. Then $F_1,F_2,F_3$ are homogeneous of weights $-2,-1,1$. So a noninvertible Keller map there can commute with nontrivial actions of the multiplicative group on source and target.

**The two bounds together.** For $d\le15$ we have $\lfloor d/4\rfloor+2\lt6$, so $\mathcal N_d$ is empty. This is far weaker than Moh's theorem quoted above. From $d=16$ on the bounds are compatible.

## What changes with the normalization?

The map $(b,M,F)\mapsto b+MF$ gives a product decomposition whenever the indicated value $b$ and derivative $M$ are allowed to vary. Its inverse takes the value and the derivative at zero and normalizes by $M^{-1}$. The following dimensions hold for $d\ge2$. The fourth column measures the dimension of **either** the full Keller locus under those constraints **or** its automorphism locus. The last three columns concern nonautomorphisms only. The upper bounds are for the whole nonautomorphism locus, and the lower bound is for each of its irreducible components. The first row is the space $\mathcal J_d$ of this chapter. The fourth is the space called $J_d$ in the two preprints.

| Value at zero | Derivative at zero | Determinant | Dimension | First upper bound | Present upper bound | Lower bound |
| --- | --- | --- | --- | --- | --- | --- |
| $0$ | $I_2$ | $1$ | $d$ | $\lfloor2d/3\rfloor$ | $\lfloor d/4\rfloor+2$ | $6$ |
| $0$ | In $\mathrm{SL}_2$ | $1$ | $d+3$ | $\lfloor2d/3\rfloor+3$ | $\lfloor d/4\rfloor+5$ | $9$ |
| $0$ | In $\mathrm{GL}_2$ | Any nonzero constant | $d+4$ | $\lfloor2d/3\rfloor+4$ | $\lfloor d/4\rfloor+6$ | $10$ |
| Arbitrary | In $\mathrm{SL}_2$ | $1$ | $d+5$ | $\lfloor2d/3\rfloor+5$ | $\lfloor d/4\rfloor+7$ | $11$ |
| Arbitrary | In $\mathrm{GL}_2$ | Any nonzero constant | $d+6$ | $\lfloor2d/3\rfloor+6$ | $\lfloor d/4\rfloor+8$ | $12$ |

The product decomposition respects invertibility, so all entries in a row differ from the first row by the same number.

[Furter, Propositions 10 and 11](#furter) gives $d+6$ for the full automorphism variety, and proves that it is reducible for $d\ge4$.

**Reducibility ([Adachi, Corollary 1.2](#kellerdim)).** The space $\mathcal J_d$ is reducible for every $d\ge4$, and so are the spaces in the other rows. Otherwise its closed subset $\mathcal A_d$ of equal dimension would be the whole irreducible space, whereas the free normalization factors are irreducible and the full automorphism variety is reducible. [Furter's corollary to Proposition 11, p. 19](#furter), has the range $4\le d\le100$, where Moh's theorem identifies the Keller locus with the automorphism locus. The argument here uses Proposition 11 and the equality of dimensions, without a result on the conjecture in bounded degree. It says nothing about $d=2,3$. A component of $\mathcal J_d$ containing a nonautomorphism has dimension between $6$ and $\lfloor d/4\rfloor+2$, hence less than $d$. Neither bound proves that such a component exists or that it does not.

[Peretz, Definitions 2.4–2.5](#peretzvar) fixes zero and requires determinant one. Thus the second row answers the plane part of the first question after Remark 8. There are two difficulties in using the subsequent text as a proof.

* Theorem 5.1 on p. 184 gives $d+4$ for automorphisms, while its proof explicitly lists both constraints of the second row. Starting with Furter's $d+6$ removes two dimensions for translation and one for the determinant. The row with $d+4$ has a different determinant convention. The same correction applies to Corollary 5.1(1) on that page.
* The proof of Theorem 4.1 on p. 183 uses equality of dimensions for an open stratum of exact degree $d$ and the ambient locus. A nonempty open subset of a reducible variety can miss every component of maximal dimension. The induction above gives an independent reason here. Lower degrees have strictly smaller dimension, and the shear family already has dimension $d$ in the normalized exact-degree stratum.

## What would a better bound mean?

Both bounds describe a set that is not known to be nonempty. If the plane conjecture is true, every $\mathcal N_d$ is empty and the bounds hold for lack of objects. If it is false, they restrict the families in which counterexamples occur.

**A sublinear bound is equivalent to the conjecture ([Adachi, Proposition 7.1](#kellerbounds)).** The plane conjecture over $\mathbb C$ holds if and only if there is a function $\varphi$ with $\varphi(d)/d\to0$ such that $\dim C\le\varphi(d)$ for every $d\ge2$ and every irreducible component $C$ of $\mathcal J_d$ containing a nonautomorphism.

If the conjecture holds, there are no such components. Conversely, one counterexample produces large families in higher degree. Let $F=(P,Q)\in\mathcal N_m$ have degree $m$. For $d\ge m$ put $r=\lfloor d/m\rfloor$ and consider

$$
(P,\ Q+f(P)),\qquad f\in z^2\mathbb C[z],\quad \deg f\le r .
$$

These maps are target shears of $F$, so they lie in $\mathcal N_d$. The powers of $P$ are linearly independent. The maps therefore form an affine space of dimension $r-1$, contained in some component $C$. Thus $\varphi(d)\ge\lfloor d/m\rfloor-1$ for all $d\ge m$, which contradicts $\varphi(d)/d\to0$. The preprint argues with value and derivative at zero free. Then $f$ may also have a constant and a linear term, and the dimension is $r+1$.

The hypothesis concerns all large $d$ at once. It cannot be tested at a single degree. The bound $\lfloor d/4\rfloor+2$ is linear in $d$, so it does not satisfy this hypothesis.

**Two open questions ([Questions 7.2 and 7.3](#kellerbounds)).**

* Can conditions on Newton edges alone exclude potentials of degree $hk$ with $\gcd(g,j)\mid k$? The two divisibility conditions used above cannot.
* Let $C$ be a component of $\mathcal J_d$ containing a nonautomorphism. Suppose its general member has exact degree $d$, two directions and $2g=3j$. Is $C$ the closure of a single orbit of $\mathrm{Aff}_2$? Such an orbit has dimension six, and exactly six integers $k$ in $[1,2g]$ are divisible by $\gcd(g,j)$. In the preprint the question is stated with value and derivative at zero free, for pairs of affine maps of source and target with equal determinants. Those orbits have dimension $11$.

## Three other ways of measuring a family

**Linear subspaces.** [Bernal-González, Calderón-Moreno and Prado-Bassas, Theorem 2.1](#lineability), show that even allowing a nonzero scalar determinant, a complex vector space of maps all of whose nonzero members are Keller has dimension at most one. For independent $F,G$ the polynomial $\det(DF(0)+tDG(0))$ would have degree $n$ and a root. This does not constrain the dimension of a nonlinear family in the same way. Their Theorem 4.2 starts with a counterexample in dimension at least three. Adding polynomials in its last coordinates to its first coordinate preserves the collision by a target shear. Such a construction needs the first counterexample and lets the degree grow.

**Zero fibers.** [Enrich Lucas and Planas-Vilanova, Theorem 2.4](#baselocus), distinguish the number of rational points of $F^{-1}(0)$ from the number of maximal ideals in its coordinate ring and the dimension of that ring as a vector space. In characteristic zero these three numbers, in that order, are nondecreasing and bounded by the function field degree. Over an algebraically closed field each point contributes length one by étaleness. Their Theorem 8.2 uses irreducibility of the zero fiber for **every** Keller map in the given dimension. Translating a collision to zero explains why the universal statement suffices. A single map could have a singleton zero fiber and a larger fiber elsewhere. Compare the [zero fiber over a valuation ring](../arithmetic/arithmetic.md#finiteness-of-the-zero-fiber).

**Families with projective extensions.** [Mboya, Mboya and Kinyanjui, Theorem 8.2](#nambu), assume a smooth projective family with irreducible fibers containing the relative affine space and a simultaneous extension of the Keller maps to projective space. The nonautomorphism locus lies in the closed image of the support of the relative ramification divisor on the boundary. Equality does not follow. Proposition 9.2 uses the [three-variable example](scope.md#a-genuine-polynomial-collision-in-three-variables) with different scalings on source and target. For $s\ne0$ its noninjectivity persists. At $s=0$ one obtains $(z+4y^2,y,2x)$, an automorphism. This degeneration has no simultaneous extension with the hypotheses above. Such an extension would give constant geometric degree by the top self-intersection of the pulled-back hyperplane class in a smooth projective family. Here the degree drops from three to one. For a strict inclusion under those hypotheses, blow up a boundary point of $\mathbb P^2$ and use the blow-down to extend the identity on the affine plane. The exceptional divisor is ramified although the affine map is an automorphism.

## Sources

### KellerDim

Ryosuke Adachi. [Dimensions of Varieties of Plane Keller Maps](https://hexagonmath.org/2612.03184v1). Hexagon preprint v1 (2026). Theorem 1.1 and Corollary 1.2, p. 1, §2 on leading forms, Lemma 3.1, pp. 6–7, and §4 on shears and the induction, pp. 8–9. The [disclosure](../../guides/README.md#preprint-disclosures) describes the text as primarily AI-generated and reports human understanding of some parts.

### KellerBounds

Ryosuke Adachi. [Dimension Bounds for Noninvertible Components of Varieties of Plane Keller Maps](https://hexagonmath.org/2612.05788v1). Hexagon preprint v1 (2026). [PDF](https://hexagonmath.org/pdf/2612.05788v1), Theorems 1.1–1.2, p. 2, Lemmas 2.2–2.5, pp. 5–10, Definition 3.1 and Lemma 3.2, p. 10, Proposition 3.3, pp. 11–12, and Propositions 4.1–4.2, pp. 12–16. See §5 on induction, pp. 16–17, §6 on affine symmetries, pp. 17–19, Corollary 6.1 and Proposition 7.1, p. 19, and Questions 7.2–7.3, p. 20. The [disclosure](../../guides/README.md#preprint-disclosures) describes the text as primarily AI-generated and reports human understanding of some parts.

### MLTmate

Leonid Makar-Limanov and Leonid Trakhtenberg. [Properties of a Jacobian mate](https://archive.mpim-bonn.mpg.de/5148/1/mpim-preprint_2024-33.pdf). MPIM preprint 2024–33. The sections on the complexity of a counterexample and on the algorithm, printed pp. 8–11. The leading edge is written there as a proper power on p. 8, its direction and the divisibility condition are on p. 10, and the bound used above is on p. 11.

### OkaBoundary

Mutsuo Oka. [Note on boundary obstruction to Jacobian conjecture of two variables](https://math.ac.vn/uploads/files/0702123.pdf). Acta Mathematica Vietnamica 32 (2007), 123–139. Lemma 3.1, p. 126, Theorem 3.2, p. 127, §4.2, p. 129, Example 5.1 and the proof of Theorem 5.2, pp. 136–137. Compare the distinct question about a single component in [Cassou-Noguès, §4](../elliptic/models.md#okareply).

### PeretzVar

Ronen Peretz. [The Jacobian Variety](https://math.ac.vn/uploads/files/0702177.pdf). Acta Mathematica Vietnamica 32 (2007), 177–187, Definitions 2.4–2.5, Remark 8 and the questions following it, Theorem 3.1 and the dimension comparison, pp. 179–182. See also Theorems 4.1 and 5.1 on pp. 183–184 for the two qualifications above.

### Furter

Jean-Philippe Furter. [On the Variety of Automorphisms of the Affine Plane](https://doi.org/10.1006/jabr.1997.7054). Journal of Algebra 195 (1997), 604–623. [Author manuscript](https://www.math.u-bordeaux.fr/~jpfurter/onTheVarietyOfAutomorphismsOfTheAffinePlane.pdf#page=15), §6, pp. 15–19, especially the normalization by the determinant, Proposition 10 on p. 17 and Proposition 11 on p. 19.

### FurterDual

Jean-Philippe Furter. [On the degree of the inverse of an automorphism of the affine space](https://doi.org/10.1016/S0022-4049%2897%2900098-4). Journal of Pure and Applied Algebra 130 (1998), 277–292. [Author manuscript](https://www.math.u-bordeaux.fr/~jpfurter/onTheDegreeOfTheInverseOfAnAutomorphismOfTheAffineSpace.pdf#page=12), notation on p. 2, Proposition 2, the coefficient scheme and the corollary on pp. 12–13. The cited bounded-degree result is not an input here.

### FurterHDR

Jean-Philippe Furter. [Sur les automorphismes polynomiaux de l’espace affine](https://www.math.u-bordeaux.fr/~jpfurter/surLesAutomorphismesPolynomiauxDeLEspaceAffine.pdf#page=38). Habilitation, 2008, §§4.2–4.3, printed pp. 36–37, PDF pp. 38–39, Propositions 4.1 and 4.3.

### XavierComp

Frederico Xavier. [An organizing principle in the study of the Jacobian Conjecture](https://arxiv.org/abs/2606.22041v1). Preprint, v1 (2026), Theorem 1.1 and its constructibility and limit argument in §2, pp. 1–4.

### JelonekComp

Zbigniew Jelonek. [On mappings with Jacobian one](https://arxiv.org/abs/2607.20597v2). Preprint, v2 (25 October 2026), Lemma 2.1, Theorem 2.2 and Corollary 2.3, p. 2. The corollary has a dimension restriction and an irreducibility hypothesis.

### Pissolato

João Vítor Pissolato. [On the Density of Polynomial Mappings Satisfying the Jacobian Conjecture](https://arxiv.org/abs/2608.19069v1). Preprint, v1 (2026), Theorem 1.2 and Definitions 2.1–2.3, pp. 2–3, Lemma 3.1, Corollary 3.5, Lemma 3.8 and Theorem 3.9, pp. 3–7. The Bézout comparison above concerns the open set used in the proof.

### Lineability

L. Bernal-González, M. C. Calderón-Moreno and J. A. Prado-Bassas. [Counterexamples to the Jacobian Conjecture from the viewpoint of lineability](https://arxiv.org/abs/2611.03572v1). Preprint, v1 (2026), Theorem 2.1, Corollary 2.2 and Theorem 4.2 on pp. 4 and 8–9, over $\mathbb C$.

### BaseLocus

Bartomeu Enrich Lucas and Francesc Planas-Vilanova. [Around the base ideal and the base locus of a Keller map](https://arxiv.org/abs/2611.29705v1). Preprint, v1 (2026), Theorem 2.4 and Theorem 8.2, pp. 4–5 and 12–13. The term *base locus* here means the affine zero fiber.

### Nambu

Geoffrey Mboya, Stephen Mboya and Carringtone Kinyanjui. [Ramification divisors and twisted Nambu brackets of Keller maps](https://arxiv.org/abs/2611.34216v2). Preprint, v2 (27 November 2026), Theorems 6.1–6.2 and 8.2, Proposition 9.2 and Remark 9.3, pp. 7 and 13–15. The inclusion for families requires the relative extension hypotheses.
