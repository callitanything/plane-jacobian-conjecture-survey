# Common zeros in different degrees

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

In a homogeneous Jacobian equation, components of different degrees give separate tests. The same direction must pass them all. For the cubic $u(v^2-u^2)$ these tests compare terminating hypergeometric series with one varying parameter. A three-term recurrence settles adjacent indices. For more widely separated indices one can use a zero at each end of an interval to bound a sum of squared differences.

The one-variable result below is independent of JC(2). Its two applications are different. One reduces a [necessary pole configuration](descent.md#three-poles-and-multiple-roots) to a nonhomogeneous cubic. The other rules out [a construction with no affine critical points](#removing-the-critical-point).

## Which variable is the root?

For $c_0>0,\ b<c_0/2$ real let

$$
F_n(x)={}_2F_1(-n,b;c_0;x)
=\sum_{j=0}^n(-1)^j\binom nj\frac{(b)_j}{(c_0)_j}x^j .
$$

The factorials in parentheses are rising. We keep **both** $b,c_0$ fixed. The index $n$ need not be the actual degree if the series terminates earlier.

* [Driver and Jordaan, Theorem 3.2](#djzeros) count real roots and give their intervals for one $n$. For instance, for $-n<b<0$ and $-j<b<-j+1$ they find $j$ negative roots. Whether a second index has a root at exactly the same point is a further question.
* [Dominici, Johnston and Jordaan, Theorem 1(i)](#djjreal) give orthogonality on $(-\infty,0)$ for $c_0>0,\ b<1-n$. The weight depends on $n$. In (463) the hypothesis $b>-(d_0+1)$ is already outside that range for $n=\ell$ and $i\ge2$.
* [Vidunas, Lemma 2.1(i)](#vidzeros) excludes common roots at adjacent indices using a descending recurrence. His lower parameter $1-k-c$ moves with the degree $k$ in (2.11). The proof idea applies here with a different recurrence.
* With $\gamma=1/(1-x)$, [Jooste and Jordaan, (3)](#jjzeros) give $M_n(-b;c_0,\gamma)=(\gamma/(\gamma-1))^n(c_0)_n F_n(x)$ wherever the parameters allow this expression. At $x<0$ one has $0<\gamma<1$. The variable of the Meixner polynomial is **fixed** at $-b$ and the parameter $\gamma$ moves. Their Theorem 6 studies the zeros in the first variable, with $-1<\beta<0$ in place of $c_0$, and assumes the absence of common zeros for indices two apart.

## A comparison on two intervals

**[Q0044](../../cases/Q0044.md), Theorem 174.** Any common zero of two members of this sequence with distinct indices is negative real. Adjacent indices have no common zero. For $\ell>i\ge2$ put $d_0=\ell-i$. Then $F_\ell,F_{d_0}$ have no common zero if

$$
\begin{aligned}
d_0+1+b&>0,\\
8(d_0+1+b)\sqrt{(d_0+1)(d_0+c_0)}&>i^2(c_0-2b)^2 .
\end{aligned}
\qquad\text{(463)}
$$

The [contiguous relation](#dlmfcont) at $a=-n$ and the [terminating sum at one](#dlmfchuv) give

$$
\begin{aligned}
(n+c_0)F_{n+1}+n(1-x)F_{n-1}&=(2n+c_0-(n+b)x)F_n,\\
F_n(1)&=(c_0-b)_n/(c_0)_n>0 .
\end{aligned}
\qquad\text{(464)}
$$

Omit the $F_{-1}$ term. Consecutive zeros would descend to $F_0=0$, impossible. Suppose $F_{d_0}(x)=F_\ell(x)=0$ with $d_0>0,\ i\ge2$. Choose $s^2=1-x$, taking $s>0$ if possible. Define

$$
v_n=\sqrt{(c_0)_n/n!}\thinspace s^{-n}F_n(x),\quad
p_n=\sqrt{(n+1)(n+c_0)},\quad p_{-1}=v_{-1}=0 .
$$

Then

$$
s(p_n v_{n+1}+p_{n-1}v_{n-1})
=\big((n+b)s^2+n+c_0-b\big)v_n .
\qquad\text{(465)}
$$

Use the intervals $I_1=\lbrace0,\ldots,d_0-1\rbrace$ and $I_2=\lbrace d_0+1,\ldots,\ell-1\rbrace$. The adjacent exterior values vanish and each interval contains a nonzero entry. For each $I$ set

$$
\begin{aligned}
B_I&=\sum_{n\in I}|v_n|^2,\qquad
\eta_I=B_I^{-1}\sum_{n\in I} n|v_n|^2,\\
R_I&=2 B_I^{-1}\mathop{\mathrm{Re}}\nolimits\sum_{n\in I} p_n v_{n+1}\overline{v_n}.
\end{aligned}
$$

Multiply (465) by $\overline{v_n}$ and sum. The two off-diagonal sums are conjugates, giving

$$
R_I=(\eta_I+b)s+(\eta_I+c_0-b)/s .
\qquad\text{(466)}
$$

For nonreal $s$ the imaginary part gives $(|s|^2-1)(\eta_I+b)=c_0-2b>0$. This determines $\eta_I$ uniquely, contradicting $\eta_{I_1}<\eta_{I_2}$.

Take $s>0$. Use only $I=I_2$. Then

$$
\begin{aligned}
D_I&=2\eta_I+c_0-R_I\\
&\ge B_I^{-1}\sum_{n=d_0}^{\ell-1}p_n|v_{n+1}-v_n|^2>0,\\
sD_I&=(s-1)\big(c_0-2b-(s-1)(\eta_I+b)\big).
\end{aligned}
\qquad\text{(467)}
$$

The inequality follows from $p_n+p_{n-1}\le2n+c_0$ by the arithmetic-geometric mean inequality for $n\ge1$. The endpoint values are zero and all edge weights are positive. For $0<s\le1$, $(s-1)(\eta_I+b)\le\max(0,-b)<c_0-2b$, impossible in (467). Thus $s>1$ and $x<0$.

Now sum differences from $v_{d_0}=0$. By Cauchy–Schwarz,

$$
|v_{d_0+j}|^2\le j\sum_{n=d_0}^{\ell-1}|v_{n+1}-v_n|^2
\qquad(1\le j\lt i).
$$

Sum in $j$ to obtain $D_I\ge2p_{d_0}/(i(i-1))$. If $d_0+1+b>0$, maximize the quadratic in $s-1$ in (467). This gives

$$
2p_{d_0}/i^2\lt sD_I\le \frac{(c_0-2b)^2}{4(d_0+1+b)} ,
$$

contrary to (463).

### A known case after locating the root

For indices two apart, the first half of the proof lets us apply an existing theorem even though the roles of variable and parameter are interchanged. Given a common zero $x<0$, **fix** $\gamma=1/(1-x)\in(0,1)$. By [Jooste and Jordaan (2014), (4) and Theorem 3.1(ii)(a)](#jjbounds) with $k=0,\ \beta=c_0$, the two Meixner polynomials would have a common zero at $-b$, necessarily

$$
-b=\frac{c_0\gamma+(\ell-1)(1+\gamma)}{1-\gamma}>\ell-1 .
$$

This conflicts already with $d_0+1+b>0$ for $d_0=\ell-2$. One recovers the same location by setting $n=\ell-1$ in (464), since $F_n$ cannot vanish there. The Meixner theorem requires the real parameter range. The two-interval argument supplies it and covers larger separations as well.

The strict inequality $b<c_0/2$ matters for the location assertion. At equality take $x=2$. Equation (464) becomes $(n+c_0)F_{n+1}=n F_{n-1}$ there, and every odd index gives a zero.

## A sparse test for a homogeneous cubic

Take $q=u(v^2-u^2)$ over $\mathbb C$, $\xi=v-ru,\ S=u\xi^2$, and $A$ monic of degree $f\ge2$. For an integer $t\ge1$ put

$$
D=ft,\qquad m=(2f+1)t+1,\qquad d=(3f+1)t .
$$

Write $G_{[w]}$ for the homogeneous part of total degree $d+1-w$ of a polynomial $G$.

**Theorem 173.** Suppose $r\ne0$ and

$$
G_{[3i]}=\alpha_i u^{D-i}\xi^{m-2i},\qquad
\alpha_i=[S^{D-i}]A(S)^t,\qquad 0\le i\le f .
\qquad\text{(460)}
$$

A polynomial solution of $J_{u,v}(z,q)=G$ requires $A(S)=S^f$. No conditions are imposed on any other homogeneous parts.

Indeed a homogeneous part $u^h P(Y)$ of $z$, $Y=v/u$, contributes $-3u^{h+1}T_{h/3}P$ with $T_k=(Y^2-1)\partial_Y-2kY$. By [the leading test](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) we need $3\nmid t,\ r^2\ne1$. Set $k=d/3$. All $k-i$ are nonintegral and at least $1/3$. The [quotient functional](weights.md#one-or-two-linear-conditions) gives

$$
\begin{aligned}
\alpha_i\Pi_{m-2i,k-i}(r)&=0,\quad 0\le i\le f,\\
\Pi_{h,a}(r)&=L_a((Y-r)^h),\\
L_a(Y^{2j})&=\prod_{\nu=1}^j\frac{2\nu-1}{2\nu-1-2a},\qquad
L_a(Y^{2j+1})=0 .
\end{aligned}
\qquad\text{(461)}
$$

Write $m=2\ell+\epsilon,\ \epsilon\in\lbrace0,1\rbrace$. Then

$$
\begin{aligned}
b&=\epsilon/2-t/6,\qquad c_0=\epsilon+1/2,\\
\Pi_{m-2i,k-i}(r)&=a_i r^\epsilon F_{\ell-i}(r^2),\qquad a_i\ne0 .
\end{aligned}
\qquad\text{(462)}
$$

In fact $[r^\epsilon]\Pi$ is nonzero and the ratio from the coefficient of $r^{2j+\epsilon}$ to the next is $(j-\ell+i)(j+b)/((j+1)(j+c_0))$. The parameter $b$ is fixed because $m-2i-1-2(k-i)=t/3$.

For $1\le i\le f$ there are no common roots of $F_\ell,F_{\ell-i}$.

* For $t=1$ we have $\epsilon=0,\ b=-1/6$. At a negative real $x$ every nonconstant term is negative. Increasing the index makes the value strictly smaller.
* For $t\ge2$, $d_0\ge f(t-1)+t/2,\ d_0+1+b>f(t-1)$ and $p_{d_0}\ge d_0$. Since $c_0-2b=1/2+t/3$ and $8(t-1)^2>(1/2+t/3)^2$, (463) holds for $i\ge2$. For $i=1$ use (464).

Since $\alpha_0=1$ and $r\ne0$, we must have $\alpha_1=\cdots=\alpha_f=0$. Any first nonzero coefficient below the top in $A$ survives in $A^t$, proving the theorem.

The hypothesis $r\ne0$ cannot simply be dropped. Take $r=0,\ t=2,\ A=S^f+1$ and $G=\xi^3 A(S)^2$. Every power of $Y$ on the right is odd in the corresponding test, and all $k-i$ for $0\le i\le2f$ are nonintegral. By [(361)](weights.md#one-or-two-linear-conditions) the class of each such power is zero. A preimage of $Y^{m-2i}$ has degree $m-2i-1\le d-3i$, so it can be homogenized. Thus even the full equation has a polynomial solution for this choice.

## The direction on the model plane

Now take the [three-pole assumption (389)](descent.md#three-poles-and-multiple-roots) with $f\ge2$. Before we can apply the sparse test we have to justify both $r\ne0$ and homogeneity. Return to the possibly nonhomogeneous cubic of [(408)](leading.md#two-sources-of-the-gap),

$$
\begin{aligned}
q&=uv^2-Cv-u^3-2\lambda u^2-Bu,\qquad \xi=v-ru-c,\\
S&=u\xi^2-C\xi,\qquad Z=\xi A(S),\quad
N=\deg_{x,y} S/\deg_{x,y} Z,\quad\sigma=f-1/N .
\end{aligned}
$$

Here $N$ is a positive integer by [degree descent](descent.md#the-exceptional-ratio). We have $3\nmid t$ and the [gap (409)](leading.md#two-sources-of-the-gap) with $G$ rescaled.

**[Q0043](../../cases/Q0043.md), Theorem 170.** We have $r\ne0$ and

$$
\sigma>1\quad\Longrightarrow\quad
\lambda=c=B=C=0,\quad A(0)\ne0,\quad [S^{f-1}]A(S)=0 .
\qquad\text{(455)}
$$

To exclude $r=0$, suppose it holds. Then $m$ is odd by [(417)](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape), since $L_{d/3}$ is nonzero on even powers. Thus $t$ is even. For $t\equiv1\bmod3$ [weights one and two](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) give $c=C=0$. For $t\equiv2\bmod3$ use [(430)](endpoints.md#from-six-weights-to-three-equations), which only requires terms up to weight two and no division by $r$. Its first equation has $\Pi_{m,k_1}(0)=0,\ \Pi_{m-1,k_1}(0)\ne0$, forcing $c=0$ and then $C=0$. Thus $\xi=v,\ S=uv^2$, and $q$ is even in $v$.

### The first term of opposite parity

For every factor with nonconstant $S$ take its degree $\ell_i$ over $S$ as in [(412)](leading.md#on-each-factor-curve)–[(415)](leading.md#why-the-leading-terms-must-agree), counting repeated factors. Set $L'=\sum_i\ell_i$ over these factors. For constant $S$ the factors are $S-\beta$ with $\beta\ne0$ or $u$ up to scale, since $\xi\nmid G$. They contribute $\mu_i=0$ or $-2$. Otherwise $\mu_i=\ell_i-2s_i$, so $L'\equiv\sum_i\mu_i=t+1\equiv1\bmod2$ by [(394)](descent.md#three-poles-and-multiple-roots). The relation $\delta_i/\ell_i=f-1/N$ implies $N\mid\ell_i$. In particular $N$ is odd.

For the roots $\xi_\nu$ over $S$ put $Z_\nu=A(S)\xi_\nu$. The leading terms satisfy

$$
\lim_{S\to\infty} Z_\nu^N/S=\theta\ne0\qquad\text{for every root}.
\qquad\text{(456)}
$$

Indeed each factor has a single pole of $S$ and $Z^N/S$ has order zero there. The value equals the limit of $u^{fN-1}\xi^{2(fN-1)+N}$. For each factor one root over $u$ has the same leading term as the input $\xi$ on the same general line by [the proof of (415)](leading.md#why-the-leading-terms-must-agree). Thus every factor gives the same value.

The $Z_\nu$ have no poles at finite $S$. By conjugacy,

$$
\begin{aligned}
\frac{G}{v^{t+1}A(S)^t}
&=\prod_{\nu=1}^{L'}(1-Z_\nu/Z)=1+\sum_{j=1}^{L'}H_j(S)Z^{-j},\\
H_j&\in\mathbb C[S],\qquad \deg H_j\le\lfloor j/N\rfloor,\\
[S]H_N&=-(L'/N)\theta\ne0,\qquad g_j=A^{t-j}H_j .
\end{aligned}
\qquad\text{(457)}
$$

In fact the leading coefficients of $S^{1/N}$ occur equally often among the $N$-th roots of $\theta$. Their product expression is $(1-\theta S/Z^N)^{L'/N}$. The last equality in (457) is in the fraction field, with polynomial left side.

Take the least odd $j$ with $H_j\ne0$. It is at most $N$, and $\deg g_j=D-fj+\lfloor j/N\rfloor$. Odd indices give the even part in $v$. Its first drop in degree is $j+3(fj-\lfloor j/N\rfloor)$, a strictly increasing lower bound for subsequent drops. The monomials $v^{t+1-j}S^a=u^a v^{2a+t+1-j}$ are distinct for distinct $(j,a)$. Thus the leading form of the even part of $G$ is a single monomial, proportional to $u^a v^{2b'}$ with nonnegative exponents.

This part must come from the odd part of $z$ in $v$. Its top form $z_h$ has $J(z_h,q_3)\ne0$ for $q_3=u(v^2-u^2)$, since otherwise $z_h^3/q_3^h$ would be constant by Euler's formula, impossible by parity. Hence the monomial must equal $J(z_h,q_3)$ up to scale. But $Y^{2b'}$ never belongs to the image of $T_{h/3}$. This holds even for integral $h/3$, by [(361)](weights.md#one-or-two-linear-conditions) at $r=0$ with odd $n$, when all even powers are nonzero multiples of $[1]$ in the quotient. This proves $r\ne0$.

For $\sigma>1$, [Theorem 161](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) and [Theorem 165](endpoints.md#the-uniform-obstruction) give $\lambda=c=B=C=0$ in the two residue classes. Now [(450)](descent.md#the-exceptional-ratio) gives $A(0)\ne0$. At weight three we need $[S^{D-1}]A^t$ times the class of $(Y-r)^{m-2}$ to vanish. With $k=d/3$ multiply by $Y^2-1$ to pass from $T_{k-1}$ to $T_k$. Applying $L_k$ and [(417)](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) gives

$$
L_k((Y^2-1)(Y-r)^{m-2})=\frac{2kr}{m-1}\Pi_{m-1,k}(r)\ne0 ,
$$

using $T_k((Y-r)^{m-1})$ and the nonvanishing of consecutive values. Hence $t[S^{f-1}]A=0$, proving (455).

### What survives the homogeneous test

**Corollary 175.** With [(389)](descent.md#three-poles-and-multiple-roots), the remaining case requires

$$
f=2,\quad N=1,\quad \sigma=1,\quad r\ne0,\quad
(\lambda,B,C)\ne(0,0,0).
\qquad\text{(468)}
$$

The case $f=1$ was [excluded earlier](weights.md#what-follows-from-each-theorem). Suppose $\lambda=B=C=0$. Then $c=0$ by [Theorem 161](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) for $t\equiv1\bmod3$ or by $B=mc^2/(r^2-1)$ in [(430)](endpoints.md#from-six-weights-to-three-equations) for $t\equiv2\bmod3$. These weights precede any correction, even for $\sigma=1$. Now [(409)](leading.md#two-sources-of-the-gap) implies (460). Indeed a correction $\xi^{t+1-j}S^a$ has weight $j+3(D-a)$, divisible by three only for $3\mid j$. Then $j\ge3$ and $D-a\ge\lceil j\sigma\rceil\ge3(f-1)$, making the weight greater than $3f$. Theorem 173 gives $A=S^f$, contrary to [(450)](descent.md#the-exceptional-ratio). Hence $q$ is nonhomogeneous, forcing $\sigma=1$ by (455). The only possibility is $f=2,N=1$, giving $d=7t,\ m=5t+1$.

## Removing the critical point

The construction below starts independently of [(389)](descent.md#three-poles-and-multiple-roots) and [(395)](descent.md#two-changes-that-preserve-the-problem). Take $q=u(v^2-u^2)$, $\xi=v-ru,\ r^2\ne1,\ S=u\xi^2,\ X=1/\xi,\ Z=\xi A(S)$. Suppose $A$ is monic of degree $f\ge2$, all its roots are multiple, and $a_0=A(0)\ne0$. Choose one root $\beta$, a constant $a\ne0$ and an integer $N\ge4$. This $N$ is a construction parameter. Use [(397), (396), (397)](descent.md#two-changes-that-preserve-the-problem) in order.

$$
\begin{gathered}
\begin{aligned}
S_1&=S-Z^N,& X_1&=A(S_1)/Z,& u_1&=S_1 X_1^2,& \eta&=1/X_1,\\
w&=\eta-a,& T&=u_1 w^2,& Y_1&=w A(T),& X'&=1/w,\\
k&=\beta/(a a_0),& S_2&=T-kY_1,& X_2&=A(S_2)/Y_1,\\
U&=k a_0 X_2+S_2 X_2^2,& V&=1/X_2 .
\end{aligned} \\
\text{(458)}
\end{gathered}
$$

Regard $U,V$ as independent coordinates. Use the inverse substitutions to define $Q(U,V)=q(u,v)$.

**[Q0043](../../cases/Q0043.md), Proposition 171.** This is a polynomial without critical points. A general fiber has genus one. The smooth affine surface $\ell^3=Q(U,V)$ admits a nonconstant morphism to the projective elliptic curve $E$ with equation $u(v^2-u^2)=\ell^3$. Thus a polynomial mate of $Q$ would give a counterexample.

On $XZ=A(S)$ we have $q=S+2rS^2X^3+(r^2-1)S^3X^6$. The smooth locus is the union of $X\ne0$ and $Z\ne0$ since all roots are multiple. The former chart is the plane region $\xi\ne0$, which excludes the unique critical point of the cubic. At $X=0,\ Z\ne0$ we have $dq=dS$ in the coordinates $S,Z$.

A change of type [(397)](descent.md#two-changes-that-preserve-the-problem) is an automorphism on the surface. Near the line $\xi=0$ on the plane it gives a local isomorphism onto a neighborhood of $\tilde\xi=0$. Indeed [the two expansions](descent.md#poles-in-the-two-charts) $\tilde S=-\tilde C\xi+O(\xi^2)$ and $\tilde X=1/\xi+O(1)$ give regular $\tilde u,\tilde\xi$ with $\tilde\xi=\xi+O(\xi^2)$. Denominators remaining after cancellation are units restricting to one, and the inverse uses $-P_0$. The first change gives $u_1=u+O(\xi^{N-2}),\ \eta=\xi+O(\xi^N)$. Thus the transformed $q$ is regular on the new plane and still has just one critical point, at $(0,0)$.

After translation the critical point is $(u_1,w)=(0,-a)$. The chart $X'\ne0$ of $X'Y_1=A(T)$ corresponds to $w\ne0$. Near $X'=0$ use the isomorphism

$$
\begin{aligned}
X_1&=X'/(1+aX'),\qquad S_1=T(1+aX')^2,\\
Z&=(1+aX')\left(Y_1+\frac{A(S_1)-A(T)}{X'}\right)
\end{aligned}
$$

with inverse obtained by reversing the translation. This introduces no new critical points on the smooth locus. At the single critical point, $T=0,\ Y_1=-aa_0$ and $S_2=\beta$. Hence the last change sends it to $X_2=0$, outside the plane chart $V\ne0$. Near $V=0$ the local isomorphism with the region near $w=0$ applies. Thus $Q$ is regular everywhere and has no critical point.

Birationality identifies the smooth projective model of a general fiber with the projective completion of $u(v^2-u^2)=\text{nonzero constant}$. The finitely many divisors outside the common open set can give fiber components for only finitely many values. A coordinate would have general fiber of genus zero. The triple cover is smooth since $dQ$ never vanishes and irreducible since the nonempty zero divisor of $Q$ is reduced. The map $[u:v:\ell]$ to $E$ is regular wherever $u,v$ are, since simultaneous vanishing would contradict $dQ\ne0$. In the remaining chart near $X=0$ use $[SX^3:1+rSX^3:\ell X]$. On a general fiber of $\ell$ this map is nonconstant.

**Comparison.** The projective curve becomes constant after adjoining a cube root. This says nothing by itself about the punctures. In [Cogolludo-Agustín and Libgober, Theorem 3.1](#clthree) the rank formula concerns an elliptic threefold $u^2+v^3=F(x,y,1)$ and a sixfold cyclic cover of the plane. Their §3.1 assumes an irreducible branch curve of degree divisible by six with only nodes and cusps. No such hypotheses on a projective branch curve were used here. [Friedland's finite generation criterion](../polynomials/exactness.md#fri01) also has an extra hypothesis. We can test a mate directly.

## Pulling back a putative mate

**Proposition 172.** If $J_{U,V}(P,Q)=1$ for a polynomial $P$, the following equation has a polynomial solution $z$ on the original plane.

$$
\begin{aligned}
D_1&=A(S_1)/A(S),\qquad D_2=A(S_2)/A(T),\\
J_{u,v}(z,q)&=G=D_1D_2,\\
M_1&=(2f+1)N-2,\qquad t=fN-1+f(f-1)M_1 .
\end{aligned}
\qquad\text{(459)}
$$

Use $m,d$ as in (460). The two-form transformation [(398)](descent.md#poles-in-the-two-charts) gives a rational solution $z=P(U,V)$. We check that it has no poles.

First $D_1$ is polynomial and $D_1\equiv1\bmod\xi$. As $X_1=D_1/\xi$ and $\xi^2\mid S_1$, $u_1$ is polynomial. Write

$$
T=S_1(1-a X_1)^2,\quad K=\xi-aD_1,\quad w=K/D_1,\quad V=K/G .
$$

Here $T,K$ are polynomial. Since $T\equiv S_1\bmod D_1$, we have $D_1\mid A(T)$ and $Y_1$ is polynomial. Taylor expansion gives $D_2\in1+w\mathbb C[T,Y_1]$ so $G$ is polynomial. Only $K=0$ could give poles of $U$. There $D_1$ is a unit and the local isomorphism at $w=0$ applies. Thus only factors of $G$ could give poles of $z$.

We record the degree comparison also needed for **[Q0044](../../cases/Q0044.md), Corollary 176**. Put

$$
\begin{gathered}
D'=f(f-1),\quad H'=f+(2f+1)D',\\
t=NH'-1-2D',\quad w_\ast=N(3f+1)-3>3f .
\end{gathered}
$$

For nonzero $c_1,c_2$ we have

$$
\begin{aligned}
G&=c_1\thinspace\xi\thinspace S_1^{H'} Z^{-1-2D'}(1+E_1)\\
&=c_2\thinspace\xi\thinspace Z^t(1-H'S/Z^N+E_2),\qquad \deg E_i<-w_\ast .
\end{aligned}
\qquad\text{(469)}
$$

Use total degree in $u,\xi$ and numerator degree minus denominator degree for rational functions. In $G=\xi X_1 D_2$ successively replace $X_1,w,T,Y_1,S_2$ by

$$
S_1^f/Z,\quad -a,\quad a^2 S_1^{2f+1}/Z^2,\quad -a T^f,\quad ka T^f .
$$

This gives $D_2$ proportional to $T^{D'}$ to leading order. Each relative error has degree bounded above by the maximum degree of $1/S_1,1/X_1,1/T,T^{1-f}$. All are below $-w_\ast$ because the degrees of $S_1,X_1,T$ are $N,fN-1,M_1$ times $3f+1$, respectively. Expanding $S_1^{H'}$ through first order in $S/Z^N$ gives the second line. Thus [(427)](endpoints.md#the-uniform-obstruction) holds after scaling. On $u=0$ the same steps with $S=0,\ Z=a_0\xi$ keep all relative errors of negative degree and give $\deg_\xi G(0,\xi)=t+1$.

At a pole with irreducible equation $R=0$, write $z=R^{-h}z_0$ with $h>0$ and $z_0$ a local unit. Cancellation of the highest pole in (459) gives $R\mid J(R,q)$. Thus $q$ is constant on the curve in characteristic zero. For $\alpha\ne0$, $q-\alpha$ is irreducible since $v^2=u^2+\alpha/u$ has a simple pole on the right. Neither this factor nor $v\pm u$ divides $G$, by its leading form proportional to $u^{ft}\xi^m$ and $r^2\ne1$. We already excluded $u$ by restriction. Hence $z$ is polynomial.

### What the extreme degrees detect

Solvability of (459) requires $3\nmid t$ and $\Pi_{m,d/3}(r)=0$ as before. For $r\ne0$ weight three requires $[S^{f-1}]A=0$. At the original origin $D_1=1,\ T=0,\ S_2=\beta$ and

$$
dS_2=a^2(1+\beta A'(0)/a_0)\thinspace du-(\beta/a)\thinspace d\xi\ne0 .
$$

Use $N\ge4$ here. For $g=\mathop{\mathrm{ord}}\nolimits _ \beta A$ the lowest part of $G$ is proportional to the $g$-th power of this linear form. If $g=3k'+1$, this power is outside the image, since $[(Y-r')^g]\ne0$ for integral $k'$ in the quotient by $T _ {k'}$ for any direction $r'$, including $\pm1$ by [(361)](weights.md#one-or-two-linear-conditions).

These tests can hold simultaneously. Take $A=(S^2-1)^g$ with $g>0$ divisible by three, $\beta=1$ and $f=2g$. Then $t\equiv2\bmod3$. Choose a nonzero root $r$ of $\Pi_{m,d/3}$, whose roots are simple and avoid $\pm1$. Weight three vanishes. The direction of $dS_2$ is $r'=r+a^3/\beta$, so choose $a$ making it a root of $\Pi_{g,(g-1)/3}$ different from $r$. At both ends $2k$ is nonintegral for the corresponding $T_k$, so a degree $n$ polynomial in its image has a preimage of degree $n-1$. This verifies solvability for these homogeneous parts.

### Why no mate exists

**Corollary 176.** Equation (459) has no polynomial solution. Hence no polynomial $Q$ from (458) has a mate.

If $r\ne0$, (469) gives (460) for $G/c_2$, contradicting $A(0)\ne0$ by Theorem 173. If $r=0$, weight zero forces $t$ even, so $f,N$ are odd. Then $\xi=v,\ S=uv^2$, and $v Z^t$ is odd in $v$ while $v S Z^{t-N}$ is even. Both are polynomials since $t\ge N$. By (469) the leading form of the even part is

$$
-c_2 H'\thinspace u^{ft-fN+1}v^{m-(2f+1)N+2}.
$$

This is impossible by [the even monomial argument](#the-first-term-of-opposite-parity). The failure persists even for the examples passing both extreme degree tests.

## Sources

### DJZeros

K. Driver and K. Jordaan. [Zeros of the hypergeometric polynomial F(−n,b;c;z)](https://arxiv.org/abs/0812.0708v1). Preprint, v1 (2008), §3, Theorem 3.2, especially (iv), p. 8.

### DJJReal

D. Dominici, S. J. Johnston and K. Jordaan. [Real zeros of 2F1 hypergeometric polynomials](https://doi.org/10.1016/j.cam.2012.12.024). Journal of Computational and Applied Mathematics 247 (2013), 152–161. [Institutional copy](https://repository.up.ac.za/bitstreams/245d339d-758d-4a9f-a034-0a36426099bb/download), p. 2, Theorem 1(i).

### JJBounds

A. Jooste and K. Jordaan. [Bounds for zeros of Meixner and Kravchuk polynomials](https://doi.org/10.1112/S1461157013000260). LMS Journal of Computation and Mathematics 17 (2014), 47–57, p. 50, (4) and Theorem 3.1(i)–(ii), with $k=0$. Their normalization in (4) differs from the monic normalization in the 2023 preprint below.

### VidZeros

Raimundas Vidunas. [Belyi maps from zeroes of hypergeometric polynomials](https://arxiv.org/abs/2402.16826v2). Preprint, v2 (2024), p. 4, Lemma 2.1(i), (2.11)–(2.12) and proof. Compare [the published version](https://doi.org/10.3390/math13010156), §2.2, (19).

### JJZeros

A. S. Jooste and K. Jordaan. [On zeros of quasi-orthogonal Meixner polynomials](https://arxiv.org/abs/2302.04193v2). Preprint, v2 (2023), (3) on p. 3 and Theorem 6 on p. 5.

### DLMFCont

NIST Digital Library of Mathematical Functions. [Derivatives and Contiguous Functions](https://dlmf.nist.gov/15.5#E11), §15.5, (15.5.11), consulted 16 December 2026.

### DLMFChuV

NIST Digital Library of Mathematical Functions. [Special Cases](https://dlmf.nist.gov/15.4#E24), §15.4, (15.4.24), consulted 16 December 2026.

### CLThree

J. I. Cogolludo-Agustín and A. Libgober. [Mordell-Weil groups of elliptic threefolds and the Alexander module of plane curves](https://arxiv.org/abs/1008.2018v2). Preprint, v2 (2011), §3.1, p. 10, (21), Theorem 3.1 and the definition of the cyclic cover immediately following it.
