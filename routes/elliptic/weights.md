# Jacobi polynomials and a prescribed Jacobian on a cubic

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

For the [cubic and parameters below](#the-normal-forms), the equation $J(z,q)=\xi\phi(U)-c_0$ has no polynomial solution $z$ when $\phi$ is monic of positive degree and $c_0\ne0$. The proof eliminates a free parameter by comparing the next five degrees with **all** possible valuations of a root of a Jacobi polynomial.

One application concerns [Orevkov maps](../curves/boundary.md#testing-realizability-on-a-compactification), a class of hypothetical counterexamples with specified behavior at infinity. The family $\mathfrak S(e)$ prescribes numerical data for their boundary. In [Theorem 1.1 and §7(a)](../curves/boundary.md#adaelliptic), Adachi excludes $e\equiv1\pmod 3$ and asks about $e\equiv2\pmod 3$. In the latter class a fractional power prevents the original residue calculation. Two independent equations appear one degree lower. With the geometric reduction in that preprint, the [cubic obstruction](#what-follows-from-each-theorem) excludes this class too.

The argument in [Q0038](../../cases/Q0038.md)–[Q0039](../../cases/Q0039.md) also rules out a pole pattern of an intermediate curve using the [model](models.md) and [contact bound](contact.md). These are restrictions on particular configurations. [Corollary 249](four.md#an-application-with-three-sections) gives a different argument using three sections.

**How to follow the calculation**

1. The [one-variable quotient](#passing-to-a-quotient-in-one-variable) gives the Jacobi polynomial. The [root interval](#a-uniform-interval-for-the-roots) bounds its valuations at $3$.
2. The [parity argument](#two-leading-terms-of-opposite-parity) reduces the remaining work to [three simultaneous tests](#the-remaining-residue-class). Their [incompatible minima](#contradiction-with-all-three-tests) give the contradiction.
3. A [free first correction](#when-the-first-correction-really-is-free) requires a further comparison. The [construction tests](#testing-the-construction) explain why a few point evaluations alone cannot settle the question.

## The normal forms

Work over $\mathbb C$. Write $J(z,q)=z_uq_v-z_vq_u$. For a positive integer $t$ put

$$
\begin{aligned}
m&=3t+1,\qquad K=4t+1,\qquad Q_0=r^2-1\ne0,\\
q&=uv^2-Cv-u^3-2\lambda u^2-bu,\qquad \xi=v-ru-c,\\
U&=u\xi^3-C\xi^2-D\xi .
\end{aligned}
\qquad\text{(356)}
$$

All parameters can be complex. In particular $C,D$ may vanish.

**One change of plane (Theorem 142).** For monic $\phi$ of degree $t$ and $c_0\ne0$ there is no $z\in\mathbb C[u,v]$ with

$$
J(z,q)=\xi\phi(U)-c_0.
\qquad\text{(357)}
$$

The constant matters. For $c_0=0$, take $t=1,\ c=\lambda=C=D=b=0,\ \phi(U)=U$ and any root of (362) below. Then $W^4=T_{4/3}f$ for some cubic $f$ by (361), and $z=-u^4 f(v/u)/3$ solves the equation.

**Repeated changes (Theorem 151).** Take positive integers $A,s$ with $t=s+A(3s+1)$. Suppose

$$
G=\sum_{i=0}^{3s+1}\xi^{1-i}P_i(U),\qquad
\deg P_i=t-Ai,\qquad G\in\mathbb C[u,v],\quad u\nmid G .
\qquad\text{(378)}
$$

Then $J(z,q)=G$ has no polynomial solution. We allow rational summands and reducible $G$. Normalize $P_0=\phi$ to be monic by scaling $z,G$.

### What follows from each theorem

* **Adachi's question (Corollary 144).** For $3\nmid e$, [Proposition 3.7 and Theorem 4.3](../curves/boundary.md#adaelliptic) take the specified data to a configuration $(\mathrm{Cf}_e)$ of Definition 4.1. Proposition 5.7 gives (5.5). In (6.1) put $u=\rho,\ v=\alpha+y_0\rho+c_1$ and take $r=y_0,\ c=c_1,\ b=\lambda^2+s/2,\ C=\mu_3,\ D=\mu_2$. Thus $\xi=\alpha,\ U=\beta,\ r\ne\pm1$. The paper's cubic $t$ is $q-s\lambda/2$ and our integer $t$ is $e$. The coordinate change has determinant $-1$, so $z=-g/(2\varepsilon)$ satisfies (357). This contradicts Theorem 142 for the whole remaining class. This implication takes the preprint's reduction to (6.1) as input. No formal verification of that reduction is assumed.
* **The intermediate field (Theorem 150).** Let $J(P,Q)\in\mathbb C^\times,\ \deg P>\deg Q$ and $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. Use the smooth projective model $C'$ of a general $Q$-fiber for $M$. The following conditions with $3\nmid t$ and the three points distinct are incompatible.

$$
\deg Q/\deg P=3/(4t),\quad g(C')=1,\quad
(P)_{\infty,C'}=4t(p'_1+p'_2)+tp'_3 .
\qquad\text{(377)}
$$

Indeed [Theorem 134](models.md#why-a-second-plane-appears-in-a-proof) and [Lemma 135](contact.md#how-the-hypotheses-arise) produce a polynomial $z$ and irreducible $G=J(z,q)$ of degree $K$. Divide the old $v,\xi$ by $\sqrt a$, the old $B$ of [(342)](contact.md#iterating-the-change) by $a^{3/2}$, and rescale the cubic, dropping the constant. This gives (356) with $C=2\epsilon/\sqrt a$ and $D$ equal to the coefficient of the second term in the expansion in $1/\xi$ after scaling. If $\delta=t$ in [(334)](contact.md#an-abstract-contact-bound), [(340)](contact.md#checking-the-equation-at-the-missing-line) gives (357) up to a scalar.

Otherwise $s=t-\delta>0,\ \delta=A(3s+1)$ by [(334)](contact.md#an-abstract-contact-bound). In [(342)](contact.md#iterating-the-change)–[(344)](contact.md#checking-the-equation-at-the-missing-line), $Z=1/\xi$ and $G'=ZG$ is polynomial in $U,Z$. Its curve has birational parametrization

$$
\begin{aligned}
U&=\mathcal B(S),\qquad Z=L(S)/N(S),\qquad (L,N)=1,\\
\deg\mathcal B&=3s+1,\qquad \deg L=t,\qquad \deg N=s .
\end{aligned}
$$

Hence $G'$ is proportional to $\mathop{\mathrm{Res}}\nolimits _ S(\mathcal B(S)-U,N(S)Z-L(S))$. The values of $Z$ are distinct for general $U$, and coprimality rules out vertical factors. Over $U=\infty$ each value of $L/N$ has the same leading term $a _ \ast U^A$, $a_\ast\ne0$, since $t-s=A\deg\mathcal B$. The product of the $N(S)$ has degree $s$ in $U$. Thus the coefficient of $Z^i$ has degree $s+A(3s+1-i)$ with leading coefficient proportional to $\binom{3s+1}{i}(-a_\ast)^{3s+1-i}$, with the same factor for all $i$. This gives (378), and irreducibility with $K>1$ gives $u\nmid G$.

Condition (377) concerns a general fiber in $M$. [Chau, Theorem 3](../curves/fibers.md#chaugenus) needs irreducibility and equal genus on all affine fibers on the original plane.

A [construction meeting local tests](contact.md#running-two-changes-backwards) also produces (378). We return to the construction at the end.

## Passing to a quotient in one variable

Use the word *weight* for the drop $w$ from degree $K$ on the right. In (357) the extra constant enters at weight $K$. In (378) summand $i$ has degree $K-(4A+1)i$, measured by the difference of the numerator and denominator degrees. Hence the first correction to $\xi\phi(U)$ has weight at least five. Put

$$
\begin{aligned}
\chi&=1/u,\quad \Delta=1+2\lambda\chi+b\chi^2-Cc\chi^3+C^2\chi^4/4,\\
E&=\sqrt\Delta,\quad R=u\Delta^{1/3},\quad Y=(v-C/(2u))/(uE),\\
q+Cc&=R^3(Y^2-1),\\
Z_\ast&=EY-r-c\chi+C\chi^2/2,\qquad \xi=uZ_\ast,\quad W=Y-r .
\end{aligned}
\qquad\text{(359)}
$$

Use formal roots with constant term one. Let $\phi(U)=\sum_{j=0}^t\phi_jU^{t-j}$, so $\phi_0=1$. Write

$$
k_w=(4t-w)/3,\qquad T_k f=(Y^2-1)f'-2kYf .
$$

**Coefficient test (Lemma 146).** At weights with no correction the following polynomial must belong to $T_{k_w}\mathbb C[Y]$.

$$
\begin{aligned}
N_w&=[\chi^w]\Delta^{-k_w-1/2}
\sum_{j=0}^t\phi_j\chi^{4j} Z_\ast^{m-3j}
\left(1-\frac{C\chi^2}{Z_\ast}-\frac{D\chi^3}{Z_\ast^2}\right)^{t-j}.
\end{aligned}
\qquad\text{(360)}
$$

Indeed, write $\varepsilon=1/R,\ P=u/R=\Delta^{-1/3}$. Then $\varepsilon=P\chi$ and $v=C/(2u)+RP^{-1/2}Y$. Hence

$$
du\wedge dv=R P^{-1/2}(P-\varepsilon P')\thinspace dR\wedge dY ,
$$

with derivative in $\varepsilon$. The coefficients of $z$ in $R$ are polynomials in $Y$. In $dz\wedge dq$ the coefficient at $R^{4t+2-w}$ comes from the $R^{4t-w}$ term of $z$ by $-3T_{k_w}$. Equate this with the corresponding term of $G\thinspace du\wedge dv$. In the coefficient of $\varepsilon^w$ in $P^{-1/2}(P-\varepsilon P')R^{-K}G$, the factor $R^{-K}G$ contributes $P^K$ times the sum in (360). Change variables in the residue against $\varepsilon^{-w-1}d\varepsilon$. Since $P-\varepsilon P'=P^2d\chi/d\varepsilon$, the factor left is $P^{K+1/2-w}=\Delta^{-k_w-1/2}$. This is where the plane and polynomiality both enter.

### One or two linear conditions

In the vector space $\mathbb C[Y]/T_k\mathbb C[Y]$, for the nonnegative $k$ used below with $3k$ integral,

$$
(n-2k)[W^{n+1}]+2r(n-k)[W^n]+n Q_0[W^{n-1}]=0
\qquad(n\ge0).
\qquad\text{(361)}
$$

Omit the last term at $n=0$. If $k$ is nonintegral, $n-2k$ never vanishes. The quotient has dimension one by triangularity on monomials. Its normalized functional is

$$
L_k(Y^{2i})=\prod_{j=1}^i\frac{2j-1}{2j-1-2k},
\qquad L_k(Y^{2i+1})=0 .
$$

Set $\Pi_{n,k}(r)=L_k(W^n)$. Two consecutive values cannot vanish together, by descending in (361) to $1$. At $r=\pm1$ the upward recurrence gives only nonzero values. The derivative $-n\Pi_{n-1,k}$ shows all roots are simple.

If $k$ is integral the row $n=2k$ can be removed because $(Y^2-1)^k$ belongs to the kernel. The other rows have distinct leading degrees. A basis of the quotient is $[1],[Y^{2k+1}]$. For any $N\ge2k+1$, $[W^N],[W^{N-1}]$ are also a basis since (361) recovers all lower powers.

### The leading Jacobi polynomial

At weight zero $N_0=W^m$. This excludes $3\mid t$ since then $k_0$ is integral and $m\ge2k_0+1$. Otherwise we need

$$
\Pi_{m,k_0}(r)=0 .
\qquad\text{(362)}
$$

This is [Adachi's Lemma 6.4](../curves/boundary.md#adaelliptic) in the one-change setting. Differentiating the power and using (361) gives the differential equation

$$
(r^2-1)\Pi''-2(m-1-k_0)r\Pi'+m(m-1-2k_0)\Pi=0 .
$$

It is the Jacobi equation of degree $m$ with $\alpha=\beta=k_0-m=-(5t+3)/3$. The polynomial solution is unique up to scale since $2k_0$ is nonintegral. [Pakovich and Zvonkin, Proposition 5.2](#dzq) and [Orevkov, §5](../curves/germs.md#orevkovgerms) also use Jacobi polynomials with negative parameters in explicit formulas for maps. Here the issue is which roots can pass the next tests. A local irreducibility theorem such as [Nguyen-Dang, Theorem A.2](#arithjacobi) has different hypotheses. For the prime $3$ both our parameters have negative valuation, whereas the theorem requires one to be integral there. We will need bounds valid for every root, without an irreducibility assertion.

### The next two weights

Write $d_w=m-2k_w-1=(t+2w)/3,\ z_1=c-r\lambda$. Then

$$
N_1=d_1\lambda W^m-m z_1 W^{m-1}.
\qquad\text{(363)}
$$

For $t\equiv1\pmod3$, $k_1$ is integral and both coefficients vanish, giving $c=\lambda=0$. For weight two put $d=d_2$. Expanding (360) gives

$$
\begin{aligned}
N_2={}&\tfrac d2\big(b+(d-2)\lambda^2\big)W^m\\
&+\big((m/2-t)C+mr(b-\lambda^2)/2-m(d-1)\lambda z_1\big)W^{m-1}\\
&+\tfrac12m(m-1)z_1^2W^{m-2}.
\end{aligned}
$$

For $t\equiv2\pmod3$ now $k_2$ is integral. Eliminate the last term by (361) with $n=m-1$ and equate the remaining two coefficients to zero. This gives

$$
\begin{aligned}
b&=\frac{2-t}3\lambda^2+\frac{m z_1^2}{Q_0},\\
C&=\frac m3\left(r\lambda^2+2\lambda z_1+\frac{r z_1^2}{Q_0}\right).
\end{aligned}
\qquad\text{(364)}
$$

### Removing the zero root

If $r=0$, (362) makes $m$ odd. In (363) we obtain $c=0$, even for nonintegral $k_1$ since $L_{k_1}(Y^{m-1})\ne0$. Then $C=0$ by (364) or, for $k_2$ nonintegral, by $\lambda=0$ and the even term of $N_2$. Thus $q$ is even in $v$, while $U$ is odd. The even part of $G$ in $v$ must come from the odd part of $z$. Its top term cannot cancel against the cubic. Indeed a homogeneous polynomial $f$ of positive degree $n$ with $J(f,q_3)=0$ for $q_3=uv^2-u^3$ must be proportional to $q_3^{n/3}$. Euler's formula makes the differential of $f^3/q_3^n$ zero and $q_3$ is squarefree. Such a power is even in $v$.

In (357) the even part is $v\phi_{\rm odd}(U)-c_0$, which is nonzero and cannot be constant since a nonzero top term of its Jacobian has degree at least two. Its highest monomial is proportional to $u^\ell v^{3\ell+1}$ for some odd $\ell$. This is the parity argument of [Adachi, Proposition 6.5](../curves/boundary.md#adaelliptic).

In (378), $m=(3A+1)(3s+1)$ is odd, so $A,s,t$ are even. In addition to the possible monomial just described, $P_1$ contributes $u^{t-A}v^{3(t-A)}$ times a nonzero constant, of a different degree. The other summands all have smaller degree than this one. Hence in either problem the leading even monomial has the form $u^\ell v^n$ with $n=3\ell$ or $3\ell+1$ even. The leading equation now requires $[Y^n]=0$ for $k=(\ell+n-1)/3$. For nonintegral $k$ this fails by $L_k$. For integral $k$ it fails since $n\ge2k+1$. Consequently $r\ne0$.

### When the cubic is odd in total degree

If $(\lambda,c)=(0,0)$ then $N_3=-tD W^{m-2}$. Using

$$
T_k((Y^2-1)f)=(Y^2-1)T_{k-1}f
\qquad\text{(365)}
$$

we see that $D\ne0$ would imply $L_{k_0}((Y^2-1)W^{m-2})=0$. But $T_{k_0}(W^{m-1})$ and (362) give this value as $2k_0 r\Pi_{m-1,k_0}(r)/(m-1)\ne0$. Hence $D=0$.

In (357), $q$ is now odd in total degree, $U$ even, and the even part of the right side is the nonzero constant $-c_0$. It must come from the odd part of $z$. Whenever the leading Jacobian cancels, subtract a multiple of an odd power of $q$ by the preceding homogeneous argument. The resulting Jacobian is either zero or has degree at least two. This proves Theorem 142 for $t\equiv1\pmod3$, in agreement with [Adachi, Propositions 6.8–6.9](../curves/boundary.md#adaelliptic).

In (378) with $t\equiv2\pmod3$, (364) would also force $b=C=0$, making $q$ homogeneous. The Jacobian would vanish to order at least two at the origin. Yet when $C=D=0$, $G(0,v)$ is a nonzero polynomial of degree at most one by (378), since $U=0$ there and the sum has no pole. This gives a contradiction. We will use this observation again for $t\equiv1\pmod3$.

## A uniform interval for the roots

Normalize the $3$-adic valuation by $\nu(3)=1$. The roots are algebraic by (362), so we can use any embedding into $\overline{\mathbb Q}_3$. Write $\rho=\nu(r)$. For $3\nmid t$ we have $\rho>1/2$. For $t\equiv2\pmod3$ **Lemma 147** gives

$$
\frac12<\rho<\frac56 .
\qquad\text{(366)}
$$

Indeed, the coefficient of $r^\ell$ for $\ell=m-2i$ in (362) is

$$
\frac{(-1)^m m!\thinspace3^i}{\ell!\thinspace2^i i!\prod_{j=1}^i(3(2j-1)-8t)} .
\qquad\text{(367)}
$$

The product is a unit. For $i>0$ the valuation exceeds $i$ because $\binom m{2i}(2i-1)!!$ is divisible by $3$, using $3\mid m-1$ for $i=1$. If $\rho\le1/2$ only the leading term has minimum valuation, which is impossible at a root.

Now suppose $\rho\ge5/6$ and $t\equiv2\pmod3$. Set $\theta=2\rho-3/2\ge1/6$ and let $s(n)$ denote ternary digit sum in this paragraph. Since $\nu(n!)=(n-s(n))/2$, minimizing the term valuation amounts to minimizing

$$
s(\ell)+s(i)+\theta\ell,\qquad \ell+2i=m .
\qquad\text{(368)}
$$

If the digits of $\ell$ contain two powers $3^j,3^{j+d}$, allowing repeats, remove them and add half their sum to $i$. For $d=0$ the total digit sum decreases. For $d\ge1$, the digit sum of $(1+3^d)/2$ is $d+1$, and carries can only decrease it. The increase in the total digit sum is at most $d-1<3^j(1+3^d)/6$, by checking $d=1,2$ and then comparing increments. Thus a minimizer has at most one power.

For even $m$ only $\ell=0$ remains. For odd $m$ we have $\ell=3^j$, where $j\ge3$ is impossible since replacing it by $1$ increases $s(i)$ by at most $j<(3^j-1)/6$. Write $m=18a+7$. For $\ell=1,3,9$ the possible $i$ are $9a+3,9a+2,9a-1$ with sums $s(a)+1,s(a)+2,s(a-1)+4$, the last only for $a\ge1$. Since $s(a-1)\ge s(a)-1$, only $\ell=1$ minimizes (368). Again a unique minimum contradicts (362).

## Two leading terms of opposite parity

We finish (378) for $t\equiv1\pmod3$. We already have $\lambda=c=D=0$. Separate the odd and even parts in total degree. The first terms in the two parts come from $i=0,1$ respectively since $\xi$ is odd and $U$ even. In each part the next summand is lower by $2(4A+1)>4$. Up to weight four in each part, after separate scalings we need only

$$
\begin{gathered}
\xi^e(U^a+\beta U^{a-1}+\cdots),\qquad
(e,a)=(1,t),\ (0,j),\qquad j=t-A=(3A+1)s\ge4 . \\
\text{(380)}
\end{gathered}
$$

Set $M=3a+e$ and $k_w=(4a+e-1-w)/3$ temporarily. If $k_4$ is integral then **Lemma 152** gives

$$
\begin{aligned}
0={}&\left(3a+e-1+\frac{1-8a-2e}{3}r^2\right)b^2\\
&-2(a+e)r b C+\big(r^2+3(a+e-1)\big)C^2 .
\end{aligned}
\qquad\text{(381)}
$$

For verification put $k=k_4,\ d=M-2k-1=(a+e+7)/3$, $f=(rb+C)/2,\ g=r(C^2-b^2)/8$. Then $Z_\ast=\sqrt\Delta\thinspace W+f\chi^2+g\chi^4+O(\chi^6)$. Replace $K,m,t$ by $4a+e,M,a$ in the coefficient calculation. At weight four the following class vanishes.

$$
\begin{aligned}
&\tfrac d8(C^2+(d-2)b^2)W^M\\
&+\big(Mg+\tfrac{d-1}{2}(Mf-aC)b\big)W^{M-1}\\
&+\left(\tbinom M2 f^2-a(M-1)Cf+\tbinom a2 C^2\right)W^{M-2}
+\beta W^{M-3}.
\end{aligned}
$$

Since $M-2\ge2k+1$ prescribe the functional values $1,0$ on $W^{M-2},W^{M-3}$. This kills the free $\beta$. For $H=(M+d-3)/(d-1)$, (361) gives the next two values on $W^{M-1},W^M$ as $-rH$ and $(r^2(M+d-1)H-(M-1)Q_0)/d$. Substitution and multiplication by $8/(d-2)$ give (381).

* If $j\equiv1\pmod3$, the second part already has integral $k_0$ and $M\ge2k_0+1$, impossible.
* If $3\mid j$ it has integral $k_2$. For $M=3j$ the two coefficients of $W^M,W^{M-1}$ in twice the weight-two expression are $(M-2k_2-1)b$ and $Mrb+(M-2j)C$. These must vanish, making $b=C=0$, already excluded by the order at the origin.
* If $j\equiv2\pmod3$ both parts have integral $k_4$. In the order $b^2,bC,C^2$, the coefficient valuations in (381) are $(0,\rho,1)$ for $(0,j)$ and $(1,\rho,1)$ for $(1,t)$, using $2\rho>1$. Hence $bC\ne0$ and the first equation makes $b/C$ algebraic. Embed it together with $r$. Tying for minimum requires $\nu(b/C)=1/2$ in the first equation. Now only $C^2$ has minimum valuation in the second.

## The remaining residue class

Return to (356) with $t\equiv2\pmod3$. We have $r\ne0,\ (c,\lambda)\ne(0,0)$. Set $\ell_0=z_1/Q_0,\ h_0=\lambda+r\ell_0$. By (363) the values of $L_{k_1}$ on $W^m,W^{m-1}$ are proportional to $(3mQ_0\ell_0,(t+2)\lambda)$ with a nonzero proportionality factor. Thus $[h_0:\ell_0]$ is determined over $\mathbb Q(r)$. In the chart $\ell_0=1,\ h_0=h$ we have

$$
\begin{aligned}
\lambda&=h-r,\qquad c=rh-1,\\
b&=\frac{2-t}3(h-r)^2+mQ_0,\qquad
C=\frac m3(r(h^2+1)-2h).
\end{aligned}
\qquad\text{(369)}
$$

All equations below are homogenized in $h_0,\ell_0$ before testing $\ell_0=0$. Give these two variables degree one, $b,C$ degree two, $D$ degree three and $\phi_j$ degree $4j$. Then (360) is homogeneous of degree $w$.

### Constructing the equations

Use the following functionals. The numbering 5 and 6 refers to **two tests at weight five**.

| Test | Argument | Quotient parameter | Powers of $W$ | Initial values |
| --- | --- | --- | --- | --- |
| 3 | $(Y^2-1)N_3$ | $k_0$ | $m,m-1$ | $0,1$ |
| 4 | $(Y^2-1)N_4$ | $k_1$ | $m,m-1$ | $3m Q_0,(t+2)(h-r)$ |
| 5 | $N_5$ | $k_5$ | $m-3,m-4$ | $1,0$ |
| 6 | $N_5$ | $k_5$ | $m-3,m-4$ | $0,1$ |

The first two use (362)–(363) and (365). The last two use $m-3\ge2k_5+1$. For (378) with $A=1$ the first correction adds a multiple of $W^{m-4}$, killed by test 5. We handle its contribution to test 6 below.

Extend by (361) and multiply by the following nonzero factors to clear denominators.

$$
\begin{aligned}
w=3,4:\quad &(m-2k)(m+1-2k)\prod_{i=1}^{w-1}((m-i)Q_0),\quad k=k_{w-3},\\
w=5:\quad &(m-4)Q_0\prod_{i=1}^3(m-i-2k_5).
\end{aligned}
$$

Test 3 gives

$$
\begin{aligned}
6rD+mQ_0g&=0,\\
g&=(2t+3)(rh^3-3h^2+3rh-r^2)+9(2t+1)Q_0 .
\end{aligned}
\qquad\text{(370)}
$$

Its overall multiplier is $-4(t+3)(t+6)(3t-1)t^2Q_0^2/81$. Write the uncorrected results of tests 4, 5, 6 as $V_i+\phi_1 B_i$. Here $V_i,B_i$ have homogeneous degrees five and one. When all three tests vanish, substitute $D$ from (370) and eliminate $\phi_1$ without dividing by any $B_i$. The following forms of degree six vanish.

$$
\begin{aligned}
a_4&=(t+2)(t+5)(t+8)(4t-1),\quad d_\ast=3t-2,\\
a_5&=(t-1)(t+4)(t+7)(t+10),\\
F&=\frac{1180980\thinspace r(V_4B_6-V_6B_4)}{a_4a_5d_\ast^2Q_0^4},\\
H&=\frac{-787320\thinspace r(V_5B_6-V_6B_5)}{(t+1)a_5^2d_\ast Q_0^3}.
\end{aligned}
\qquad\text{(371)}
$$

Alternatively, if $D=0$ then tests 3–5 alone give

$$
g=0,\qquad M=\frac{3542940(V_4B_5-V_5B_4)}{(t+1)a_4a_5d_\ast Q_0^3}=0 .
\qquad\text{(372)}
$$

Here $M$ has degree six and $g$ degree three. The letters $F,H,M$ in these calculations denote auxiliary polynomials.

### Reproducing the finite calculations

The following expansions give both the coefficients in Lemma 148 and the later test at weight eight. Write $Z_\ast=EW+S$ with $S=r(E-1)-c\chi+C\chi^2/2$. In (360) the coefficient of $\phi_j W^{m-i}$ is

$$
\begin{aligned}
\sum_{a,e,p}\ &\binom{t-j}{a}\binom{t-j-a}{e}(-C)^a(-D)^e
\binom{m-3j-a-2e}{p}\\
&\quad\cdot [\chi^n]\thinspace S^p\Delta^{(d_w-i)/2},\\
i&=3j+a+2e+p,\qquad n=w-4j-2a-3e\ge p.
\end{aligned}
\qquad\text{(373)}
$$

The nonnegative indices count the two correction terms and then the number of factors $S$. For $\Delta^\gamma$ start at $f_0=1$ and use $nf_n=\sum_{i=1}^{\min(n,4)}((\gamma+1)i-n)\Delta_i f_{n-i}$ where $\Delta_i=[\chi^i]\Delta$.

[Exact computation](../../tools/check_weights.py) implements these sums over $\mathbb Q[t,r,h,D]$, checks (370), performs the divisions with zero remainder, verifies integral coefficients and computes the tables below. Run `python -I tools/check_weights.py` with [python-flint](../../CONTRIBUTING.md#optional-symbolic-calculations). There are $192,123,207$ terms in $F,H,M$ respectively. This calculation keeps $t$ indeterminate.

For each $h^j$ the table gives the coefficient valuation for $1/2<\rho<5/6$.

| $j$ | $F$ | $H$ | $M$ |
| --- | --- | --- | --- |
| 0 | $5+\rho$ | $4+\rho$ | $5+\rho$ |
| 1 | $4+2\rho$ | $3+2\rho$ | $5$ |
| 2 | $4+\rho$ | $2+3\rho$ | $3+3\rho$ |
| 3 | $\ge\min(5,2+4\rho)$ | $4$ | $4$ |
| 4 | $2+3\rho$ | $2+\rho$ | $3+\rho$ |
| 5 | $3+2\rho$ | $2+2\rho$ | $\ge3+2\rho$ |
| 6 | $2+5\rho$ | $2+3\rho$ | $3+\rho$ |

In the output, substitute $t=2+3a$. Entry `1:5-` in row $j$ means the coefficient of $r^1 h^j$ is $3^5(-1+3f(a))$ for $f\in\mathbb Z[a]$. A plus denotes residue $+1$ and a star gives only a lower bound. Add $i\rho$ to each bound in column $i$ and compare the affine functions at the two endpoints. For example, the last row for $F$ has candidates $6+\rho,4+3\rho,2+5\rho,2+7\rho$. Only the third is minimal and it has entry `5:2-`. The nonzero constant and leading coefficients exclude $h_0=0$ and $\ell_0=0$ in the tests using these forms. Write $\sigma=\nu(h)$.

### Contradiction with all three tests

For $H=0$ the values in the table plus $j\sigma$ must have a tie for minimum. The lower polygon joins indices $0,4,6$ with slopes $-1/2,\rho$, with index 5 also on the second edge. Thus $\sigma=1/2$ or $-\rho$. At $-\rho$ only index 5 minimizes for $F$, so $\sigma=1/2$.

Take $\pi^2=3,\ x=r/\pi,\ y=h/\pi$. Then $d=\nu(x)=\rho-1/2$ is in $(0,1/3)$ and $\nu(y)=0$. Write $\equiv$ for equality up to terms of valuation greater than $2d$. The signed entries give

$$
\begin{aligned}
F/(3^5 r)&\equiv y^2-1-xy-x^2(1+y^2+y^4),\\
H/(3^4 r)&\equiv 1-y^4-xy+x^2(1+y^2).
\end{aligned}
\qquad\text{(374)}
$$

Indeed the bound for an entry $i$ with printed valuation $v$ is $v+(i+j-1)/2-a_\ast+(i-1)d$, with $a_\ast=5,4$ respectively. For $i=0$ it is at least $1-d>2d$, and for $i\ge4$ at least $3d$. The terms with zero constant part of the bound for $i=1,2,3$ give (374). The errors from replacing units by their signs have valuation at least one.

The first line implies $y^2=1$ in the residue field. Thus $1+y^2+y^4$ has positive valuation and $y^2\equiv1+xy$. The second line would give

$$
0\equiv1-(1+xy)^2-xy+x^2(1+y^2)=-3xy+x^2 .
$$

The right side has valuation exactly $2d$. This proves Theorem 142 and also excludes (378) when $A\ge2$ in this residue class.

### A shorter argument when the linear term vanishes

Assume the correction is present and $D=0$ as in the second calculation in [Q0038](../../cases/Q0038.md), Theorem 143. In (372) the coefficients of $g$ have valuations $2\rho,1+\rho,1,\rho$ in ascending order. Its lower polygon gives

$$
\begin{array}{c|c}
\rho&\text{possible }\sigma\\
\hline
\rho<3/4&\rho/3\\
\rho=3/4&1/4\\
\rho>3/4&\rho-1/2,\ 1-\rho
\end{array}
$$

For $\rho<3/4$ only index 4 minimizes for $M$. For $\rho>3/4,\ \sigma=\rho-1/2$ only index 3 does. In the remaining case $\rho\ge3/4,\ \sigma=1-\rho$, put $u_\ast=rh/3$. The signed entries `0:4-` and `1:3+` in rows 3 and 4 give

$$
M/(3^4 h^3)=u_\ast-1+E_1,\quad
\nu(E_1)\ge\min(2\rho-1,2-2\rho).
\qquad\text{(375)}
$$

The other entries in these rows have normalized valuation at least $2\rho-1$, and rows $0,1,2,5,6$ give bounds $4\rho-2,2\rho-1,4\rho-2,1,2-2\rho$. But

$$
\begin{aligned}
g/(3h^2)&=(2t+3)\left(u_\ast-1-\frac{r^2}{3h^2}\right)+E_2,\\
E_2&=(2t+3)r/h+3(2t+1)Q_0/h^2 .
\end{aligned}
$$

Here $\nu(E_2)\ge2\rho-1$. The term $r^2/(3h^2)$ has valuation $4\rho-3$, strictly below both error bounds by (366). Since $2t+3$ is a unit, substituting $M=0$ leaves that term alone at the minimum, contradicting $g=0$.

## When the first correction really is free

For $A=1$ in (378), $t=1+4s\ge5$. Through weight eight we have

$$
G=\xi\phi(U)+\kappa U^{t-1}+\text{terms of degree at most }K-9 .
\qquad\text{(382)}
$$

The next term of $P_1$ starts at weight nine, and the $i=2$ summand at ten. Allow arbitrary $\kappa,D$. Writing $S_6$ for the value of test 6 on $W^{m-4}$, we have

$$
V_4+\phi_1 B_4=0,\qquad V_5+\phi_1 B_5=0,\qquad
V_6+\phi_1 B_6+\kappa S_6=0 .
\qquad\text{(383)}
$$

**Lemma 153.** Use the next integral $k_w$, namely $k_8$. Since $m-6\ge2k_8+1$, give $W^{m-6},W^{m-7}$ values $0,1$ and multiply the functional by $(m-7)Q_0\prod_{i=1}^6(m-i-2k_8)$. Call the result $\ell_8$. The $\phi_2$ term dies. Define $V_8,B_8$ as before from the $\phi_0,\phi_1$ terms. We get

$$
\begin{aligned}
V_8+\phi_1 B_8+\kappa S_8&=0,\\
S_8&=\ell_8\left([\chi^3]\Delta^{-k_8-1/2} Z_\ast^{m-4}
\left(1-\frac{C\chi^2}{Z_\ast}-\frac{D\chi^3}{Z_\ast^2}\right)^{t-1}\right).
\end{aligned}
\qquad\text{(384)}
$$

For $n=m-4,\ \eta_\ast=(t+4)/6$, apply $\ell_8$ to the sum of

$$
\begin{aligned}
&([\chi^3]\Delta^{\eta_\ast})W^n,\\
&\big([\chi^3] (nS-(t-1)C\chi^2)\Delta^{\eta_\ast-1/2}\big)W^{n-1},\\
&-\tbinom n3 Q_0^3 W^{n-3}.
\end{aligned}
$$

These are the surviving terms since $[\chi]S=-Q_0$ in the chosen chart and $\ell_8(W^{n-2})=0$. Thus $V_8,B_8,S_8$ have homogeneous degrees $8,4,3$.

Eliminate $\phi_1$ from the first two equations of (383) and both $\phi_1,\kappa$ from the last two and (384). Substitute for $D$ from (370). The following integer polynomials of homogeneous degrees six and nine must vanish, whether or not some $B_i,S_i$ vanish.

$$
\begin{aligned}
L_\ast&=\frac{3542940\thinspace r(V_4B_5-V_5B_4)}{(t+1)a_4a_5d_\ast Q_0^3},\\
P_\ast&=\frac{-578547930240\thinspace r}{a_8Q_0^4}
\big(V_5(B_8S_6-B_6S_8)-B_5(V_8S_6-V_6S_8)\big),\\
a_8&=(t-2)(t+13)(t+16)(3t-5)(t-1)^2(t+1)^2\\
&\hspace{2em}\cdot(t+4)^3(t+7)^3(t+10)^3 .
\end{aligned}
\qquad\text{(385)}
$$

### Five point evaluations of the lower envelope

[The same computation](../../tools/check_weights.py) expands all $217$ and $522$ terms respectively before putting $t=2+3a$. For each resulting term $d_{nij}a^n r^i h^j$, consider the lower bound on twice its valuation

$$
2\nu(d_{nij})+iX+jY,\qquad X=2\rho,\quad Y=2\sigma .
\qquad\text{(386)}
$$

Here $X,Y$ are real variables. In the next table all minimizing terms have $n=0$, so the bounds are attained on each such term.

| Point | $(X,Y)$ | $L_\ast$ minimum, count | $P_\ast$ minimum, count |
| --- | --- | --- | --- |
| 0 | $(1,0)$ | $8,3$ | $9,1$ |
| 1 | $(2,0)$ | $10,5$ | $10,1$ |
| 2 | $(1,1)$ | $12,13$ | $15,13$ |
| 3 | $(2,1)$ | $13,2$ | $16,1$ |
| 4 | $(2,2)$ | $14,2$ | $18,4$ |

The common minimizers at the endpoints are exactly the minimizers in the open segment whenever the intersection is nonempty, by affinity. The sign records the residue of the coefficient after dividing by its power of $3$.

| Segment | $L_\ast$ | $P_\ast$ |
| --- | --- | --- |
| 0 to 1 | $+(2,4),+(2,6)$ | $-(1,6)$ |
| 2 to 3 | $+(1,1),-(1,3)$ | $-(1,6)$ |
| 2 to 4 | $+(1,1),+(2,0)$ | $-(2,1),+(3,0)$ |

Fix $1<X<2$ as guaranteed by (366). For $L_\ast$, on $Y=0$ there is a unique minimizer with $j=6$, and on $Y=X$ a unique one with $j=0$. Thus the leading and constant coefficients are nonzero, excluding both projective endpoints. Off the interval $0\le Y\le X$ one of those terms is the unique minimizer. For $1<Y<X$ the common minimizer of $L_\ast$ at $Y=1,X$ is just $(1,1)$. For $0\le Y\le1$ only $(1,6)$ minimizes for $P_\ast$. At $Y=X$ the reductions of $L_\ast /(3^5r^2)$ and $P_\ast /(3^6r^3)$ require respectively $1+h/r=0$ and $1-h/r=0$ in characteristic three. This is impossible. Theorem 151 follows, and with it Theorem 150.

## Testing the construction

**Why the five local tests can all pass.** In [(348)–(350)](contact.md#running-two-changes-backwards), also allowing the shifted cubic described there, $D=0$ and the coordinate $w=Z-p(U)$ is now unrelated to weight. A solution in $U,Z$ gives $z=-F$ and $J(z,q)=G_0$ since $J_{u,v}(U,Z)=-\xi$. The only possible pole is on $\xi=0$, where $q$ varies, so $z$ is polynomial. Conversely, if $z$ is polynomial then $F$ is Laurent in $Z$. Since $q_1=Cc+(U+k)Z+O(Z^2)$ for some constant $k$, a lowest term $a(U)Z^{-d}$ with $d>0$ would imply $(U+k)a'+da=0$, impossible for a nonzero polynomial. This proves Lemma 145. In $G_0=\xi(1-w\psi(Uw^3+Cw))$ the leading term of each $P_i$ comes from $-\xi\psi_s U^s w^{3s+1}$, with $\psi_s$ the leading coefficient of $\psi$. The resulting $G_0$ is irreducible by the chart calculation in [Theorem 140](contact.md#cancellation-and-the-two-chart-boundaries). Thus Theorem 151 precludes a mate for **every** such construction.

For a further necessary test, express $F$ in $B,T$ as $F_2$ and write $q_2$ for $q_1$ in these coordinates. They are polynomial since $q_2$ is regular and varies on $T=0$ by [(353)](contact.md#cancellation-and-the-two-chart-boundaries), and $J_{B,T}(F_2,q_2)=\psi(B)-T$. With $\Psi'=\psi,\ \Psi(0)=0$ the polynomial form

$$
(\Psi(B)-BT)\thinspace dT-F_2\thinspace dq_2
$$

is closed, hence exact by polynomial integration. On substituting $B=Cw+Uw^3,\ T=1/w$ at fixed $U$, the second summand is regular at $w=0$ and the first has residue $-C\psi(0)$. Hence

$$
\psi(0)=0 .
\qquad\text{(376)}
$$

**Proposition 149.** In [(348)](contact.md#running-two-changes-backwards), given $n\ge0,\ A\ge1,\ s\ge5(2n+1)+1$ with $3\nmid t$, one can meet (362), (376) and all five [local conditions](contact.md#five-points-and-a-moving-order-of-approximation) through order $2n+1$, with no affine critical point of $Q$. Indeed $\Pi_{m,k_0}$ has $m$ distinct roots different from $\pm1$, so we can avoid $0,\pm\sqrt3$. Take $p(U)=U^A+\eta$ as in the interpolation there. Each $B_i$ is a nonconstant polynomial in $\eta$, so also avoid $B_i=0$. Prescribe the extra value at zero and raise to the required degree. The polynomials may change with $n$. For $t\equiv2\pmod3$ even (364) already precludes a mate since $c=\lambda=0,\ C\ne0$.

### Allowing another coefficient

**Proposition 154.** Keep the four simple roots and the condition $\xi\ne0$ at the critical points in the [shifted construction](contact.md#five-points-and-a-moving-order-of-approximation). Assume $CD\ne0$, take $a\ne0,\ p(U)=aU+\eta,\ \deg\psi=s\ge1$ and use

$$
\begin{aligned}
Z&=1/\xi,\quad u=CZ+DZ^2+UZ^3,\quad w=Z-p(U),\\
E&=D\eta-C,\quad B=Uw^3+Dw^2-Ew,\quad T=1/w,\\
B&=-E x+(D+E\psi(0))x^2+x^3y,\quad T=1/x+\psi(B).
\end{aligned}
\qquad\text{(387)}
$$

Then $u$ and $Q=q(u,v)$ are polynomial on the input and there is no mate. For fixed $a$, general $\eta$ and $s\ge6$ one can choose $\psi$ to avoid every affine critical point of $Q$ and satisfy

$$
D+E\psi(0)=0 .
\qquad\text{(388)}
$$

To check polynomiality write $L=1+x\psi(B)$. Then

$$
U=-DT+ET^2+BT^3=L(-Dx^2+ExL+BL^2)/x^3 .
$$

The parentheses are divisible by $x^3$. On $L\ne0$ use $Z=x/L+p(U)$ and the polynomiality of $u/Z$ and $u/Z^2-C/Z=D+UZ$ in $U,Z$. Near $L=0$ we have coordinates $B,T$. Inserting $Z=1/T+\eta-aDT+O(T^2)$ cancels the $T^{-2}$ term in $u$ and leaves coefficient $C+E-D\eta=0$ at $T^{-1}$. The constant term is $B$ plus a constant and $\xi=T+O(T^2)$, so $Q$ is regular and varies there.

Again $J_{x,y}(U,Z)=-L,\ G_1=1-w\psi(B)=1/L$. A mate normalized to determinant $-1$ gives a rational $F$ in [(350)](contact.md#running-two-changes-backwards). At $w=0$, $x=w/G_1=w+\psi(0)w^2+O(w^3)$ makes $y$ regular by (387). The other possible pole $G_1=0$ is an open part of the graph $T=\psi(B)$, where $U\sim B\psi(B)^3,\ Z\sim aU,\ u\sim UZ^3$ as $B\to\infty$. Thus $q_1\sim Q_0u^3$ varies there, proving polynomiality of $F$. As for (376), the only possible pole of $F_2$ is on $T=0$, where $q_2$ varies. The same residue with $B=-Ew+Dw^2+Uw^3$ gives (388).

For $R_\ast=1-\xi p(U)$,

$$
B=R_\ast^3u+\frac{-C R_\ast^3+D R_\ast^2p(U)-E R_\ast}{\xi},
\qquad G_0=\xi-R_\ast\psi(B).
$$

The numerator vanishes at $\xi=0$ and $B$ there equals $u$ plus a constant. Thus $G_0$ is polynomial and has no factor $\xi$. Irreducibility follows on the open chart from that of $G_1$. Pulling back gives a polynomial solution with right side $G_0$ by the same pole argument. Each leading coefficient again comes from $-\xi\psi_s U^s w^{3s+1}$, giving (378) with $A=1$, impossible. In fact after normalization $\kappa=-(3s+1)/a,\ \phi_1=(3s+1)\eta/a$ in (382), since using $Dw^2$ instead of $Uw^3$ costs two degrees in $U$ in the coefficient expansion. These parameters move subject to $\kappa\ne0,\ D\phi_1+C\kappa\ne0$ when $E\ne0$. The contradiction allowed them to vary freely.

Finally $q_1=D+Cc+(U+\text{constant})Z+O(Z^2)$ adds one critical point to the four off $Z=0$. For fixed $a$ and general $\eta$ all $E,w_i$ are nonzero and the $B_i$ are distinct and nonzero. Compare the cubic coefficients $-U_i$ and, for equal nonzero $U_i$, the quadratic coefficients in $\eta$. For $U_i=0$ the quadratic and linear coefficients are $2D,-3DZ_i-C$. Interpolate $\psi(B_i)=1/w_i$ and $\psi(0)=-D/E$ and raise to degree $s$. Then $L\ne0$ avoids all five points. On $L=0$ use the coordinates $u,\xi$ and the hypothesis on $\xi=0$. This verifies the construction for general $\eta$. It gives no such interpolation guarantee after fixing $\kappa,\phi_1$ to solve (383).

## Sources

### DZQ

See [DZTrees](../foundations/existence.md#dztrees).

### ArithJacobi

Khai-Hoan Nguyen-Dang. [Arithmetic of Jacobi polynomials](https://hexagonmath.org/2610.00468v2). Hexagon preprint v2, posted 22 October 2026. Theorem A.2, p. 47. This comparison checks the hypotheses only. The [disclosure](../../guides/README.md#preprint-disclosures) lists a mix of human and AI writing and human understanding of all parts.
