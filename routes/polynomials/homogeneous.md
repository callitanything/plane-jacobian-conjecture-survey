# Two weighted homogeneous generators

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

Suppose $U,V$ are homogeneous for coprime integer weights of opposite signs and generate a proper subalgebra of $\mathbb C[x,y]$. For fixed $P=H(U,V)$, the [criterion below](#a-necessary-and-sufficient-equation) characterizes the existence of a mate making a noninvertible Keller pair. It combines a prescribed form for $U,V$ with a polynomial Jacobian equation. The functions may each contain arbitrarily many monomials and the resulting component may have arbitrarily many weights. This changes the problem from [counting weights](sparse.md) to asking how much of the function field those weights recover.

All fields here contain $\mathbb C$. [Makar-Limanov, lemma on the second coordinate](newton.md#mlpolytope) recovers $y$ from $x$ and both components of a Keller pair, even on a line with $x$ fixed. Here we first have access to the weighted pieces of just one component. The other component will be constrained by a trace calculation.

## The field of the coefficients

**[Q0065](../../cases/Q0065.md), Lemma 300.** Let $K/L$ be a finite extension of function fields of one variable over $\mathbb C$. Take a nonconstant $v\in L$ and extend $D=d/dv$ to $K$ and to an independent variable $w$ with $Dw=0$. Suppose

$$
\begin{aligned}
P&\in K[w,w^{-1}],\quad Q=\sum_{j=l}^n q_j w^j\in L[w,w^{-1}],\\
l&\lt n,\qquad lnq_l q_n\ne0,\\
(DP)Q_w-P_w DQ&=h w^{b-1},\quad h\in K,\quad b\in\mathbb Z .
\end{aligned}
\qquad\text{(855)}
$$

Then all coefficients of $P$ and $h$ belong to the largest abelian Galois extension $K_0$ of $L$ contained in $K$.

Take the compositum of all such extensions. Let $\tau$ be normalized trace from $K$ to $K_0$. By [Kaltofen, Theorem 2.1 and its corollary](#kaldiff), a derivation extends uniquely to a finite separable extension and commutes with the automorphisms over the base in a normal closure. Summing over embeddings gives $D\tau=\tau D$. The constants of $D$ in $K$ are exactly $\mathbb C$, since annihilating any transcendental element would force $D=0$ by separability.

Suppose $P-\tau P$ is nonzero and its highest term is $p_m w^m$. For this difference (855) holds with $h-\tau h$ on the right. The coefficient on the left at $w^{m+n-1}$ is

$$
nq_n Dp_m-mp_m Dq_n .
\qquad\text{(856)}
$$

If this vanishes then $p_m^n/q_n^m$ is a nonzero constant. Hence $p_m^{|n|}\in L$. The field $L(p_m)$ is cyclic Galois over $L$ because $L$ contains all roots of unity. This gives $p_m\in K_0$, contradicting $\tau p_m=0$. The same argument works at the lowest term $p_a w^a$ using $q_l$. Since $a+l<m+n$, the two nonzero terms cannot match a single power on the right. This proves $P=\tau P$, then $h\in K_0$.

**Why both endpoint exponents matter.** Take $K=\mathbb C(t)$ and $L=\mathbb C(v)$ for $v=t^3-t$. This cubic extension is nonnormal, since the discriminant $4-27v^2$ is nonsquare. Thus $K_0=L$. For $P=t$ and $Q=1+w$ the left side is $Dt$ and for $Q=1+w^{-1}$ it is $-(Dt)w^{-2}$. Each is a single power while $t$ does not descend.

## A necessary and sufficient equation

**[Q0074](../../cases/Q0074.md), Theorem 359.** Give $x,y$ weights $q,-p$ with $p,q$ coprime positive integers. Suppose $U,V$ are homogeneous for these weights and
$\mathbb C[U,V]\subsetneq\mathbb C[x,y]$. Fix $H\in\mathbb C[X,Z]$ and put $P=H(U,V)$. A polynomial mate giving a nonautomorphic Keller pair exists **if and only if** all the following hold, allowing exchange of the axes with reversal of the signs of the weights, and exchange of $U,V$ with the corresponding change in $H$.

First the generators have the form

$$
\begin{aligned}
q&=1,\quad p=i\ge3,\quad T=x^iy,\\
U&=xf(T),\quad V=yg(T),\qquad f(0)g(0)\ne0 .
\end{aligned}
\qquad\text{(1043)}
$$

There are $d\ge2$, nonzero constants $\lambda,\mu$ and a polynomial $S$ in $T$ with

$$
S(0)=1,\qquad S'=\mu f^{i-1},\qquad S^d=1+\lambda T f^i g .
\qquad\text{(1044)}
$$

Finally, for $\Delta=1+X^iZ$ and $H_\ast(X,Z)=H(X,Z/\lambda)$ there exists $R\in\mathbb C[X,Z]$ with

$$
d\Delta J_{X,Z}(R,H_\ast)+R J_{X,Z}(\Delta,H_\ast)\in\mathbb C^\times .
\qquad\text{(1045)}
$$

This last equation is precisely [the cyclic construction, (869)](cyclic.md#a-symmetry-with-a-pole). Solving it is the remaining difficulty.

### Axes and coordinates

Suppose such a pair $P,Q$ exists. If $P$ is constant along either axis then $Q$ is affine linear there, and [injectivity on a line](../curves/fibers.md#oneline) gives a contradiction. Each axis therefore needs a generator with a nonconstant restriction. The weights there have opposite signs. Order the generators so

$$
T=x^p y^q,\qquad U=x^s f(T),\quad V=y^r g(T),\quad
s,r\ge1,\quad f(0)g(0)\ne0 .
\qquad\text{(1046)}
$$

The integers $qs,pr$ are coprime. Otherwise take $\zeta$ of prime order dividing both. The nonidentity transformation $(x,y)\mapsto(\zeta^q x,\zeta^{-p}y)$ fixes $P$. Since $P$ has a linear term at the origin, one multiplier must be one. Along the fixed axis the transverse derivative of $P$ is zero, hence its tangential derivative is a nonzero constant by the Jacobian equation. The line theorem again applies. The same reasoning excludes $P\in\mathbb C[x^s,y^r]$ when $sr>1$.

Choose integers $a,b$ with $asq-brp=1$. Set

$$
\begin{aligned}
w&=U^a V^b=x^{as}y^{br}\chi(T),\qquad \chi=f^a g^b,\\
v&=U^{pr} V^{qs}=T^{sr} f^{pr}g^{qs},\\
A&=T^{as-br-1}\chi^{p-q}.
\end{aligned}
\qquad\text{(1047)}
$$

The exponent matrix for $w,v$ has determinant one. Thus $U,V$ are Laurent monomials in $w,v$. The other change of coordinates gives $x=T^{-br}(w/\chi)^q$, $y=T^{as}(w/\chi)^{-p}$, so $\mathbb C(x,y)=\mathbb C(T,w)$ and

$$
dx\wedge dy=-A w^{q-p-1}\thinspace dT\wedge dw .
\qquad\text{(1048)}
$$

### The outer polynomial

Put $K=\mathbb C(T)$, $L=\mathbb C(v)$. In (855) exchange the roles of $P,Q$. Now $P\in L[w,w^{-1}]$ has both positive and negative exponents by its two axis restrictions, and $Q\in K[w,w^{-1}]$. By (1048) the right side is a nonzero constant times $(A/v') w^{q-p-1}$. Thus the coefficients of $Q$ and $A/v'$ belong to $K_0$.

By [Binder, Proposition 1.2(7),(10)](#binderpoly), an intermediate field containing a nonconstant polynomial has a polynomial generator whose degree is the index in $K$. Geometrically, Lüroth's theorem gives a rational intermediate curve. The unique pole of $v$ in $K$ is the only point above the pole on this curve. Choose a coordinate $B$ with that point downstairs at infinity. Then $B$ is polynomial in $T$ and $v$ polynomial in $B$.

Every element of the Galois group of $K_0/L$ acts on $B$ by an affine map, fixing the unique pole of $v$. Averaging a finite orbit gives a common fixed point $\beta$. The multipliers on $B-\beta$ form a group of order $d=[K_0:L]$. Thus

$$
K_0=\mathbb C(B(T)),\qquad
v=c+\alpha(B-\beta)^d,\qquad \alpha\ne0 .
\qquad\text{(1049)}
$$

This includes $d=1$. Since $A\thinspace dT=(A/v')\thinspace dv$ descends to the $B$-line, the ramification index $e_u$ of $B$ at a finite point $u$ satisfies

$$
e_u\mid 1+\mathop{\mathrm{ord}}\nolimits_u A .
\qquad\text{(1050)}
$$

Indeed a differential of order $j$ pulls back to order $e_u(j+1)-1$. At zero, $e_0$ divides both $sr$ and $as-br$. They are coprime, since a prime dividing both would contradict $asq-brp=1$. Hence $e_0=1$.

### Why both exponents are one

If $sr>1$, the zero of $v$ at $0$ has order $sr$ and must come from the outside ramification in (1049). Hence $c=0$ and $d=sr$. The polynomial $f^{pr}g^{qs}$ is an $sr$-th power. Comparing multiplicities modulo $s$ and $r$ gives $f=f_0^s$ and $g=g_0^r$ since $\gcd(qs,pr)=1$. Put $\xi=xf_0(T)$, $\eta=yg_0(T)$. Then

$$
K_0=\mathbb C(\xi^p\eta^q),\qquad
w=\xi^{as}\eta^{br},\qquad K_0(w)=\mathbb C(\xi,\eta).
$$

Both $P,Q$ lie in this last field. Their Jacobian is a nonzero constant, so the chain rule gives

$$
\begin{aligned}
J(\xi,\eta)&=f_0g_0+T(pf'_0g_0+qf_0g'_0)\\
&\in\mathbb C(T)\cap K_0(w)=K_0 .
\end{aligned}
\qquad\text{(1051)}
$$

Its degree in $T$ is $\deg f_0+\deg g_0$ since the top coefficient is multiplied by $1+p\deg f_0+q\deg g_0$. This last number is the degree of $\xi^p\eta^q$ in $T$, strictly larger. A nonconstant polynomial in $K_0$ cannot have degree below that index. Thus $f,g$ are constants and $P\in\mathbb C[x^s,y^r]$, already excluded. We have $s=r=1$.

### Accounting for finite ramification

Now $v=Tf^p g^q$ has a simple zero at $0$, so the outer map of (1049) is unramified over zero. At any nonzero root $u$ of $fg$, put $F=\mathop{\mathrm{ord}}\nolimits_u f$ and $G=\mathop{\mathrm{ord}}\nolimits_u g$. We have $e_u=pF+qG$ and

$$
\begin{aligned}
1+\mathop{\mathrm{ord}}\nolimits_u A
&=1+(p-q)(aF+bG)\\
&=(a-b)(pF+qG)+1-F-G .
\end{aligned}
$$

Since $0\le F+G-1<e_u$, (1050) forces $F+G=1$. At every remaining finite point (1050) gives $e_u=1$. Consequently, with $D=\deg B$,

$$
\begin{aligned}
B'&=\gamma f^{p-1}g^{q-1},\qquad\gamma\ne0,\\
D&=1+(p-1)\deg f+(q-1)\deg g,\\
(d-1)D&=\deg f+\deg g .
\end{aligned}
\qquad\text{(1052)}
$$

The last line follows from $\deg v=dD$. Its right side is positive by the proper subring hypothesis. Thus $d\ge2$ and $\min(p,q)=1$, since otherwise $D>\deg f+\deg g$.

Choose the order to give $q=1$, $p=i$. We can take $a=1$, $b=0$, hence $w=U$. This keeps $v,K_0$ and only changes $w$ by a power of $v$ and possibly inversion. Since $B(0)\ne\beta$, take $S=(B-\beta)/(B(0)-\beta)$ in (1049). We obtain (1044) with $i\ge1$ for now.

### Returning to polynomials

We know $Q\in\mathbb C(S)[U,U^{-1}]$ and

$$
V=\frac{S^d-1}{\lambda U^i},\qquad
U^{-i}\thinspace dU\wedge dS=\mu\thinspace dx\wedge dy .
\qquad\text{(1053)}
$$

There are no finite coefficient poles in $S$.

* If $s_0^d\ne1$, choose $t_0$ with $S(t_0)=s_0$. We have $t_0f(t_0)\ne0$. On $T=t_0$ the variable $U$ runs through $\mathbb C^\times$. A nonzero Laurent polynomial in $U$ leading a pole would give a pole of $Q$ in the original plane.
* If $s_0^d=1$, the restriction of $P$ to $S=s_0$ in the Laurent chart is $H(U,0)$, nonconstant by the axis restriction. The derivative in $S$ of a pole of $Q$ produces a pole of strictly higher order in $P_U Q_S$ than is possible in $P_S Q_U$. This contradicts (1053).

On a new plane take $U=X$, $S=1-X^iY$, $Z=(S^d-1)/X^i$. The new first polynomial is $H_\ast(X,Z)$ and its mate is in $\mathbb C[X,X^{-1},Y]$. Their Jacobian is a nonzero constant by (1053). Since $Z(0,Y)=-dY$ and $H(0,V)$ is nonconstant, the same pole argument excludes a pole at $X=0$.

Now replace $S$ by $\zeta S$ with $\zeta^d=1$ at fixed $X$. The first component is invariant and the Jacobian is multiplied by $\zeta$. The pole argument applies to each translate of the mate. Average the translates with weights $\zeta^{-1}$ to preserve the determinant. Only powers of $S$ congruent to one modulo $d$ remain, giving $S R(X,Z)$ with $R$ Laurent in $X$ and polynomial in $Z$. Because $S(0,Y)=1$ and $Z(0,Y)=-dY$, a lowest negative power of $X$ in $R$ cannot cancel. Thus $R$ is a polynomial.

This mate vanishes on $X^iY=1$. The [punctured-line estimate (867)](cyclic.md#what-the-punctured-line-forces) gives $i>1+(1+r_0)b_0$ for a positive degree ratio $r_0$ and a positive integer pole order $b_0$. In particular $i\ge3$. For $Q_\ast=SR(U,Z)$, $P=H_\ast(U,Z)$ and $Z=(S^d-1)/U^i$ the calculation is

$$
\begin{aligned}
dQ_\ast\wedge dP={}&\big(d\Delta J(R,H_\ast)+R J(\Delta,H_\ast)\big)(U,Z)\\
&{}\cdot U^{-i}\thinspace dU\wedge dS .
\end{aligned}
\qquad\text{(1054)}
$$

Here $d$ multiplying $\Delta$ denotes the covering degree. In the new plane the last form is $-dX\wedge dY$, so algebraic independence of $X,Z$ gives (1045).

Conversely, given (1043)–(1045), take $Z=\lambda V$ in the **original** plane and use $Q_\ast=S(T)R(U,\lambda V)$. Equations (1053)–(1054) give the constant Jacobian. For any root $t_0$ of $S$, necessarily nonzero, this mate vanishes on the closed curve $x^iy=t_0$ isomorphic to $\mathbb C^\times$. Such a curve cannot be closed in an affine line, so the mate is not a coordinate. This proves both directions.

## Choosing two elements in a quotient

**[Q0074](../../cases/Q0074.md), Corollary 360.** Let $m\ge2$ be even, $T=x^my$ and

$$
\mathcal B=\mathbb C[x^2,x(1-2T),-4y(1-T)] .
\qquad\text{(1055)}
$$

A Keller pair in $\mathcal B$ with at least one member polynomial in two homogeneous elements of $\mathcal B$ for weights $(1,-m)$ exists exactly when (1045) has a solution $R,H_\ast$ for $i=m$ and some $d\ge2$.

Indeed [the invariant ring (731)](../finite-maps/quotient.md#the-two-charts-and-the-quotient) after exchanging axes is (1055). Its elements are invariant under $(x,y)\mapsto(-x,x^{-m}-y)$. Thus every pair there fails injectivity, and the two generators lie in a proper subring. Theorem 359 applies.

In reverse, choose $\zeta^d=1$ with $\zeta\ne1$. Put

$$
\begin{aligned}
f&=1-2T,\qquad S=\zeta+(1-\zeta)f^m,\\
g&=(S^d-1)/(T f^m),\qquad U=xf,\quad V=yg .
\end{aligned}
\qquad\text{(1056)}
$$

The numerator has a simple zero at $T=0$ and is divisible by $f^m$. Thus $g$ is polynomial, $g(0)\ne0$ and (1044) holds with $\lambda=1$. The involution sends $T$ to $1-T$, fixing $U,S$ and $V=(S^d-1)/U^m$. Hence $H_\ast(U,V)$ and $S R(U,V)$ belong to $\mathcal B$ and give the required pair by (1053)–(1054). These identities apply also for $m=2$.

Taking just the two standard elements $x(1-2T)$ and $-4y(1-T)$ would force $dm=m+2$ by (1052). The only possible even $m$ is two, already excluded by [(867)](cyclic.md#what-the-punctured-line-forces). The freedom to change the two homogeneous generators is essential. Nothing here forces a general counterexample into such a subring.

## Sources

### KalDiff

Erich Kaltofen. [The Algebraic Theory of Integration](https://kaltofen.math.ncsu.edu/bibliography/84/Ka84_integration.pdf#page=9). [Author bibliography](https://kaltofen.math.ncsu.edu/bibliography/index.html), lecture notes listed in 1984, based on a 1983 course. §2, pp. 9–10, Theorem 2.1 and its corollary on conjugation. The two extreme powers in (855) supply the extra descent.

### BinderPoly

Franz Binder. [Fast computations in the lattice of polynomial rational function fields](https://doi.org/10.1145/236869.236895). ISSAC 1996, 43–48. The locators refer to the author manuscript, §1, Theorem 1.1 and Proposition 1.2, especially (1), (3), (7), (8) and (10), PDF pp. 1–2.
