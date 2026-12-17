# Shears on a surface and descent of degree on the plane

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

Under the stated genus-one pole configuration, transformations of $XZ=A(S)$ reduce the degree of an input-plane function and give a factorization through a Keller pair. The same transformations also lead to a conditional construction. One of them fixes $Z$ and replaces $S$ by $S-P_0(Z)$, where $P_0(0)=0$. On a [smooth Danielewski surface](../finite-maps/surfaces.md#dfs), each monomial change is a flow of the second shear field of [Kutzschebauch and Leuenberger, Definition 2.3](#klflow), with coordinates $(x,y,z)=(X,Z,S)$. Composing gives the polynomial change. Here $A$ may have multiple roots. More importantly, the surface is a chart between **two planes**, so we must keep track of poles in both directions. What makes this useful is a way to choose the shear so a positive integer measured on the input plane decreases.

There are several related termination arguments. [Kaliman, Proposition 3.10](#kalga) starts with a pseudo-affine modification and simple modifications through which it factors, with restrictions on the centers and the images of exceptional components. A sequence preserving that factorization cannot extend indefinitely. Below we must actually produce the successive changes. For a potential exceptional degree ratio, a second estimate using [Kuroda's form of the Shestakov–Umirbaev inequality](#kuroda) rules out the obstruction. The Jacobian controls the first varying coefficient at infinity in the main estimate, and the multiplicity of the leading relation controls the exceptional estimate.

## Three poles and multiple roots

Return to $z=P,\ q=Q$ for a plane Keller pair over $\mathbb C$ with $\deg Q<\deg P$. Let $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$ and let $C'$ be the smooth projective model of a general $q$-fiber in $M$. Assume

$$
\begin{aligned}
g(C')&=1,\qquad (z)_{\infty,C'}=d(p'_1+p'_2)+t p'_3,\\
\deg Q/\deg P&=3/d,\qquad d=(3f+1)t,\quad f,t\ge1,\quad 3\nmid t .
\end{aligned}
\qquad\text{(389)}
$$

The points are distinct and $f,t$ are integers. For $f=1$ see the [exclusion by the cubic](weights.md#what-follows-from-each-theorem). Here take $f\ge2$.

**[Q0040](../../cases/Q0040.md), Lemma 156.** After a nonzero scaling and translation of $Q$ (use the same normalization on every plane), $M=\mathbb C(u,v)$ with

$$
\begin{aligned}
q&=uv^2-Cv-u^3-2\lambda u^2-Bu,\qquad z\in\mathbb C[u,v],\\
G&=J_{u,v}(z,q),\qquad \deg_{u,v}z=d,\quad \deg_{u,v}G=d+1,\quad H=1/G,\\
u,H,Hv&\in\mathbb C[x,y],\quad \gcd(H,Hv)=1,\quad J_{x,y}(u,v)=jH,\quad j\ne0 .
\end{aligned}
\qquad\text{(390)}
$$

There is a monic $A_0$ of degree $f$ such that, for

$$
X=1/v,\qquad S=uv^2-Cv,\qquad Z=A_0(S)/X ,
\qquad\text{(391)}
$$

$S,Z$ are polynomials on the input plane and $z,q\in\mathbb C[X,S,Z]$. Every prime factor of $H$ divides $Q-\alpha$ for a root $\alpha$ of $A_0$ with multiplicity in $H$ equal to the multiplicity $m_\alpha$ of that root. We do not assume $G$ irreducible or reduced.

**Changes to the proof for $f=1$.** In the [restriction theorem](../curves/restriction.md#why-the-possible-defect-vanishes) take $\rho=i/d$ for $i=1,2$. Since $\lfloor it/d\rfloor=0$, the spaces on the fiber are $\mathcal L_{C'}(i(p'_1+p'_2))$. The same bounds $(4-i)/3$ on coefficients at orders $i$ and the two constant values at $p'_3$ give the [quartic and the rational coordinates](models.md#the-quartic-from-two-poles). From now on $X$ denotes $1/v$, distinct from the generator in that quartic.

Use [Theorems 110 and 113](../curves/differentials.md#recovering-an-exact-degree-from-a-period) with $q$ fixed, since $d/3$ has denominator three. Write $a_1=a_2=d,\ a_3=t$ and $s=z^{-1/a_i}$. For an input polynomial $H$ the differential $H\thinspace dz=h_i(s,q)\thinspace ds$ has no zeros or poles on the general curve. Formula [(260)](../curves/differentials.md#recovering-an-exact-degree-from-a-period) gives degrees $0,0,f$ at $s=0$. Holomorphicity and verticality of the zero divisor give, near each finite $q$,

$$
h_1(0,q),h_2(0,q)\in\mathbb C^\times,\qquad
h_3(s,q)=A_0(q)\cdot\text{a holomorphic unit}.
\qquad\text{(392)}
$$

In [the regularity argument on the model plane](models.md#regularity-on-the-model-plane) normalize $H=1/G$. Integrating $\partial_s X$, a unit times $h_3$ at the third point with initial value zero, gives

$$
X=s A_0(q)\cdot\text{a holomorphic unit}.
\qquad\text{(393)}
$$

In particular $v$ still diverges at the third point for every finite $q$. The bounded-sequence argument there gives polynomiality of $z$ on the model. On a general line $|u|\asymp R,\ |q|\asymp R^3$ as $R\to\infty$, growth $R^d=o(|z|)$ would force $|u|/R\to\infty$ at the first two points or $|u|/R\to0$ at the third by those same pole estimates. The actual poles at the first two points give the opposite degree bound and the degree of $G$.

Let $T_\alpha$ be the component of the finite normalization over $q=\alpha$ through the third point in the completion. By (393) these are the only vertical components on which $v$ can have a pole. Each component of a fiber meets a pole of $z$ since it maps onto the $z$-line, and the other two points give no such vertical pole. On general fibers there are no poles of $v$ off the three points. At an affine prime of the input the map to the normalization preserves the order by the Keller condition. Over $T_\alpha$, the orders of the pole of $v$ and the zero of $H$ both equal $m_\alpha$. Away from these primes $u,v$ are regular and $HG=1$ makes $H$ a unit. This proves the assertions on $H,Hv$. Now $u=CX+SX^2$ and $S=q+u^3+2\lambda u^2+Bu$ give $H\mid u$ and $S\in\mathbb C[x,y]$. Thus $H\mid A_0(S)$ and $Z$ is polynomial there.

**Recovering the surface ring.** The polynomial $q$ in $X,S$ equals $S+O(X)$. For the Laurent polynomial $z$ in $X$, the coefficient of $X^{-i}$ for $i>0$ must be divisible by $A_0(S)^i$. Indeed $w=X/A_0(q)$ is a coordinate together with $q$ by (393). We have $A_0(S)=A_0(q)(1+O(w))$, so $w'=X/A_0(S)$ and $S$ are coordinates and $s/w'$ is a unit. In $z=s^{-t}$ the coefficient of $w'^{-i}$ is regular near every finite $S$. This is just the stated quotient. The coefficient of $w'^{-t}$ is a polynomial without zeros, hence a nonzero constant. Since $du\wedge dv=dX\wedge dS$, this gives

$$
XG=XJ_{X,S}(z,q)=c_\ast Z^t+\text{terms with exponent of }X>-t,\qquad c_\ast\ne0 .
\qquad\text{(394)}
$$

## Two changes that preserve the problem

The algebraic argument combines Theorems 155 and 157 in [Q0040](../../cases/Q0040.md) with Theorem 169 in [Q0043](../../cases/Q0043.md). Assume $u,\xi$ algebraically independent rational functions of $x,y$, $C,j$ constants, $j\ne0$, and $A$ monic of degree $f\ge2$. Require

$$
\begin{aligned}
X&=1/\xi,\quad S=u\xi^2-C\xi,\quad Z=\xi A(S),\qquad XZ=A(S),\\
z,q&\in\mathbb C[u,\xi]\cap\mathbb C[X,S,Z],\\
G&=J_{u,\xi}(z,q)\ne0,\quad H=1/G,\quad b=H\xi,\\
u,H,b,S,Z&\in\mathbb C[x,y],\quad \gcd(H,b)=1,\quad J_{x,y}(u,\xi)=jH .
\end{aligned}
\qquad\text{(395)}
$$

Then **one can make $H$ constant** by finitely many of the following changes, keeping (395), $z,q$ and the field $\mathbb C(u,\xi)$. For $p$ polynomial use

$$
\tilde u=u,\quad \tilde\xi=\xi-p(u),\quad
\tilde C=C,\quad \tilde A(T)=A(T+Cp(0)).
\qquad\text{(396)}
$$

For a polynomial $P_0$ with $P_0(0)=0$ use

$$
\begin{aligned}
\tilde S&=S-P_0(Z),\quad\tilde Z=Z,\quad\tilde A=A,\quad
\tilde X=A(\tilde S)/Z,\\
\tilde C&=C+P_0'(0)A(0),\qquad\tilde\xi=1/\tilde X,\qquad
\tilde u=\tilde C\tilde X+\tilde S\tilde X^2 .
\end{aligned}
\qquad\text{(397)}
$$

Start (395) at $(u,v,A_0)$ for (389). At the end the two rational generators form a polynomial Keller pair on the input, and $z,q$ form a polynomial Keller pair in the generators. Take a counterexample of minimum field degree among **all** plane counterexamples. If it also satisfied (389), it would have $M=\mathbb C(x,y)$, since otherwise the degree factors into two smaller degrees greater than one. This consequence by itself allows the upper endpoint.

### Poles in the two charts

From $u=CX+SX^2$ and the surface equation,

$$
\begin{aligned}
du\wedge d\xi&=dX\wedge dS,\qquad
\frac{dX\wedge dS}{X}=\frac{dS\wedge dZ}{Z},\\
J_{x,y}(S,Z)&=jbZ,\qquad XG=1/b\in\mathbb C[X,S,Z].
\end{aligned}
\qquad\text{(398)}
$$

For the last inclusion $XJ_{X,S}$ takes pairs of the three generators into the ring. By coprimality, $X=H/b$ has the full order of $H$ at each of its prime factors, so $H\mid u$. A Laurent polynomial in $X$ over $\mathbb C[S]$ lies in the surface ring precisely when substituting $X=wA(S)$ gives Laurent coefficients polynomial in $S$.

For (396), $\tilde H=H,\ \tilde b=b-Hp(u)$. Directly,

$$
\tilde S=S-2u\xi p(u)+up(u)^2+Cp(u)=S-Cp(0)+O(X).
$$

On the input $u\xi=ub/H$ is regular and $u\xi-C=SX$ is divisible by $H$, including multiplicities. Thus $\tilde S$ is regular and $\tilde A(\tilde S)\equiv A(S)\equiv0\bmod H$, making $\tilde Z$ regular. To test the surface ring in reverse, put $\tilde X=w\tilde A(\tilde S)$. We have

$$
X=\frac{\tilde X}{1+\tilde Xp(u)},\quad
S=\tilde S+Cp(0)+O(\tilde X),\quad A(S)=\tilde A(\tilde S)(1+O(w)).
$$

Thus $X,S,Z$ have Laurent series in $w$ with polynomial coefficients in $\tilde S$. Since $z,q$ are polynomials in $\tilde u,\tilde\xi$, their Laurent polynomials in $\tilde X$ pass the surface ring test.

For (397), $\tilde X-X=(A(S-P_0(Z))-A(S))/Z$ is polynomial in $S,Z$. Changing the sign gives the inverse, so the surface ring is unchanged. Formula (398) gives $\tilde b=b,\ \tilde H=b\tilde X$ and the Jacobian equality in (395). In particular $\tilde H-H$ is a polynomial multiple of $b$ on the input, preserving coprimality. Possible poles of $\tilde u$ lie on $b=0$. At each prime there $\xi$ vanishes, and

$$
\begin{aligned}
S&=-C\xi+O(\xi^2),\quad Z=A(0)\xi+O(\xi^2),\\
\tilde S&=-\tilde C\xi+O(\xi^2),\quad \tilde X=1/\xi+O(1).
\end{aligned}
$$

These estimates include multiplicity and cancel the pole of $\tilde u$. Conversely on the new model plane $z,q$ are regular off $\tilde\xi=0$ by the surface ring, and at that line the inverse expansions give regular $u,\xi$. This verifies (395) for both changes.

**A nonconstant polynomial.** Expand $z=\sum_i z_i(S)X^i$ and similarly $q$. The constant term of $XG$ in $X$ is

$$
\frac{d}{dS}\left(\sum_i i z_i(S)q_{-i}(S)\right).
\qquad\text{(399)}
$$

The sum is divisible by $A(S)$ and $f\ge2$, so the derivative cannot be a nonzero constant. Thus $b$ is nonconstant. Also $\xi\nmid G$ in $\mathbb C[u,\xi]$, since otherwise $1/b$ would be polynomial in $u,\xi$ and regular off $H=0$ on the input, contrary to coprimality.

## The degree estimates

Use input degree, subtracting denominator degree for a rational function. For algebraically independent rational functions $U,V$ of degrees $k>0,w$, let $h=\deg J(U,V)$ and reduce $w/k=a_0/B_0$. If a polynomial $\Phi$ has degree $m\ge1$ in $V$ and leading coefficient of degree $D$ in $U$, then

$$
\deg\Phi(U,V)\ge Dk+mw-\lfloor m/B_0\rfloor(k+w-h-2).
\qquad\text{(400)}
$$

At a general point of input infinity take $x=1/w_0,\ y=\zeta/w_0$ and $U=T^{-k}$ with $T=w_0$ times a unit. The equality of two-forms shows the first coefficient of $V$ depending on $\zeta$ is at exponent $k-h-2$, so $k+w-h-2\ge0$. Compare each Puiseux root of $\Phi$ over $1/U$ with $V$. Its coefficients are constants, so contact order is at most $k-h-2$. To exceed $-w$ its leading term must agree. A term of exponent $a_0/B_0$ in $U$ has $B_0$ conjugates counting each with the same multiplicity. At most $\lfloor m/B_0\rfloor$ roots can agree. Taking the product gives (400), including repeated roots. If no initial terms agree, the loss is zero.

### Lowering the degree of the first coordinate

Suppose $H$ nonconstant. Put $k=\deg u,\ h_0=\deg H$. Subtract multiples of $u^i$ from $\xi$ by (396) whenever $w=\deg\xi=ik$ with $i\ge0$ and the leading term can be canceled.

To see this ends with $w<0$, expand

$$
G=\sum_{i\le t_0+1}g_i(S)\xi^i,\qquad
g_{t_0+1}\ne0,\qquad A(S)^{t_0}\mid g_{t_0+1}.
\qquad\text{(401)}
$$

Here $t_0\ge0$ since $G$ has a pole along $H=0$ where $S$ is regular and $X$ vanishes. Divisibility follows from $XG$ in (398). For $m=\deg_\xi G,\ D=\deg_u[\xi^m]G$,

$$
m\ge(2f+1)t_0+1,\qquad m\le2D+t_0+1,\qquad D\ge f t_0 .
$$

Indeed $m=\max(2\deg g_i+i)$, since at a tie the corresponding powers of $u$ differ. Hence $m\le4D$ for $D>0$, and $m=1$ for $D=0$.

If the procedure stops at $w\ge0$ with $w/k$ integral, no initial term in (400) can agree, so $\deg G(u,\xi)\ge0$, contradicting $HG=1$. Otherwise $B_0\ge2,\ a_0\ge1$. For $m=1$ there is again no agreement. For $D>0$ use (400) with Jacobian degree $h_0$ to obtain

$$
\frac{\deg G(u,\xi)}k
\ge D+m\left(\frac{a_0}{B_0}(1-1/B_0)-1/B_0\right)
\ge D-m/B_0^2\ge0 .
$$

Thus $\deg\xi=-a<0$.

### Choosing the second shear

Write $h=\deg b=h_0-a>0$. The Jacobian inequality $k-a\ge h_0+2$ gives

$$
n=\deg S=k-2a\ge h+2,\qquad R=\deg Z=fn-a>0,
\qquad\text{(402)}
$$

where $Z$ is nonconstant by (398). Reduce $n/R=A_1/B_1$. Over all monomials $u^i\xi^j$ in $G$ put $L=1+\max(2i-j)$ and take $s_\ast$ to be the greatest $i$ attaining the maximum. Then $L\ge1$ by $\xi\nmid G$, and $2s_\ast\ge L-1$. The highest power of $X$ in $XG$ is $L$ and its coefficient has $S$-degree $s_\ast$, by inserting $u=CX+SX^2$. Thus

$$
F_0(S,Z)=Z^L XG=Z^L/b\in\mathbb C[S,Z],\quad
D_\ast=\deg_S F_0\ge fL+s_\ast .
\qquad\text{(403)}
$$

Indeed, evaluation at $Z=0$ gives the top coefficient times $A(S)^L$.

For $B_1\ge2$ use (400) on $(Z,S)$ with Jacobian degree $h+R$. Even omitting the leading coefficient contribution,

$$
LR>LR-h\ge D_\ast n-\lfloor D_\ast/B_1\rfloor(n-h-2).
$$

Hence

$$
LB_1>A_1(D_\ast-\lfloor D_\ast/B_1\rfloor)
\ge A_1(fL+s_\ast)(1-1/B_1).
\qquad\text{(404)}
$$

By (402), $e_\ast=fA_1-B_1$ is a positive integer. Now $e_\ast(B_1-1)<B_1$, so $e_\ast=1$ and $s_\ast A_1(B_1-1)<L\le2s_\ast+1$. For $s_\ast=0$ we have $L=1$. Substituting the lower bound $D_\ast=f$ in the middle expression contradicts the strict inequality both when $A_1\ge2$ (then $B_1>f$) and when $A_1=1$ (then $f=B_1+1$).

For $s_\ast\ge1$, $A_1(B_1-1)\le2$. Coprimality gives $A_1=1$ and $B_1=2,3$. For $B_1=3,f=4$, $\lfloor(4L+s_\ast)/3\rfloor\le L+s_\ast$ contradicts (404) even at $D_\ast=4L+s_\ast$. Thus only $B_1=2,f=3$ remains, with $R=2n,\ a=n,\ k=3n$. Now $L>s_\ast$ and $L\ge3$, since $L=2$ would force $s_\ast=1,\ D_\ast\ge7$, impossible in (404).

For $B_1=1$, $S$ must start with a multiple of $Z^{A_1}$, meaning their leading forms agree up to scale. Otherwise there is no contact gain and $LR-h\ge D_\ast n$, impossible. Choose this monomial in (397) to make $\tilde n=\deg\tilde S<n$. Thus $\deg\tilde X=f\tilde n-R<a$ and

$$
\deg\tilde u\le\max(\deg\tilde X,\tilde n+2\deg\tilde X)\lt n+2a=k .
$$

The new generators remain algebraically independent. Repeating lowers a positive integer. To complete the descent it remains to handle the exceptional ratio.

### The exceptional ratio

Suppose $f=3,\ R=2n$ in the preceding situation. Write $\Phi=F_0$. By (403)–(404),

$$
\begin{aligned}
D_\ast&\ge(7L-1)/2,\qquad L\ge3,\\
2Ln-h&\ge D_\ast n-\lfloor D_\ast/2\rfloor(n-h-2)\ge D_\ast(n+h+2)/2 .
\end{aligned}
\qquad\text{(451)}
$$

It follows that

$$
h/n<(4L-D_\ast)/(D_\ast+2)\le(L+1)/(7L+3)\le1/6 .
\qquad\text{(452)}
$$

Let $D'$ be the $(1,2)$-weighted degree of $\Phi$. Since $D'\ge D_\ast>2L$, its top part vanishes on the leading forms of $S,Z$. Their ratio $Z_{\rm top}/S_{\rm top}^2$ satisfies a polynomial over $\mathbb C$, so equals some $c_0\ne0$. Put

$$
W=Z-c_0 S^2,\quad w=\deg W<2n,\quad
\Delta=H-c_0^{-1}bS .
$$

Since $J(S,W)=jbZ$, $w\ge n+h+2$. In

$$
XW=A(S)-S^3-c_0S^2\Delta/b
$$

the left side has degree $n+w>2n$ and the first difference has degree at most $2n$. Thus $\deg\Delta=h+e$ with $e=w-n>0$. Now $HZ=b A(S)$ and coprimality give $H\mid A(S)$. Reduce $bS$ modulo $H$ to get

$$
H\mid b^3 A(-c_0\Delta/b),\qquad n+h\le3(h+e),\qquad e\ge(n-2h)/3 .
\qquad\text{(453)}
$$

The dividend has leading term from $(-c_0\Delta)^3$, so is nonzero.

Let $B_0$ be the reduced denominator of $\rho=w/n\in(1,2)$. Set $\Psi(s,z')=\Phi(s,z'+c_0s^2)$. Its $(1,2)$-degree is still $D'$ by invertibility on weighted leading forms, so its $(1,\rho)$-degree $E'$ is at least $D'\rho/2$. Apply [Kuroda, Theorem 2.1 and Lemma 3.1(ii)](#kuroda) to $S,W$ with input weights $(1,1)$. The degrees of $dS$ and $dS\wedge dW$ are $n,2n+h+2$. In the initial part of $\Psi$, the exponents of $z'$ are congruent modulo $B_0$. After inserting the leading form of $S$, the leading form of $W$ as a root has the same multiplicity as all its $B_0$-th root of unity multiples. Thus its multiplicity is at most $E'/(\rho B_0)$. The inequality gives

$$
\begin{aligned}
2Ln-h&=\deg\Psi(S,W)\ge E'n-\frac{E'}{\rho B_0}(w-n-h-2)\\
&\ge\frac{D'}2\left(w-\frac{e-h-2}{B_0}\right).
\end{aligned}
\qquad\text{(454)}
$$

If $B_0=2$, then $w=3n/2$ and the parentheses exceed $5n/4$. If $B_0\ge3$, they are at least $n+(2e+h+2)/3>(11n-h)/9>65n/54$ by (452)–(453). Both bounds exceed $4Ln/D'\le8Ln/(7L-1)\le6n/5$. This contradicts (454) and proves the descent.

One further consequence is

$$
(C,A(0))\ne(0,0).
\qquad\text{(450)}
$$

Otherwise both vanish at every stage. On $u=0,\ \xi\ne0$ we have $S=Z=0$, so $z,q$ restrict to polynomials in both $\xi$ and $1/\xi$. Both are constant there, forcing $u\mid G$, impossible at the last stage.

## The initial direction in the model plane

**Corollary 158.** Under (389) the first reduction (396) only needs $\xi=v-ru-c$ with $r^2\ne1$. The top form of $G$ is proportional to

$$
u^{ft}(v-ru)^{(2f+1)t+1}.
\qquad\text{(405)}
$$

Each irreducible factor other than $u$ gives a curve on whose completed normalization $q$ has just one pole, with $v/u\to r$. Compare [Chau's result](../curves/boundary.md#chau04) about components of the nonproperness set in the **target**. The curves here are critical components in the intermediate model.

Take all factors $G_i$ with multiplicities. Write $X^{\mu_i}G_i=g_i(S)+O(X)$ with $g_i\ne0,\ e_i=\deg g_i$ in (391). By (394),

$$
\sum\mu_i=t+1,\qquad \prod g_i=c_1 A_0^t,\qquad \sum e_i=ft .
$$

For $K_i=\deg_{u,v}G_i$ we have $K_i\ge3e_i+\mu_i$ since a contribution to $S^e X^{-\mu}$ from $u^\ell v^j$ requires $\ell\ge e,\ j=\ell+e+\mu$. Summing forces equality for each $i$ and the presence of $u^{e_i}v^{2e_i+\mu_i}$. Every term $X^{-\mu}S^e$ satisfies $\mu\le\mu_i,\ 3e+\mu\le K_i$, so $2e+\mu\le2e_i+\mu_i$. This also bounds the $v$-degree. If $\deg_{x,y}v>k=\deg_{x,y}u$, the displayed monomial uniquely attains the maximal degree after substitution in each factor, impossible since $HG=1$. Therefore (396) can achieve negative degree using only a linear polynomial. Also $h_0=\deg H<k$ by the Jacobian inequality.

Let $e_{i\alpha}=\mathop{\mathrm{ord}}\nolimits _ \alpha g_i$. Along $T_\alpha$ the order of $X^{\mu_i}G_i$ is at most $e_{i\alpha}$ by restriction to $s=0$ in (393). The orders sum to $tm_\alpha=\sum_i e_{i\alpha}$, so each is exact. Write $F_\alpha$ for the reduced product of input primes over $T_\alpha$. Up to nonzero constants, comparison at every input prime gives

$$
H=\prod_\alpha F_\alpha^{m_\alpha},\qquad
G_i(u,v)=H^{-\mu_i}\prod_\alpha F_\alpha^{e_{i\alpha}}.
\qquad\text{(406)}
$$

If $G_i$ is not proportional to $u$, substitution $u=0,\ S=-Cv$ gives a nonzero polynomial in $v$. Since $\mu+e\le\mu_i+e_i$ for every term above, this implies $\mu_i+e_i\ge0$, hence $e_i-\mu_i\le K_i$. Formula (406) now bounds the input degree of $G_i$ by $(e_i-\mu_i)h_0<K_i k$. Thus its leading form vanishes in direction $v=ru$.

The leading coefficient of $v^{(2f+1)t+1}$ in $G$ is proportional to $u^{ft}$ by equality in the two exponent bounds. At the directions $v/u=\pm1$ the leading form is nonzero because of the order $d+1$ poles from (392). Every finite direction of $v/u$ on a factor therefore gives a pole of $q$. There is at most one such pole by the [boundary tree argument](contact.md#how-the-hypotheses-arise) applied separately to each factor. Indeed $H$ has a pole at the generic point of that curve and $z,q$ are regular there, so the input boundary component dominating it meets the connected pullback of output infinity in at most one point. This proves (405) and the pole assertion.

## A change in reverse

Take the cubic in (390), let $\xi=v-ru-c$, and form $S,Z,\tilde S$ as in (395), (397) with $P_0$ nonconstant. **Proposition 159** sets

$$
G=\frac{A(\tilde S)}{A(S)},\qquad t=f\deg P_0-1 .
\qquad\text{(407)}
$$

This is a polynomial of degree $(3f+1)t+1$, since $Z\mid P_0(Z)$, $\deg S=3$ and $\deg Z=3f+1$. Use $\tilde u,\tilde\xi$ as independent inputs. Then $Q=q(u,v)$ is polynomial. A polynomial $z$ with $J_{u,v}(z,q)=G$ would give a counterexample.

Indeed $q=S+Cc+O(X)$ is polynomial in $X,S$. Also $XG=\tilde X$ belongs to the surface ring. Expand at fixed $q$ using $S=q-Cc+O(X)$ with coefficients polynomial in $q$. The equation becomes

$$
X(\partial_X z)_q=\tilde X/(\partial_S q)_X .
$$

The coefficients of $X^{-i}$ on the right for $i>0$ are divisible by $A(q-Cc)^i$. To see this substitute $X=wA(q-Cc)$, giving $Z=w^{-1}+O(1)$ and $(\partial_S q) _ X=1+O(X)$ with polynomial coefficients. Division by $-i$ gives the same divisibility for $z$. Substituting back $X=w'A(S)$ and using $A(q-Cc)=A(S)(1+O(w'))$ gives the surface ring test for $z$. The regularity argument for (397) now gives two input polynomials and $J _ {\tilde u,\tilde\xi}(z,q)=XG/\tilde X=1$. A general cubic fiber is smooth at its three points at infinity and in the affine plane since the critical locus has only finitely many values. Its completed genus is one and the change is birational. Hence $Q$ cannot be a coordinate.

This is a sufficient construction **conditional on solving the equation**. [Q0042](../../cases/Q0042.md), [Corollary 166](endpoints.md#the-uniform-obstruction) excludes its polynomial solutions. A multiple pole alone is easy to produce. For instance take $C\ne0$, $\xi=x^{-f}$ and $u=Cx^f+(\alpha-Cc)x^{2f}+x^{2f+1}y$. Then $J_{x,y}(u,v)=f x^f$ and $Q-\alpha\equiv xy\bmod x^f$. But $J_{u,v}(z,q)=\xi$ is impossible by successively subtracting powers of $q$ as in the [homogeneous cancellation argument](weights.md#removing-the-zero-root).

## Sources

### KLFlow

Frank Kutzschebauch and Matthias Leuenberger. [Lie algebra generated by locally nilpotent derivations on Danielewski surfaces](https://arxiv.org/abs/1311.1075v2). Preprint, v2 (2014), §2, pp. 3–5, especially Definition 2.3 and the displayed flows on p. 4.

### KalGa

Shulim Kaliman. [Proper Gₐ-actions on ℂ⁴ preserving a coordinate](https://arxiv.org/abs/1506.06082v3). Preprint, v3 (2016), Proposition 3.10, p. 10, and the proof immediately following it.

### Kuroda

Shigeru Kuroda. [A generalization of the Shestakov-Umirbaev inequality](https://arxiv.org/abs/0707.1361v1). Preprint, v1 (2007), Theorem 2.1, (2.7) on p. 3, and Lemma 3.1(ii), pp. 4–5.
