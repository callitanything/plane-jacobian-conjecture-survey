# An elliptic curve with one pole of maximum order

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

For the stated degree ratio with numerator three, a genus-one intermediate fiber cannot have a single pole of maximal order. The proof studies $RS=F(X)$ and the function $R-S+\lambda X$, tracking how the surface is reached from the plane. In the smooth case [Leuenberger, §4](#leusurf) uses the birational projection to $(R,X)$, contracting lines over the roots. His Proposition 4.5 concerns a $\mathbb C^\times$-fibration with a double section. It forces degree four and leads to a linear combination of $R,S$ and $F''(X)$. Here the degree is three, the general projective curve has genus one, multiple roots are allowed, and the input map to the surface may have degree greater than one.

For simple roots the volume form of [Dubouloz, Kunyavskiĭ and Regeta, §4.2.1](leading.md#dkr) is, up to sign, $dX\wedge dR/R$. We will use this identity in a function field and determine the polynomial multiplying the plane volume form. No instance of Hypothesis (J) in their paper is needed.

## What remains after excluding two large poles

Let $z=P,q=Q$ be polynomials on the complex plane. Assume

$$
\begin{aligned}
J_{x,y}(z,q)&=j\in\mathbb C^\times,\qquad
\deg q/\deg z=3/d<1,\qquad 3\nmid d,\\
\mathbb C(z,q)&\subsetneq M\subseteq\mathbb C(x,y).
\end{aligned}
\qquad\text{(492)}
$$

Suppose the smooth projective curve $C'$ of $M/\mathbb C(q)$ has genus one.

**[Q0047](../../cases/Q0047.md), Theorem 184.** The function $z$ cannot have exactly one pole of order $d$.

**Corollary 185.** Every pole of $z$ has order at most $d/2$.

Indeed the pole arithmetic of [(255)](../curves/differentials.md#what-changes-in-genus-one) and [(259)](../curves/differentials.md#how-many-poles-and-which-angles) applies with first component $q$ and ratio $d/3$. The rotation has order three. There are two or three poles. Their orders are $d/c_i$ with positive integers $c_i$ all congruent to the same nonzero residue modulo three. Some $c_i>3$. Two poles of order $d$ would give [configuration (389)](descent.md#three-poles-and-multiple-roots), excluded by [Corollary 181](dual.md#the-obstruction-through-weight-ten). This proves the corollary given the theorem.

For the theorem suppose $p_0$ is the unique pole of order $d$. Write $a_i$ for the pole orders, $f_0=0$. The other one or two poles satisfy

$$
a_i=t_i,\qquad d=(3f_i+1)t_i,\qquad f_i,t_i\in\mathbb Z_{>0}.
\qquad\text{(493)}
$$

The proof uses two comparisons of leading terms. The first comes from scaling the **curve** and determines the two possible sections for the small poles. The second compares the resulting Laurent polynomials with degrees on the **input plane**. The two degree functions need not agree.

## A cubic equation and a nonzero coefficient

**Lemma 186.** After replacing $q$ by an affine linear function of $q$ and updating $j$, there are input polynomials $X,Y,R,S\in M$, a monic cubic $F$ and a constant $\lambda$ with

$$
\begin{aligned}
M&=\mathbb C(q,X,Y)=\mathbb C(X,R),\\
R&=Y+(q-\lambda X)/2,\qquad S=Y-(q-\lambda X)/2,\\
RS&=F(X),\qquad q=R-S+\lambda X,\\
\deg X&\le2n/3,\quad \deg R,\deg S\le n,\qquad n=\deg q .
\end{aligned}
\qquad\text{(494)}
$$

At each smaller pole $X$ is a root of $F$ and exactly one of $R,S$ vanishes on the generic fiber. Different small poles use different choices.

For $i=2,3$, rounding down $(i/d)(z) _ \infty$ gives $i p_0$ by (493). [Restriction (317) and its endpoint (306)](../curves/restriction.md#what-is-being-extended) lift functions with exactly these orders to $X\in A _ {2/d}$ and $Y\in A_{3/d}$ by Riemann–Roch. The leading coefficients at $p_0$ in $s=z^{-1/d}$ are nonzero constants by the bounds [(305)](../curves/restriction.md#what-is-being-extended) and [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). Thus these orders persist over $\mathbb C(q)$. The degree of $X$ on the curve is two. The odd pole order of $Y$ makes it a generator over $\mathbb C(q,X)$.

Use $1,X,Y,X^2,XY,X^3$ as a basis of $\mathcal L(6p_0)$. Eliminate the terms of $Y^2$ from highest to lowest pole order $i$. The coefficient of $s^{-i}$ is a polynomial in $q$ of degree at most $(6-i)/3$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion), and each subtracted term stays in $A_{6/d}$. Completing the square and rescaling and translating $X$ by constants gives

$$
Y^2=X^3+A(q)X+B(q),\qquad \deg A\le1,\quad\deg B\le2 .
\qquad\text{(495)}
$$

The new $X,Y$ stay in the same filtration steps, giving the plane degree bounds. The generic cubic has simple roots, since otherwise its smooth model is rational. At each small pole, [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) gives constants with

$$
X(p_i)=a,\qquad Y(p_i)=bq+c,\qquad b^2=[q^2]B.
\qquad\text{(496)}
$$

Why must $b$ be nonzero? Set $q=\tau^3$ for large positive $\tau$, and use

$$
v=z/\tau^d,\qquad \widehat X=X/\tau^2,\qquad \widehat Y=Y/\tau^3 .
$$

The [outer part](../curves/genus.md#cutting-a-fiber-and-lifting-the-rotation), lying over the complement of small discs about the limiting finite branch values of $v$, is connected by [(249)](../curves/genus.md#the-contribution-from-gluing) since the denominator is three. Its interior is a fixed Riemann surface over the $v$-sphere as $\tau$ varies. Identify the unbranched covers over finite $v$ along the real ray and fill in infinity in coordinates $\eta=z^{-1/a_i}\tau^{d/a_i}$, so $v=\eta^{-a_i}$, choosing roots continuously.

On compact sets at finite $v$ the scaled functions are uniformly bounded by [(305)](../curves/restriction.md#what-is-being-extended). Extend the bounds over the small poles by the maximum principle. At $p_0$ do so for $\eta^2\widehat X,\eta^3\widehat Y$, whose center values are fixed and nonzero. Pass to a locally uniformly convergent subsequence with these factors at the pole. The limit of $\widehat X$ has a double pole at $p_0$. By connectedness it is nonconstant near each small pole, where it vanishes by (496).

Suppose $b=0$. Let the limiting zero at one small pole have order $r$. On a small circle about it, Rouché's theorem shows that $\widehat X$ takes every value sufficiently close to zero exactly $r$ times inside, counting multiplicities, for all large $\tau$ in the subsequence. Hence $1\le r\le2$. The three distinct roots in (495), divided by $\tau^2$, now all tend to zero. Each is a branch value with one ramified preimage. This gives three zeros of the derivative inside the circle, while convergence of derivatives gives exactly $r-1\le1$ for a sufficiently small circle. This proves $b\ne0$.

If two small poles have the same $b$, each neighborhood contains a zero of $\widehat X$ approaching its center, with $\widehat Y$ tending to $b$. But over $X=0$ only one of the two values can tend to that nonzero limit after rescaling. Thus the signs differ. Complete the square in $q$ in (495) to obtain (494). At $X=a$ the product $RS$ is constant and one factor is nonconstant affine in $q$. The other vanishes identically. This proves the lemma.

## From pole orders to a Laurent polynomial

Call a pole with $S=0$ the plus pole and one with $R=0$ the minus pole. Write $a,b$ for their respective $X$-values, reusing the letters from (496). Use $\ell_\pm=t_\pm+1$ for present poles and $t_\pm=\ell_\pm=0$ for absent ones. Put $K=d+1$.

By [Theorems 110 and 113](../curves/differentials.md#recovering-an-exact-degree-from-a-period) there is a nonzero input polynomial $H\in M$ with, along the general curve,

$$
\begin{gathered}
\frac{dX}{R+S}=H\thinspace dz=h_i(s,q)\thinspace ds,\qquad
s=z^{-1/a_i},\quad A_i(q)=h_i(0,q),\quad \deg A_i=f_i . \\
\text{(497)}
\end{gathered}
$$

Indeed $dX/(2Y)$ is a nowhere zero regular differential, and comparison at $p_0$ makes its ratio to the differential supplied by [Theorem 110](../curves/differentials.md#a-polynomial-space-on-the-plane) a nonzero constant. Near $s=0$ and any finite base value $h_i$ is $A_i(q)$ times a holomorphic unit, since its zero divisor is vertical. For $G=1/H$ we get

$$
\begin{aligned}
dz\wedge dq&=G\thinspace dX\wedge dR/R,\\
J_{x,y}(X,R)&=jRH,\qquad
G=-a_i s^{-a_i-1}/h_i(s,q).
\end{aligned}
\qquad\text{(498)}
$$

Use $dX\wedge dq=(R+S)dX\wedge dR/R$ for the first identity.

**Lemma 187.** For $L=z$ put $(k,r_+,r_-)=(d,t_+,t_-)$. For $L=G$ use $(K,\ell_+,\ell_-)$. There is a finite expansion

$$
L=\sum_i g_i(X)R^i,\qquad g_i\in\mathbb C(X),\qquad
\max_i(2\deg_X g_i+3i)=k .
\qquad\text{(499)}
$$

Here and below degree for a fraction is numerator degree less denominator degree. Finite poles of $g_i$ can occur only at the plus value $a$ and have order at most $r_+$. The range of nonzero terms is contained in

$$
-\frac{k+2r_-}{3}\le i\le\frac{k+2r_+}{3}.
\qquad\text{(500)}
$$

If the plus pole is present, the upper endpoint occurs for $z$ with coefficient proportional to $(X-a)^{-t_+}$.

To see this, $G$ has poles only at poles of $z$ by (497). Put $D_0=(X-a)^{r_+}(X-b)^{r_-}$, omitting absent factors, and $E=r_++r_-$. Only a pole of order $k+2E$ at $p_0$ remains for $D_0L$. Hence

$$
\begin{aligned}
D_0 L&=\sum_{j\ge0,\ \epsilon=0,1} c_{j\epsilon}(q) X^jY^\epsilon,\\
c_{j\epsilon}&\in\mathbb C[q],\qquad 3\deg c_{j\epsilon}+2j+3\epsilon\le k+2E .
\end{aligned}
\qquad\text{(501)}
$$

Indeed these basis monomials have every nonnegative pole order except one, each once. In $s^K G=-d/h_0$ the coefficient of $s^l$ has degree at most $l/3$ in $q$, since [(253)](../curves/differentials.md#a-polynomial-space-on-the-plane) gives the strict bound $(l+1)/3$ before inversion and $A_0$ is a nonzero constant. The same bound holds for $s^2 X,s^3Y$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion), and $s^d z=1$. Successive subtraction proves (501), with a nonzero constant coefficient at the largest pole order.

At highest weight substitute $S=X^3/R$, $q=R-X^3/R$, $Y=(R+X^3/R)/2$. The total leading part cannot cancel. The functions $X,R-X^3/R$ are algebraically independent, and the involution $R\mapsto-X^3/R$ fixes them and negates $R+X^3/R$. Dividing by $D_0$ gives (499).

On $R\ne0$ a general point of any line $X=c$ lies over general $q$, since $q=R-F(c)/R+\lambda c$ is nonconstant there. Thus only $X=a$ can be polar in this chart, with order $r_+$. Distinct powers of $R$ are independent on that line, so $\deg_X g_i\ge-r_+$ for nonzero terms. Exchanging $R,S$ and negating $q$ gives the corresponding lower bound $-r_-$ for the degree of $g_iF^i$, the coefficient of $S^{-i}$. This proves (500).

At the plus pole the linear coefficient of $X-a$ in $s$ is $(q-\lambda a)A_+(q)$. Consequently

$$
\left.(X-a)^{t_+}z\right|_{X=a}
=\big(R A_+(R+\lambda a)\big)^{t_+}.
\qquad\text{(502)}
$$

The right side has degree $(f_++1)t_+=(d+2t_+)/3$ in $R$. Its last coefficient survives, and (499) and the finite pole bound force the asserted form.

## Counting the roots available for cancellation

Return to input degrees. Write $D=\deg X$, $r=\deg R$, $r'=\deg S$ and $h=\deg H$. Then $r+r'=3D$ and $\max(r,r')=n$ by (494). Suppose after exchanging the two factors if necessary that $r=n>r'$. Now $D<2n/3$. The degree of each term of $z$ in (499) is at most

$$
D\deg_X g_i+ni\ \le\ dD/2+(n-3D/2)i.
$$

Without the plus pole all $i\le\lfloor d/3\rfloor<d/3$, giving degrees strictly below $\deg z=dn/3$. With it the rightmost term alone attains the largest upper bound by (502), and exceeds $dn/3$. Hence

$$
r=r'=n=3k_0,\qquad D=2k_0,\qquad k_0\in\mathbb Z_{>0}.
\qquad\text{(503)}
$$

Compare [the contact estimate (400)](descent.md#the-degree-estimates) and [Kuroda's inequality](descent.md#kuroda). Let $U,V$ be algebraically independent rational functions on the input plane of degrees $\alpha>0,\beta\in\mathbb Z$, with $\deg J(U,V)=h'$. Let $\Phi$ be Laurent polynomial in $V$ over $\mathbb C(U)$, of weighted degree $E'$ with weights $\alpha,\beta$. At a general point of the input line at infinity take $U=T^{-\alpha}$ and $V=(v_0+\cdots)T^{-\beta}$. Let $m$ be the multiplicity of $v_0\ne0$ in the highest weighted part at $U=1$, using leading terms of the rational coefficients. If $v_0$ varies then $m=0$. We have

$$
\deg\Phi(U,V)\ \ge\ E'-m(\alpha+\beta-h'-2).
\qquad\text{(504)}
$$

Indeed $J(U,\Phi)=\Phi_V J(U,V)$ and each input partial derivative lowers degree by at least one, also for fractions. Thus formal differentiation in $V$ increases input degree by at most $\alpha-h'-2$. After $m$ derivatives the leading part survives and its degree is $E'-m\beta$. This proves (504) even when $\beta\le0$.

Apply this to $G$ with $U=X,V=R$. The leading exponents $i$ in (499) all have the parity of $K$. Half their width bounds the multiplicity of a nonzero root. By (498) and (500),

$$
-h\ge K k_0-m(2k_0-h-2),\qquad
K/2\lt m\le(K+\ell_++\ell_-)/3 .
\qquad\text{(505)}
$$

Thus $2(\ell_++\ell_-)>K$. A single small pole would give at most $d/2+2\le K$. With two, put $\delta=d-2(t_++t_-)$. Then $0\le\delta<3$ and $2\delta=3\sum_{i=+,-}(f_i-1)t_i$. This forces $\delta=0$ and

$$
f_+=f_-=1,\quad t_+=t_-=t,\quad d=4t,\quad K=4t+1,\quad m=2t+1 .
\qquad\text{(506)}
$$

The endpoints in (500) are $-m,m$. At $X=1$ multiplication of the leading part by $R^m$ gives a polynomial of degree at most $m$ in $R^2$ with a nonzero root of multiplicity $m$. Hence the leading part of $G$ is

$$
c_0 X^{-t-1}(R-\kappa X^3/R)^m,\qquad c_0\kappa\ne0.
\qquad\text{(507)}
$$

## Can the two poles use the same root?

Suppose $a=b$ and $F'(a)\ne0$. We claim in the input ring that

$$
X-a\mid H^2.
\qquad\text{(508)}
$$

On a general curve the two points above $X=a$ are exactly the small poles. A prime divisor of $X-a$ on the input plane must therefore be vertical over $q$. Otherwise it would give a point of the general fiber with finite $z$ and $X=a$, via the affine normalization in $M$.

On the normalization of $\mathbb P^1_z\times\mathbb A^1_q$ use the [valuation comparison along a vertical component](../curves/differentials.md#from-a-zero-on-the-plane-to-a-zero-at-a-pole). The image of each such divisor in $q=\alpha$ reaches a pole with the valuation unchanged. It cannot reach $p_0$ because $X$ has constant nonzero leading coefficient there. At a small pole the coefficient of $s$ in $X-a$ is $\pm(q-\lambda a)A_i(q)$, so the order along that component is at most two. If $H$ did not vanish there, (498) would give $A_i(\alpha)\ne0$, hence $\alpha=\lambda a$ and $Y=0$ on the component. But (494) and (497) give

$$
\partial_s Y=\big(F'(X)-\lambda(q-\lambda X)/2\big)h_i,
$$

nonzero there. This proves (508). It gives $h\ge k_0$, whereas (505) and (506) give $(m+1)h+2m\le k_0$.

## Two denominators and a second comparison

We can now write $F=(X-a)(X-b)(X-c)$, allowing $a=b$ if the root is multiple. Use

$$
\begin{aligned}
u&=R/(X-a),\qquad v=S/(X-b),\qquad X=uv+c,\\
q&=u(X-a)-v(X-b)+\lambda X .
\end{aligned}
\qquad\text{(509)}
$$

Thus $M=\mathbb C(u,v)$, $dX\wedge dR/R=-du\wedge dv$ and $\deg u=\deg v=k_0$.

**Lemma 188.** The two planes have the following polynomial functions.

$$
Hu,Hv\in\mathbb C[x,y],\qquad
z\in\mathbb C[u,v],\qquad G=-J_{u,v}(z,q)\in\mathbb C[u,v].
\qquad\text{(510)}
$$

Near the plus pole put $w=1/u$ and $F_1=F/(X-a)$. By (497),

$$
\begin{aligned}
q&=(X-a)/w-w F_1(X)+\lambda X,\\
\partial_s w&=\big(1-w^2 F_1'(X)+\lambda w\big)h_+(s,q).
\end{aligned}
$$

Solve this holomorphic differential equation with parameter $q$ and $w(0,q)=0$. The solution agrees generically with the meromorphic function. It is identically zero in $s$ at the root of the linear polynomial $A_+$, and the coefficient of $s$ is $A_+$. Thus near every finite $q$ and $s=0$,

$$
w=s A_+(q)\cdot\text{a holomorphic unit}.
\qquad\text{(511)}
$$

Here $v=(X-c)w$ is regular. At the minus pole use $1/v$ with the exchanged factors. At $p_0$ both $u,v$ are $s^{-1}$ times units.

On the general fiber the expressions in (509) and $u=F_1(X)/S$, $v=(F(X)/(X-b))/R$ leave no other poles, since simultaneous vanishing of $R,S$ requires a special $q$. Thus on the input plane only vertical poles are possible. Comparing orders at the poles as for (508), (498) and (511) show that $H$ clears all of them.

Conversely, if $z$ has a pole on the finite $(u,v)$-plane, approach it in the common open set of the two birational models with $u,v$ bounded and $|z|\to\infty$. The polynomial $q$ stays bounded. Pass to a subsequence where it converges. By [the neighborhoods (308)](../curves/restriction.md#recovering-growth-from-either-expansion) we approach one of the three pole charts with $s\to0$. In each chart at least one of $u,v$ diverges. This proves polynomiality of $z$, and the assertion about $G$ follows from (498).

To finish the theorem, substitution of $uv,u^2v$ for $X,R$ preserves algebraic independence, so (507) gives the ordinary leading part of $G$ in the new plane, of degree $K$,

$$
c_0(uv)^t(u-\kappa v)^m .
\qquad\text{(512)}
$$

On the input plane $J(u,v)=-jH$ and $\deg G=-h$. Thus $u-\kappa v$ cancels at the top. Put $W=v-u/\kappa-c_1$, subtracting the constant leading term if the difference has degree zero and constant initial form. Now $HW$ is a nonzero polynomial by (510), and $J(u,W)=-jH$. Consequently

$$
-h\le w:=\deg W\lt k_0,\qquad k_0+w-h-2\ge0 .
$$

As a polynomial in $u,W$, $G$ has degree $K=2t+m$ with a nonzero term $u^{2t}W^m$. At weights $k_0,w$ the leading weight is at least $2tk_0+mw$, and no leading term has $W$-exponent greater than $m$. If $w\ne0$ then $-k_0<w<k_0$, so the reduced denominator of $w/k_0$ is at least two. The leading exponents of $W$ agree modulo this denominator. The multiplicity of a nonzero root at $u=1$ is at most $\lfloor m/2\rfloor=t$. If $w=0$, the input leading term of $W$ varies and no cancellation is possible. Now (504) gives

$$
\begin{aligned}
-h&\ge 2tk_0+mw-t(k_0+w-h-2)\\
&=tk_0+(t+1)w+th+2t\\
&\ge tk_0-h+2t ,
\end{aligned}
$$

a contradiction. This proves Theorem 184.

## Starting from a polynomial parametrization

**Proposition 189.** Drop (492) and take independent $u,v$. Try the particular chart

$$
\begin{aligned}
X&=uv,\quad R=u,\quad F=X^3+AX^2+BX,\\
S&=v(X^2+AX+B),\qquad Q=R-S+\lambda X .
\end{aligned}
\qquad\text{(513)}
$$

For complex constants $A,B,\lambda$, the only case without critical points is $A=B=\lambda=0$. No case has a polynomial mate $P$ with $J(P,Q)=1$.

Where $R\ne0$ the critical equations in $X,R$ are $R^2=-F$ and $F'=\lambda R$. For $\lambda=0$, $F'$ has a zero off the roots of $F$ unless $F$ has a triple root, by counting multiplicities. For $\lambda\ne0$ consider $F'^2+\lambda^2 F$. A simple root of $F$ contributes nothing, and a triple root only three out of four. With a double root translate to $F=X^2(X-c)$, $c\ne0$. Removing $X^2$ leaves

$$
9X^2+(\lambda^2-12c)X+4c^2-\lambda^2c.
$$

The two lower coefficients cannot both vanish. There is again a root off $F=0$.

In the remaining case $Q=u-u^2v^3$, vanishing of $Q_v$ implies $Q_u=1$. Write $P=\sum_{i\ge0}p_i(v)u^i$. Constant determinant one gives

$$
p'_0=-1,\qquad p'_i=2v^3p'_{i-1}-3(i-1)v^2p_{i-1}\quad(i\ge1).
$$

Inductively $\deg p_i=3i+1$, with leading coefficient equal to the preceding one times $(3i-1)/(3i+1)$. The series cannot terminate. The restriction to (513) is essential to this construction test. Theorem 184 never requires such a parametrization.

## Sources

### LeuSurf

Matthias Leuenberger. [Complete algebraic vector fields on Danielewski surfaces](https://doi.org/10.5802/aif.3015). Annales de l'Institut Fourier 66 (2016), 433–454. [Published text](https://www.numdam.org/article/AIF_2016__66_2_433_0.pdf#page=14), Definition 4.1 and the following projection, p. 445, and Proposition 4.5, pp. 448–449.
