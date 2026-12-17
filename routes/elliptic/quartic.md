# Two chosen poles, a quartic and a quadric

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

Take a complex plane Keller pair with $\deg Q/\deg P=2/d$ in lowest terms, $d\ge3$, and $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. For the genus-one curve of $M/\mathbb C(Q)$ with connected outer part and rotation of order two, only [two pole patterns](#a-restriction-on-all-the-poles) remain. A quartic model $Y^2=aX^4+\cdots$ has two points at infinity on the smooth projective curve when the quartic is separable and the characteristic is different from two. Locally set $t=1/X$ and use $t^2Y$. Its values at $t=0$ are $\pm\sqrt a$. Thus both points are rational over the base field precisely when $a$ is a square. See [Cremona, p. 81](#cremquart). Here we start with the two points and construct the model, with bounds on the coefficients as functions of the base parameter.

A correction in the literature concerns a different step. [Cremona and Fisher](#cfquart) treat equivalence of binary quartics, including reducible cases and vanishing of one of the two invariants. They work with nonzero discriminant in characteristic different from two and three and also exclude the field with five elements on p. 2 of their manuscript. For quartics with the same invariants their Theorem 11 uses the equality of classes in the cubic algebra to test proper equivalence. Our field is $\mathbb C(q)$. We need no equivalence criterion.

We will also encounter a **quadric surface**, only after removing two linear factors from a quartic. Compare [Blanc and van Santen, Lemmas 2.1–2.2](#bvsquad) on the smooth surface $xy=z(z+1)$. In the automorphism in Lemma 2.2(2) one can see the shape of the change fixing $y$ and translating $z$ by a multiple of $y$ by setting the scale to one. Formula (561) below also handles a multiple root and tracks the denominator on a second plane. Their Theorem 2 about the standard embedding into $\mathrm{SL}_2$ concerns **extension** of a given plane automorphism, with determinant $\pm1$ required and sufficient. The variety there is three-dimensional, and invertibility on the plane is an assumption.

## A restriction on all the poles

Let $z=P,q=Q$ be polynomials on the complex plane. On the smooth projective curve $C'$ of $M/\mathbb C(q)$ write $g'$ for the genus. Assume

$$
\begin{aligned}
J_{x,y}(z,q)&=j\in\mathbb C^\times,\qquad
\mathbb C(z,q)\subsetneq M\subseteq\mathbb C(x,y),\\
\deg q/\deg z&=2/d,\qquad d\ge3\text{ odd},\qquad g'=1,\\
&\text{connected outer part},\qquad h=2 .
\end{aligned}
\qquad\text{(547)}
$$

The [outer part](discs.md#the-comparison-to-be-proved) is defined using $z/q^{d/2}$. The [order of rotation](rotation.md#two-assertions-about-the-same-cubic) is $h$. Connectedness is an extra hypothesis.

**[Q0050](../../cases/Q0050.md), Theorem 202.** The poles of $z$ number exactly four, with orders up to permutation

$$
(d,d/3,d/3,d/3)\quad\text{or}\quad
(d,d,d,t),\quad d=(2f+1)t,\quad f,t\in\mathbb Z_{>0}.
\qquad\text{(548)}
$$

In particular there cannot be exactly two poles of order $d$. When at most one has this order, [Corollary 193](discs.md#which-orders-remain) already gives the first tuple. Otherwise **choose two** poles $p_1,p_2$ of order $d$. There are one or two additional poles, possibly including a third pole of order $d$. Every order is $a_i=d/(2f_i+1)$ for some $f_i\ge0$, with at least one positive $f_i$ by [(255)](../curves/differentials.md#what-changes-in-genus-one).

## A double cover with bounded coefficients

**Lemma 203.** After an affine linear change of $q$, updating $j$, there are input polynomials $X,Y,R,S\in M$ satisfying

$$
\begin{aligned}
M&=\mathbb C(q,X,Y)=\mathbb C(X,R),\\
R&=Y+(q-L(X))/2,\quad S=Y-(q-L(X))/2,\\
RS&=F(X),\qquad q=R-S+L(X),\\
\deg F&=4,\qquad\deg L\le2,\qquad 4F_4+L_2^2\ne0,\\
\deg X&\le n/2,\quad \deg R,\deg S\le n,\qquad n=\deg_{x,y}q .
\end{aligned}
\qquad\text{(549)}
$$

Here $F_4=[X^4]F$, $L_2=[X^2]L$. On $C'$ the only poles of $X$ are simple poles at $p_1,p_2$. At each additional pole $X$ is a root of $F$ and one of $R,S$ vanishes. Two additional poles make opposite choices.

Put $D_0=p_1+p_2$. For $i=1,2$ lift $\mathcal L(iD_0)$ to $A_{i/d}$ by [restriction (306), (317)](../curves/restriction.md#what-is-being-extended). Although $\lfloor(i/d)(z)_\infty\rfloor$ may be larger than $iD_0$, the negative-power coefficients at the other poles are constant by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). Vanishing at one general value suffices for vanishing on the generic curve.

Riemann–Roch gives $X$ with the two simple poles and $Y\in\mathcal L(2D_0)$ independent of $1,X,X^2$. The kernel of taking the two leading double-pole coefficients is $\mathcal L(D_0)$ of dimension two. The coefficient vectors of $X^2,Y$ are constant and independent. Subtract a constant multiple of $X^2$ from $Y$ and scale so that $Y/X^2$ takes the values $1,-1$ at the two poles. They lie over the same value of the degree-two map $X$, so $Y$ generates the quadratic extension.

Expand $Y^2$ in the basis $1,X,\ldots,X^4,Y,XY,X^2Y$ of $\mathcal L(4D_0)$. Eliminate both leading coefficients at order $i=4,3,2$ using $X^i,X^{i-2}Y$, then use $X,1$ at orders one and zero. Bound [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) keeps each coefficient polynomial of degree at most $(4-i)/2$ in $q$, since subtraction keeps the remainder in $A_{4/d}$. At order four only $X^4$ is needed. Completing the square preserves $Y\in A_{2/d}$ and its leading signs. Thus

$$
\begin{aligned}
Y^2&=X^4+c_3X^3+c_2X^2+c_1X+c_0\\
&\quad+q(\beta_2 X^2+\beta_1 X+\beta_0)+\delta q^2 .
\end{aligned}
\qquad\text{(550)}
$$

The general quartic has simple roots since a repeated root gives genus zero. At each additional pole $X$ is constant and $Y=\rho q+\epsilon$ with $\rho^2=\delta$.

**The two signs in the limit.** Take $q=\tau^2$ for positive $\tau\to\infty$, and let $\widehat X=X/\tau,\ \widehat Y=Y/\tau^2$. Identify the outer regions over $z/\tau^d$ as for [the cubic model](single.md#a-cubic-equation-and-a-nonzero-coefficient). Bound [(305)](../curves/restriction.md#what-is-being-extended) gives a normal family after multiplication at the two chosen poles by the requisite powers of $\tau z^{-1/d}$. At the other poles use the maximum principle in $\tau^{d/a_i}z^{-1/a_i}$. Along a subsequence the limits $x_0,y_0$ have simple and double poles respectively at $p_1,p_2$, still with signs $1,-1$ for $y_0/x_0^2$. They satisfy

$$
y_0^2=x_0^4+\beta_2 x_0^2+\delta .
$$

The polynomial cannot be a square, as that would force a single sign on the connected outer part. Thus $4\delta\ne\beta_2^2$.

Also $\delta\ne0$. Otherwise two or more distinct branch values of $\widehat X$ tend to zero. At an additional pole $x_0$ vanishes to order $r=1$ or $2$. Indeed by Rouché's theorem the preimage count for nearby values in a sufficiently small neighborhood is $r$ and cannot exceed two. Each branch value near zero has just one ramified preimage, necessarily inside this neighborhood. This gives at least two zeros of the differential, whereas convergence of derivatives gives exactly $r-1\le1$.

If two additional poles had the same $\rho$, one could similarly find points above $\widehat X=0$ near each with $\widehat Y\to\rho\ne0$. Only one of the two points over zero has that limit by (550). Thus the signs differ. Complete the square in $q$ and rescale to obtain (549). Explicitly take $q_{\rm new}=2\sqrt\delta\thinspace q$ and $L=-(\beta_2 X^2+\beta_1 X+\beta_0)/\sqrt\delta$. Then $F_4=1-\beta_2^2/(4\delta)\ne0$ and $4F_4+L_2^2=4$. The degree bounds follow from [(305)](../curves/restriction.md#what-is-being-extended).

## A determinant and its possible exponents

Label the additional poles by $p_+$ for $S=0$ and $p_-$ for $R=0$, with $X$-values $a,b$ and orders of $z$ equal to $t_+,t_-$. Use $\ell_\pm=t_\pm+1$ for present poles and $t_\pm=\ell_\pm=0$ otherwise. Omit factors for absent poles. A lone additional pole can be taken to be $p_+$. Write

$$
K=d+1,\quad k=\deg X,\quad M_0=K+(\ell_++\ell_-)/2 .
\qquad\text{(551)}
$$

Use total input degree, extended by subtraction to fractions, unless other variables or weights are specified.

**Lemma 204.** There is a nonzero polynomial $H\in M\cap\mathbb C[x,y]$ such that

$$
\begin{aligned}
H\thinspace dz&=dX/(2Y)\quad\text{on }C',\\
G&=1/H,\qquad J_{x,y}(X,R)=j R H,\\
n&=2k,\quad\deg R=\deg S=2k,\qquad h_0=\deg H\lt k/2 .
\end{aligned}
\qquad\text{(552)}
$$

Take $(m,r_+,r_-)=(d,t_+,t_-)$ for $D=z$ and $(K,\ell_+,\ell_-)$ for $D=G$. There are finite expansions

$$
\begin{aligned}
D&=\sum_i g_i(X)R^i,\qquad g_i\in\mathbb C(X),\\
\max_i(\deg_X g_i+2i)&=m,\qquad
-(m+r_-)/2\le i\le(m+r_+)/2
\end{aligned}
\qquad\text{(553)}
$$

where the interval is for nonzero terms.

Indeed $dX/(2Y)$ is a nonzero regular differential. Compare at $p_1$ using [Theorems 110 and 113](../curves/differentials.md#recovering-an-exact-degree-from-a-period) to normalize $H$. We have $dz\wedge dq=G\thinspace dX\wedge dR/R$. At each pole, for $s=z^{-1/a_i}$,

$$
\begin{aligned}
H\thinspace dz&=h_i(s,q)\thinspace ds,\qquad A_i(q)=h_i(0,q),\quad \deg A_i=f_i,\\
G&=-a_i s^{-a_i-1}/h_i(s,q).
\end{aligned}
\qquad\text{(554)}
$$

Near each finite base value and $s=0$ the function $h_i$ is $A_i$ times a holomorphic unit.

For $B_0(X)=(X-a)^{r_+}(X-b)^{r_-}$ put $E=r_++r_-$. At each additional pole $2Y$ is generically nonzero, so $X$ minus its value vanishes simply. Now $B_0D$ has only the two chosen poles, each of order $m+E$. Eliminate at both poles as for (550) to get

$$
\begin{aligned}
B_0D&=\sum_{j\ge0,\ \epsilon=0,1}c_{j\epsilon}(q)X^jY^\epsilon,\\
2\deg c_{j\epsilon}+j+2\epsilon&\le m+E,\qquad c_{j\epsilon}\in\mathbb C[q].
\end{aligned}
\qquad\text{(555)}
$$

At the chosen poles the coefficients of $s^\nu$ in $sX,s^2Y$ have $q$-degree at most $\nu/2$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion), and in $h_i$ strictly below $(\nu+1)/2$ by [(253)](../curves/differentials.md#a-polynomial-space-on-the-plane). Inversion preserves the desired bound for $s^KG$ since the constant coefficient is a nonzero constant. The leading coefficient matrices in the elimination are constant and invertible.

At weights $1,2$ for $X,R$ use $S=F_4 X^4/R$, $q=R-S+L_2 X^2$ and $2Y=R+S$ in the top part. Here $X,q$ are algebraically independent and the involution $R\mapsto-F_4 X^4/R$ fixes them while negating $Y$. Hence the leading part of (555) survives and yields the maximum in (553).

On any $X=c$ with $R\ne0$ the function $q=R-F(c)/R+L(c)$ varies. Thus [the argument of Lemma 187](single.md#from-pole-orders-to-a-laurent-polynomial) bounds finite poles of $g_i$ by $r_+$ at $X=a$ alone. In the other chart it bounds those of $g_iF^i$ by $r_-$ at $X=b$. These coefficients have degrees at least $-r_+,-r_-$ respectively, proving the interval in (553).

We have $\deg R+\deg S=4k$. If $k<n/2$, exchange $R,S$ and the labels if necessary, negating $q,L,j$, so $\deg R=n$. The input degree of each term of $z$ is at most $dk+(n-2k)i$. With no plus pole all $i\le\lfloor d/2\rfloor$, giving degrees below $\deg z=dn/2$ since $d$ is odd. Otherwise by (554)

$$
\left.(X-a)^{t_+}z\right|_{X=a}=\big(R A_+(R+L(a))\big)^{t_+}
$$

since the linear coefficient of $X-a$ in $s$ is $(q-L(a))A_+(q)$. This has degree $(d+t_+)/2$ in $R$. At that endpoint (553) forces $g_i$ proportional to $(X-a)^{-t_+}$. Thus this term alone attains the highest bound, above $dn/2$. Both cases are impossible. Consequently $n=2k$ and both factors have degree $2k$.

Finally [the disc bound (516)](discs.md#the-comparison-to-be-proved) gives $Kk+h_0\le\mu(k-h_0-2)$ with $\mu\le M_0<2K$. Strictness uses the existence of a pole smaller than $d$. This yields $h_0<k/2$.

## Removing the extra poles

**Lemma 205.** If two additional poles have $a=b$, the root of $F$ there is multiple. Hence we can set $u=R/(X-a)$ and

$$
\begin{aligned}
v&=S,\qquad F_3(X)=F(X)/(X-a)
&&\text{for one extra pole},\\
v&=S/(X-b),\qquad F_2(X)=\frac{F(X)}{(X-a)(X-b)}
&&\text{for two}.
\end{aligned}
\qquad\text{(556)}
$$

In either case $uv=F_r(X)$ for $r=3$ or $2$ respectively. We have

$$
\begin{aligned}
Hu,Hv&\in\mathbb C[x,y],\qquad J_{x,y}(X,u)=juH,\\
\deg u&=k,\qquad\deg v=(r-1)k,\qquad z,G\in\mathbb C[X,u,v].
\end{aligned}
\qquad\text{(557)}
$$

At weights $1,1,r-1$ for $X,u,v$, the function $G$ has a representative of weight at most $K$, and its Laurent polynomial on substituting $v=F_r(X)/u$ has weight exactly $K$.

**If the root is shared.** Suppose $a=b$ but $F'(a)\ne0$. The two additional poles exhaust the points over $X=a$ on a general curve. Every prime divisor of $X-a$ on the input is vertical since $z$ is finite on that plane. On the normalization over the $z$-sphere each image component reaches infinity with unchanged valuation, as in [the proof of (508)](single.md#can-the-two-poles-use-the-same-root). Neither chosen pole is possible since $sX$ is a unit at each.

At an additional pole the linear coefficient of $X-a$ is $\pm(q-L(a))A_i(q)$. Thus on a component above $q=\alpha$ the order of $X-a$ is at most $1+\mathop{\mathrm{ord}}\nolimits _ \alpha A_i$, while the order of $H$ is $\mathop{\mathrm{ord}}\nolimits _ \alpha A_i$. If the latter were zero we would have $\alpha=L(a)$ and $Y=0$ on the component. This contradicts

$$
\partial_s Y=\big(F'(X)-(q-L(X))L'(X)/2\big)h_i .
$$

Therefore $X-a\mid H^2$, impossible since $k>2h_0$.

**Denominators in both directions.** On the generic curve $u$ can have poles only at $p_1,p_2,p_+$, since we can also write $u=(F(X)/(X-a))/S$ and $R=S=0$ requires special $q$. The corresponding statement holds for $v$. At $p_+$ put $\xi=1/u$ and $F_\ast=F/(X-a)$. Then

$$
\begin{aligned}
q&=(X-a)/\xi-\xi F_\ast(X)+L(X),\\
\partial_s\xi&=(1-\xi^2 F_\ast'(X)+\xi L'(X))h_+(s,q).
\end{aligned}
$$

The holomorphic solution with initial value zero, as at [(545)](rotation.md#from-the-rotation-to-a-second-plane), gives near all finite base values

$$
1/u=s A_+(q)\cdot\text{a holomorphic unit}.
\qquad\text{(558)}
$$

Here $v=F_r(X)/u$ is regular. The minus pole if present gives the exchanged calculation. At the chosen poles $sX,s^2R,s^2S$ are units by (549) and $F_4\ne0$. Thus (554) shows that $H$ clears every vertical pole of $u,v$. This proves the input polynomiality. The determinant follows from (552).

Conversely, a pole of $z$ in the chart $(X,u)$ with $u\ne0$ would give bounded $X,u,v,q$ and unbounded $z$ near a general point. By [(308)](../curves/restriction.md#recovering-growth-from-either-expansion) a subsequence approaches a pole, where $X$, $u$ or $v$ diverges. This proves $z\in\mathbb C[X,u,u^{-1}]$. Use also the $v\ne0$ chart. Then $G=u J_{X,u}(z,q)=-v J_{X,v}(z,q)$ lies in both rings. Their intersection is $\mathbb C[X,u,v]$, since for $j>0$ the coefficient of $u^{-j}$ must be divisible by $F_r^j$, including when there are multiple roots. Substitution $R=(X-a)u$ in (553) gives weight $K$ for $G$. Rewriting negative powers using $v$ preserves the bound because $\deg F_r=r$.

## Two bounds on contact

**Lemma 206.** The case $r=3$ is impossible. For $r=2$ there is a nonzero $\kappa$ such that $W=X-\kappa u$ has degree $w$ with

$$
\begin{aligned}
h_0+2&\le w\lt k,\qquad 2w\ge k-h_0,\quad w/k=A/B\text{ in lowest terms},\\
-h_0&\ge Kk-m(k-w)-\lfloor m/B\rfloor(w-h_0-2),\\
K&\lt m\le M_0 .
\end{aligned}
\qquad\text{(559)}
$$

Here $m$ is the multiplicity at $u=1/\kappa$ of the leading homogeneous part of $G(X,u,F_2(X)/u)$ evaluated at $X=1$. In fact

$$
B\ge3\ \Longrightarrow\ m>3K/2,\qquad
B=2\ \Longrightarrow\ m>8K/5 .
\qquad\text{(560)}
$$

The following first steps apply to both $r$. In the input variables $G$ has degree $-h_0$. Its top part in $X,u$ must therefore vanish on substituting their leading forms. Their ratio is a constant $\kappa\ne0$. The width of the $u$-exponents of the top part is at most $M_0$ by (553), so $m\le M_0$ with the analogous definition for $r=3$. By (557), $\deg J_{x,y}(u,W)=k+h_0$, so $w\ge h_0+2$. Now set

$$
\begin{aligned}
T&=F_r(W)/u=v+\frac{F_r(X-\kappa u)-F_r(X)}u,\\
H^{r-1}T&\in\mathbb C[x,y],\qquad rw-k\ge-(r-1)h_0 .
\end{aligned}
\qquad\text{(561)}
$$

Indeed the difference quotient is polynomial of degree at most $r-1$ in $X,u$, and $Hv,Hu,X,H$ are polynomial. The degree bound follows since $T\ne0$ and $w>0$.

### First comparison in the coordinates u and W

In $u,u^{-1},W$ the total degree of $G$ is $K$. Among degree $K$ terms the smallest $W$-exponent occurs in a nonzero multiple of $u^{K-m}W^m$, by putting $u=1$ and $X=\kappa+W$ in the top part. Thus the highest weight at $k,w$ is at least $Kk-m(k-w)$, and no leading term has $W$-exponent above $m$. The leading exponents are congruent modulo $B$. At $u=1$ the multiplicity of any nonzero root is at most $\lfloor m/B\rfloor$. Apply [the rational degree estimate (504)](single.md#counting-the-roots-available-for-cancellation) with Jacobian degree $k+h_0$ to get the degree inequality in (559). Since $B\ge2$ it implies

$$
\theta=\frac wk(1-1/B)+\frac{h_0+2}{kB},\qquad
K\le m(1-\theta)-h_0/k .
\qquad\text{(562)}
$$

In particular $m>K$.

For $r=3$ we have $3w+2h_0\ge k$ by (561), so $w>k/5$. If $B\ge3$ then

$$
\theta\ge\frac wk\left(1-\frac5{2B}\right)+\frac1{2B}+\frac2{kB}>\frac15 .
$$

For $B=2$ we have $\theta>1/4$. But $t_+\le d/3$ since the lone additional pole is small. Hence $m\le K+(d/3+1)/2\le5K/4$, contradicting (562).

For $r=2$, (561) gives $2w+h_0\ge k$, so $w>k/3$. If $B\ge3$ then

$$
\theta\ge\frac wk(1-3/B)+1/B+2/(kB)>1/3 ,
$$

proving the first bound in (560).

### A second comparison when the degree ratio is one half

Suppose $r=B=2$. Then $w=k/2$, $T$ in (561) has input degree zero and $uT=F_2(W)$. The function $G$ has a representative of total degree at most $K$ in $u,W,T$ since $X=W+\kappa u$ and $v-T$ has degree at most one in $u,W$. Eliminate products $uT$ and substitute $u=F_2(W)/T$ to write

$$
G=\sum_{j=0}^{D} b_j(T)W^j,\quad b_D\ne0,\quad
b_j\in\mathbb C[T,T^{-1}],\qquad D\ge 2K-m>0 .
\qquad\text{(563)}
$$

For the lower bound look at the term $u^{K-m}W^m$. The coefficient of this negative power of $u$ has degree exactly $m$ in $W$ and is divisible by $F_2(W)^{m-K}$. The coefficient of $T^{m-K}$ therefore has degree $2K-m$ in $W$. The exponents of $T$ occurring in $b_D$ lie in

$$
-\lfloor D/2\rfloor\le i\le K-D .
\qquad\text{(564)}
$$

Indeed for $i=-i'<0$ the coefficient of $T^{-i'}$ is $F_2(W)^{i'}c(W)$ with $\deg c\le K-i'$. If it contributes to $W^D$ its degree is $D$, so $2i'\le D\le K+i'$. Use the total degree bound for nonnegative $i$.

Since $\deg G=-h_0$, the input leading term of $T$ equals a nonzero root $\tau$ of $b_D$. Its multiplicity $p$ is at most $K-\lceil D/2\rceil$ by (564). Put $Y_1=T-\tau$ and $t_1=\deg Y_1$. Polynomiality of $HT$ and $J(W,T)=-jHT$ give

$$
0>t_1\ge-h_0,\qquad w+t_1-h_0-2\ge0 .
$$

Hence $-w/2<t_1<0$ and the reduced denominator of $t_1/w$ is at least two. Multiply (563) by $T^{\lfloor D/2\rfloor}$ to get a polynomial in $W,Y_1$, since $2i'\le D$ for every surviving negative exponent. Its input degree is unchanged. It contains $W^D Y_1^p$ and no leading term at weights $w,t_1$ can have $Y_1$-exponent greater than $p$. Another application of [(504)](single.md#counting-the-roots-available-for-cancellation), with the multiplicity at a nonzero root now at most $p/2$, gives

$$
\begin{aligned}
-h_0&\ge D w+p t_1-\tfrac p2(w+t_1-h_0-2)\\
&\ge (D-p/2)w+p .
\end{aligned}
$$

Thus $2D<p\le K-D/2$. By (563), $2K-m\le D<2K/5$. This proves the second bound of (560).

**End of Theorem 202.** There must be four poles. If only the two chosen ones had order $d$, we would have $m\le M_0\le K+d/3+1\le3K/2$, contradicting (560). Hence this branch gives exactly the second tuple in (548).

**Corollary 207.** In that second tuple label the third maximal pole $p_+$ and the one of order $t$ by $p_-$. We have $1/3<w/k\le1/2$. At equality on the right, $(f-2)t<2$.

Indeed $m\le M_0=(3K+t+1)/2\le7K/4$. If $w/k>1/2$ then $B\ge3$ and $w/k\ge(B+1)/(2B)$. Consequently $\theta\ge(1-1/B^2)/2\ge4/9$, impossible by (562). At equality on the right, substitute $d=(2f+1)t$ in $5M_0>8K$.

## A direct construction and a genus drop

Drop (547) and take complex constants $a,b,c,d_0,\lambda,\nu$. A direct parametrization suggested by (556) is

$$
\begin{aligned}
u&=x,\quad X=a+xy,\quad v=y(X-b),\qquad uv=(X-a)(X-b),\\
Q&=u(X-c)-v(X-d_0)+L(X),\qquad L(X)=\lambda X^2+\nu X .
\end{aligned}
\qquad\text{(565)}
$$

**Proposition 208.** If the general fiber is irreducible of genus one, this $Q$ has a finite critical point and so admits no polynomial mate of Jacobian one. This is a test of the specific parametrization. [Examples with smooth irreducible fibers](models.md#a-construction-from-the-literature) show why the qualifications matter.

For $x\ne0$ use $u,X$ and put $A=X-c$, $D=(X-a)(X-b)(X-d_0)$ and $T=AD$. Then $Q=Au-D/u+L$. The curve $Q=q$ is birational for general $q$ to the double cover with discriminant

$$
(q-L)^2+4T .
\qquad\text{(566)}
$$

By the genus hypothesis this has degree at least three in $X$. Consequently $E=(T')^2+T(L')^2$ has degree at least five. Indeed for $T=X^4+pX^3+\cdots$ the sixth coefficient of $E$ is $4(4+\lambda^2)$. If it vanishes, the fifth is $8p+4\lambda\nu$, twice the cubic coefficient of (566).

Away from $T=0$ the critical equations are $u^2=-D/A$ and $AuL'=T'$. Thus each root of $E$ off $T=0$ gives a critical point. When $L'=0$ we have $T'=0$ there and either square root works.

* If $D(c)=0$, at $X=c$ we have $Q_u=0$ and $u Q_X=u^2+L'(c)u-D'(c)$. There is a nonzero solution unless $D'(c)=L'(c)=0$. Then $c$ has multiplicity at least three in $T$. With multiplicity four, $a=b=c=d_0$ and $x^2\mid Q-L(c)$, giving critical points on $x=0$. With multiplicity three, $E$ has order four there and does not vanish at the remaining simple root, so a root remains off $T=0$.
* If $D(c)\ne0$, $E$ misses every simple root of $T$. At a triple root its order is three or four. It remains to consider one double and two simple roots. Translate the double root to $s=0$ and write $T=s^2(s^2+ps+r)$ and $L'=\alpha s+\beta$, now with $r(p^2-4r)\ne0$. Then

$$
E/s^2=(4s^2+3ps+2r)^2+(s^2+ps+r)(\alpha s+\beta)^2.
$$

If the constant and linear terms vanish then $\beta^2=-4r$ and $\alpha\beta=-4p$. The quadratic coefficient is then $-3(p^2-4r)\ne0$. Thus $E$ again has a root off $T=0$.

**When genus drops.** Take $a=1$, $b=d_0=0$, $c=-1$, $\lambda=2i$ and $\nu=0$. On $x=0$ we have $Q_y=-1$. On $x\ne0$ a critical point would require $E=4X^2=0$, but $Q_u=1$ at $X=0$, and $A=0$ with $D\ne0$ cannot give a critical point either. This $Q$ has no critical point. However (566) is $q^2-4(1+iq)X^2$, giving genus zero.

A different obstruction still works. Factor $Q=fg$ with $f=i+x(1+iy)$, $g=X+1+iXy$. On $f=0$ with $z_0=1+iy$ we have $x=-i/z_0$, $X=1/z_0$ and $g=2$. Any polynomial $P$ restricts to a Laurent polynomial $p(z_0)$ and the determinant restricts to $-2i z_0 p'(z_0)$. Its constant term is zero.

## Sources

### CremQuart

J. E. Cremona. [Classical Invariants and 2-descent on Elliptic Curves](https://doi.org/10.1006/jsco.1998.1004). Journal of Symbolic Computation 31 (2001), 71–87. [Published text, §4, p. 81](https://www.sciencedirect.com/science/article/pii/S0747717198910045/pdf#page=11), passage about the two points at infinity checked in a search extract only. The local coordinate argument is given above.

### CFQuart

J. E. Cremona and T. A. Fisher. [On the equivalence of binary quartics](https://doi.org/10.1016/j.jsc.2008.09.004). Journal of Symbolic Computation 44 (2009), 673–682. [Authors' manuscript of December 3, 2008](https://www.dpmms.cam.ac.uk/~taf1000/papers/quarticequiv.pdf), introduction and §§1–2, pp. 1–3, and Theorem 11, p. 7. Page references are to that manuscript.

### BvsQuad

Jérémy Blanc and Immanuel van Santen. [Embeddings of Affine Spaces into Quadrics](https://arxiv.org/abs/1702.00779v2). 2017, v2, Theorem 2, p. 3, and §2, Lemmas 2.1–2.2, pp. 5–6. The second author is listed as Immanuel van Santen (né Stampfli) on the title page.
