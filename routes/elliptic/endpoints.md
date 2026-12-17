# When the first local and global tests agree

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

A proposed construction can meet four successive tests at infinity and match the equation to order two at **every** affine critical point. Two more degrees at infinity exclude the entire construction. This chapter explains both results of [Q0042](../../cases/Q0042.md) and gives a [calculation with indeterminate parameters](../../tools/check_endpoint.py).

## A local comparison

Suppose we want $dz\wedge dq=G\thinspace du\wedge dv$. Near a nondegenerate critical point take holomorphic coordinates with $q=q(p)+XY$. Write $G\thinspace du\wedge dv=g\thinspace dX\wedge dY$, including the Jacobian of the change of variables. Then

$$
Xz_X-Yz_Y=g .
$$

The criterion is the vanishing of **every** diagonal coefficient $[X^iY^i]g$. Indeed, off the diagonal divide by the nonzero integer $i-j$ to solve, preserving convergence. Compare [León and Scárdua, Corollary 2.2](#leonscardua) with $p=q=1$ in their notation. They use $\eta\wedge\omega_0=dh\wedge\omega_0$ with $\omega_0=d(XY)$ in this case. After the constant term vanishes, any $g$ is in $(X,Y)$, so its two-form has the required expression on the left.

In the original coordinates one can detect the first nonconstant diagonal term without solving for the coordinates. With $H=\mathop{\mathrm{Hess}}\nolimits q$ at the critical point and $W_0=H^{-1}\nabla G$, one needs

$$
\mathop{\mathrm{tr}}\nolimits\big(H^{-1}(\mathop{\mathrm{Hess}}\nolimits G-\partial_{W_0}H)\big)=0 .
$$

Differentiate $G=W\cdot\nabla q$ with $W=(-z_v,z_u)$. One derivative gives $W(p)=W_0$. Two derivatives followed by contraction with $H^{-1}$ leave twice the divergence of $W$ after the displayed subtraction.

For polynomial solvability, compare [Yakovenko's global division](leading.md#yakdiv) with the following uniform obstruction. Here the top form of the cubic has isolated critical point at the origin. No hypothesis about the distinctness of the affine critical values will be needed.

## The uniform obstruction

Use the [notation of (408)](leading.md#two-sources-of-the-gap) over $\mathbb C$.

$$
\begin{aligned}
q&=uv^2-Cv-u^3-2\lambda u^2-Bu,\quad \xi=v-ru-c,\\
S&=u\xi^2-C\xi,\qquad Z=\xi A(S),\qquad f=\deg A\ge2,\quad A\text{ monic},\\
D&=ft,\quad m=(2f+1)t+1,\quad d=D+m-1=(3f+1)t .
\end{aligned}
$$

**Theorem 165.** Let $t\equiv2\bmod 3$ be positive. Assume $G$ is polynomial and

$$
\deg\big(G-\xi^{t+1}A(S)^t\big)\le d-6 .
\qquad\text{(427)}
$$

If there exists a polynomial $z$ with $J_{u,v}(z,q)=G$, then

$$
r=0\qquad\text{or}\qquad \lambda=c=B=C=0 .
\qquad\text{(428)}
$$

**Corollary 166.** The [construction (407)](descent.md#a-change-in-reverse) has no polynomial solution. In fact, with $P_0$ of degree $N\ge1$ vanishing at zero, its right side before scaling is

$$
G_{\rm raw}=A(S-P_0(Z))/A(S).
$$

By [Corollary 164](leading.md#a-test-that-uses-the-construction), solvability requires $r\ne0$ and $t=fN-1\equiv2\bmod3$. Thus $\sigma=f-1/N>1$. After scaling, [Theorem 160](leading.md#two-sources-of-the-gap) gives (427). Now (428) makes the origin a critical point with $\xi=0$, where $G_{\rm raw}=1$. This is impossible. The gap (427) alone does not prescribe that value. In particular, the corollary leaves open what happens for [the pole pattern (389)](descent.md#three-poles-and-multiple-roots) in general.

## From six weights to three equations

We prove the theorem. Assume $r\ne0$. Set $W=Y-r,\ Q_0=r^2-1,\ k_w=(d-w)/3$. With $E=[S^{D-1}]A^t$, $\alpha_0=1,\alpha_1=E$, use the one-variable test [(359)](weights.md#passing-to-a-quotient-in-one-variable)–[(361)](weights.md#one-or-two-linear-conditions). The error in (427) has no terms below weight seven. A term of $A^t$ with degree $D-2$ can first contribute at weight six. Thus for $0\le w\le5$ we need

$$
\begin{aligned}
\Delta&=1+2\lambda\chi+B\chi^2-Cc\chi^3+C^2\chi^4/4,\\
Z_\ast&=\sqrt\Delta\thinspace Y-r-c\chi+C\chi^2/2,\\
N_w&=[\chi^w]\Delta^{-k_w-1/2}
\sum_{j=0}^1\alpha_j\chi^{3j}Z_\ast^{m-2j}(1-C\chi^2/Z_\ast)^{D-j},\\
N_w&\in T_{k_w}\mathbb C[Y],\qquad T_k=(Y^2-1)\partial_Y-2kY .
\end{aligned}
\qquad\text{(429)}
$$

For nonintegral $k$ write $\Pi_{n,k}(r)=L_k(W^n)$ using the quotient functional with $L_k(1)=1$. Weight zero requires $\Pi_{m,k_0}(r)=0$, so $r$ is algebraic and $Q_0\ne0$. Write $z_1=c-r\lambda$. The next conditions are

$$
\begin{aligned}
(t+2)\lambda\Pi_{m,k_1}&=3m z_1\Pi_{m-1,k_1},\\
B&=(2-t)\lambda^2/3+m z_1^2/Q_0,\\
C&=m(r\lambda^2+2\lambda z_1+r z_1^2/Q_0)/3 .
\end{aligned}
\qquad\text{(430)}
$$

Indeed $m-2k_w-1=(t+2w)/3$. In [the calculation](weights.md#the-next-two-weights) of $N_2$ change $m/2-t$ to $m/2-D=(t+1)/2$. The integral $k_2$ gives the two basis elements $[W^m],[W^{m-1}]$ after eliminating $[W^{m-2}]$.

Assume $(\lambda,c)\ne(0,0)$, since otherwise (430) proves (428). Put $\lambda=h_0-rl_0,\ c=rh_0-l_0$, so $z_1=Q_0 l_0$. Consecutive $\Pi$ values cannot vanish together. Thus weight one fixes an algebraic $[h_0:l_0]$. With $h=h_0/l_0$ the formulas for $l_0=1$ are

$$
\begin{aligned}
\lambda&=h-r,\qquad c=rh-1,\\
B&=(2-t)(h-r)^2/3+m Q_0,\qquad C=m(r(h^2+1)-2h)/3 .
\end{aligned}
\qquad\text{(431)}
$$

We keep the homogeneous equations for $l_0=0$.

Apply a linear functional $\ell$ in each row of the table, prescribing its values on the indicated powers of $W$. This yields $V_i+E B_i=0$.

| $i$ | $k$ | Exponents | Values | Argument |
| --- | --- | --- | --- | --- |
| 3 | $k_0$ | $m,m-1$ | $0,1$ | $(Y^2-1)N_3$ |
| 4 | $k_1$ | $m,m-1$ | $3mQ_0,(t+2)(h-r)$ | $(Y^2-1)N_4$ |
| 5 | $k_5$ | $m-3,m-4$ | $1,0$ | $N_5$ |
| 6 | $k_5$ | $m-3,m-4$ | $0,1$ | $N_5$ |

The first two rows follow from weights zero and one and $T_k((Y^2-1)R)=(Y^2-1)T_{k-1}R$. In the fourth weight row before normalization the first value is $3mQ_0l_0$ and the second $(t+2)\lambda$. The other rows use integral $k_5$ and $m-3\ge2k_5+1$. Extend each pair of values by [(361)](weights.md#one-or-two-linear-conditions) in both directions. The upward denominators are $n-2k$ and the downward ones $nQ_0$, all nonzero in the ranges used.

We get $B_3=2r k_0/(m-1)\ne0$ and

$$
\begin{aligned}
E=\frac{m(m-1)Q_0}{18r}\big(& (2t+3)(rh^3-3h^2+3rh-r^2)\\
&+(6m+3)Q_0\big) .
\end{aligned}
\qquad\text{(432)}
$$

After eliminating $E$ and dividing by the nonzero factors in [(449)](#quintics), the last three rows give

$$
F=J_1=J_2=0 .
\qquad\text{(433)}
$$

Here $J_1,J_2$ are names of polynomials. All three are quintics in $h$ homogenized in $h_0,l_0$. In (429) the weights of $\lambda,c,B,C,E$ are $1,1,2,2,3$ and the functional at weight four contributes one. Hence even at $l_0=0$ the top coefficients of the quintics must vanish.

## The open interval of valuations

Embed the number field of $r,[h_0:l_0]$ into $\overline{\mathbb Q}_3$, write $\nu(3)=1$ and set $\rho=\nu(r)$. The weight-zero equation gives

$$
\begin{array}{c|c}
m\bmod3 &\rho\\
\hline
0 & 2/3\le\rho\le1\\
1 & 1/2<\rho<1\\
2 & 1/2\le\rho\le1
\end{array}
\qquad
\rho=1\ \Longrightarrow\ m\text{ odd}.
\qquad\text{(434)}
$$

In fact the coefficient of $r^{m-2i}$ is

$$
(-1)^m3^i\frac{\prod_{b=0}^{2i-1}(m-b)}
{2^i i!\prod_{k=1}^i(6k-3-2d)} .
\qquad\text{(435)}
$$

The final product consists of units. A sole leading minimum excludes $\rho<1/2$, also equality when $3\mid m(m-1)$. If $3\mid m$ the stronger bound follows from [(425)](leading.md#what-a-nonzero-correction-would-require), which only needs the unit property for that product. For $\rho\ge1$ the [digit sum test (368)](weights.md#a-uniform-interval-for-the-roots) leaves $m-2i=0$ for even $m$ and at most $1,3$ for odd $m$, since $(3^j-1)/2>j$ for $j\ge2$. Moving from $1$ to $3$ lowers the digit sum of $i$ by at most one. A tie requires $\rho=1$ and $3\nmid(m-1)/2$.

For now assume $1/2<\rho<1$. Put

$$
\begin{aligned}
\chi_0&=(t+4)r^2,\qquad V_0=(J_2-J_2|_{m=0})/m,\\
U&=\big((\chi_0-3)J_1-r(\chi_0-9)J_2\big)/(3m).
\end{aligned}
\qquad\text{(436)}
$$

Both are polynomials, and $U=0$ is necessary. The columns give lower bounds for the valuations of the coefficients of $h^j$. An unstarred bound is exact. See [the computation](#reproducing-the-calculation) for the coefficient test.

| $m\bmod3$ | Polynomial | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $0,2$ | $F$ | $2+\rho$ | $2$ | $3\rho$ | $2$ | $1+\rho$ | $2\rho$ |
| 0 | $U$ | $3+\rho$ | $3$ | $2+3\rho$ | $3$ | $2+\rho$ | $2+2\rho$ |
| 0 | $V_0$ | $3$ | $(4+\rho)^\ast$ | $3$ | $2+\rho$ | $(3+2\rho)^\ast$ | $(3+\rho)^\ast$ |
| 2 | $J_2$ | $3$ | $3+\rho$ | $3$ | $2+\rho$ | $2+2\rho$ | $(3+\rho)^\ast$ |
| 1 | $J_1$ | $4+\rho$ | $(3+2\rho)^\ast$ | $(4+\rho)^\ast$ | $2+2\rho$ | $(3+\rho)^\ast$ | $(3+2\rho)^\ast$ |
| 1 | $J_2$ | $(3+2\rho)^\ast$ | $2+3\rho$ | $2+2\rho$ | $2+\rho$ | $2+2\rho$ | $2+3\rho$ |

Columns zero and five exclude $h_0l_0=0$. Set $\eta=\nu(h)$. In each vanishing row the minimum after adding $j\eta$ must occur at least twice.

### When three divides m

The lower hull for $F$ joins columns $0,1,5$ since $\rho\ge2/3$. Thus $\eta=\rho$ or $\eta=(1-\rho)/2$. In the latter case only column one minimizes for $U$. In the former,

$$
F(r)=3mrQ_0^3\big((6tm-3t+5m-5)r^2+18m^2-12m-6\big)
$$

with $F(r)$ denoting $h=r$. This has valuation $2+\nu(m)+\rho$. The divided difference $(F(h)-F(r))/(h-r)$ has valuation two by column one, so $\nu(h-r)=\nu(m)+\rho$. But

$$
J_2|_{m=0}=2r(t-2)(t+1)(t+2)(\chi_0-3)(r-h)^5
$$

has valuation greater than $3+\nu(m)$, while $m V_0$ has precisely that valuation by column zero. They cannot sum to zero.

### When m has residue two

For $\eta\le0$ only column five minimizes for $F$. For $\eta>0$ the tie for $J_2$ must be between columns zero and three. Thus $\eta=(1-\rho)/3$. In $F$ column five beats column two by $3\eta-\rho=1-2\rho<0$ and also beats every other column.

### When m has residue one

For $\eta>(2-\rho)/3$ only column zero minimizes for $J_1$. In $J_2$ only column three minimizes for $-\rho<\eta\le(2-\rho)/3$, and only column five for $\eta<-\rho$. At the remaining $\eta=-\rho$, $x=rh$ is a unit.

After substituting $h=x/r$ form the polynomials

$$
\widehat F=r^3F,\quad
\widehat V=r^3\big((3-(t+1)r^2)r J_2+(t+1)r^2 J_1\big).
$$

Set $g=x^2-2x+r^2$. Then

$$
\begin{aligned}
\widehat F|_{m=1}&=-3tr^2\big((t-1)r^2-(t+2)x+3\big)g^2,\\
\widehat V|_{m=1}&=135t(t+2)r^2 Q_0 x g^2 .
\end{aligned}
\qquad\text{(437)}
$$

Subtract these values and divide each difference by $m-1$. The first quotient reduces to $x^5$ in the residue field, the second has valuation at least three. Since $m>1$, $\widehat F=0$ gives $1+2\rho+2\nu(g)=\nu(m-1)$. Thus the second value in (437) has valuation $2+\nu(m-1)$, too small for $\widehat V=0$.

## The two endpoints

At $\rho=1$ start from the lowest power of $r$ in (435). At $\rho=1/2$ start from the highest. In each case normalize the two polynomials $\Pi_{m,k_j}(r)$ for $j=0,1$ by dividing by the indicated term. Write the result as $F_j(z_\ast)$ for $F_j(\zeta)=\sum_{i\ge0}a_{ji}\zeta^i$. The unit $z_\ast$ here is independent of the notation for the unknown primitive $z$.

* At $\rho=1$, $m$ is odd of residue zero or two. Divide by the linear term, set $z_\ast=r^2/9$ and use

$$
a_{ji}=\frac{3^i\prod_{k=1}^i(m-2k+1)(t+3-6k+2j)}{(2i+1)!},
\qquad H_j=F_j+2\zeta F'_j .
\qquad\text{(438)}
$$

* At $\rho=1/2$, $m$ has residue two. Divide by $(-r)^m$, set $z_\ast=3/r^2$ and use

$$
a_{ji}=\frac{\prod_{b=0}^{2i-1}(m-b)}
{2^i i!\prod_{k=1}^i(6k-3-2d+2j)},\qquad
H_j=mF_j-2\zeta F'_j .
\qquad\text{(439)}
$$

These are finite sums at the original integers. In both cases $F_0(z_\ast)=0$ and the logarithmic derivative $r\Pi' _ {m,k_1}/\Pi_{m,k_1}$ equals $H_1(z_\ast)/F_1(z_\ast)$ wherever defined.

### Why finite precision suffices

Write $t=3T-1,\ m=3M+a$, with $a=0,2$ and $2d=3m-t-3$. Work in $\mathbb Z_3\langle T,M,\zeta\rangle$, the ring of series that reduce to polynomials modulo every $3^b$. In (438) the coefficients have valuation at least $\lfloor i/3\rfloor$, since $\nu((2i+1)!)\le i$ and at least one factor $m-2k+1$ in each successive triple is divisible by three. In (439) the factors $6k-3-2d+2j$ reduce to nonzero constants. The bound for $i\ge1$ is $\lfloor2i/3\rfloor-\nu(i!)\ge(i-1)/6$. The term $i=2$ of (438) is divisible by three as well. Modulo three,

$$
\begin{array}{c|cc}
& F_0 & F_1\\
\hline
(438),\ a=0 &1-\zeta&1+\zeta\\
(438),\ a=2 &1+\zeta&1-\zeta\\
(439),\ a=2 &1-\zeta&1+\zeta
\end{array}
\qquad\text{(440)}
$$

In particular $F_1(z_\ast)$ is a unit. If $l_0=0$, (430) would force $\lambda=0$, so we may use $h$. In rows one and three iterate $\zeta\mapsto\zeta+F_0(\zeta)$ starting at one. Its divided difference is divisible by three. This gives a unique root in the unit disk even in a complete extension field, and constructs it as a series in $T,M$. Reverse the signs for row two.

We also use uniqueness in two variables. For two points with the same reduction, the difference of each restricted series is a linear combination of the coordinate differences, with coefficients reducing to its partial derivatives. This follows by polynomial subtraction at every precision. Invertibility of the reduced Jacobian of two equations therefore gives at most one common zero in the residue class. We will exhibit exact comparison points.

### Valuation one

Using $\Pi' _ {m,k_1}=-m\Pi_{m-1,k_1}$, (430) gives

$$
x=rh/3=3z_\ast-\frac{(9z_\ast-1)H_1(z_\ast)}{(t+2)F_1(z_\ast)}.
\qquad\text{(441)}
$$

For $m\equiv2\bmod3$ one has $z_\ast\equiv x\equiv-1$ and $h$ is a unit. At this endpoint the terms of $J_2$ in columns zero, two and three start with coefficients $-27,27,9r$ and all other coefficients have valuation greater than three. Thus $J_2/27$ reduces to $-1+h^2(1+x)=-1$.

For $3\mid m$ substitute $r=3\sqrt{z_\ast},\ h=x/\sqrt{z_\ast}$ into $P=U,J_2,F$ and multiply by $z_\ast^3/(\sqrt{z_\ast})^\epsilon$ to obtain $P^\circ$. Here $\epsilon=1,0,1$ respectively is the parity of the total degree in $r,h$ of every term of $P$. The power $z_\ast^3$ clears negative exponents. Using (438) modulo $3^5$ gives, coefficient by coefficient,

$$
\frac{1}{3^4}(U^\circ,J_2^\circ,F^\circ)
\equiv(1-M,\ T^2-T,\ M^2-T^2)\pmod3 .
\qquad\text{(442)}
$$

Thus $T\equiv M\equiv1$, with invertible Jacobian of the first two equations. At the exact point $T=M=1$ we have $t=2,m=3,d=2$. The values $r=3,\ h=-1$ satisfy (438), (441) and all three equations. Uniqueness leaves only this point, contrary to $m\ge5t+1$.

### Valuation one half

Here $m=3M+2$. Use (439) and

$$
s=r^2=3/z_\ast,\qquad
x=h/r=1-\frac{(3-z_\ast)H_1(z_\ast)}{(t+2)F_1(z_\ast)}.
\qquad\text{(443)}
$$

Write $a_\ast=F/r,\ b_\ast=J_1/r,\ c_\ast=J_2$ evaluated at $h=rx,\ r^2=s$. By parity they belong to $\mathbb Z_3\langle T,M\rangle$. Testing finitely many residues alone encounters an entire line of common zeros.

**Lemma 167.** On $T+M+1=0$ one has $z_\ast=4,\ x=2$ and $a_\ast=b_\ast=c_\ast=0$.

Here $t=-m-2$. Take $M$ a nonnegative integer, a dense set in $\mathbb Z_3$, so (439) terminates. With $d=(4m-1)/2$, $\Pi_{m,k}$ for $k=k_0,k_1$ is proportional to

$$
[w^m]\thinspace (1-2rw+w^2)^{m-k-1/2}.
$$

This is the [Gegenbauer generating function](#gegen). Expanding and dividing by the leading coefficient gives (435) normalized in the same way, with $d$ replaced by $d-j$ for $k_j$. The two exponents are $(m-1)/3,m/3$, both nonintegral, so the leading factors are nonzero.

Set $r^2=3/4$ and $L(y)=y^3-2ry^2+y$. The first coefficient is $[y^{-1}]L^{(m-1)/3}$ at infinity, using $w=1/y$. This residue coefficient is unchanged by translation. With $Y_1=y-2r/3$ one has $L=Y_1^3+\text{constant}$. Only exponents congruent to $m-1\equiv1\bmod3$ occur. The coefficient vanishes, so the root from (440) is $z_\ast=4$.

For the second coefficient $[y^0]L^{m/3}$ apply $r\partial_r+m$ **before** imposing $r^2=3/4$. The result is

$$
m[y^{-1}]\left(y^2-8ry/3+1\right)L^{m/3-1}.
$$

The quadratic has zero constant term in $Y_1$, while the powers in $L^{m/3-1}$ are congruent to two modulo three. Again the coefficient vanishes. Thus $H_1/F_1=-m$ and (443) gives $x=2$. Both identities extend by continuity. Finally after $t=-m-2,\ h=2r$ all three polynomials in (433) are divisible by $4r^2-3$, proving the lemma.

### Dividing out the line

Set

$$
(R_1,R_2,R_3)=
\frac{1}{T+M+1}
\left(\frac{a_\ast}{3^6},\frac{b_\ast+c_\ast}{3^8},
\frac{b_\ast+3a_\ast}{3^8}\right).
\qquad\text{(444)}
$$

Divisibility by powers of three is checked at finite precision. For the linear factor Lemma 167 is essential. The remainder at $T=-M-1$ vanishes identically as a series, since otherwise its lowest nonzero term would dominate for $M$ sufficiently small and nonzero. Divide by the monic factor at every precision to obtain restricted series for all three quotients. At the original integers $t+m+2>0$, so the three quotients must vanish.

The computation modulo $3^{12}$ gives

$$
\begin{aligned}
R_1&\equiv -T^2-T+M^2,\\
R_2&\equiv -T^2M+TM^2+TM-M^3+M^2-M,\\
R_3&\equiv -T^3-T^2M-T^2-TM+M^2\pmod3 .
\end{aligned}
\qquad\text{(445)}
$$

Since $T,M\in\mathbb Z_3$, $T\equiv1$ would give $M^2\equiv2$, impossible. The only remaining pairs modulo three are $(0,0),(-1,0)$. At the first the linear terms of $R_1,R_2$ are $-T,-M$, giving uniqueness.

At the second write $T=-1+3T',\ M=3Y$. We verify below that $(-1,0)$ is an exact zero, so the reduction of $R_1/3$ is $T'$ by differentiation. Put $T=9X-1$. Coefficientwise,

$$
\begin{aligned}
R_1/9&\equiv X+Y^2-Y,\\
R_2/27&\equiv X-Y^3-Y^2+Y,\\
R_3/9&\equiv -X+Y^2-Y\pmod3 .
\end{aligned}
\qquad\text{(446)}
$$

Vanishing forces $X\equiv Y^2-Y\equiv Y^3\equiv0$. The Jacobian of the first and third rows in $X,Y$ is invertible at zero.

Both centers have $m=2$, with $t=-1,-4$ respectively. On $M=0$, (439) and (443) give $z_\ast=-t,\ x=-(t+2)$. Each entry of $t^5(a_\ast,b_\ast,c_\ast)$ is a polynomial in $t$ divisible by $(t+1)(t+4)^2$. Since $T+M+1=(t+4)/3$ here, the quotients vanish at both centers. Uniqueness leaves only these two points, neither compatible with $m\ge5t+1,\ t\ge2$. This finishes Theorem 165.

## A construction that passes four weights

**Proposition 168.** Take $f\ge4$ odd with $3\mid f$ and $9\nmid f$, $N\ge5$ odd, $t=fN-1$. In [(407)](descent.md#a-change-in-reverse) one can arrange $r\ne0$, $(\lambda,c)\ne(0,0)$ and simultaneously

* (429) at weights zero through three for the scaled right side,
* $G_{\rm raw}\in\mathfrak m_p^3$ at every affine critical point $p$ of $q$.

Thus even a constant local primitive matches the equation through degree two there.

Indeed $m=(2f+1)t+1$ is odd and divisible by three. Use the unit root of (438), $r^2=9z_\ast$ and $h=3x/r$ from (441). The sums terminate, so $r,h$ are algebraic and we can embed into $\mathbb C$. Set the coefficients by (431) and (432). Taking $l_0=1$ ensures $(\lambda,c)\ne(0,0)$. At weights zero, one and three the quotient is one-dimensional. The test at weight three is nonzero as a functional since $L_{k_0}(Y^2-1)=2k_0/(1-2k_0)\ne0$. At weight two both coefficients were eliminated in (430).

Let $\mathcal R$ be the resultant in $u$ of $q_v,q_u$ on $v=ru+c$, both taken as quadratics. The same precision as for (442) gives

$$
z_\ast^3\mathcal R/9\equiv-(T-M)^2\pmod3 .
\qquad\text{(447)}
$$

Now $T=fN/3,\ M=f((2f+1)N-2)/3$, hence $T-M\equiv2f/3\ne0$. In particular $\xi$ is nonzero at every critical point. There are at most four such points. For $C\ne0$ eliminate $v=C/(2u)$ to obtain $4u^2(3u^2+4\lambda u+B)=C^2$. For $C=0$ use the two axes. The pairs $(s_i,\xi_i)=(S(p_i),\xi(p_i))$ are distinct since we can recover $u,v$ with $\xi_i\ne0$.

Choose

$$
A(S)=(S-\beta)^{f-1}(S-\delta),\qquad
\delta=-E/t-(f-1)\beta .
$$

This keeps $[S^{D-1}]A^t=E$. We can choose $\beta$ so that all $x_i=\xi_i A(s_i)$ are nonzero and distinct. As polynomials in $\beta$ their leading coefficients recover $\xi_i$ up to a common nonzero factor. Their unique root of multiplicity at least $f-1$ is $s_i$. Thus equality or vanishing excludes only finitely many $\beta$. Interpolate $P_0(0)=0,\ P_0(x_i)=s_i-\beta$ with degree exactly $N$, possible since there are at most five conditions and we can add a degree $N$ polynomial vanishing at all the inputs. At each $p_i$ we have $S-P_0(Z)-\beta=0$ and $A(S)\ne0$. This gives order at least $f-1\ge3$ as required.

## Reproducing the calculation

Run [check_endpoint.py](../../tools/check_endpoint.py) as in [the verification instructions](../../CONTRIBUTING.md#optional-symbolic-calculations). Its output labels A, B, C represent the three polynomials $F,J_1,J_2$. They have 122, 218 and 189 terms. All coefficient checks use polynomial variables, with no bound on $t$ or $m$.

### Quintics

In (429) put $\omega=r(\sqrt\Delta-1)-c\chi+C\chi^2/2$, so $Z_\ast=\sqrt\Delta W+\omega$. Choosing $(-C)^a$ and $\omega^p$ with $s=2j+a,\ i=s+p,\ n=w-3j-2a$ contributes to $W^{m-i}$ the following multiple of $\alpha_j$.

$$
\binom{D-j}a(-C)^a\binom{m-s}p
[\chi^n]\omega^p\Delta^{((t+2w)/3-i)/2} .
\qquad\text{(448)}
$$

Sum for $a,p\ge0,\ p\le n$. Compute the powers by $\Delta(\Delta^e)'=e\Delta'\Delta^e$. In the recurrence [(361)](weights.md#one-or-two-linear-conditions) each step multiplies all existing values by the denominator for the new value. Call the cleared rows $v_i+E b_i$. With

$$
\begin{aligned}
K&=(m-2)(t+3)(t+6)(t-3m+3)Q_0^2,\\
L&=(t+2)(t+5)(t+8)(t-3m+5),\qquad L'=(t+4)(t+7)(t+10)
\end{aligned}
$$

the normalization is

$$
\begin{aligned}
b_3&=-rK/27,\qquad E=-v_3/b_3,\\
b_3v_4-v_3b_4&=K m(m-3)(m-2)L Q_0^3 F/157464,\\
b_3v_5-v_3b_5&=-K(m-4)(t+1)L'Q_0 J_1/7085880,\\
b_3v_6-v_3b_6&=-K(m-4)(m-3)L'Q_0^2 J_2/2361960 .
\end{aligned}
\qquad\text{(449)}
$$

All the factors removed are nonzero by $m\ge5t+1,\ t\ge2,\ rQ_0\ne0$. Exact division produces the integral polynomials. The program tests (432), the identities at $m=0,1$, $h=r$, the point of (442), divisibility in Lemma 167 and the two centers after (446).

### Valuations

Substitute $t=3T-1,\ m=3M+a$. For a term $T^l M^n r^i h^j$ with coefficient of valuation $v$, test $v+i\rho$ against the indicated linear bound at both endpoints. For each exact bound there is a single term with identical linear function and $l=n=0$. The signs printed refer to the residue of its coefficient after division by $3^v$. A question mark denotes a starred entry. The seven rows correspond to $F$ twice, $U,V_0,J_2,J_1,J_2$ in table order. The two divided differences after (437) and the separate check of $J_2$ at $\rho=1$ use the same coefficient method.

### Restricted series

Modulo $3^b$ use $i<3b$ in (438), $i<6b+4$ in (439), by the bounds before (440). Remove powers of three before division by units. Iterate $b$ times and check $F_0(z_\ast)=0$ at working precision. For (438) with $3\mid m$ take $b=5$ for (442) and apply the same computation to $9\mathcal R$ for (447). For (439) take $b=12$. After the divisions in (444) and (446) the three rows still have four, one and two digits respectively. Monic division preserves the working precision. The infinite divisibility argument for the comparison line is separate.

## Sources

### LeonScardua

Victor León and Bruno Scárdua. [Relative Cohomology and Deformations of Foliations with Holomorphic First Integrals](https://doi.org/10.1007/s12346-026-01577-y). Qualitative Theory of Dynamical Systems 25 (2026), article 152. §2.2, especially Corollary 2.2 on p. 18.

### Gegen

NIST Digital Library of Mathematical Functions. [Generating Functions](https://dlmf.nist.gov/18.12#E4), §18.12, equation 18.12.4, consulted 16 December 2026. The comparison line uses the binomial expansion of this identity.
