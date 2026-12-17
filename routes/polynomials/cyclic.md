# A cyclic component and the next term on an arc

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

A prescribed rational cyclic symmetry of one polynomial constrains any polynomial mate. Over $\mathbb C$, a mate of $Q$ is a polynomial $P$ with $J(P,Q)\in\mathbb C^\times$. A rational action on the source gives an equation in two new variables. It also makes certain tests on leading coefficients stronger. In the examples below, a polynomial can pass the tests at all finite points of one coordinate and still fail after a change of scale near a root.

## Three inputs from the literature

* [Gwoździewicz, Theorem 1.1](../curves/fibers.md#oneline) gives invertibility from injectivity on one affine line. In particular, if one component restricts to a constant, the other has derivative a unit on that line and the theorem applies. The conclusion need not follow from injectivity on a *punctured* line by this argument.
* [Guccione, Guccione and Valqui, Theorem 2.6, (2.7) and part (1)](newton.md#ggvshape) supply a weighted homogeneous polynomial $A$ with $J(A,Q_w)=Q_w$ for a Keller pair of polynomials, a primitive weight $w$ of positive sum and positive $w$-degree of $Q$. Here $Q_w$ is the top part. The particular weight $(-1,i)$ will convert the existence of $A$ into a congruence.
* [Żołądek, Proposition 3.6 and Lemma 3.9](newton.md#zol) use the first coefficient in an inverse expansion that varies with the transverse parameter. In the left chart write $\varphi=F$, $p=H$, $1-\gamma=\theta$, allowing the same multiplier on $p$ and $1-\gamma$ to clear denominators in their ratio. Substitution of $T=-p\varphi\widetilde\psi_N$ into (3.14) gives (947) below. The integral in (3.13) is a primitive of $F^{-\theta/H}$ up to scale. In particular a **negative** $\theta$ can already occur in the literature. The exclusion of nonnegative integral exponents in (A.4) matters in using Lemma A.4. The [root count below](#when-some-exponents-are-integral) handles mixed exponents.

## A symmetry with a pole

Let $i,d\ge2$ be integers and put

$$
\begin{aligned}
S&=1-X^iY,& U&=S^d=1+X^iV,& V&=(S^d-1)/X^i,\\
\sigma_\zeta(X,Y)&=(X,\zeta Y+(1-\zeta)X^{-i}),&&&\zeta^d&=1.
\end{aligned}
$$

The expression for $V$ is polynomial and $S\circ\sigma_\zeta=\zeta S$. Compare the [chart with a pole](symmetry.md#a-reflection-that-is-regular-only-on-a-larger-surface) arising from the other ruling on a surface. A theorem about polynomial automorphisms of the source cannot be applied directly to $\sigma_\zeta$.

**[Q0066](../../cases/Q0066.md), Theorem 305.** Suppose $Q$ is invariant under these transformations and has a mate. If $Q(0,Y)$ is constant, $Q$ is linear in $X$ alone and the pair is invertible. Otherwise there is a mate of the form $SR(X,V)$, with $Q=H(X,V)$ and $R,H\in\mathbb C[X,V]$, satisfying

$$
dU J_{X,V}(R,H)+R J_{X,V}(U,H)\in\mathbb C^\times .
\qquad\text{(869)}
$$

Conversely **any** solution of (869) in the independent variables $X,V$, with $U=1+X^iV$, gives a plane counterexample upon substitution. The [classification for two homogeneous generators](homogeneous.md#a-necessary-and-sufficient-equation) leads to this same equation.

Indeed, in the constant case the line criterion applies and $Q-Q(0,0)$ is irreducible and divisible by $X$. In the other case let $P$ be any mate. By the chain rule,

$$
J(P\circ\sigma_\zeta-\zeta P,Q)=0.
$$

If the difference started with $X^{-j}C(Y)$ at $X=0$ for $j>0$, its bracket with $Q$ would have nonzero coefficient $-jC(Y)Q_Y(0,Y)$ in degree $-j-1$. Thus all the translates are polynomials. Their average with weights $\zeta^{-1}$ has the original Jacobian with $Q$ and transforms by $\zeta$. In the Laurent ring in $X$ with polynomial variable $S$, this average divided by $S$ and the invariant $Q$ both belong to $\mathbb C[X,X^{-1},V]$. The lowest nonzero coefficient $C(V)$ in powers of $X$ specializes to $C(-dY)\ne0$, and $S(0,Y)=1$. Thus neither expression has a negative power of $X$. Finally $J_{X,Y}(X,V)=-dS^{d-1}$, so $J_{X,Y}(SR,H)$ is the negative of the expression in (869). The closed curve $S=0$ is a copy of $\mathbb C^\times$ in the zero fiber of $SR$. An affine line cannot contain it as a closed subset. This proves the converse.

## What the punctured line forces

The initial bounds also explain the strict sign in the first test. Write $M=\deg_Y P$, $N=\deg_Y Q$ and $r=M/N$ for a Keller pair with $M,N>0$. Take Laurent series $X=x(t)$, $Y=y(t)$, with $x$ nonconstant and bounded, $h=\mathop{\mathrm{ord}}\nolimits_t(x-x(0))$. Suppose

$$
\mathop{\mathrm{ord}}\nolimits_t Q=-b<0,\qquad \mathop{\mathrm{ord}}\nolimits_t P>-rb.
$$

Then $y$ has a pole of order $B$ and

$$
B>h+(1+r)b .
\qquad\text{(863)}
$$

For the proof ([Q0066](../../cases/Q0066.md), Theorem 303), replace $Y$ by $y(t)+s$ and give $s$ weight $\lambda$ and $t$ weight one. The minimum weights $f,g$ of the two polynomials satisfy $g\le-b$ and $f+g\le h+\lambda$ by the Jacobian identity in $t,s$. At very negative $\lambda$ the latter inequality is strict and $f/g$ tends to $r$. As long as it is strict, on each interval with single minimizing powers $j,k$ of $s$ the initial Jacobian vanishes, giving $kf-jg=0$. Hence $f/g$ is constant by continuity across finitely many corners. Equality must eventually occur, by the hypothesis on $\mathop{\mathrm{ord}}\nolimits _ t P$ as $\lambda\to+\infty$. At first equality write $g=-b _ \ast$, so $b_\ast\ge b$, $f=-rb_\ast$ and $\lambda_\ast=-h-(1+r)b_\ast$. If $-B\ge\lambda_\ast$, substitute $s=Z-y(t)$ in both $s$-derivatives. All coefficients now have orders at least $h+b_\ast$ and $h+rb_\ast$ respectively. Both $Y$-derivatives would vanish on $X=x(0)$. This contradicts the Jacobian identity. The pair $P=Y,Q=X+Y$ at $x=t,y=t^{-1}$ shows why equality in the hypothesis is insufficient.

We also need the opposite end ([Q0061](../../cases/Q0061.md), Proposition 278). If $Y=1/t$, $X=f(t)$ is a bounded Puiseux series, $P$ stays bounded and $Q$ has pole order at least one in $t$, the pair is triangular up to translation and scaling. Otherwise $P$ depends on $Y$ and some positive power of $u$ in $P(f(t)+u,1/t)$ has unbounded coefficient, by substitution back. Choose the smallest $\sigma>0$ making all coefficients bounded after $u=t^\sigma w$. The initial forms are $H(w)$ of positive degree and $t^{-q}B(w)$ with $q\ge1$. The bracket in $t,w$ starts with $qH'B\thinspace t^{-q-1}$ and is also $J(P,Q)t^{\sigma-2}$. This forces $\sigma+q=1$, impossible. Thus $P$ depends only on $X$, and the conclusion follows from $P' Q_Y\in\mathbb C^\times$.

Boundedness of $f$ matters. For $P=X-Y^2$, $Q=Y+P^2$ and $f=t^{-2}$ one has $P=0$ and $Q=1/t$ along the arc although $P$ depends on $Y$.

Apply these results when $P$ is constant on $X^iY=g(X)$, where $g(0)\ne0$ and $\deg g<i$. This rules out an automorphism, so both $Y$-degrees are positive. The derivative of $Q$ along the curve with respect to $X$ has no zeros on $\mathbb C^\times$. It is a Laurent unit, hence $Q$ restricts to a constant plus a single nonconstant monomial. A positive power is impossible by the preceding paragraph with the axes exchanged at $X=\infty$. For a power $X^{-b}$, (863) gives

$$
i>1+(1+r)b .
\qquad\text{(867)}
$$

Thus (869) has no solution for $i=2$. For $i\ge3$ it remains a construction problem. A polynomial solving a leading equation below alone would fall short of (869).

## The congruence at zero

**[Q0067](../../cases/Q0067.md), Theorem 312.** In (869) take $P=SR$. Subtract the constant from $Q$ and scale both polynomials. By (867) and $J_{X,S}(P,Q)=-X^{-i}J_{X,Y}(P,Q)$, the terms of lowest $S$-degree can be normalized as

$$
\begin{gathered}
P=X^{-a}S+O(S^2),\qquad Q=X^{-b}+O(S),\\
a+b=i-1,\qquad a>rb,\qquad J_{X,Y}(P,Q)=-b .
\end{gathered}
$$

Here the coefficients are Laurent polynomials in $X$. Write $r=m/n$ in lowest terms. With $S$ fixed and $X\to0$ the first terms are

$$
c_1 X^{-mh}B(S)^m,\qquad c_2 X^{-nh}B(S)^n,
\qquad h\in\mathbb Z_{>0},\quad c_1 c_2\ne0.
\qquad\text{(894)}
$$

To see this, first put $Y=X^{-\nu}Z$ for $\nu>0$. Both restrictions at $X=0$ have degree at least two by the line criterion. Hence the minimum weights have sum at most $-4\nu<1-\nu$. As in the proof of (863), their ratio stays $r$ from $\nu=\infty$ down to $\nu=i$. At $\nu=i$ the substitution reads $S=1-Z$. Vanishing of the leading Jacobian makes the ratio of the $n$-th power of the first leading polynomial to the $m$-th power of the second constant. Factorization gives (894), also a case of [GGV, Proposition 2.1(2b)](newton.md#ggvshape).

The character of $P$ gives $B(0)=0$ and $m\deg B\equiv1\bmod d$. The second expression in (894) has to be a polynomial in $X,Y$, hence $B(1)=0$. Invariance gives at least $d+1$ distinct zeros including zero. Applying the weighted theorem to the **first** component with weight $(-1,i)$ gives $A=X^{1-i}T_0(S)$ with $T_0$ polynomial. The equation $J(A,P_w)=P_w$ and $T=-mhT_0$ give

$$
T'-\frac{i-1}{h}\frac{B'}B T=1 .
$$

Average $\zeta^{-1}T(\zeta S)$ over $\zeta^d=1$. Since $B^n$ is invariant, this retains the equation and gives $T\in S\mathbb C[S^d]$. It vanishes at every zero of $B$. Its degree is therefore greater than one, and cancellation at infinity forces

$$
\deg T=\frac{(i-1)\deg B}{h}\in 1+d\mathbb Z_{>0},\qquad
mh\equiv i-1\pmod d .
\qquad\text{(896)}
$$

For the last congruence multiply the formula for $\deg T$ by $mh$. In [Q0067](../../cases/Q0067.md), Example 313, $d\ge3$, $w$ is a positive multiple of $d$, $i=5w+1$, $h=i$ and $\deg B=i(d+1)$. Hence the displayed degree would be $5w(d+1)$, divisible by $d$. This excludes a mate although both endpoint equations in that example hold. The first test depends only on $Q$ since $\deg B/h$ is the degree in $S$ of its leading coefficient divided by its pole order in $X$.

## A test after changing scale

The following common calculation also applies without cyclic symmetry. Substitute $X,Y\in\mathbb C(Z)((s^{-1}))$ and suppose

$$
\begin{aligned}
Q&=s^H F(Z)+O(s^{H-1}),\\
J_{s,Z}(X,Y)&=c_0s^{\theta-1}+O(s^{\theta-2})
\end{aligned}
$$

with $H>0,\theta$ integers, $c_0\in\mathbb C^\times$, $0\ne F\in\mathbb C[Z]$. **[Q0069](../../cases/Q0069.md), Lemma 324.** Existence of a mate implies existence of a rational solution of

$$
T'-\frac{\theta}{H}\frac{F'}{F}T=1 .
\qquad\text{(947)}
$$

Indeed take $\xi=Q^{1/H}=sF^{1/H}+O(1)$ and invert this series at infinity. Writing $c_1=J_{X,Y}(Q,P)$ gives

$$
H\xi^{H-1}(\partial_ZP)_\xi=c_1 J_{s,Z}(X,Y)(\partial_\xi s)_Z.
$$

The coefficient of $\xi^{\theta-H}$ in $P$, divided by $c_0c_1/H$, is a function $g$ with $g'=F^{-\theta/H}$. Then $F^{\theta/H}g$ solves (947). Its average over the conjugates in $\mathbb C(Z,F^{1/H})/\mathbb C(Z)$ is rational and still solves it, since the derivative extends uniquely to this algebraic extension. The argument also works when $\theta-H$ is negative. It uses the Jacobian of **both** input coordinates with respect to the two parameters.

**Application to a leading coefficient ([Q0068](../../cases/Q0068.md), Theorem 318).** Suppose that $Q$ has a polynomial mate. Put $N=\deg_Y Q$, $N_c=\deg_Y Q(c,Y)$ with $0<N_c<N$, and $u=\mathop{\mathrm{ord}}\nolimits_c [Y^N]Q$. Use $d=1$ in general, or $d\ge2$ when $c\ne0$ and $Q\in\mathbb C(X)[(1-X^iY)^d]$ for an integer $i\ge1$. Then

$$
u\le N-N_c\qquad\text{or}\qquad
\begin{cases}
u>N,\\
u\big(N-(d+1)N_c\big)\ge N(N-N_c).
\end{cases}
\qquad\text{(924)}
$$

Suppose $u>N-N_c$. Let $v_j=\mathop{\mathrm{ord}}\nolimits_c[Y^j]Q$ with missing coefficients ignored. Choose

$$
\lambda=\max_{j\lt N}\frac{u-v_j}{N-j}\ \ge\ \frac{u}{N-N_c}>1.
$$

Substitute $X=c+s^{-e},Y=s^{e\lambda}Z$ with $e$ a positive common denominator. Here $H/e=\lambda N-u\ge\lambda N_c>0$ and $\theta/e=\lambda-1>0$. The leading polynomial has degree $N$, at least two terms and no constant term. In the cyclic case the coefficients in powers of $1-X^iY$ are regular at $c$, by the invertible affine substitution there. Their top terms have distinct $Z$-degrees divisible by $d$. Hence $F\in\mathbb C[Z^d]$ and it has at least $d+1$ distinct roots. A rational solution of (947) has no finite poles when $\theta>0$, by comparing leading terms, and must vanish at all these roots. At infinity this gives

$$
d+1\le\deg T=\frac{(\lambda-1)N}{\lambda N-u}.
$$

Thus $u>N$ and $dN\lambda\le(d+1)u-N$. Inserting the lower bound for $\lambda$ proves (924). For comparison $Q=Y+X^2Y^2$ has $N=u=2,N_0=1$, failing both alternatives with $d=1$. The mate hypothesis is indispensable. This proof uses (947) to recover the positive-weight calculation. The original proof in [Q0068](../../cases/Q0068.md) uses [GGV](newton.md#ggvshape).

## When some exponents are integral

Suppose $\theta<0$. Write $\alpha=-\theta/H$, let $\beta_x=\alpha\mathop{\mathrm{mult}}\nolimits_x F$ at the roots of $F$, and put

$$
I=\sum_{\beta_x\in\mathbb Z}\beta_x,\qquad
J_\ast=\lvert \lbrace x:\beta_x\notin\mathbb Z\rbrace\rvert.
$$

**[Q0070](../../cases/Q0070.md), Lemma 328.** If $T'+\alpha(F'/F)T=1$ has a rational solution, then

$$
J_\ast\le 1+I.
\qquad\text{(958)}
$$

For prescribed multiplicities with **freely movable distinct roots** this is also sufficient.

A finite pole of $T$ must be a root $x$ and its order must be $\beta_x$. At every root with nonintegral $\beta_x$ the function $T$ vanishes. At infinity $T\sim Z/(1+\alpha\deg F)$. Clearing the possible poles gives a polynomial of degree $1+I$ with at least $J_\ast$ distinct zeros. Thus, for example, at least two distinct roots require at least one integral exponent.

For sufficiency, $I=0$ allows at most one root and an affine linear solution works. For $I>0$, ask for a meromorphic differential $\omega$ on $\mathbb P^1$ with zeros of the positive integral orders $\beta_x$. Specify simple poles with residues

* $1+\beta_x$ for the $J_\ast$ nonintegral exponents,
* $1$ repeated $I+1-J_\ast$ times,
* the negative of the sum of all the preceding residues.

The orders sum to $-2$. In any expression of the residue ratios by integers, the positive sum is at least $I+1$, larger than every zero order. This avoids the exceptional locus of [Gendron and Tahar, Theorem 1.2(ii), (1.4)](#gtres), so $\omega$ exists. Take the negative pole to infinity. Put the integral roots at the zeros and the other roots at the first group of simple poles, retaining their prescribed multiplicities. For $T=dZ/\omega$ the functions $1/T$ and $T'/T+\alpha F'/F$ have identical finite principal parts and both vanish at infinity. They agree, proving the assertion. The theorem leaves the positions of the roots free. For a test with fixed roots take $\alpha=1/2$ and $F=Z^2(Z-1)(Z-2)$. Then $I=1$ and $J_\ast=2$. The poles, zeros and leading term force $T=(Z-1)(Z-2)/(3Z)$, but at $1$ its derivative is $-1/3$ and the equation requires $2/3$. Moving the last root to $-1$ permits $T=(Z^2-1)/(3Z)$, as substitution verifies. Thus (958) alone cannot handle fixed positions. It also gives no guarantee of cyclic symmetry.

## Separating the factors still leaves a test

The following application is Theorem 330 in [Q0070](../../cases/Q0070.md). The common factor $A$ is essential to the argument. Take integers

$$
\begin{aligned}
t&\in3\mathbb Z_{>0},& b&=2t-1,& i&=4t+1,\\
p&=6t+1,& d&=bp,& \tau&=2t-3,\\
k&>2,& ik&\equiv i-1\pmod d,& j&=3tk>d+1,
\end{aligned}
$$

with $j\equiv1\bmod d$. For any $A\in\mathbb C[X]$ having a root $x\ne0$ of multiplicity $b$, put $[A] _ {<i}=\sum_{n<i}[X^n]A\thinspace X^n$ with $n\ge0$. Use the preceding $S,U$ and arbitrary $R_\nu\in\mathbb C[X]$ to define

$$
\begin{aligned}
T_\nu&=[A]_{\lt i}+X^iR_\nu,& W_\nu&=X^{-i}(AU-T_\nu),\\
B&=X^{-2}S(1-U)+S^j\prod_{\nu=1}^k W_\nu,\\
Q&=X^{-b}(1-U)+B^d+X^{d\tau}U-\frac bd XU .
\end{aligned}
$$

Then $Q$ is a polynomial in $X,V$ with **no polynomial mate**, even if some $T_\nu(x)=0$. Here polynomiality uses $1-U=-X^iV$, $i>b$, $j\equiv1\bmod d$ and $S^d=U$.

For expansions at $Y=\infty$ write $X=x+Y^{-\lambda}(v(Y^{-1})+Y^{-\sigma}Z)$ with rational $\lambda>1$, $\sigma\ge0$, and $v$ a power series. If $Q$ starts with $Y^H F(Z)$, $H>0$, substituting $Y=s^u$ to clear denominators gives Jacobian $-u s^{u(1-\lambda-\sigma)-1}$. Hence $\alpha=(\lambda+\sigma-1)/H$ in (958).

Begin with $X=x+Y^{-p}Z$. Each $W_\nu$ starts with $\gamma Z^b-x^{-i}T_\nu(x)$ for the same $\gamma\ne0$. Let $l$ count the zero values of $T_\nu(x)$ and let $k_h$ be the multiplicities of its distinct nonzero values. Since $j>d+1$, the $S^j$ term dominates. Up to a nonzero scalar this gives

$$
H=dj,\quad
F=\left(Z^{bl}\prod_h(Z^b-c_h)^{k_h}\right)^d,\quad
d\alpha=(p-1)/j=2/k
$$

with distinct nonzero $c_h$.

* If some $k_h\ge k/2$, choose one index in that group. Its leading polynomial has simple nonzero roots. At one of them choose $v$ by formal implicit solution of $W_\nu=0$ along $X=x+Y^{-p}v(Y^{-1})$. Take $\lambda=p$ and $\sigma=(j-d-1)/k_h$, so $0<\sigma<6t<p$. The leading terms in that group are now equal nonzero multiples of $Y^{-\sigma}Z$, since differences of $T_\nu$ within it vanish to order at least one at $x$. All other factors have nonzero constant leading term. The two terms of $B$ balance. Thus $H=d(d+1)$ and $F=(c_0+c_1Z^{k_h})^d$ with $c_0c_1\ne0$. Now $0<d\alpha=(p-1+\sigma)/(d+1)<1$ since $12t<d+1$. All $k_h\ge2$ distinct roots have nonintegral exponents, violating (958).
* Otherwise, any nonzero group gives at least $b$ nonintegral exponents. The integral sum is at most $2bl/k$. Thus (958) forces $l\ge(b-1)k/(2b)>0$, also true when $l=k$. Take $\sigma_\ast=(j-d-1)/l<6tb/(b-1)$ and $X=x+Y^{-\lambda}Z$ with $\lambda=p+\sigma_\ast/b>\sigma_\ast$. In the zero group $AU$ starts with a nonzero multiple of $Y^{-\sigma_\ast}Z^b$, while $T_\nu=O(Y^{-\lambda})$. The other factors still have nonzero constant leading terms. Balance now gives $H=d(d+1)$, $F=(c_0+c_1Z^{bl})^d$ with $c_0c_1\ne0$, and $0<d\alpha=(p-1+\sigma_\ast/b)/(d+1)<1$. Again $bl>1$ contradicts (958).

Thus allowing separate corrections to the factors does not suffice. With a different $A$ in each factor the common root and the above division into groups may disappear. Neither this construction nor the root-placement criterion decides (869).

## Sources

### GTRes

Quentin Gendron and Guillaume Tahar. [Différentielles abéliennes à singularités prescrites](https://doi.org/10.5802/jep.174). Journal de l’École polytechnique — Mathématiques 8 (2021), 1397–1428. Théorème 1.2(ii), (1.4), p. 1399, and proof of Lemme 3.8, p. 1413.
