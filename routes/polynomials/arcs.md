# Recovering the plane from weighted parts

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

For a complex plane Keller pair $F=(P,Q)$, let $K=\mathbb C(x,y)$ and $N(F)=[K:\mathbb C(P,Q)]$. A [birational Keller map](../foundations/scope.md) is an automorphism. For a counterexample of least $N(F)$ and coprime weights $(q,-p)$ with $p>q>1$, the weighted pieces of $P$ generate the full input field. The proof compares a proper intermediate field with extension along an arc. Decomposing $F$ into two noninvertible polynomial Keller maps would suffice, by multiplicativity of the degrees. A proper intermediate **field** alone need not provide the two polynomial maps.

Fix coprime positive integers $p\ge q$. Give $x,y$ weights $q,-p$, writing $H_j$ for the part of weight $j$ in $H$. Put

$$
\begin{aligned}
T&=x^p y^q,\qquad E_P=\mathbb C(P_j:j\in\mathbb Z),\\
E&=\mathbb C(P_j,Q_j:j\in\mathbb Z),\qquad n=[K:E].
\end{aligned}
\qquad\text{(1057)}
$$

Both the number of terms and the number of homogeneous generators are unrestricted. Compare [the three-weight theorem](sparse.md) and [two homogeneous generators](homogeneous.md).

## What the literature gives

