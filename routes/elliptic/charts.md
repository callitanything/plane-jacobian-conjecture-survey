# Alternating degree descent on two surfaces

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

For the connected genus-one configuration with degree ratio $2/d$, alternating changes on two surfaces leave only the pole orders $(3t,t,t,t)$ for positive odd $t$. Two equations of surfaces in the same function field allow complementary tests for poles. The argument below keeps the **intersection of the two coordinate rings** fixed, while changing the degree of a generator measured on an input plane. After descent, parity of a degree measured on the **original surface** gives the contradiction.

## What the literature supplies

On a smooth surface $UT=F(W)$ the two-form $dW\wedge dU/U$ extends without zeros. Compare [Dubouloz, Kunyavskiĭ and Regeta, §4.2.1](leading.md#dkr) and [the role of Hypothesis (J)](leading.md). We use the form in the function field, also when $F$ has a repeated root. The problem here is to control denominators under two different changes.

A different use of two equations occurs in [Borisov, Gabber and Vasiu, Example 23.8](../finite-maps/covers.md#bgv). With $(f_i,g_i)\in\Theta_K$ as defined on p. 13, so $f_i$ monic separable, $f_i(0)\ne0$ and $g_i$ monic, their affine complete intersection has equations

$$
xf_1(x)+yg_1(y)z=0,\qquad wf_2(w)+xg_2(y)=0 .
$$

They give an open embedding of the plane and a finite flat projection dropping $w$. Their subsequent construction with finite étale covers on p. 111 assumes positive characteristic and further restrictions on the polynomials. In (568) the two surface rings are compared by passing to their common field over $\mathbb C$. We use the Jacobian of the given plane functions.

There is also a different way of reaching a differential equation. In [Valqui, Guccione and Guccione, Theorem 1.2](#vggabel), the case where the minimum of the degree gcd over counterexamples is 16 is expressed by two polynomial unknowns $A,q_1$ with initial conditions (1.2) and equation (1.3). The authors use an Abel equation of the second kind. The term $4yAA'$ illustrates the nonlinearity. See also [the Laurent systems](../foundations/existence.md). Below, the surface fixes a cubic $D$ and an exponent. The corresponding equation (593) is linear in a single polynomial. Its behavior at zero and infinity suffices.

## The remaining divisor and the separate descent statement

**[Q0051](../../cases/Q0051.md), Theorem 209.** Use [the connected genus-one assumptions (547)](quartic.md#a-restriction-on-all-the-poles) for a plane Keller pair $z,q$ and an intermediate field $\mathbb C(z,q)\subsetneq M\subseteq\mathbb C(x,y)$. Thus $\deg q/\deg z=2/d$ with $d\ge3$ odd and the rotation order is two. On the smooth projective curve of $M/\mathbb C(q)$ we must have

$$
\begin{aligned}
d&=3t,\qquad t\text{ positive and odd},\\
(z)_\infty&=3t\thinspace p_1+t(p_2+p_3+p_4),\qquad [M:\mathbb C(z,q)]=6t .
\end{aligned}
\qquad\text{(567)}
$$

The points are distinct. By [Theorem 202](quartic.md#a-restriction-on-all-the-poles) we need only exclude the other tuple $(d,d,d,t)$ with $d=(2f+1)t$, $f\ge1$.

The following statement is independent of genus. In the input variables $x,y$ write $J=J_{x,y}$ and take algebraically independent rational functions $W,U$. Let $F$ be quadratic, $A$ monic of degree $f\ge1$, and $b$ a constant. Both polynomials may have multiple roots. Assume

$$
\begin{aligned}
UT&=F(W),\quad Y=1/T,\quad S=(W-b)T,\quad Z=T A(S),\\
YZ&=A(S),\qquad R_0=\mathbb C[U,W,T],\quad R_\infty=\mathbb C[Y,S,Z],\\
z,q&\in R_0\cap R_\infty,\qquad J(z,q)=j\in\mathbb C^\times,\\
H&=J(W,U)/(jU),\qquad B=HT,\\
W,U,H,B,S,Z&\in\mathbb C[x,y],\qquad \gcd(H,B)=1 .
\end{aligned}
\qquad\text{(568)}
$$

The letter $Y$ now denotes $1/T$. In particular a pole of $T$ on the input is a zero of $Y$, where the second ring can be used.

**Theorem 210.** These conditions force $f=1$. The following two operations suffice to make $B$ a nonzero constant. Recompute the remaining quantities by (568). Both operations preserve (568), $\mathbb C(W,U)$ and $R_0\cap R_\infty$, leaving $x,y,z,q,F$ unchanged.

For $p\in\mathbb C[t]$ with $p(0)=0$ take

$$
\begin{aligned}
W'&=W-p(U),\qquad U'=U,\quad b'=b,\\
A_{\rm new}(s)&=A\big(s+p'(0)F(b)\big).
\end{aligned}
\qquad\text{(569)}
$$

For $P_0\in\mathbb C[t]$ with $P_0(0)=0$ take

$$
\begin{aligned}
S'&=S-P_0(Z),\qquad Z'=Z,\qquad A_{\rm new}=A,\\
b'&=b+P_0'(0)A(0),\quad Y'=A(S')/Z,\quad W'=b'+Y'S' .
\end{aligned}
\qquad\text{(570)}
$$

In the descent each use of (570) can be chosen to decrease $\deg U$ strictly. Here degree measures total input degree, extended to fractions by subtraction.

## Why the two operations are allowed

Directly from (568) and $W=b+YS$ we have

$$
\begin{aligned}
\frac{dW\wedge dU}{U}&=-\frac{dW\wedge dT}{T}=-dY\wedge dS,\qquad
\frac{dY\wedge dS}{Y}=\frac{dS\wedge dZ}{Z},\\
G=1/H&=U J_{W,U}(z,q)\in R_0,\\
YG=1/B&=-Y J_{Y,S}(z,q)\in R_\infty,\\
J(W,T)&=-jB,\qquad J(S,Z)=-jBZ .
\end{aligned}
\qquad\text{(571)}
$$

The inclusions follow by applying the brackets to pairs of generators, for instance $U J_{W,U}(U,T)=-F'(W)$.

**Lemma 211.** $H$ is nonconstant, and constant $B$ requires $f=1$.

Expand $z=\sum_i z_i(W)U^i$ and similarly $q$. As in [the constant coefficient test (399)](descent.md#poles-in-the-two-charts),

$$
[U^0]G=-\frac{d}{dW}\left(\sum_i i z_i(W)q_{-i}(W)\right).
$$

The sum is divisible by $F$, since the zero index drops out and every negative-power coefficient is divisible by $F$. A multiple of a quadratic cannot have nonzero constant derivative. For $YG$ take the coefficient of $Y^0$ in the second ring. This gives a derivative of a multiple of $A(S)$, with the same consequence for $f\ge2$.

**Lemma 212.** To check preservation, first use $UB=HF(W)$, $HS=(W-b)B$, $HZ=BA(S)$ and coprimality to obtain

$$
H\mid U,\qquad H\mid W-b,\qquad H\mid A(S).
\qquad\text{(572)}
$$

**Change (569).** We have $T'=T+D$ with $D=(F(W-p(U))-F(W))/U\in\mathbb C[U,W]$. The inverse uses $-p$, so the first ring and the field are fixed. Also $H'=H$ and $B'=B+HD$. Since $p(U)T=(p(U)/U)F(W)$,

$$
S'=S-p(U)T+(W'-b)D\equiv S-p'(0)F(b)\pmod H .
$$

Thus $H\mid A_{\rm new}(S')$ and $Z'$ is polynomial on the input.

An element of the old intersection lies in the new $R_0$. Using $W'=b+Y'S'$ and $U=Y'F(W')$ it is Laurent in $Y'$ with polynomial coefficients in $S'$. To belong to the new $R_\infty$, the coefficient of $Y'^{-i}$ must be divisible by $A_{\rm new}(S')^i$ for every $i>0$. Equivalently, substitute $Y'=w A_{\rm new}(S')$ and test the coefficients of $w$. In the inverse formulas,

$$
Y=\frac{Y'}{1-Y'D},\quad
S=S'+p'(0)F(b)+O(Y'),\quad A(S)=A_{\rm new}(S')+O(Y').
$$

The two errors are polynomial multiples of $Y'$ in $Y',S'$. After substitution $Y,S,Z=A(S)/Y$ are Laurent series in $w$ over $\mathbb C[S']$. The old $R_\infty$ expression therefore passes the test.

**Change (570).** Now $Y'=Y+E$ with $E=(A(S-P_0(Z))-A(S))/Z\in\mathbb C[S,Z]$. The inverse uses $-P_0$ and the second ring and field stay fixed. By (571) preservation of $dS\wedge dZ/Z$ gives $B'=B$ and $H'=BY'=H+BE$. These are coprime input polynomials.

For $W'=b'+Y'S'$ and $U'=Y'F(W')$ the only possible input poles lie at $B=0$. At each prime factor $T=B/H$ vanishes. In the local ring at its generic point

$$
\begin{aligned}
S&=(W-b)T,\qquad Z=A(0)T+O(T^2),\\
S'&=(W-b')T+O(T^2),\quad Y'=1/T+O(1),\quad W'=W+O(T).
\end{aligned}
\qquad\text{(573)}
$$

Here $O(T^i)$ denotes divisibility by $T^i$, so repeated factors are included. Hence $U'=U+O(1)$ and both functions are polynomial on the input.

An element of the old intersection is now Laurent in $T'$ over $\mathbb C[W']$ by the new $R_\infty$ expression. Use (573) backwards with formal variable $T'$. Since $S'=(W'-b')T'$ and $Z'=T'A(S')$,

$$
T\in T'\mathbb C[W'][[T']],\quad W=W'+O(T'),\quad U=F(W')/T'+O(1).
$$

In the old $R_0$ expression, each coefficient of $T'^{-i}$ with $i>0$ is therefore divisible by $F(W')^i$, as at least $i$ copies of the polar term are needed. This gives membership in the new $R_0$. Both intersection arguments work for arbitrary elements and both changes are reversible. This proves Lemma 212.

## First lower the degree of W

Assume $B$ is nonconstant and write

$$
k=\deg U>0,\quad w=\deg W\ge h+2,\quad h=\deg H>0,\quad \deg T=2w-k .
\qquad\text{(574)}
$$

Use $J(W,U)=jHU$ for the inequality and Lemma 211 for $h>0$.

**Lemma 213.** Repeating (569) with fixed $U$ makes $B$ constant or gives $\deg T\le0$.

Write

$$
G=\sum_{i\le t_0+1}g_i(S)T^i,\quad g_i\in\mathbb C[S],\quad
g_{t_0+1}\ne0,\quad t_0\ge0,\quad A^{t_0}\mid g_{t_0+1}.
\qquad\text{(575)}
$$

This is a finite sum. A positive power is necessary at $H=0$, where $G$ has a pole, $S$ is regular and $Y$ vanishes. Divisibility follows from $G/T\in R_\infty$.

In $G\in\mathbb C[U,U^{-1},W]$ put $m=\deg_W G$, $D_0=\deg_U[W^m]G$. Put $d_i=\deg g_i$ for nonzero coefficients. Substitution of $T=F(W)/U$ and $S=(W-b)T$ gives each term degree $3d_i+2i$ in $W$, with leading coefficient proportional to $U^{-d_i-i}$. At equal degree these powers are distinct. Hence

$$
m=\max_i(3d_i+2i)\ge(3f+2)t_0+2,\qquad D_0\ge-(m+t_0+1)/3 .
\qquad\text{(576)}
$$

When $m\ge3$ we have $D_0\ge-3m/7$. For $t_0\ge1$ use $(t_0+1)/m\le2/7$, for $t_0=0,m\ge4$ use $1/m\le1/4$, and for $m=3$ use integrality. For $m=2$ we still have $D_0\ge-1$.

If $w/k>1/2$ write $l$ for its reduced denominator. The maximum weight at $k,w$ is at least $D_0k+mw>0$. The leading $W$-exponents agree modulo $l$, so at $U=1$ the multiplicity of a nonzero root is at most $\lfloor m/l\rfloor$. Apply [the derivative bound (504)](single.md#counting-the-roots-available-for-cancellation) to $U,W$ to obtain

$$
-h\ge D_0k+mw-\lfloor m/l\rfloor(w-h-2).
\qquad\text{(577)}
$$

For $l\ge3$, $(w/k)(1-1/l)\ge(1-1/l^2)/2\ge4/9$. For $l=2$ this expression is at least $3/4$. Either contradicts (577) for $m\ge3$. For $m=2$ the floor vanishes when $l\ge3$, and the case $l=2$ is again impossible.

Thus $l=1$ and the top part must cancel. The leading term of $W$ is proportional to that of $U^{w/k}$. Subtract the matching multiple by (569), lowering the positive integer $w$. This proves the lemma.

## Then lower the degree of U

### When T has degree zero

**Lemma 214.** If $B$ is nonconstant and $\deg T=0$, then $f=1$ and a linear $P_0$ in (570) lowers $k$.

Write $G\in R_0$ in $W,T$ as

$$
\begin{aligned}
G&=\sum_{r=0}^D c_r(T)W^r,\quad c_r\in\mathbb C[T,T^{-1}],\quad c_D\ne0,\\
D&=\max_i d_i\ge f t_0 .
\end{aligned}
\qquad\text{(578)}
$$

In (575) with $S=(W-b)T$, terms of the same largest $d_i$ are distinguished by their powers of $T$. The highest exponent in $c_D$ is at most $D+t_0+1$. For $i>0$, the coefficient of $T^{-i}$ in $G$ is divisible by $F(W)^i$, so all exponents are at least $-\lfloor D/2\rfloor$. If $D=0$ then $t_0=0$ and $G$ is a polynomial of degree at most one in $T$. Its constant term must vanish by the coefficient calculation in Lemma 211, making $B=T/G$ constant. Hence $D>0$.

Since $\deg G=-h$, the leading form of $T$ is a nonzero root $\tau$ of $c_D$, say of multiplicity $p$. Put $V=T-\tau$ and $\deg V=-a<0$. As $HV=B-\tau H$ is polynomial and $\deg J(W,V)=\deg B=h$,

$$
a\le h,\qquad w-a\ge h+2,\qquad a\lt w/2 .
\qquad\text{(579)}
$$

The reduced denominator $l$ of $a/w$ is at least three. Now $T^{\lfloor D/2\rfloor}G$ is a polynomial in $W,V$ containing $W^DV^p$. Its terms of highest weight at $w,-a$ have $V$-exponents at most $p$ and congruent modulo $l$. Thus [(504)](single.md#counting-the-roots-available-for-cancellation) gives

$$
-h\ge Dw-pa-\lfloor p/l\rfloor(w-a-h-2).
$$

If $p\le2D+1$ then $\lfloor p/l\rfloor\le D$, so the right side is at least $D(h+2)-(D+1)a\ge 2D-h$, impossible. Hence

$$
2D+2\le p\le \lfloor D/2\rfloor+D+t_0+1 .
\qquad\text{(580)}
$$

Together with $D\ge f t_0$ this forces $f=1$. Take $A(S)=S-\alpha$ and $P_0(Z)=Z/\tau$. Then $Y'=Y-1/\tau$, $S'=\alpha+Y'Z$, $\deg Y'=-a$ and $\deg Z=w$. Thus $\deg S'=w-a$, $\deg W'=w-2a>0$ and $\deg U'=2w-5a<k=2w$. The new $U'$ is a nonconstant polynomial by preservation of (568).

### When T has negative degree

**Lemma 215.** If $B$ is nonconstant and $\deg T<0$, the ratio $\deg S/\deg Z$ is a positive integer, and a monomial of that degree in (570) lowers $k$.

Write $\deg T=-a$, $\beta=\deg B=h-a>0$. By (574),

$$
n=\deg S=w-a\ge\beta+2,\quad r=\deg Z=fn-a>0,\quad k=2n+3a .
\qquad\text{(581)}
$$

Use that $Z$ is nonconstant by (571). Expand $G$ uniquely in $U^iW^j$ with $i,j\ge0$ and $T^l W^j$ with $l>0,j\ge0$ using $UT=F(W)$. After putting $W=b+YS$ and $U=YF(W)$, the pairs consisting of the largest $Y$-exponent and the $S$-degree of its coefficient are respectively

$$
(3i+j,2i+j),\qquad (j-l,j).
$$

They are distinct. Some term of the first kind is necessary. Otherwise $1/B=G/T\in R_0$ would be regular off $H=0$ on the input, contradicting coprimality. It follows that

$$
\begin{aligned}
L&=\deg_Y(YG)\ge1,\\
s_\ast&=\deg_S[Y^L]\big(YG\big)\ge2(L-1)/3,\qquad L\le2s_\ast+1.
\end{aligned}
\qquad\text{(582)}
$$

By (571),

$$
\Phi(S,Z)=Z^L/B\in\mathbb C[S,Z],\qquad
D_\ast=\deg_S\Phi\ge fL+s_\ast .
\qquad\text{(583)}
$$

Indeed negative powers of $Y$ in $YG$ can be rewritten using $Z$, and $\Phi(S,0)$ is $A(S)^L$ times the coefficient in (582).

Write $n/r=c/l$ in lowest terms. If $l\ge2$, apply [(504)](single.md#counting-the-roots-available-for-cancellation) to $Z,S$ with $\deg J(Z,S)=\beta+r$. Leading $S$-exponents agree modulo $l$, so

$$
\begin{aligned}
Lr-\beta&\ge D_\ast n-\lfloor D_\ast/l\rfloor(n-\beta-2),\\
Ll&>c(D_\ast-\lfloor D_\ast/l\rfloor).
\end{aligned}
\qquad\text{(584)}
$$

These are [the integer constraints of (403)–(404)](descent.md#choosing-the-second-shear) with $A_1=c,B_1=l,h=\beta$. In particular $fc-l>0$ by (581). For $f\ge2$ that floor comparison leaves only $f=3,c=1,l=2,L\ge3$. For $f=1$, as in [Lemma 201](rotation.md#the-endpoint-when-the-surface-equation-is-linear), $(c-l)(l-1)<l$ forces $c=l+1$ and $s_\ast c(l-1)<L\le2s_\ast+1$. This requires $s_\ast=0,L=1$, incompatible with (584) since $D_\ast\ge1$.

For the exceptional triple $f=3,c=1,l=2$ we have all the hypotheses of [the calculation (451)–(454)](descent.md#the-exceptional-ratio). In detail, substitute $Y,B,\beta,-j$ there for $X,b,h,j$. Then

$$
\begin{aligned}
r&=2n,\quad \deg Y=n,\quad Y=H/B,\quad HZ=BA(S),\quad H\mid A(S),\\
J(S,Z)&=-jBZ,\qquad n\ge\beta+2,\quad \beta>0,\quad L\ge3,\\
D_\ast&\ge3L+s_\ast\ge(7L-1)/2 .
\end{aligned}
$$

Here $\deg H=n+\beta$ as required. Equations (583)–(584) give [(451)](descent.md#the-exceptional-ratio). The argument subtracting a multiple of $S^2$ from $Z$ uses $H\mid A(S)$ in [(453)](descent.md#the-exceptional-ratio) and polynomiality of $S$ and the difference in [(454)](descent.md#the-exceptional-ratio). It needs no particular representation by the earlier variables $u,\xi$. The same contradiction follows.

Hence $l=1$. The input leading forms of $S,Z^c$ are proportional, since otherwise the multiplicity in [(504)](single.md#counting-the-roots-available-for-cancellation) is zero and $Lr-\beta\ge D_\ast n\ge fLn$, impossible by (581). Use (570) with that multiple of $Z^c$. Now $n'=\deg S'<n$, $a'=\deg Y'=fn'-r<a$. Since $W'=b'+Y'S'$ is nonconstant polynomial, $w'=n'+a'>0$, and $\deg U'=2n'+3a'<k$.

**End of Theorem 210.** Lemma 212 preserves the hypotheses. If Lemma 213 does not give a constant $B$, one of Lemmas 214–215 applies. Each use of (570) lowers the positive integer $k$. Thus some stage has constant $B$, and Lemma 211 forces $f=1$.

## Applying descent to three equal large poles

In the quartic model [(549)](quartic.md#a-double-cover-with-bounded-coefficients)–[(558)](quartic.md#removing-the-extra-poles) choose $p_+$ to be the third pole of order $d$ and $p_-$ the pole of order $t$, exchanging factors and negating $q,L,j$ if necessary. Use the affine normalization of $q$ there. Set

$$
\begin{aligned}
W&=X,\qquad U=u,\qquad T=v,\qquad F=F_2,\qquad S=(W-b)T,\\
q&=(W-a)U-S+L(W).
\end{aligned}
\qquad\text{(585)}
$$

Then $M=\mathbb C(W,U)$ and [(557)](quartic.md#removing-the-extra-poles) gives $W,H,B=HT,S$ polynomial on the input, $J(W,U)=jHU$ and $z,q\in R_0$. We check the rest of (568).

The polynomial $A_+$ from [(554)](quartic.md#a-determinant-and-its-possible-exponents) is a nonzero constant and $A_-$ has degree $f$. Vertical poles of $U$ could occur only at components reaching $p_+$, so by [(558)](quartic.md#removing-the-extra-poles) there are none. Thus $U$ is an input polynomial. At primes where $T$ is regular, $G\in R_0$ and $HG=1$ make $H$ a unit. At $p_-$ use $s=z^{-1/t}$. Equations [(554)](quartic.md#a-determinant-and-its-possible-exponents) and [(558)](quartic.md#removing-the-extra-poles) give

$$
Y=1/T=s A_-(q)\cdot\text{unit},\qquad
H=s^{t+1}A_-(q)\cdot\text{unit}.
\qquad\text{(586)}
$$

The factors $s$ do not affect vertical orders. Thus $Y,H$ vanish to the same order along each such component, and the orders stay unchanged on input primes. This proves $\gcd(H,B)=1$.

Normalize $A_-(L(b)-S)$ to a monic polynomial $A(S)$. From $W=b+YS$ and $U=YF(W)$ we have

$$
q=L(b)-S+Y\Lambda(Y,S),\qquad \Lambda\in\mathbb C[Y,S].
$$

Thus $q\in R_\infty$. At each prime of $H$, (586) gives the same order to $A_-(q)$ and $Y$ as to $H$. Hence $H\mid A(S)$ and $Z=BA(S)/H$ is polynomial on the input.

To put $z$ in $R_\infty$ use $w=Y/A_-(q)$ and $q$ as coordinates near $p_-$. There $S$ is regular. Indeed starting at $S=L(b)-q$ when $Y=0$, the equation for $q$ has derivative $-1$ in $S$ and so solves holomorphically for $S$ at all finite $q$. The quotient $A(S)/A_-(q)$ is a nonzero constant plus a holomorphic multiple of $w$. Thus $w'=Y/A(S)$ and $S$ are also local coordinates with $s/w'$ a unit. In the expansion of $z=s^{-t}$ in $w'$ the coefficients are regular near every finite $S$. Since $z\in R_0$ it is Laurent in $Y$ over $\mathbb C[S]$. For $i>0$ the coefficient of $Y^{-i}$ divided by $A(S)^i$ has no finite pole. This proves $z\in R_\infty$.

By Theorem 210, $f=1$. At the endpoint with $B$ constant write $S=\alpha+Y_\ast Z_\ast$ using the current variables and $Y_\ast=H/B$. Then $Y_\ast,Z_\ast$ are polynomial on the input, and by (571)

$$
\begin{aligned}
\mathbb C(Y_\ast,Z_\ast)&=M,\qquad R_\infty=\mathbb C[Y_\ast,Z_\ast],\\
J(Y_\ast,Z_\ast)&=-j B,\qquad J_{Y_\ast,Z_\ast}(z,q)=-1/B .
\end{aligned}
\qquad\text{(587)}
$$

### Returning to the original surface

**Lemma 216.** In (568) give the **initial** $W,U$ total degree one each, and denote this degree on fractions by $\delta$. Then $\delta G$ is odd.

Indeed $\delta T=1$. Every nonconstant element of the initial $R_0$ has positive $\delta$. In its unique expansion used for (582) the leading terms are

$$
U^iW^j,\qquad \lambda^l U^{-l}W^{2l+j},\qquad \lambda=[W^2]F .
$$

These are distinct monomials up to scale. The current $W$ at every stage is nonconstant by algebraic independence and belongs to the current intersection by $W=b+YS$. Hence it lies in the original $R_0$ by Lemma 212. Each $\delta F(W)=2\delta W$ is therefore even.

In (570) the value of $B$ is unchanged. In (569) we have $B'=B F(W')/F(W)$. Multiply up to the constant endpoint $B_\ast$ to obtain for the original $G,T$

$$
G=\frac{T}{B_\ast}\prod_{\text{changes (569)}}\frac{F(W')}{F(W)} .
\qquad\text{(588)}
$$

Each ratio has even degree. This proves the lemma.

For (585) the same $\delta G$ is exactly $K=d+1$ by [Lemma 205](quartic.md#removing-the-extra-poles), since $r=2$ there and all three weights are one. But $d$ is odd. This contradiction excludes the second tuple in [(548)](quartic.md#a-restriction-on-all-the-poles). The first now gives $d=3t$ and the sum of the four pole orders is $6t$, the degree of $z$ on the curve. This proves Theorem 209.

## A direct attempt on the second plane

Drop the input map in (568) and all the geometric hypotheses of [(547)](quartic.md#a-restriction-on-all-the-poles). Take independent $W,U$ with $UT=F(W)$ for a quadratic $F$. Let $A(S)=S-\alpha$, $Y=1/T$, $S=(W-b)T$ and $Z=T(S-\alpha)$. In this second plane take

$$
q=(W-a)U-(W-b)T+L(W),\qquad \deg L\le2 ,
\qquad\text{(589)}
$$

where $a,b,\alpha$ are arbitrary. We have $W=b+YS$, $U=YF(W)$ and $S=\alpha+YZ$. Thus $q$ belongs to both rings and $J_{Y,Z}(W,U)=-YU$.

Perform (570) once and then (569) once. Use arbitrary $P_0,p$ vanishing at zero, including zero polynomials. Explicitly,

$$
\begin{aligned}
Y_1&=Y-P_0(Z)/Z,\quad Z_1=Z,\quad b_1=b-\alpha P_0'(0),\\
W_1&=b_1+Y_1(\alpha+Y_1Z),\quad U_1=Y_1F(W_1),\\
W'&=W_1-p(U_1),\quad U'=U_1,\quad\alpha'=\alpha-p'(0)F(b_1),\\
Y'&=U'/F(W'),\qquad Z'=\big((W'-b_1)/Y'-\alpha'\big)/Y' .
\end{aligned}
\qquad\text{(590)}
$$

**Theorem 217.** In the $Y',Z'$ plane $Q=q$ is polynomial and admits no polynomial $P$ with $J_{Y',Z'}(P,Q)=1$. The claim here is for this ordered pair of changes.

Polynomiality follows from the intersection argument in Lemma 212. Initially

$$
q_Z(0,Z)=0,\qquad q_Y(0,Z)=(b-a)F(b)-Z+\alpha L'(b).
$$

Thus there is a critical point on $Y=0$. If $p=0$, (570) is a plane automorphism and this critical point remains. If $P_0=0$, (569) is locally invertible along the line. In fact the inverse in Lemma 212 gives $Y=Y'/(1-Y'D)$ and $S=S'+c+Y'M(Y',S')$ for $c=p'(0)F(b)$ and polynomial $M$. Substituting $S'=\alpha'+Y'Z'$ makes $Z=(S-\alpha)/Y$ regular and equal on $Y'=0$ to $Z'$ plus a constant. The transverse derivative of $Y$ there is one.

With both changes this point can leave the chart. Let $F(W)=W^2+1$, $a=b=0$, $L=0$, $\alpha=1$. With $v=W(U+T)$ the general fiber is birational to $v^2=q^2+4W^2(W^2+1)$, of genus one by the four simple roots. Take $P_0(Z)=Z$. At the critical point $(Y,Z)=(0,0)$ we have $Y_1=-1,W_1=-2,U_1=-5$. For $p(U)=(2+i)U/5$ this gives $W'=i$, a pole of $Y'$. This calculation tracks one point only.

### An impossible leading term

**Lemma 218.** Under (589) take $z\in R_0$ and $G=U J_{W,U}(z,q)$. In the initial degree $\delta$ the leading term of $G$ cannot equal that of

$$
c W^r T^{2r+1},\qquad c\ne0,\quad r>0\text{ even}.
\qquad\text{(591)}
$$

Let $v=W/U$, $\lambda=[W^2]F$ and $\mu=[W^2]L$. At the top degree we have $T\sim\lambda Uv^2$ and $q\sim U^2D(v)$ for $D(v)=v(1+\mu v-\lambda v^2)$. If (591) holds, $m=\delta z>0$. Write the leading form of $z$ as $U^m R(v)$ with $R$ polynomial by the expansion in Lemma 216. Since $U J_{W,U}=J_{v,U}$, the part of $G$ of degree $m+1$ is

$$
U^{m+1}\big(2D R'-mD'R\big).
\qquad\text{(592)}
$$

If it vanishes, $R^2/D^m$ has zero derivative. The simple root of $D$ at zero implies $m$ is even and $R$ is proportional to $D^{m/2}$. Subtract that multiple of $q^{m/2}$ from $z$, decreasing $m$ while preserving $G$. Since $G\ne0$, eventually (592) survives. Comparing to (591) gives $m=3r$ and

$$
2D R'-3r D' R=c_1 v^{5r+2},\qquad c_1\ne0.
\qquad\text{(593)}
$$

Subtract a multiple of $D^{3r/2}$ from $R$ to cancel its coefficient of $v^{3r/2}$. Its new order $j_0$ at zero satisfies $2j_0\ne3r$. Thus the left side has order precisely $j_0$, forcing $j_0=5r+2$. But for $\deg R>5r$ the coefficient factor $2\deg R-9r$ is nonzero, giving degree $\deg R+2>5r+2$ on the left. This contradiction proves Lemma 218.

### Where the putative mate could have poles

Assume $n=\deg P_0\ge1$ and $l=\deg p\ge1$. For a mate $z=P\in\mathbb C[Y',Z']$, the coordinate identity of (571) gives

$$
G'=U'J_{W',U'}(z,q)=-T'J_{Y',Z'}(z,q)=-T' .
\qquad\text{(594)}
$$

It remains to get $z$ back into the **original** first ring. The second ring makes it Laurent in $T'$ over $\mathbb C[W']$. On $U'\ne0$ the only possible polar lines are $W'=\rho$ with $F(\rho)=0$.

On each such line write $u=U'$. The degrees in $u$ of $W_1=\rho+p(u)$, $T_1=F(W_1)/u$ and $S_1=(W_1-b_1)T_1$ are $l,2l-1,3l-1$. Hence $Z=T_1(S_1-\alpha)$ has degree $m_0=5l-2$, and $Y=1/T_1+P_0(Z)/Z$ has degree $(n-1)m_0$. In turn $S,W,U$ have degrees $nm_0,(2n-1)m_0,(5n-3)m_0$. Only $(W-a)U$ can lead in (589), giving $\deg_u q=(7n-4)m_0>0$.

A pole of $z$ of order $s>0$ on this line therefore gives order $s+1$ for the determinant in $W',U'$, since $q_{U'}$ does not vanish identically there. This contradicts (594). Thus $z$ is Laurent in $U'$ over $\mathbb C[W']$ too. Intersection of the two Laurent rings, as in [Lemma 205](quartic.md#removing-the-extra-poles), puts it in the new first ring. Lemma 212 then puts it in the old first ring.

Finally (570) preserves $G/T$ and (569) preserves $G$, so

$$
G=-T\frac{F(W')}{F(W_1)} .
\qquad\text{(595)}
$$

In the original degree $\delta$, $Z$ has degree three with leading term that of $WT^2$. Since $\delta Y=-1$, the leading forms of $Y_1,W_1,U_1$ are proportional to those of $Z^{n-1},Z^{2n-1},Z^{5n-3}$. We have $l(5n-3)>2n-1$, so $p(U_1)$ dominates in $W'$. Thus (595) leads with a multiple of the leading term of $TZ^r$ where $r=2(l(5n-3)-(2n-1))$ is positive and even. This is (591), forbidden by Lemma 218. Theorem 217 follows.

## Sources

### VGGAbel

Christian Valqui, Jorge A. Guccione and Juan J. Guccione. [A differential equation for polynomials related to the Jacobian conjecture](https://revistas.pucp.edu.pe/index.php/promathematica/article/view/10409). Pro Mathematica 27, nos. 53–54 (2013), 83–98. [Published PDF](https://revistas.pucp.edu.pe/index.php/promathematica/article/download/10409/10859#page=2), definition of the minimum on p. 84, Theorem 1.2 and (1.2)–(1.3) on p. 85, §§3.2–3.3 on pp. 94–95. The theorem numbering differs from [arXiv v3](https://arxiv.org/abs/1310.8249v3), Theorem 2 on p. 2. We compare the equations, without using the equivalence as an input.
