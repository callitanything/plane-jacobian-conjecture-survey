# How far apart are the terms of a prescribed Jacobian?

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

For the prescribed cubic and a polynomial right side with the degree gap below, a polynomial solution forces $3\nmid t$ and $r^2\ne1$. The proof compares homogeneous terms at infinity. With a fixed cubic $q$, asking for $J_{u,v}(z,q)=G$ means asking for the class of $G\thinspace du\wedge dv$ to vanish in

$$
\Omega^2/(dq\wedge d\mathbb C[u,v]).
$$

A polynomial identity in this quotient is a global condition. Checking a critical value, testing a period and computing a leading term are different ways of learning about it.

## Three relevant comparisons

1. **Division of forms.** [Yakovenko, (3.10)](#yakdiv) gives a decomposition of a polynomial top form as $\sum_i a_i(q)\mu_i+dq\wedge d\zeta$ for a semiquasihomogeneous polynomial in two variables. The $\mu_i$ represent the quotient by the differentials divisible by the differential of the leading form. Division by its gradient ideal and Euler's identity reduce degree. For $q_3=u(v^2-u^2)$ the derivatives $v^2-3u^2,2uv$ have only the origin as common zero, so this input is available. Compare the freeness statement of [Gavrilov, Theorem 1](../polynomials/primitives.md#gavmorse). The passage from one-forms modulo exact forms and multiples of $dq$ to two-forms above by exterior differentiation is a vector space isomorphism. Multiplying by $q$ introduces the extra term $dq\wedge\omega$ on differentiating.
2. **Periods.** [Novikov, §1 and Lemma 1](#novper) assumes that the top part of the Hamiltonian splits into distinct linear factors. For a suitable system of one-forms, the determinant of the period matrix is proportional to a product of linear factors for critical values counted with multiplicity. The sum of the degrees of the forms must satisfy the equality in the lemma. The cubic has the required top part. A single period on a single fiber still gives much less information than the whole determinant.
3. **A rational chart.** [Dubouloz, Kunyavskiĭ and Regeta, §4](#dkr) use $xy=p(z)$ with simple roots and pairs in $k[x,z,x^{-1}p(z)]$ viewed in $k[x^{\pm1},z]$. Their Hypothesis (J) says that a nonzero constant Jacobian for this rational plane map gives a biregular plane automorphism. Theorem 2 for $\deg p\ge3$ **assumes** (J) to obtain a lower bound on bracket width. It cannot supply the passage from the surface to a plane automorphism. Compare the two polynomiality checks in [degree descent](descent.md#poles-in-the-two-charts), which even allow multiple roots.

For a family with a growing degree one wants an obstruction that works uniformly. The next argument uses a gap in degree inside a Laurent expression. It is important to derive the gap separately for the proof and construction problems.

## Two sources of the gap

Use

$$
\begin{aligned}
q&=uv^2-Cv-u^3-2\lambda u^2-Bu,\quad \xi=v-ru-c,\\
S&=u\xi^2-C\xi,\quad X=1/\xi,\qquad Z=\xi A(S),\\
f&=\deg A\ge2,\qquad t\ge1,\qquad D=ft,\qquad p=2f+1,\\
m&=pt+1,\quad d=(3f+1)t,\qquad D+m=d+1 .
\end{aligned}
\qquad\text{(408)}
$$

Here $A$ is monic, $f,t$ are integers and $p$ need not be prime. Rescale $G$ and the unknown $z$ by a common constant to give the top term $u^D(v-ru)^m$ coefficient one.

**[Q0041](../../cases/Q0041.md), Theorem 160.** In either setting below we obtain the finite expansion

$$
G=\xi^{t+1} A(S)^t+\sum_{j\ge1}\xi^{t+1-j}g_j(S),\qquad
\deg g_j\le D-\lceil j\sigma\rceil .
\qquad\text{(409)}
$$

A negative bound forces the zero polynomial. If $\sigma=1$ the coefficient $\kappa=[S^{D-1}]g_1$ is nonzero. The first possible degree drop from $d+1$ in summand $j$ is $j+3\lceil j\sigma\rceil$. Thus the correction starts at least seven degrees down if $\sigma>1$, and exactly four down if $\sigma=1$.

* **Necessary condition.** Start with [(389)](descent.md#three-poles-and-multiple-roots) for $f\ge2$. By [Corollary 158](descent.md#the-initial-direction-in-the-model-plane), the first shear gives $A(S)=A_0(S+Cc)$, $3\nmid t,\ r^2\ne1$ and $G=J_{u,v}(z,q)$ before normalization. Here $\sigma=-\deg_{x,y}\xi/\deg_{x,y} S$.
* **Proposed construction.** Start with [(407)](descent.md#a-change-in-reverse), with $N=\deg P_0,\ t=fN-1$. No initial restriction on $r$ or $t\bmod3$ is needed. Here $\sigma=f-1/N$. For each root $\beta$ of $A$ take all $N$ solutions of $P_0(Z)=S-\beta$, including multiplicities. At $S=\infty$, each $Z$ starts with a nonzero multiple of $S^{1/N}$, so $\xi=Z/A(S)$ starts at exponent $-\sigma$. The leading coefficient in $\xi$ is proportional to $A^t$. Expansion proves (409). When $\sigma=1$, we have $f=2,N=1$ and all the initial terms agree, giving $\kappa\ne0$.

### On the input plane

We prove the necessary condition. In formulas on the input, restore the constant before normalizing $G$. Use the notation of [(395)](descent.md#two-changes-that-preserve-the-problem) with $b=H\xi$ and put

$$
\begin{gathered}
k=\deg u,\quad a=-\deg\xi,\quad h=\deg b,\quad h_0=\deg H=a+h,\\
n=\deg S=k-2a,\quad R=\deg Z=fn-a .
\end{gathered}
$$

These are positive integers, and $N=n/R$ is a positive integer by the [exceptional-ratio argument](descent.md#the-exceptional-ratio). In particular $\sigma=a/n=f-1/N\ge1$. We need

$$
2h\lt n,\qquad 2h_0\lt k .
\qquad\text{(411)}
$$

Indeed, $Z/b=A(S)G$ is polynomial on the input by [(395)](descent.md#two-changes-that-preserve-the-problem) and coprimality. It is nonconstant as a polynomial in the independent $u,\xi$. Thus $h<R$, enough for $n\ge2R$. When $n=R$ one can lower $S$ to $\tilde S=S-\beta Z$ by [(397)](descent.md#two-changes-that-preserve-the-problem) with $\tilde n=\deg\tilde S<n$. Then [(398)](descent.md#poles-in-the-two-charts) gives $\tilde n\ge h+2$. If $2h\ge n$, then $\deg\tilde X=f\tilde n-R>0$, hence $\tilde H=b\tilde X$ is nonconstant and $\deg\tilde\xi<0$. The integer ratio conclusion applies again, contradicting $1/2<\tilde n/R<1$. The second inequality in (411) is equivalent to the first.

### On each factor curve

Take a factor $G_i$ of [(406)](descent.md#the-initial-direction-in-the-model-plane), counting multiplicities. The new expression is

$$
\begin{aligned}
X^{\mu_i}G_i&=P_i(X,S)\in\mathbb C[X,S],\qquad
P_i(0,S)=c_i\prod_\alpha(S-\alpha+Cc)^{e_{i\alpha}},\\
e_i&=\sum_\alpha e_{i\alpha},\qquad m_i=2e_i+\mu_i,\qquad c_i\ne0 .
\end{aligned}
\qquad\text{(412)}
$$

Indeed $1/v=X(1+O(X))$ and $uv^2-Cv=S+Cc+O(X)$. The chart isomorphism and $\xi\nmid G$ give irreducibility of $P_i$. The highest power of $\xi$ in $G_i$ has exponent $m_i$ and coefficient proportional to $u^{e_i}$ by the degree argument for [(405)](descent.md#the-initial-direction-in-the-model-plane).

If $S$ is constant on this curve, $P_i$ is linear in $S$ alone and contributes no roots in $X$. This handles a possible factor $u$. For $C\ne0$ that factor would have $e_i=0,\ \mu_i=-1$, inconsistent with $\deg G_i=3e_i+\mu_i$. For $C=0$ it gives $P_i=S$.

Otherwise $u$ is nonconstant, since the only possible factor in $u$ alone is $u$. Its degree on the completed normalization is $m_i$. Every pole of $u$ gives a pole of $q$ by [(405)](descent.md#the-initial-direction-in-the-model-plane) and $r^2\ne1$, so there is just one, denoted $\infty$. Put $\delta_i=\mathop{\mathrm{ord}}\nolimits_\infty\xi$.

Away from this point $S,Z$ are regular. At any other pole of $v$ both $q,u$ are finite and boundedness of $uv^2-Cv$ gives $u=O(1/v)$, so $S$ is bounded. The equation $XG=0$, after the shift, is monic up to scale of degree $t$ in $Z$ with remaining coefficients polynomial in $X,S$ by [(394)](descent.md#three-poles-and-multiple-roots) and the substitution for the surface ring. Thus $Z$ stays finite there too.

Write $\ell_i>0$ for the degree of $S$. At its only pole $u\xi^2$ dominates, so $\ell_i=m_i-2\delta_i$. The pole sum of $\xi$ off $\infty$ is $e_i$, by intersection with $X=0$ at finite $S$ in (412). Since $Z=\xi A(S)$ is regular there,

$$
e_{i\alpha}\le m_\alpha\ell_i,\qquad s_i=e_i-\delta_i\ge0,\qquad
\mu_i=\ell_i-2s_i .
\qquad\text{(413)}
$$

Here $s_i$ is the sum of the orders of zeros of $\xi$ off $\infty$.

### Why the leading terms must agree

By [(406)](descent.md#the-initial-direction-in-the-model-plane), (411) and (413),

$$
\deg_{x,y}G_i=\sum_\alpha e_{i\alpha}\deg F_\alpha-\mu_i h_0
\le2s_i h_0\le s_i k ,
\qquad\text{(414)}
$$

strictly at the last step if $s_i>0$. Over $u=\infty$ the $m_i$ roots in $\xi$ are conjugate expansions at the unique pole of $u$, all with leading exponent $-\delta_i/m_i$ in $u$. If none agrees to leading order with the input $\xi$ on a general line, then

$$
\deg_{x,y}G_i=e_i k-m_i\min(a,\delta_i k/m_i)\ge s_i k .
$$

Equality throughout would force $s_i=0$, hence $\mu_i=\ell_i$ and $\deg_{x,y}G_i=0$. In [(406)](descent.md#the-initial-direction-in-the-model-plane) each $F_\alpha$ then occurs with exponent $e_{i\alpha}-m_\alpha\ell_i\le0$. Every factor of positive degree must have exponent zero. Thus $G_i(u,v)$ would be constant, impossible by algebraic independence. Some root must agree. Thus

$$
\delta_i/\ell_i=a/n=\sigma .
\qquad\text{(415)}
$$

Over $S=\infty$ the $\ell_i$ roots of $P_i(1/\xi,S)=0$ therefore all have exponent $-\sigma$. Multiplying the factorizations in (412) gives

$$
G/(\xi^{t+1}A(S)^t)=\prod_\nu(1-\xi_\nu(S)/\xi)
$$

after normalization. There is at least one root since $\xi\nmid G$. Expansion gives (409). When $\sigma=1$, the limit of $S\xi=u\xi^3-C\xi^2$ at the unique pole is shared by all conjugates. The root that agrees on the input shows that this is the same nonzero limit on all factors. Thus the first sum of leading coefficients does not cancel.

## Four degree drops for an arbitrary right side of this shape

**Theorem 161.** Assume (408)–(409) with $\sigma\ge1$ and $G$ polynomial, allowing $\kappa=0$ even when $\sigma=1$. A polynomial solution of $J(z,q)=G$ requires $3\nmid t,\ r^2\ne1$. If $t\equiv1\pmod3$, then $\lambda=c=0$ and

$$
\kappa=0\quad\Longrightarrow\quad B=C=0 .
\qquad\text{(410)}
$$

Use [(359)](weights.md#passing-to-a-quotient-in-one-variable)–[(361)](weights.md#one-or-two-linear-conditions) with $b$ replaced by $B$, $W=Y-r,\ Q_0=r^2-1,\ k_w=(d-w)/3$. Write $\alpha_1=[S^{D-1}] A^t$. The required classes for $0\le w\le4$ in the quotient by $T_{k_w}$ are zero for

$$
\begin{aligned}
N_w={}&[\chi^w]\Delta^{-k_w-1/2}
\bigg(Z_\ast^m(1-C\chi^2/Z_\ast)^D\\
&\qquad+\alpha_1\chi^3 Z_\ast^{m-2}(1-C\chi^2/Z_\ast)^{D-1}\bigg)
+\mathbf1_{w=4}\kappa W^{m-3}.
\end{aligned}
\qquad\text{(416)}
$$

This follows by inserting $S=u^3 Z_\ast^2(1-C\chi^2/Z_\ast)$ in (409). If $3\mid t$, the class of $W^m$ at $k_0$ is nonzero since $m\ge2k_0+1$. Even for $r=\pm1$ this follows by [(361)](weights.md#one-or-two-linear-conditions) upwards from $[W^{2k_0+1}]$. Hence $3\nmid t$ and

$$
\Pi_{m,k_0}(r)=L_{k_0}((Y-r)^m)=0 .
\qquad\text{(417)}
$$

This also excludes $\pm1$. The leading coefficient in $r$ is $(-1)^m$ directly from the functional. This choice avoids ambiguity about possible degree drops in formulas for Jacobi polynomials with negative parameters.

For $t\equiv1\pmod3$, use $m-2k_w-1=(t+2w)/3$. Weight one gives $\lambda=c=0$ as in [(363)](weights.md#the-next-two-weights). If $r=0$, then $m$ is odd and weight two gives $C=0$ by applying $L_{k_2}$ to

$$
\frac{t+4}{6}B W^m+\frac{t+1}2 C W^{m-1}.
$$

In general weight three contributes just $\alpha_1 W^{m-2}$ and weight four has no term from $\alpha_1$. Put $e=(t+8)/3\ge3$. We get

$$
\begin{aligned}
8N_4&=e A_\ast W^m+E_\ast W^{m-1}+F_\ast W^{m-2}+8\kappa W^{m-3},\\
A_\ast&=C^2+(e-2)B^2,\\
E_\ast&=mr(C^2-B^2)+2(e-1)(mrB+(t+1)C)B,\\
F_\ast&=m(m-1)r^2B^2+2(m-1)(t+1)rBC+((t+1)^2-m)C^2 .
\end{aligned}
\qquad\text{(418)}
$$

For $\kappa=0$ use [(361)](weights.md#one-or-two-linear-conditions) at $n=m-1$. The two basis coefficients vanish since $k_4$ is integral. Thus $F_\ast=(m-1)Q_0 A_\ast$ and $E_\ast=r(m-1+e)A_\ast$. Divide the second equation, with all terms on the left, by $e-1$. Subtract $r(m-1)$ times that difference from the first. Using $((t+1)^2-1)/(e-2)=3t$ gives

$$
r(C^2-(m+2-e)B^2)=2(t+1)BC,\qquad pB^2+3C^2=0 .
\qquad\text{(419)}
$$

If the two coefficients are not both zero, we have $rBC\ne0$. Put $J_\ast=d+(p+1)/2$. Since $p+3(m+2-e)=2J_\ast$,

$$
r^2=-\frac{3p(t+1)^2}{J_\ast^2}.
\qquad\text{(420)}
$$

### Why the rational square is impossible

**Lemma 162.** For odd $p>1$, $t\equiv1\pmod3$ positive, $m=pt+1,\ d=(3p-1)t/2$, (417) and (420) are incompatible.

Normalize $\nu=\nu_3$ by $\nu(3)=1$ and set $\rho=\nu(r)$. The coefficient of $r^{m-2i}$ in (417) is

$$
\frac{(-1)^m m!\thinspace3^i}
{(m-2i)!\thinspace2^i i!\prod_{j=1}^i(6j-3-2d)} .
$$

The product is a unit. If $m\not\equiv2\pmod3$, the argument for [(367)](weights.md#a-uniform-interval-for-the-roots) gives $\rho>1/2$ since $3\mid m(m-1)$. For $p\equiv2\pmod3$, $3\mid m$ and $J_\ast$ is a unit, whereas (420) gives $\rho=1/2$.

For $3\mid p$ we have $m\equiv1\pmod3$ and $\rho<1$. Indeed if $\rho\ge1$, [(368)](weights.md#a-uniform-interval-for-the-roots) with $\theta\ge1/2$ gives a unique minimizer. The digit argument leaves $\ell=0$ for even $m$. For odd $m$ it leaves $\ell=1$ or $3$, since $(3^j-1)/2>j$ for $j\ge2$. At $\ell=1$ the index $i=(m-1)/2$ is a multiple of three, so moving to $\ell=3$ increases the digit sum of $i$. Thus $1/2<\rho<1$, contradicting $2\rho\in\mathbb Z$ from (420).

Now $p\equiv1\pmod3$ remains. The valuation $1/2$ passes the first test. Keep $t$ fixed and compare with $p=1$. Write

$$
\begin{aligned}
y&=-p(t+1)^2/J_\ast^2,\\
a_i(p)&=\frac{\prod_{b=0}^{2i-1}(m-b)}
{2^i i!\thinspace y^i\prod_{j=1}^i(6j-3-2d)},\qquad E(p)=\sum_{i\ge0}a_i(p).
\end{aligned}
\qquad\text{(421)}
$$

Here $y$ is a unit, the sum is finite and at (420) it is $\Pi_{m,d/3}(r)/(-r)^m$. For $p=1$, $r^2=-3,\ m=t+1,\ d=t$. With $V=v-ru,\ W_0=v+ru$ the cubic $uv^2-u^3$ is proportional to $V^3-W_0^3$. Every $V^{3j+2}$ belongs to the image of taking a Jacobian with this cubic. Expand $(V^3-W_0^3+W_0^3)^jV^2$ and use the primitives proportional to $W_0^{3i+1}$ for $V^2W_0^{3i}$, multiplying by powers of the cubic. Since $t+1\equiv2\pmod3$, the leading test gives $E(1)=0$.

Set $\Delta_i=(a_i(p)-a_i(1))/(p-1)$. Among the $2i$ numerator factors, at least $\lfloor2i/3\rfloor$ are divisible by three at both endpoints. A telescoping difference loses at most one. The units $y^{\pm1}$ and the denominator factors apart from $i!$ have integral difference quotients. Hence

$$
\nu(\Delta_i)\ge\lfloor2i/3\rfloor-1-\nu(i!).
$$

For $i\ge5$ this is at least one by writing $i=3a+b,\ 0\le b<3$, which gives $\lfloor2i/3\rfloor-\nu(i!)=a-\nu(a!)+\lfloor2b/3\rfloor$. Also $\nu(a_3(p))\ge1$ and

$$
a_4(p)=a_3(p)\frac{(m-6)(m-7)}{8(21-2d)y}.
$$

The multiplier is $-1\bmod3$ with integral difference quotient, and $\nu(\Delta_3)\ge0$. Thus $\Delta_3+\Delta_4\equiv0\bmod3$. For $i=1,2$ the denominators are units, so compute the difference quotients modulo three by differentiation in $p$ at $t=p=1$. There $(m,d,J_\ast,y)=(2,1,2,-1)$ and the derivatives are $(1,3/2,2,1)$. This gives $\Delta_1\equiv-11/2,\ \Delta_2\equiv-1/28\bmod3$. Consequently

$$
(E(p)-E(1))/(p-1)\equiv1\pmod3.
\qquad\text{(422)}
$$

This excludes $E(p)=0$ and proves (410).

### What a nonzero correction would require

**Proposition 163.** Suppose $t\equiv1\pmod3,\ \kappa\ne0$ and a solution exists. Then $r\ne0$. If also $3\mid m$, every such valuation satisfies $\rho>2/3$ and $m>6$.

Apply the weight-four functional with values $1,0$ on $W^{m-2},W^{m-3}$, using $m-2\ge2k_4+1$. The next two values are as in the [calculation of (381)](weights.md#two-leading-terms-of-opposite-parity), with $M=m,\ d=e$ there. Substitution in (418) and division by $e-2$ give

$$
(m-1-(m+2-e)r^2)B^2-2r(t+1)BC+(r^2+3t)C^2=0.
\qquad\text{(423)}
$$

If both $B,C$ vanished the last term in (418) would remain alone with nonzero class. Hence $r=0$ is impossible, since it implies $C=0$ and then $B=0$.

For $3\mid m$ we have $\rho>1/2$. The coefficients in (423) have valuations $0,\rho,1$, giving $BC\ne0$ and $\nu(C/B)=-1/2$. But weight two gives

$$
\frac{t+4}{3}B\Pi_{m,k_2}+(mrB+(t+1)C)\Pi_{m-1,k_2}=0.
\qquad\text{(424)}
$$

The consecutive values at $r$ cannot vanish together, so $C/B$ is rational in $r$ and parity gives $(C/B)/r\in\mathbb Q(r^2)$.

Put $y=r^2/3$. Divide (417) by $(-r)^m$, giving $\sum_i c_i y^{-i}=0$ with $c_i$ as in (421) after dropping $y^{-i}$. For $m=3M,\ i=3a+b,\ 0\le b\le2,\ 2i\le m$, count multiples of three using $m-2i=3(M-2a-b)+b$. Then

$$
\nu(c_i)=a+b+\nu\left(\frac{M!}{(M-2a-b)!\thinspace a!}\right)\ge i/3 .
\qquad\text{(425)}
$$

The quotient is integral and divisible by three if $a\ge2$ since it includes $(2a)!/a!$. Equality can occur only at $i=0,3$. If $\nu(y)<1/3$ only the constant term minimizes. For equality $\nu(y)=1/3$ take $\pi^3=3$ and set $Y_0=\pi/y$. The integral polynomial $\sum_i c_i\pi^{-i}Y_0^i$ has reduction of degree at most three with nonzero constant term. Thus it has at most three unit roots with multiplicity by successive division by monic linear factors. All conjugates of $y$ over $\mathbb Q_3$ have the same valuation, giving $[\mathbb Q_3(y):\mathbb Q_3]\le3$. Integrality of the valuation of the norm forces degree three. The value group is then $\tfrac13\mathbb Z$. Since $\rho=2/3$, (424) forces $\nu(C/B)$ into that group as well, a contradiction. Hence $\rho>2/3$. At $m=6$ equality in (425) holds at the final index $i=3$, making that term alone minimal for $\nu(y)>1/3$. Smaller multiples of three are outside (408).

## A test that uses the construction

**Corollary 164.** A solution for [(407)](descent.md#a-change-in-reverse) would require

$$
3\mid f\deg P_0,\qquad r\ne0 .
\qquad\text{(426)}
$$

Before normalization, that right side equals one along $\xi=0$. Indeed $P_0(Z)$ is divisible by $\xi A(S)$. Hence $t\equiv1\pmod3$ and $\sigma>1$ are impossible by (410). The homogeneous cubic has a critical point at the origin where $\xi=0$. When $\sigma=1$, $f=2,\ N=1$ give $t=1,\ m=6$, contrary to Proposition 163 and Theorem 160. Thus $t=fN-1\equiv2\pmod3$.

If now $r=0$, then $m$ is odd and weight one forces $c=0$ by the nonzero value on $Y^{m-1}$ of $L_{k_1}$. Weight two has integral $k_2$ and the coefficient $(t+1)C/2$ of $W^{m-1}$ must vanish. Thus $C=0$ and on $v=0$ we have $q_v=0,\ q_u=-3u^2-4\lambda u-B$. At a root of the latter $\xi=0$, again impossible.

The same value one holds before scaling at every multiple root of $A$ on $S=\beta$, since the linear Taylor term contains $A'(S)$ and the remaining terms retain $A(S)$ after division. Thus such a curve must avoid every critical point of $q$. These tests depend on the exact form [(407)](descent.md#a-change-in-reverse). The necessary condition (409) alone has no prescribed value along $\xi=0$.

## Sources

### YakDiv

Sergei Yakovenko. [Bounded decomposition in the Brieskorn lattice and Pfaffian Picard–Fuchs systems for Abelian integrals](https://arxiv.org/abs/math/0201114v1). Preprint, v1 (2002), §§2.1–2.2, pp. 2–3, and §3.6, (3.10)–(3.11), pp. 9–10.

### NovPer

D. Novikov. [Modules of Abelian integrals and Picard-Fuchs systems](https://arxiv.org/abs/math/0110126v3). Preprint, v3 (2002), §1 on regularity at infinity and the Petrov module, p. 3, Lemma 1 and the remark on degrees, p. 4.

### DKR

Adrien Dubouloz, Boris Kunyavskiĭ and Andriy Regeta. [Bracket Width of Simple Lie Algebras](https://ems.press/content/serial-article-files/26631). Documenta Mathematica 26 (2021), 1601–1627. Theorem B, pp. 1603–1604, §4.2.1, Proposition 6 and its proof, pp. 1617–1619, and §4, the map before Hypothesis (J), Theorem 2 and its proof, pp. 1621–1622.
