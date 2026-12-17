# A final coefficient test for three poles

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

After the [homogeneous test](common.md#what-survives-the-homogeneous-test) the difficulty is a nonhomogeneous cubic, with a correction to its prescribed Jacobian already at weight four. There is an advantage to knowing how the determinant arises. **Composition predicts the next terms of the correction.** Two linear functionals at weights six and ten now prescribe incompatible residues. This completes the exclusion of [(389)](descent.md#three-poles-and-multiple-roots) and also rules out a mate for a construction in which all critical points can be removed.

## Three comparisons with the literature

* **Orders under composition.** [Leuenberger and Regeta, Proposition 6 and Lemma 12](../finite-maps/surfaces.md#lrorders) track a generating two-form and extremal Laurent exponents under automorphisms on a Danielewski surface. The degree assumption of Lemma 12 is at least three. Here the defining polynomial is quadratic and we need to pass between a surface and a plane.
* **Products over roots.** [Matsumura, §1](#matsudisc) recalls Schur's formula for the resultant of successive terms of a three-term recurrence. For monic orthogonal polynomials $p_n$, [Ismail, Jang, Kim and Stanton, Definition 4.2 and Theorem 4.3](#linkedops) use a second sequence $f_n$ of degree $n$ linked by $f_n=C_n(x-A_n)p_{n-1}-B_n p_{n-2}$, with scalar coefficients. The product formula gives the resultant of $f_n,p_{n-1}$. Our recurrence comes from a quotient of polynomials. We need a bound at **each** root of one polynomial, followed by two tests at that very root.
* **One period.** [Gavrilov and Iliev, §3, Proposition 5](#gipetrov) identify a Petrov module with a module of Abelian integrals on a specified family of ovals for their Hamiltonian (1). The Hamiltonian has a quartic term. Here we take coefficients of a two-form at infinity. Only a necessary condition for belonging to the image of the differential is needed.

## Two degree functions

Work over $\mathbb C$. Begin with independent variables $u,\xi$, a monic quadratic $A$ and a constant $C$. Put $S=u\xi^2-C\xi,\ X=1/\xi,\ Z=\xi A(S)$. The sequence below also makes sense in the absence of a Keller pair.

At stage $i=1,\ldots,s$ use a nonzero polynomial $P_i$ with $P_i(0)=0,\ N_i=\deg P_i$. The unindexed letters on the right always mean the current data.

$$
\begin{aligned}
S_i&=S-P_i(Z),\quad X_i=A(S_i)/Z,\quad C_i=C+P_i'(0)A(0),\\
u_i&=C_i X_i+S_i X_i^2,\quad \eta_i=1/X_i,\qquad A_i=A .
\end{aligned}
\qquad\text{(470)}
$$

For $i<s$ take a nonzero polynomial $p_i$ with $k_i=\deg p_i\ge0$. The next $u,\xi,A(T),C$ are

$$
u_i,\quad w_i=\eta_i-p_i(u_i),\quad A_i(T+C_i p_i(0)),\quad C_i .
\qquad\text{(471)}
$$

Recompute $S,X,Z$ each time. For $U=u_s,\ V=\eta_s$, the [two-form identity (398)](descent.md#poles-in-the-two-charts) gives

$$
G_\ast=J_{u,\xi}(U,V)=\prod_{i=1}^s D_i,\qquad D_i=X_i/X ,
\qquad\text{(472)}
$$

with $X$ taken immediately before stage $i$.

**[Q0045](../../cases/Q0045.md), Lemma 177.** First hold the original $S$ fixed and measure pole order at $Z=\infty$, using negative orders for zeros. The leading term of $XG_\ast$ is a nonzero constant multiple of $Z^{t_1}$, where we compute backwards by

$$
\begin{aligned}
J_s&=0,\qquad t_i=2N_i-1+(5N_i-2)J_i,\\
J_{i-1}&=k_{i-1}+(2+5k_{i-1})t_i\quad(2\le i\le s).
\end{aligned}
\qquad\text{(473)}
$$

The initial orders of $S_1,X_1,u_1$ are $N_1,2N_1-1,5N_1-2$. If $u_i$ has positive order and $\eta_i$ negative, the leading term of $w_i$ is proportional to that of $u_i^{k_i}$, even at $k_i=0$. The next $S,Z$ have orders $1+2k_i,2+5k_i$ times the order of $u_i$. Hence the leading term in $S_{i+1}$ comes from $-P_{i+1}(Z)$. The new orders of $X_{i+1},u_{i+1}$ are $2N_{i+1}-1,5N_{i+1}-2$ times that of the new $Z$. All leading coefficients remain constant. Substitute in $XG_\ast=X_1\prod_{i=2}^s(w_{i-1}X_i)$ to get (473).

### Total degree on the initial plane

Assume $P_1(Z)=\ell Z,\ \ell\ne0$. Now use total degree in the original $u,\xi$, subtracting denominator degree for rational functions. Then

$$
\begin{aligned}
\deg S_1&=\deg X_1=7,\qquad \deg u_1=21,\quad\deg\eta_1=-7,\\
t&=t_1=1+3J_1,\qquad m=5t+1 .
\end{aligned}
\qquad\text{(474)}
$$

For $s\ge2$, with $b_\ast\ne0$,

$$
G_\ast=b_\ast\xi X_1 u_1^{2t_2}w_1^{5t_2+1}(1+E_\ast),\qquad \deg E_\ast\le-21 .
\qquad\text{(475)}
$$

Keep $w_1$ intact. Replacing $S,Z$ just before stage two by $u_1w_1^2,u_1^2w_1^5$ gives relative errors of degree at most $-21$. The gap between the degrees of $Z^{N_2}$ and $S$ is at least 21. Thereafter $\deg u_i,\deg X_i\ge21$ for $i\ge2$. Each replacement by a leading term in the proof of (473) has at least this gap. Thus $X_2\prod_{i=3}^s D_i$ may be replaced by a nonzero constant times the power $Z^{t_2}$ on the second input, giving (475).

Suppose $k_1\ge1$ and the initial $A(S)=S^2+a$. We can also replace $w_1$ by a multiple of $u_1^{k_1}$ at the same precision. The missing linear term in $A$ gives $X_1=(S_1^2/Z)(1+a/S_1^2)$, and $C_1X_1/(S_1 X_1^2)$ has degree at most $-14$. Therefore

$$
\begin{aligned}
G_\ast&=b_1\thinspace\xi X_1 u_1^{J_1}(1+E_1),&\quad \deg E_1&\le-21,\\
&=b_2\thinspace\xi Z^t\left(1-\frac{S}{\ell Z}\right)^{m/3}(1+E_2),
& \deg E_2&\le-14 .
\end{aligned}
\qquad\text{(476)}
$$

Here $b_1,b_2\ne0$. Substitute $S_1=-\ell Z+S$ in $S_1^{5J_1+2}/Z^{2J_1+1}$ and use $5J_1+2=m/3$. For $s=1$ both lines hold with $J_1=0$.

## Why a putative counterexample forces this shape

**Theorem 178.** Assume [(389)](descent.md#three-poles-and-multiple-roots), so [Corollary 175](common.md#what-survives-the-homogeneous-test) applies. In the coordinates of [(408)](leading.md#two-sources-of-the-gap) take

$$
q=uv^2-Cv-u^3-2\lambda u^2-Bu,\qquad
\xi=v-ru-c,\qquad G=J_{u,v}(z,q).
$$

Then $G$ is proportional to (472) with $P_1(Z)=\ell Z,\ s\ge2,\ k_1\ge1$, and

$$
\begin{aligned}
t&=1+3J_1,\quad J_1=k_1+(2+5k_1)t_2,\quad m=5t+1,\quad 3\mid m,\\
\lambda&=c=0,\qquad BC\ne0,\quad A(S)=S^2+a,\\
\nu(r)&>2/3,\qquad \nu(C/B)=-1/2 .
\end{aligned}
\qquad\text{(477)}
$$

The valuations are at any place above three of the field generated by $r,C/B$, normalized by $\nu(3)=1$.

Follow [degree descent](descent.md#choosing-the-second-shear) until $H$ becomes constant. The original input degree ratio $\deg_{x,y} S/\deg_{x,y} Z=1$ gives the linear first operation. The resulting $\deg_{x,y}S_1$ is strictly less than $\deg_{x,y}Z$. If $\deg_{x,y}\eta_1<0$, the positive integer ratio condition at the next reduction would fail. Hence this first operation stands alone. Later, combine consecutive operations of type (470) by adding their polynomials. The powers subtracted strictly decrease in the reduction, so the sum is nonzero. Likewise combine consecutive shifts of type (471). At the end $J_{U,V}(z,q)=1/H_{\rm end}$ is a nonzero constant. The chain rule gives the proportionality.

At fixed $S$, the leading exponent of $XG$ in $Z$ is $t$ by [(409)](leading.md#two-sources-of-the-gap). This gives (474) by the lemma. Thus $t\equiv1\bmod3$ and $3\mid m$. Now [Theorem 161](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) forces $\lambda=c=0$. Since $\sigma=1$, the first correction has $\kappa\ne0$. [Proposition 163 and (423)–(424)](leading.md#what-a-nonzero-correction-would-require) give the claims on $B,C$ and both valuations, and $m>6$. This excludes $s=1$. Weight three has no contribution from $B,C,\kappa$, so [the last step of Theorem 170](common.md#the-first-term-of-opposite-parity) kills the linear coefficient of $A$.

It remains to exclude a constant first shift $p_1=a'\ne0$. Under simultaneous sign reversal of $u,v$ the quantities $q,\xi,S,Z,S_1,X_1,u_1,\eta_1$ are odd and $D_1=\xi X_1$ is even. Expand (475) to obtain, with $b_3\ne0$,

$$
G=b_3 D_1 u_1^{2t_2}\left(1-\frac{5t_2+1}{a'}\eta_1+E_3\right),
\qquad \deg E_3\le-14 .
$$

Since $D_1\eta_1=\xi$ and $u_1$ starts as $-\ell^5 Z^3$, the leading form of the odd part is proportional to $u^{12t_2}(v-ru)^{30t_2+1}$. It comes from the even part of $z$. If the leading Jacobian cancels, subtract a multiple of an even power of $q$ as in the [homogeneous argument](descent.md#a-change-in-reverse), and iterate. The monomial must therefore be in the image for $q_3=u(v^2-u^2)$. But $k=14t_2$ is integral and $30t_2+1\ge2k+1$, so $[(Y-r)^{30t_2+1}]\ne0$ by [(361)](weights.md#one-or-two-linear-conditions). This proves $k_1\ge1$ and gives (476).

## A construction with the same first conditions

For the second application take two stages, $P_1=\ell Z,\ \ell\ne0$, with $p=p_1$ and $P_2$ nonzero odd polynomials. We do not assume [(389)](descent.md#three-poles-and-multiple-roots). Specify

$$
\begin{aligned}
q&=uv^2-Cv-u^3-Bu,\qquad (B,C)\ne(0,0),\quad \xi=v-ru,\quad r^2\ne1,\\
A(S)&=S^2+a,\quad a\ne0,\qquad T=u_1 w_1^2-C_1 w_1,\\
Y_1&=w_1 A(T),\qquad S_2=T-P_2(Y_1).
\end{aligned}
\qquad\text{(478)}
$$

Use inverse changes to form $Q(U,V)=q(u,v)$.

**Proposition 179.**

1. For any fixed $r,B,C,a$ as above and any prescribed odd $k_1,N_2\ge7$, one can choose $p,P_2$ of those degrees and $\ell$ such that $Q$ is a polynomial with no critical point.
2. Keeping the degrees fixed but choosing $r\ne0,B,C$, one can also satisfy the tests at weights zero through three for $J(z,q)=G_\ast$.
3. For all the data in (478), a polynomial $P$ with $J_{U,V}(P,Q)=1$ would give a polynomial solution of $J_{u,v}(z,q)=G_\ast$. Conversely a solution $z\in\mathbb C[u,\xi]\cap\mathbb C[X,S,Z]$ would give a counterexample to JC(2).

### Where to send the critical points

The cubic is regular on the plane and the smooth surface $XZ=A(S)$. Indeed

$$
q=S+2r(C+SX)^2X-(B+rC)u+(r^2-1)u^3,\qquad u=C X+SX^2 .
\qquad\text{(479)}
$$

Each (470) is an isomorphism on the surface and a local isomorphism along the line where the second plane coordinate is zero, by [the chart computation](descent.md#poles-in-the-two-charts). The shift is a plane automorphism. Near $X'=1/w_1=0$ use $u_1=C_1X'+T(X')^2$ and $p(0)=0$ to obtain

$$
\begin{aligned}
X_1&=X'/(1+X'p(u_1)),\qquad S_1=T+O(X'),\\
Z&=(1+X'p(u_1))\left(Y_1+\frac{A(S_1)-A(T)}{X'}\right).
\end{aligned}
$$

The inverse uses $-p$. Thus regularity in both charts persists throughout, giving a polynomial $Q$.

On the original plane the critical points satisfy $2uv=C,\ v^2=3u^2+B$. There are at most four distinct points, all nonzero and paired by sign reversal. In the surface chart $X\ne0$ use the corresponding plane points. At $X=0,\ S=\beta$ with $\beta^2=-a$ use local coordinates $X,Z$. Then $2\beta\thinspace dS=Z\thinspace dX$ at the point, and

$$
dq=\left(\frac{Z}{2\beta}+C(rC-B)\right)dX .
$$

This adds one pair at $Z=-2\beta C(rC-B)$.

Choose $\ell$ small and nonzero so that every point is in the first new plane and all their $u_1$ are nonzero and distinct. To see this use

$$
X_1=X-2\ell S+\ell^2 Z,\qquad
u_1=(C+\ell a)X_1+(S-\ell Z)X_1^2 .
$$

* The original points with $u\ne0$ have distinct nonzero $u_1=u$ at $\ell=0$, including the points on $\xi=0$ by the local isomorphism.
* At the added pair, $X_1=-2\ell\beta+\ell^2 Z$. For $C\ne0$ use $u_1=-2\ell C\beta+O(\ell^2)$. For $C=0$ we have $Z=0,\ u_1=-6\ell^2 a\beta$.
* Original points with $u=0$ require $C=0,\ v^2=B\ne0$. Here $X_1=X+\ell^2 Z$ and $u_1=-\ell^3 Z^2 X_1$.

In particular no critical point is left on $X_1=0$. At one representative of each pair choose $w_1\ne0$ so that $Y_1$ is nonzero and distinct up to sign across pairs. The dependence on $w_1$ is nonconstant since $u_1\ne0$. Prescribe opposite values at the other points. Interpolate $p(u_1)=\eta_1-w_1$ by $p(L)=Lh(L^2)$ on at most three distinct squares. At each representative prescribe $P_2(Y_1)=T-\beta$ for one of the roots and use $-\beta$ at its opposite. The same interpolation works, and adding a suitable multiple of the vanishing polynomial in the square gives each exact prescribed degree. All critical points are now at $X_2=A(S_2)/Y_1=0$, outside the chart $V\ne0$. The local isomorphism at $w_1=0$ gives none at $V=0$ either.

### Testing the determinant in both directions

We have $D_1=1-2\ell\xi S+\ell^2\xi Z$, a polynomial equal to one on $\xi=0$. Also $X_1=D_1/\xi$, $u_1$ is polynomial by regularity along $\xi=0$ and $u_1\eta_1=C_1+S_1X_1$ is polynomial since $\xi\mid S_1$. Set $K'=\xi-D_1p(u_1)$. Then

$$
w_1=K'/D_1,\qquad T=S_1-2u_1\eta_1 p(u_1)+u_1p(u_1)^2+C_1p(u_1).
$$

Modulo $D_1$ the element $\xi$ is a unit, $u_1\equiv0$ and $T\equiv S_1$. Hence $D_1\mid A(T)$ and $Y_1$ is polynomial. Taylor expansion gives $D_2\in1+w_1\mathbb C[T,Y_1]$, so $G_\ast=D_1D_2$ is polynomial. Since $V=K'/G_\ast$ the only possible poles of $U$ lie on $K'=0$. There $D_1$ is a unit and we have the local isomorphism along $w_1=0$.

Given a mate, $z=P(U,V)$ is therefore rational with poles only on $G_\ast=0$. As in the [preceding construction](common.md#pulling-back-a-putative-mate), each pole divisor must divide some $q-\alpha$. The leading forms $u^{2t}(v-ru)^m$ up to scale and $u(v^2-u^2)$ have only $u$ in common, with multiplicity one in the latter. A pole factor must be $u-u_0$, which forces $u_0=C=0$. But all changes are local isomorphisms at the origin and preserve it by oddness, so $G_\ast(0,0)\ne0$. Thus $z$ is polynomial. Conversely a solution regular in both charts remains polynomial on the last plane and (472) gives a mate. The cubic has finitely many affine critical points and three simple points at infinity. The general projective model therefore has genus one, unchanged by birationality as for [Proposition 171](common.md#removing-the-critical-point). This rules out invertibility.

To pass the first tests fix the degrees first. We have $t\equiv1\bmod3$ and $\Pi_{m,7t/3}$ has simple roots away from $\pm1$. Choose a nonzero root $r$ and a nonzero pair $(B,C)$ satisfying the single homogeneous linear condition [(424)](leading.md#what-a-nonzero-correction-would-require), then interpolate as above. Since $S/Z$ has degree $-4$ in (476), only $\xi^{t+1}A(S)^t$ matters after normalization through weight three. At zero and two the quotients are one-dimensional and both conditions hold by construction. Weights one and three vanish identically. This proves the proposition. The construction has yet to pass weight four.

## The obstruction through weight ten

**[Q0046](../../cases/Q0046.md), Theorem 180.** Let $t>1$ be odd with $t\equiv1\bmod3$, and $B,C,a_0,r,h_0\in\mathbb C$ with $h_0\ne0,\ r^2\ne1$. Use

$$
\begin{aligned}
q&=uv^2-Cv-u^3-Bu,\qquad \xi=v-ru,\qquad S=u\xi^2-C\xi,\\
m&=5t+1,\quad d=7t,\quad K=d+1,\qquad k_w=(d-w)/3 .
\end{aligned}
\qquad\text{(480)}
$$

Here $6\mid m$. If $G$ is polynomial and

$$
\deg\left(G-\xi^{t+1}(S^2+a_0)^t
\left(1-\frac{h_0 S}{\xi(S^2+a_0)}\right)^{m/3}\right)\le K-11 ,
\qquad\text{(481)}
$$

there is no polynomial solution of $J_{u,v}(z,q)=G$.

**Corollary 181.** No intermediate field satisfies [(389)](descent.md#three-poles-and-multiple-roots), and no $Q$ from (478) has a polynomial mate.

For the first claim use [Theorem 150](weights.md#what-follows-from-each-theorem) for $f=1$ and Theorem 178 for $f\ge2$. For the second use Proposition 179(3). Both remaining cases give (476) with $s\ge2,\ k_1\ge1$. In (473) all $t_i$ are odd. The last is $2N_s-1$ and odd $t_i$ gives even $J_{i-1}$ and odd $t_{i-1}$. Thus $t=1+3J_1>1$ has the required parity and residue. Set $h_0=1/\ell$. After scaling, the relative error of degree at most $-14$ suffices for (481). Theorem 180 will give both conclusions.

### Weight zero

Suppose a solution exists. In the [quotient](weights.md#one-or-two-linear-conditions) by $T_k$ write $W=Y-r,\ Q_0=r^2-1$. We use

$$
(n-2k)[W^{n+1}]+2r(n-k)[W^n]+nQ_0[W^{n-1}]=0
\qquad\text{(482)}
$$

with the last term omitted for $n=0$. Each choice of the fraction in parentheses in (481) adds at least four to the weight. The first gives $\kappa u^{2t-1}\xi^{m-3}$, $\kappa=-mh_0/3$. Thus [(416)–(418)](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) apply with $\lambda=c=\alpha_1=0$. In particular

$$
\Pi_{m,k_0}(r)=L_{k_0}(W^m)=0 .
\qquad\text{(483)}
$$

This makes $r$ algebraic and nonzero by evenness of $m$.

**Lemma 182.** Every such root satisfies

$$
1/2<\rho=\nu(r)<5/6
\qquad\text{(484)}
$$

at any place above three with $\nu(3)=1$. To check the [digit argument](weights.md#a-uniform-interval-for-the-roots) in the present degrees, for $l+2i=m$ the coefficient of $r^l$ is

$$
\frac{(-1)^m m!\thinspace3^i}{l!\thinspace2^i i!\prod_{j=1}^i(6j-3-14t)} .
$$

The product consists of units. For $i>0$, $\binom m{2i}(2i-1)!!$ is divisible by three since $3\mid m$ for $i=1$ and the double factorial suffices thereafter. At $\rho\le1/2$ only $i=0$ minimizes the valuation. At $\rho\ge5/6$ minimize $s(l)+s(i)+(2\rho-3/2)l$ with $s$ the ternary digit sum. If $l>0$ is even, take two digit powers $3^j,3^{j+e}$ from it and add half their sum to $i$. For $e=0$ the digit sum decreases. Otherwise the increase is at most $e-1<(1+3^e)/6$. Thus only $l=0$ minimizes. Both unique minima contradict (483).

### Weight four

Here $k_4$ is integral and $m-2\ge2k_4+1$. In the basis $[W^{m-2}],[W^{m-3}]$, the first coefficient in [(418)](leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) gives [(423)](leading.md#what-a-nonzero-correction-would-require), now

$$
\left(5t-\frac{14t+1}{3}r^2\right)B^2-2r(t+1)BC+(r^2+3t)C^2=0 .
\qquad\text{(485)}
$$

For the second coefficient let $M_4$ have values $0,1$ on that basis. For $e=(t+8)/3$ use (482) to get

$$
\begin{aligned}
M_4(W^{m-1})&=-\frac{(m-2)Q_0}{e-1},\\
M_4(W^m)&=-\frac{r(m-1+e)}e M_4(W^{m-1}),\\
\kappa&=\frac{(m-2)Q_0}{8}
\left(r\left(\frac{14t+1}3 B^2-C^2\right)+2(t+1)BC\right).
\end{aligned}
$$

Thus $(B,C)\ne(0,0)$. The three coefficients in (485) have valuations $0,\rho,1$. Hence $BC\ne0$ and $b=B/C$ is algebraic of valuation $1/2$, since a smaller or larger valuation would yield a unique minimum.

Substitute $\sqrt C\thinspace u,\sqrt C\thinspace v$ and divide $q,G,z$ by $C^{3/2},C^{K/2},C^{(K-1)/2}$ respectively with a common square root. This preserves the Jacobian equation. Now $B,C,a_0,h_0$ become $b,1,a=a_0/C^3,h=h_0/C^2$. Using the equation for $\kappa$,

$$
h=-\frac{(m-2)Q_0}{8m}
\left(r\big((14t+1)b^2-3\big)+6(t+1)b\right).
\qquad\text{(486)}
$$

Put

$$
\zeta=r/b,\quad U_0=b^2/3,\quad 0<\nu(\zeta)<1/3,\quad
U_0\equiv1\pmod{\mathfrak m}.
\qquad\text{(487)}
$$

Here $\mathfrak m$ is the maximal ideal of the valuation ring on $\mathbb Q(r,b)$. Indeed after dividing (485) by $3C^2$ the remaining equation in the residue field is $5tU_0+t=0$.

### Two further linear tests

Set $\chi=1/u,\ \Delta=1+b\chi^2+\chi^4/4,\ R=u\Delta^{1/3}$. Take all series roots with constant term one. For this calculation use $Y=(v-1/(2u))/(u\sqrt\Delta)$ and $V_\ast=\sqrt\Delta\thinspace Y-r+\chi^2/2$. Then $q=R^3(Y^2-1)$, $\xi=u V_\ast$ and $S=u^3V_\ast^2(1-\chi^2/V_\ast)$. For $w=0,2,4,6,10$ form

$$
\begin{aligned}
N_w=[\chi^w]\thinspace\Delta^{-k_w-1/2}
\sum_{4i+6l\le w}&\binom{m/3}i(-h)^i\binom{t-i}l a^l\chi^{4i+6l}\\
&{}\cdot V_\ast^{m-3i-4l}(1-\chi^2/V_\ast)^{2t-i-2l}.
\end{aligned}
\qquad\text{(488)}
$$

The indices count choices of the correction in (481) and of $a$ in $S^i(S^2+a)^{t-i}$. All powers can be expanded with nonnegative exponents.

Necessarily $N_w\in T_{k_w}\mathbb C[Y]$. Indeed, as for [Lemma 146](weights.md#passing-to-a-quotient-in-one-variable), compare coefficients at $R^{K+1-w}$ in $dz\wedge dq=G\thinspace du\wedge dv$. On the left apply $-3T_{k_w}$ to the coefficient of $R^{d-w}$ in $z$. On the right put $\varepsilon=1/R,\ P=u/R=\Delta^{-1/3}$ and extract the coefficient of $\varepsilon^w$ in $P^{-1/2}(P-\varepsilon P')R^{-K}G$. The error in (481) starts no earlier than order eleven. A homogeneous form of degree $n$ has leading term $R^n$ times its value at $(1,Y)$, so rational degree also gives the correct order. Change variables in the formal residue using $\varepsilon=P\chi$ and $(P-\varepsilon P')\thinspace d\varepsilon=P^2d\chi$. The remaining factor is $P^{K+1/2-w}=\Delta^{-k_w-1/2}$. Before normalization restore $B,a_0,h_0$, put $C^2\chi^4/4$ in $\Delta$, and use $C/(2u),C\chi^2/2,C\chi^2/V_\ast$ in the three corresponding places.

Write $D=Y^2-1$. Since $T_{k+2}(D^2 f)=D^2 T_k f$, test $D^2 N_6$ in the weight-zero quotient and $D^2 N_{10}$ in the weight-four quotient.

* Take $\Lambda_0$ proportional to $L_{k_0}$ with $\Lambda_0(W^{m-1})=1$. This is possible by (483) and nonvanishing of consecutive values. We have $\Lambda_0(W^m)=0$.
* Take $\Lambda_4(W^{m-2})=1,\ \Lambda_4(W^{m-3})=0$.

Use these pairs and the finite range of recurrence (482) to form expressions in indeterminates $t,r,b,a$ after (486). This computation needs no polynomial identity (483) for indeterminate $r$. With the following nonzero normalizations both expressions must vanish upon specialization.

$$
\begin{aligned}
F_6&=\frac{1620(5t-1)(5t-2)Q_0}{7t(7t-3)}\Lambda_0(D^2 N_6),\\
F_{10}&=-\frac{320\cdot729\thinspace m(5t-2)(5t-3)(5t-4)Q_0}
{7(t+2)(7t-4)(t-1)}\Lambda_4(D^2 N_{10}).
\end{aligned}
\qquad\text{(489)}
$$

The powers range from $m-4$ to $m+4$ for weight six and $m-7$ to $m+4$ for weight ten. The upward denominators $n-2k$ are nonzero by nonintegrality of $2k_0$ and $n\ge m-2$ for $k_4$. The downward ones $nQ_0$ are nonzero as well. In (486) and (489) use $t\ge7$.

### The incompatible residues

**Lemma 183.** Both expressions (489) belong to $\mathbb Z[t,r,b,a]$ and are at most linear in $a$. On setting $t=1+3j,\ r=b\zeta,\ a=b A,\ b^2=3U_0$ we get two integral polynomials in $j,A,\zeta,U_0$ with

$$
\begin{aligned}
F_6/27&\equiv(1+2A)\zeta^3 U_0^2 &&\pmod{(3,\zeta^4)},\\
F_{10}/(243b)&\equiv jU_0+(j+1)(U_0+1)A &&\pmod{(3,\zeta)} .
\end{aligned}
\qquad\text{(490)}
$$

The scalar $A$ here denotes $a/b$. The [finite polynomial calculation](#checking-the-coefficients) follows below.

To conclude, both the constant term and the coefficient of $A$ in the first integral polynomial have valuation exactly $3\nu(\zeta)$. The multiples of three have higher valuation since $3\nu(\zeta)<1$ and $U_0$ is a unit. The coefficient of $A$ is nonzero. Thus $F_6=0$ would force $A\in\mathbb Q(r,b)$ with $\nu(A)=0$. Dividing by $\zeta^3$ and reducing gives $1+2A\equiv0$, hence $A\equiv1$. The residue of the second polynomial would be $j+2(j+1)=2\ne0$. This contradicts $F_{10}=0$ and proves Theorem 180.

The plane enters twice. A pole divisor of a rational primitive is a curve on which $q$ is constant. The comparison of two-forms at infinity then leaves a one-variable operator. The three-variable example in [the scope chapter](../foundations/scope.md#a-genuine-polynomial-collision-in-three-variables) has neither of these reductions in the form used here. The exclusion concerns the specified pole pattern and construction, with no claim that every counterexample would yield [(389)](descent.md#three-poles-and-multiple-roots).

## Checking the coefficients

Run [check_dual.py](../../tools/check_dual.py) as in [the verification instructions](../../CONTRIBUTING.md#optional-symbolic-calculations). The computation uses formal variables throughout.

Take $y=\chi^2,\ L=\sqrt\Delta,\ X_0=r(L-1)+y/2$ so $V_\ast=LW+X_0$. Given $i,l$ in (488), put $n=w/2-2i-3l$. Choose term $s$ from the last binomial and term $g$ from the expansion of the remaining power of $V_\ast$. With $s+g\le n,\ p=3i+4l+s+g$, the contribution to $W^{m-p}$ is

$$
\begin{aligned}
&\binom{m/3}i(-h)^i\binom{t-i}l a^l
\binom{2t-i-2l}s(-1)^s\binom{m-p+g}g\\
&\qquad{}\cdot[y^{n-s}]
\Delta^{((t+2w)/3-p)/2}X_0^g .
\end{aligned}
\qquad\text{(491)}
$$

For $w=6,10$ we have $l\le1$. Expand by

$$
[y^e]\Delta^\alpha=\sum_{k=0}^{\lfloor e/2\rfloor}
\binom{\alpha}{e-k}\binom{e-k}k b^{e-2k}/4^k .
$$

Form $\lambda_p=\Lambda(W^{m-p})$ by (482) and twice apply the simultaneous update $\lambda_p\gets\lambda_{p-2}+2r\lambda_{p-1}+Q_0\lambda_p$ to account for $D^2$. Multiply by (491), sum, scale as in (489), substitute (486) and divide exactly. For each monomial $t^\alpha r^\beta b^\gamma a^\delta$ we have $\beta+\gamma+\delta\equiv e\bmod2$ with $e=0$ for $F_6$ and $e=1$ for $F_{10}$. Dividing by $b^e$ thus gives

$$
(1+3j)^\alpha\zeta^\beta A^\delta(3U_0)^{(\beta+\gamma+\delta-e)/2}.
$$

Collect coefficients, divide by the indicated power of three and reduce as in (490).

| Input | Terms before | Terms after substitution | Divisor after removing $b^e$ | Residues of the constant and linear coefficients |
| --- | ---: | ---: | ---: | --- |
| $F_6$ | 57 | 58 | 27 | $\zeta^3 U_0^2,\ 2\zeta^3 U_0^2$ |
| $F_{10}$ | 197 | 201 | 243 | $jU_0,\ (j+1)(U_0+1)$ |

A second calculation solves $P^4-P+b\varepsilon^2P^2+\varepsilon^4/4=0$ with $P(0)=1$ through order twelve and substitutes directly in the two-form. It compares every coefficient with the first calculation at weights four, six, eight, ten and twelve. Eight and twelve are extra checks. The second calculation also solves the dual recurrence in rational functions before clearing denominators, expands $D^2$ separately and compares both full polynomials in (489). The two paths share (486), normalization and a polynomial arithmetic library. These are exact computations without a formal proof assistant.

## Sources

### MatsuDisc

Hideki Matsumura. [A generalization of formulas for the discriminants of quasi-orthogonal polynomials with applications to hypergeometric polynomials](https://arxiv.org/abs/2303.15934v1). Preprint, v1 (2023), §1, pp. 1–2, in particular Schur's recurrence and product for two successive terms at the top of p. 2.

### LinkedOPS

Mourad E. H. Ismail, Jihyeug Jang, Jang Soo Kim and Dennis Stanton. [Discriminants and resultants of orthogonal polynomials](https://arxiv.org/abs/2611.20962v1). Preprint, v1 (2026), p. 11, Lemma 4.1, Definition 4.2 and Theorem 4.3.

### GIPetrov

Lubomir Gavrilov and Iliya D. Iliev. [Cubic perturbations of elliptic Hamiltonian vector fields of degree three](https://arxiv.org/abs/1406.0208v1). Preprint, v1 (arXiv 2014), (1) on p. 2, family of ovals on p. 3, §3 on pp. 14–15 and Proposition 5 on p. 15.