* [Peretz, Proposition 4.2, Definition 4.3 and Theorem 4.5](#petcomp) uses geometric degree to study polynomial composition and indecomposability among nonautomorphisms. The degree product follows directly from a tower of function fields. There is a caveat about the term *semigroup* in §2. The two normalizations on p. 3 are determinant one and equality of total degree and $Y$-degree in each coordinate. The maps $(X+Y,Y)$ and $(X-Y,Y)$ both satisfy them, yet their composite has first coordinate $X$. Thus those conditions alone do not define a class closed under composition. Here we use all polynomial Keller pairs with nonzero constant determinant.
* [Binder, Proposition 1.2](homogeneous.md#binderpoly) supplies polynomial generators for fields in one variable that contain a nonconstant polynomial. This will help recover two coordinates in a **rational** factorization.
* [Peretz, Theorems 2.1 and 2.3](resultants.md#peretzphantom) and [Chau's dicritical expansions](../curves/boundary.md#chau04) use changes of variables with poles to parametrize asymptotic values. In (1058) the term independent of $v$ in the second input is a single polar monomial. The term linear in $v$ can also have a pole. Compare [the general boundary formula](../finite-maps/pullbacks.md#the-first-moving-coefficient). General dicritical expansions allow more terms.

## Three equivalent existence questions

**[Q0075](../../cases/Q0075.md), Theorem 361.** For fixed $p>q$ let $l=p-q$, $m=l+1$. The following are equivalent. Different pairs may witness them.

1. A nonautomorphic Keller pair has $E_P\ne K$.
2. A Keller pair has $n>1$.
3. Some Keller pair $G$ and $c\in\mathbb C^\times$ satisfy

$$
G\big(u^q,u^{-p}(c+u^m v)\big)\in\mathbb C[u,v]^2 .
\qquad\text{(1058)}
$$

The determinant of the substitution is the constant $q$. We call (1058) extension along an arc. It is a polynomial identity in **both** $u$ and $v$. Any $G$ in (1058) fails invertibility, since its inverse would recover a pole from polynomials. Also $n\mid N(F)$ by (1057), so 2 implies 1. In 1 the condition on automorphisms matters. For $P=x$, for instance, $E_P$ has transcendence degree one.

| Hypotheses | Consequences |
| --- | --- |
| $q>1$ | 1 and 2 agree for each pair. From 2 we get 3 with $N(G)=N(F)/n$ and $n\ge 1+ql$. If 3 holds the lower bound on $n$ in 2 is attainable. |
| $q=1<p$ | From 2 we get 3 with $N(G)\le N(F)$. If 1 holds for a given pair and 2 fails for that pair, it satisfies 3 itself. |
| $p=q=1$, $m=1$ | All three conditions are impossible. |

**[Q0075](../../cases/Q0075.md), Corollary 362.** If $F$ minimizes $N(F)$ among all counterexamples then in any polynomial coordinates on the source, $q>1$ forces $E_P=K$. If $n>1$ then $q=1$, $p\ge2$, $\gcd(n,p-1)=1$, and for some $\beta\ne0$ the field $E$ is the fixed field of

$$
(x,T-\beta)\longmapsto(\alpha x,\alpha^{p-1}(T-\beta)),
\qquad \alpha^n=1 .
\qquad\text{(1059)}
$$

Conversely such a rational action of any order greater than one fixing $P,Q$ also fixes all their parts because it commutes with scaling by weight. This gives $E\ne K$, without determining the index. The action may have a pole in the original coordinates. In particular [results on regular equivariance](symmetry.md#equivariant) require extra hypotheses. Also Galoisness of $K/E$ says nothing by itself about normality over the smaller field $\mathbb C(P,Q)$ needed in the [Galois criterion](../finite-maps/covers.md#how-galois-symmetry-completes-the-argument).

## Recovering the invariant parameter

**Lemma 363.** Choose nonnegative $a,b$ with $qa-pb=1$, using $a=1,b=0$ if $q=1$. There are a polynomial $R$, a weight-one function $w$ and one-variable rational functions $\chi,L,r_j$ with

$$
\begin{aligned}
w&=x^a y^b\chi(T),\qquad \mathop{\mathrm{ord}}\nolimits_0\chi=0,\\
E&=\mathbb C(R(T),w),\qquad R(0)=0,\quad R'(0)\ne0,\quad\deg R=n,\\
H_j&=w^j r_j(R),\quad H=P,Q,\\
dx\wedge dy&=A(T) w^{-m}dw\wedge dT,\quad A=T^{a-b-1}\chi^l,\\
A\thinspace dT&=L(R)\thinspace dR .
\end{aligned}
\qquad\text{(1060)}
$$

Write $r_j$ separately for each nonzero part in each component. The two linear directions at the origin supply parts $xf_0(T)$ and $yg_0(T)$ with $f_0(0)g_0(0)\ne0$. Use the product of their powers $a,b$ for $w$. Indeed

$$
x=T^{-b}(w/\chi)^q,\qquad y=T^a(w/\chi)^{-p}.
\qquad\text{(1063)}
$$

The quotients $H_j/w^j$ generate a field $D$ in $\mathbb C(T)$, with $E=D(w)$ and $E\cap\mathbb C(T)=D$ by transcendence of $w$. This field contains $Tf_0^p g_0^q$. Use a polynomial generator $R$ of $D$, translated so $R(0)=0$. Its degree is $n$. The polynomial $Tf_0^p g_0^q$ is a polynomial in $R$ by the unique pole at infinity, so its simple zero at $0$ forces $R'(0)\ne0$. Formula (1063) gives the two-form identity. Writing $dP\wedge dQ$ in $w,R$ gives $A/R'\in E\cap\mathbb C(T)$.

There are two kinds of regularity tests. At the axes, if $k=\mathop{\mathrm{ord}}\nolimits_0 r_j$, we have

$$
aj+pk\ge0,\qquad bj+qk\ge0.
\qquad\text{(1061)}
$$

At $T=t\ne0$ put $c=R(t)$, $e=\mathop{\mathrm{ord}}\nolimits_t(R-c)$, $h=\mathop{\mathrm{ord}}\nolimits _ t\chi$. Taking orders of the functions and the differential yields

$$
jh+e\mathop{\mathrm{ord}}\nolimits_c r_j\ge0,\qquad
1+lh=e(1+\mathop{\mathrm{ord}}\nolimits_c L).
\qquad\text{(1062)}
$$

For $c=0$ the orders of $L,r_q,r_{-p}$ for the chosen two parts are $a-b-1,-b,a$. Thus $U=qh-be$ and $V=ae-ph$ are nonnegative integers with $U+V=1$, $pU+qV=e$. We get $(e,h)=(p,a)$ or $(q,b)$.

**Lemma 364.** Suppose $n>1$. If $p=q=1$, then $A=1$ and (1062) excludes all finite ramification, impossible. So $p>q$. The sum of $e-1$ over finite points is $n-1$, by the degree of $R'$. A finite value with every preimage ramified uses at least $n/2$ of this sum. There is at most one such value and it is nonzero because $R'(0)\ne0$. If $q>1$, the remaining points above zero already use at least $(n-1)/2$, excluding even that one value.

## From both components to an arc

### Each finite fiber of the polynomial has a simple point

**Proposition 365.** Assume $n>1$ and every finite value of $R$ has at least one unramified preimage. For each $c\ne0$ choose such a point. Multiply $w$ by $(R-c)^{-h}$ to make $\chi$ a unit there. Only finitely many changes are needed. After this normalization, (1062) at the chosen points gives

$$
L(R)=\gamma R^{a-b-1},\qquad \gamma\ne0,\qquad
r_j\in\mathbb C[R,R^{-1}].
\qquad\text{(1064)}
$$

Take new variables

$$
X=w^q R^{-b},\quad Y=R^a w^{-p},\qquad
R=X^pY^q,\quad w=X^aY^b .
\qquad\text{(1065)}
$$

By (1061) every term of $w^jr_j(R)$ is polynomial in $X,Y$. Write $F=G(X,Y)$. As $dX\wedge dY=\gamma^{-1}dx\wedge dy$, this gives a Keller pair $G$. Since $\mathbb C(X,Y)=E$, we get $N(G)=N(F)/n$.

Some $c\ne0$ has a ramified preimage, since the fiber containing $T=0$ cannot alone supply the finite ramification sum. At such a point $t$, (1062) now gives $e=1+lh$ with $h\ge1$. Let $s_0^q=c$ and put $s=s_0+u^m v$, $X=u^q$, $Y=s/u^p$. Then $R=s^q$ and $w=u s^b$. For negative $j$,

$$
\mathop{\mathrm{ord}}\nolimits_c r_j\ge -jh/e\ge -j/m .
\qquad\text{(1066)}
$$

Since $s^q-c$ is divisible by $u^m$, every part is regular at $u=0$, including the nonnegative weights by (1064). Substitution into $G$ permits no other denominator. This proves (1058) with constant $s_0$.

**Determining the indices.** Use local coordinates $W=x^a y^b$, $T$ at a general point of $T=t$. Write $b_j$ for the order of $\chi^j r_j(R)$ at $t$. For $j>0$ this is at least $jh$. In $dP\wedge dQ$ the coefficient of $W^{-m}dW\wedge dT$ is a unit there by (1060) with the monomial $W$ in place of $w$. A nonzero contribution at $t$ requires a $W$-derivative from a part with $j\ne0$, $b_j=0$. It must pair with a $T$-derivative from weight $j'=-l-j$ with $b_{j'}\le1$. Now $j<0$ and $e\mid j$ since $\gcd(e,h)=1$. Thus $j'\ge e-l\ge1$ and $1\ge b_{j'}\ge j'h$. This forces $h=1$, $e=m$.

Suppose the nonzero points above zero have indices $p,q$ in counts $A_0,B_0$, and $D_0$ finite ramification points lie over nonzero values. Then

$$
\begin{aligned}
n&=1+pA_0+qB_0,\\
n-1&=(p-1)A_0+(q-1)B_0+lD_0,\\
A_0+B_0&=lD_0 .
\end{aligned}
$$

Since $D_0\ge1$, it follows that $n\ge1+ql$.

### A finite fiber has no simple point

**Proposition 366.** Now $q=1$ and $p=m\ge2$ by Lemma 364. Let $c_\ast\ne0$ be the exceptional value of $R$. Choose $t$ above it, of index $M$, and put $h=\mathop{\mathrm{ord}}\nolimits _ t\chi$. Normalize $w$ away from $0,c _ \ast$ as above. With $k=\mathop{\mathrm{ord}}\nolimits _ {c_\ast} L$ we get

$$
\begin{aligned}
L&=\gamma(R-c_\ast)^k,\qquad \gamma\ne0,\\
M(k+1)&=1+(p-1)h,\qquad \gcd(M,p-1)=\gcd(M,h)=1,\\
r_j&\in\mathbb C[R,(R-c_\ast)^{-1}],\\
j+p\mathop{\mathrm{ord}}\nolimits_0 r_j&\ge0,\qquad
jh+M\mathop{\mathrm{ord}}\nolimits_{c_\ast} r_j\ge0 .
\end{aligned}
\qquad\text{(1067)}
$$

The calculation also allows negative orders. Rescaling $w$ by $(R-c_\ast)^d$ adds $Md$ to $h$ and $(p-1)d$ to $k$. Substitute $R=c_\ast+s^M$, $w=Xs^h$ on

$$
X^pY=c_\ast+s^M .
\qquad\text{(1068)}
$$

The expression $X^j s^{jh}r_j(c_\ast+s^M)$ is regular at $s=0$ by the last inequality. At $X=0$ we have $s\ne0$ and can use $R=X^pY$ with $\mathop{\mathrm{ord}}\nolimits_0r_j\ge0$ and the other inequality. The pulled back form is

$$
w^{-p} L\thinspace dw\wedge dR=\gamma M X^{-p}dX\wedge ds .
$$

For each $s_0^M=-c_\ast$ take $s=s_0+X^p y$ in the corresponding [plane chart](../finite-maps/quotient.md#the-two-charts-and-the-quotient). The resulting pair $G(X,y)$ is polynomial Keller. It also extends in the chart for another root $s_1$, which amounts to substituting $y=v+(s_1-s_0)/X^p$ in $G$. This is (1058). Since $[\mathbb C(X,s):\mathbb C(w,R)]=M$, we get $N(G)=MN(F)/n$ for **each** chosen $M$.

If $M=n$, then $R=c_\ast+\delta(T-t)^n$ and by (1060) and (1067) the normalized $\chi$ is proportional to $(T-t)^h$. The action (1059) for $\beta=t$ fixes $R,w$ since $1+(p-1)h$ is divisible by $n$. Equality of degrees identifies the fixed field with $E$. The previous case and every choice $M<n$ would lower $N(F)$, so this is the only possibility for $n>1$ at minimum degree.

## From an arc to a proper field

**Proposition 367.** Suppose $p>q$ and (1058) holds. Put $B=T-1$ and solve $g_0+qTg_0'=B^l$ by dividing the coefficient of $T^i$ by $1+qi$. Then

$$
g_0(1)=\int_0^1(z^q-1)^l\thinspace dz\ne0 .
$$

Set $g=cg_0/g_0(1)$. The following rational functions have constant Jacobian.

$$
\begin{aligned}
X&=xB^q,\qquad Y=yg(T)B^{-p},\\
R&=X^pY^q=Tg(T)^q,\\
J(X,Y)&=B^{-l}(g+qTg')=c/g_0(1).
\end{aligned}
\qquad\text{(1069)}
$$

Indeed $J(xf(T),yh(T))=fh+T(pf'h+qfh')$. For $F=G(X,Y)$ the only possible pole is $T=1$. Near a general point of this irreducible curve choose a local branch $z^q=x$, and put $u=zB$, $s=z^p y g(T)$. We have $s^q=R$. Since $p,q$ are coprime, choose $z$ so that $s=c$ on the curve. As $R'=g^{q-1}(g+qTg')$, the order of $R-c^q$ there is $l+1=m$. Hence $s-c$ is divisible by $u^m$. Applying (1058) to $X=u^q$, $Y=s/u^p$ proves regularity and thus polynomiality. The determinant follows from (1069).

The weights of $X,Y$ are $q,-p$, so taking parts commutes with this substitution. In particular $E(F)\subset\mathbb C(X,Y)$. With $w=X^aY^b$,

$$
[K:\mathbb C(X,Y)]
=[\mathbb C(T,w):\mathbb C(R,w)]
=\deg R=1+ql .
$$

This yields $N(F)=(1+ql)N(G)$ and proves 2. If $E(G)=\mathbb C(X,Y)$ then $n=1+ql$. For $q>1$ choose a witness to 3 with $N(G)$ as small as possible. If its parts generated a proper field, Proposition 365 would supply another such witness of smaller degree. This proves attainability in the table.

## What if the second component supplies the missing field?

Suppose $F$ is nonautomorphic, $E_P\ne K$ and $E=K$. We show that $q=1<p$ and that $G=F$ works in (1058). This will finish the theorem and its corollary.

### The one-component field

**Lemma 368.** Both signs occur among the weights of $P$, by [the line criterion](../curves/fibers.md#oneline). The weights have greatest common divisor one. Otherwise a nontrivial finite diagonal action would fix $P$, forcing injectivity along a fixed axis as in [the two-generator argument](homogeneous.md#axes-and-coordinates).

Use a product of integral powers of the $P_j$ to make $w=x^ay^b\chi(T)$ of weight one. Write $D=E_P\cap\mathbb C(T)$, so $E_P=D(w)$. Positive powers of two parts of opposite sign give a nonconstant polynomial of weight zero by matching their absolute weights. Take such a polynomial for the differentiation parameter in [Lemma 300](homogeneous.md#the-field-of-the-coefficients). Use $P$ for the Laurent polynomial over $D$ and $Q$ for the one over $\mathbb C(T)$. The single power on the right in [(855)](homogeneous.md#the-field-of-the-coefficients) follows from (1063) for this $w$. Hence all coefficients of $Q$ lie in an abelian Galois subextension of $\mathbb C(T)/D$. Since $E=K$, that subextension must be all of $\mathbb C(T)$.

The group fixes infinity because $D$ contains a nonconstant polynomial. Averaging as in [(1049)](homogeneous.md#the-outer-polynomial) gives $D=\mathbb C((T-\beta)^d)$ for $d=[K:E_P] > 1$. We claim that $\beta\ne0$ and that $w$ can be chosen so

$$
\begin{aligned}
E_P&=\mathbb C((T-\beta)^d,w),\qquad \mathop{\mathrm{ord}}\nolimits_0\chi=0,\\
\frac bq&\le\mathop{\mathrm{ord}}\nolimits_t\chi\le\frac ap
\quad(t\ne0,\ (t-\beta)^d=(-\beta)^d).
\end{aligned}
\qquad\text{(1070)}
$$

If $\beta=0$, write $\chi=T^h\psi$ with $\psi$ a unit at zero. At fixed $w$ the map $T\mapsto\zeta T$ for a primitive $d$-th root of unity takes the form

$$
\begin{aligned}
x'&=\zeta^{-b-qh}x\big(\psi(T)/\psi(\zeta T)\big)^q,\\
y'&=\zeta^{a+ph}y\big(\psi(T)/\psi(\zeta T)\big)^{-p}.
\end{aligned}
\qquad\text{(1071)}
$$

It is regular near both axes and preserves $P$. Its linear part has one multiplier equal to one since $P$ has a linear term, and the other differs from one since $T$ acquires the factor $\zeta$. Suppose the first is one and the second is $\eta\ne1$. Along $y=0$ differentiation gives

$$
(1-\eta)P_y(x,0)=x'_y(x,0)P_x(x,0).
$$

Here $x'_y(x,0)$ is polynomial. Thus $P_x(x,0)$ divides the constant Jacobian on that axis, giving injectivity there. The other case exchanges axes. Hence $\beta\ne0$.

Now $R_0=(T-\beta)^d-(-\beta)^d$ has only simple roots. Multiply $w$ by a power of $R_0$ to make $\mathop{\mathrm{ord}}\nolimits _ 0\chi=0$. Take nonconstant pure powers $x^k,y^r$ in $P$. The quotients $P _ {qk}/w^{qk}$ and $P_{-pr}/w^{-pr}$ have orders $-bk,ar$ at zero, respectively, and these orders are the same at every other root $t$ of $R_0$ by membership in $D$. Regularity of the parts yields (1070). Thus $h=\mathop{\mathrm{ord}}\nolimits _ t\chi$ satisfies $qh-b\ge0$, $a-ph\ge0$. Their linear combination $p(qh-b)+q(a-ph)=1$ forces $q=1$. If $p>1$, then $a=1,b=0$ gives $h=0$.

### Removing the pole of the second component

**Proposition 369.** Choose a nonzero root $t=(1-\zeta)\beta$ of $R_0$. If $p=q=1$ and $\chi$ has order one at $t$, exchange axes and use $R_0/w=yR_0/(T\chi)$ for the generator. Thus for this root we may always take $w=x\chi(T)$ with $\chi$ a unit at $0,t$. The change

$$
T'=t+\zeta T,\quad U(T)=\frac{\chi(T)}{\chi(T')},
\quad X=xU(T),\quad Y=T'/X^p
\qquad\text{(1072)}
$$

preserves $w,R_0$, hence $P$. Its Jacobian is $\zeta U^{1-p}$, a unit at $x=0$. If $Q^\ast=Q(X,Y)$ had a pole of order $r>0$ on that axis, the coefficient of $x^{-r-1}$ in $J(P,Q^\ast)$ would be $rP_y(0,y)$ times the leading pole coefficient. This is nonzero, contradicting the chain rule.

Take $u=X$ and $v=(T'-t)/X^p=\zeta y/U(T)^p$. Along $x=0$, $u$ has order one and $v$ has nonconstant residue. A lowest negative power in $F(u,u^{-p}(t+u^p v))$ would survive this substitution since its leading coefficient is a nonzero polynomial in $v$. Thus (1058) holds.

Finally no Keller pair with determinant $a_0$ can satisfy (1058) for $p=q=1$. The closed polynomial one-form $G_1\thinspace dG_2-a_0 X\thinspace dY$ is exact on the plane. Substitute $X=u$, $Y=c/u+v$ and fix $v$. The first term is regular at $u=0$ while $X\thinspace dY$ has residue $-c\ne0$. An exact rational differential has zero residue. This also excludes the case after any exchange of axes, completing Theorem 361.

### When the orders differ

**Proposition 370.** Still assume $E_P\ne K$, $E=K$ and noninvertibility. Suppose the orders of $\chi$ differ over one finite value of $(T-\beta)^d$. Their range is one, and for $M_1=\deg_y P$, $M_2=\deg_y Q$,

$$
p\ge3,\qquad M_2>(p-2)M_1 .
\qquad\text{(1073)}
$$

Such a fiber misses $0$ and $\beta$ by (1070) and is unramified. Let $H>0$ be the difference of the largest and smallest orders, and let $t$ attain the minimum. Write $P=\sum x^j f_j(T)$ with $f_j$ polynomial. Since $f_j/\chi^j$ has the same order at each point in this unramified fiber, regularity at a maximum gives $\mathop{\mathrm{ord}}\nolimits_t f_j\ge-jH$ for $j<0$. Set

$$
\lambda=\max_{j<0,\ f_j\ne0}\frac{-j}{\mathop{\mathrm{ord}}\nolimits_t f_j}
\in(0,1/H].
$$

After $y=(t+x^\lambda v)/x^p$, the residue of $P$ is a nonconstant polynomial $A(v)$. Distinct maximizing indices give distinct positive degrees. The Jacobian in $x,v$ is $c_0 x^{\lambda-p}$ for $c_0\ne0$. If $Q$ were bounded, every $x$-derivative would have order greater than $-1$, contradicting $\lambda-p\le-1$. For leading pole term $x^{-b_0}C(v)$ of $Q$, comparison gives

$$
b_0=p-1-\lambda>0,\qquad b_0A'(v)C(v)=c_0 .
$$

Thus $A$ is linear and $C$ constant. A maximizing term has order one in $T-t$, so $\lambda=-j=H=1$. At $v=0$ the pole of $Q$ still has order $p-2$. In [the estimate (863)](cyclic.md#what-the-punctured-line-forces) take $h=1$, $B=p$, $b=p-2$, $r=M_1/M_2$ to obtain (1073).

## The two charts of a surface

**[Q0075](../../cases/Q0075.md), Theorem 371.** Fix $m\ge2$ and use

$$
\begin{aligned}
V_{m,d}&=\lbrace x^mY=z^d-1\rbrace,\qquad \omega=x^{-m}dx\wedge dz,\\
W_m&=\lbrace b^m=a(1+aY)\rbrace.
\end{aligned}
\qquad\text{(1074–1075)}
$$

These are the surfaces called $D_{m,d}$ and $W_m$ in [the quotient chapter](../finite-maps/quotient.md#a-different-quotient-for-every-exponent). The following are equivalent.

* There is an étale map $V_{m,2}\to\mathbb A^2$.
* There is an étale map $W_m\to\mathbb A^2$.
* Equation (1058) holds for a Keller pair with $p=m$, $q=1$.
* It holds for a Keller pair for some coprime $p>q\ge1$ with $p-q=m-1$.

The first two conditions are [the surface equivalence](../finite-maps/quotient.md#a-different-quotient-for-every-exponent), including the map already available from [Dubouloz and Palka, Corollary 5.2](../finite-maps/surfaces.md#dpal). To compare the first and third, the two plane charts $z=\pm1+x^m y$ differ by adding $2/x^m$ to $y$. A constant rescaling realizes any nonzero $c$. The transition preserves the determinant. Thus the regularity in the second chart is exactly (1058) and the two maps glue. In either chart $\omega=dx\wedge dy$.

The third condition implies the fourth. For the converse when $q>1$, use $V_{m,q}$ and take

$$
G(x^q,cz/x^p).
\qquad\text{(1076)}
$$

This is regular in the chart at $z=1$ by (1058). It is invariant under $(x,z,Y)\mapsto(\alpha x,\alpha^p z,\alpha^{-m}Y)$ for $\alpha^q=1$. This action permutes the special lines transitively, so the map is regular everywhere. Its two-form is $cqJ(G)\omega$. Keep just two special lines by removing the others. An affine change taking their two labels to $\pm1$ identifies the resulting open set with $V_{m,2}$ as in [the chart calculation](../finite-maps/quotient.md#a-different-quotient-for-every-exponent). This proves the equivalence.

**A construction test.** An étale map back to the plane cannot be injective on one of these special lines. Restrict to a chart containing the line and apply the line theorem. The inverse of the resulting plane automorphism would recover a pole in the other chart. An étale map [in the other direction](../finite-maps/surfaces.md#prescribing-the-branching) is known.

The original problem would still require a proof that some choice of coordinates and weights captures a hypothetical counterexample, or an actual solution of the extension problem. An arbitrary arc with bounded image need not have the form (1058).

## Sources

### PetComp

Ronen Peretz. [Injectivity of the composition operators of étale mappings](https://arxiv.org/abs/1307.1973v4). Version 4, 10 November 2014. Normalizations in §2, p. 3, Proposition 4.2, Definition 4.3 and Theorem 4.5 in §4, p. 8. We use the degree product and distinguish the normalization from the unrestricted class.
