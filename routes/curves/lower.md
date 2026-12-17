# Beyond the Davenport equation

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

The first coefficient of a two-variable Jacobian can give a one-variable equation with many solutions. How far can one lift them? In the case considered here, three coefficients can agree in infinitely many degrees. A fourth imposes exactness of a rational differential. Combined with the first three, it gives a contradiction.

## What the leading equation already says

In the [ruled surface setting](ruling.md#which-equations-still-have-to-hold), take the full source field and $h=2$. Thus $A\ge3$, $r=A-2$, $D\ge3$ is odd and $rk=D+1$. Use coordinates $t,s$ and scale so the leading polynomials $a,b$ are monic. Then

$$
\begin{aligned}
q&=a(t)s^2+p(t)s+q_0(t),\qquad z=b(t)s^D+\cdots,\\
\deg a&=2A,\quad\deg b=DA,\\
J_{t,s}(q,z)&=cG(t,s)^r,\qquad D a'b-2ab'=c\ne0 .
\end{aligned}
\qquad\text{(716)}
$$

The last identity is the Davenport equation in [Makar-Limanov's conclusion](../polynomials/newton.md#mlpolygon), up to scaling. It forces $a,b$ to be coprime and squarefree. At infinity take $Y=\sqrt a\sim t^A$. Integrating $(b/Y^D)'=-c/(2Y^{D+2})$ with constant term one gives

$$
b-Y^D=\frac{c}{2((D+2)A-1)}t^{1-2A}+O(t^{-2A}).
\qquad\text{(724)}
$$

Thus $\deg(a^D-b^2)=(D-2)A+1$, exactly $2DA+1-(2A+DA)$. In the terminology of [Pakovich and Zvonkin, Definition 1.2](../foundations/existence.md#dztrees), $(a^D,b^2)$ is a Davenport–Zannier pair. Compare [the existence theorem for prescribed multiplicities](../foundations/existence.md#dz). Any further exclusion must use more information than minimal degree of the difference.

## A graph for the ramification curve

Let $m$ denote the intersection multiplicity with the special fiber **at** the boundary point. In the case $m=k$, [Q0057](../../cases/Q0057.md), Proposition 261 gives coordinates with $G=\Pi(s)-c_1t$, $c_1\ne0$. When $k\ge3$, translate $s$ to write $\Pi=s^k+u_2s^{k-2}+u_3s^{k-3}+\cdots$. The following argument uses only (716), this form of $G$, and

$$
p\ne0,\qquad \deg p\le2A,\qquad \deg(p^2-4a q_0)\le2A .
\qquad\text{(717)}
$$

To see why these bounds appear, write $U=1/t$ and $s=U^A s_1+C(U)$ with $C$ polynomial. Regularity of $q$ gives $p+2aC=O(t^A)$ and the discriminant in $s_1$ is $U^{2A}(p^2-4a q_0)$. If $p=0$, then $C$ is divisible by $U^A$ and $s=0$ extends to a complete section disjoint from the ample boundary.

**Three comparisons ([Q0058](../../cases/Q0058.md), Theorem 263).** Assume $k\ge3$ throughout these three comparisons. Set $L=(D+1)/2$, $e=p/(2a)$, $S=s+e$, $\tau=(p^2-4a q_0)/(4a)$. Write $z=\sum B_i S^i$, $G^r=\sum R_i S^i$. From $q=a S^2-\tau$ one obtains

$$
i a' B_i-2a B_i'-(i+2)\tau' B_{i+2}=cR_{i+1}.
\qquad\text{(723)}
$$

Take $i=D,D-1,D-2$. The respective right sides divided by $c$ are $1,-(D+1)e,\binom{D+1}2e^2+r u_2$. The middle identity gives $p=L a'H-aH'$ with $H=-4aB_{D-1}/(c(D+1))$ polynomial. Subtract a multiple of $a^L$ to remove the exceptional degree $2AL$. Degree comparison gives $\deg H\le1$.

For the third equation set

$$
G_0=-\frac{16}{c}\left(a^2 B_{D-2}+\frac{D}2 a\tau b\right).
$$

The denominators from translating $s$ cancel. Using (717), obtain, for a constant $\kappa$,

$$
aG_0'-\frac{D+2}2a'G_0
=D(D+1)p^2+D(p^2\bmod a)+8r u_2a^2+\kappa a .
\qquad\text{(722)}
$$

Subtracting a multiple of $ab$ changes only $\kappa$ and permits $\deg G_0\le2A+1$. Reducing modulo $a$ gives $G_0=-2DL^2a'H^2+a\psi$ with $\deg\psi\le1$. Substitution and $2a''-(a')^2/a=4YY''$ yield

$$
4DL^2H^2Y''+D\psi Y'
+\left(D(D+1)(H')^2+8r u_2-\psi'\right)Y=O(t^{-A}).
\qquad\text{(725)}
$$

Here the discarded part of $(a'H)^2/a$ has negative powers and the free constant contributes at order $-A$ after division by $Y$.

The leading negative term of $Y$ has exponent $-j$ for $1\le j<A$. Otherwise $a=[Y] _ +^2+c_0$ with $c_0\ne0$, where $[\thinspace] _ +$ denotes polynomial part. Expanding $a^{D/2}$ in powers of $[Y]_+$ gives a first negative term of order $-A$, contradicting (724).

The operator in (725) preserves both polynomials and strictly negative powers. The multiplier of $t^i$ on its diagonal vanishes at $i=A,-j$. If $H$ were constant, this diagonal would be identically zero, forcing $\psi'=u_2=0$. Then the polynomial part of $Y$ of degree $A$ would solve an impossible constant-coefficient equation with a nonzero second derivative term. Translate the root of $H$ to zero and rescale $s$ so $H=t$. With $\Theta=t\thinspace d/dt$, $\nu=Aj$, the comparison gives

$$
\begin{aligned}
\Theta^2Y+B\Theta Y-\nu Y&=O(t^{-A}),&
B&=j-A+\beta/t,\\
(i-A)(i+j)Y_i+\beta(i+1)Y_{i+1}&=0
&& (i>-A),\quad Y_i=[t^i]Y .
\end{aligned}
\qquad\text{(728)}
$$

The homogeneous equation has the shape of [Krall and Frink, (2)](#besselold) with their parameter $a=1+j-A$. This is a nonpositive integer, exactly a case they set aside in §11. Applying the general orthogonality theory here would need separate justification.

## Why three coefficients can agree

**[Q0058](../../cases/Q0058.md), Proposition 268.** Fix any $A\ge3$ with $A\not\equiv2\pmod 3$. Choose arbitrarily large integers $D$ with $2A-1\mid D$ and $D\equiv-1\bmod 2(A-2)$. These congruences are compatible since the two moduli are coprime. Put $k=(D+1)/(A-2)$ and take

$$
\begin{aligned}
a&=t^{2A}+t,\qquad b=[a^{D/2}]_+,\qquad
p=Lt a'-a,\\
q_0&=\tfrac14[p^2/a]_+,\qquad
G=s^k+u_2s^{k-2}-t,\\
-8r u_2&=D(D+1)^2 A(A-1)+D(D+1).
\end{aligned}
$$

The binomial expansion of $a^{D/2}$ has successive exponents $DA-i(2A-1)$. The first negative one is $1-2A$ with nonzero coefficient, so the leading Davenport equation holds for some nonzero $c$. In (725) the two exponents $A,1-A$ give zero multipliers with $\psi=0$. To reverse the calculation, start with $G_0=-2DL^2 a't^2$. Write $P(Y)$ for the left side of (725). Subtract the right side of (722) with $\kappa=0$ from its left side. Direct substitution gives

$$
-aYP(Y)-D(p^2\bmod a).
$$

The difference vanishes modulo $a$ by the formula for $G_0$, and has degree at most $2A$ since $P(Y)=O(t^{-A})$. Hence it is $\kappa a$ for some constant. A multiple of $ab$ removes this term since $a(ab)'-(D+2)a'(ab)/2=-ca/2$. Use the resulting $G_0$ in the formula for $B_{D-2}$, use $H=t$ for $B_{D-1}$ and put $B_D=b$.

On translating back, the three leading coefficients of $z$ are polynomials. Indeed, once higher coefficients are polynomial, (716) in that degree requires $i a' b_i-2a b_i'$ polynomial for $b_i=[s^i]z$. A pole of order $l>0$ at a root of $a$ would have multiplier $(i+2l)a'$ there, and a pole away from the roots survives differentiation. Thus one can arrange

$$
\deg_s\bigl(J_{t,s}(q,z)-cG^r\bigr)\le D-2 .
\qquad\text{(737)}
$$

This agrees at $s^{D+1},s^D,s^{D-1}$. The remaining coefficients change the outcome.

## A trinomial and the simplicity of a zero

**[Q0059](../../cases/Q0059.md), Theorem 269.** In a full solution $\beta\ne0$. To see the obstruction, if $\beta=0$ then (728) and $a=Y^2$ give

$$
a=t^N+\delta t^u+\gamma,\quad N=2A,\quad u=A-j,\quad\delta\ne0.
$$

The constant $\gamma$ is free at this precision. Put $w=s+(LN-1)/2$. Then $q=aw^2-B_0w+q_\ast$ with $B_0=L((N-u)\delta t^u+N\gamma)$ and $q_\ast$ constant by the discriminant bound. On $w=0$ we find

$$
B_0(t)z_t(t,0)=c\bigl(\Pi(-(LN-1)/2)-c_1t\bigr)^r .
$$

For $\gamma\ne0$ this forces $u=1$ by counting distinct roots of $B_0$. For $\gamma=0$ squarefreeness of $a$ also forces $u=1$. In the latter case $q-q_\ast=tF(w)+t^Nw^2$ where $F=\delta w(w-L(N-1))$. Since $r<N-1$, the term at $t^r$ requires

$$
\left(\frac{[t^r]z}{F^r}\right)'=\frac{c(-c_1)^r}{F^{r+1}},
$$

with derivative in $w$. The right side has nonzero residue at zero, from the $w^r$ term of $(1-w/(L(N-1)))^{-r-1}$.

For $\gamma\ne0$, even the leading equation with $u=1$ is impossible. This is where a theorem about **real** zeros applies although the original coefficients are complex. Write $M=N-1$, $s_\ast=(D+3)/2$, $\lambda=s_\ast-1/2$. Form

$$
\mathcal F=[X^{Ns_\ast}] (1+\delta X^M+\gamma X^N)^\lambda.
$$

By (724) the corresponding series with exponent $D/2$ has zero coefficients from $DA+1$ to $DA+N-2$. This includes $Ns_\ast-M$ and $Ns_\ast-N$. Both partial derivatives of $\mathcal F$ vanish, so weighted homogeneity also gives $\mathcal F=0$. With $(a) _ l$ the rising factorial, put $n=\lfloor s _ \ast/M\rfloor$. Solving $Mi+Nj=Ns_\ast$ in nonnegative integers gives

$$
\begin{aligned}
\mathcal F&=\binom{\lambda}{s_\ast}\gamma^{s_\ast}Z(-\delta^N/\gamma^M),\\
Z(X)&=\sum_{l=0}^n\frac{(1/2)_l\thinspace s_\ast!}{(Nl)!\thinspace(s_\ast-Ml)!}X^l .
\end{aligned}
$$

Thus $Z$ must have a multiple root. For $n=0$ the polynomial is one. For $n>0$ the following shows that all its roots are negative and simple.

* Dividing the coefficient of $X^l$ by $(a_0)_l$, $a_0>0$, is Schur–Szegő composition with the polynomial whose coefficients are $\binom nl/(a_0)_l$. By [the Laguerre expansion](#dlmflag) this is $n!L_n^{(a_0-1)}(-X)/(a_0)_n$. Its roots are simple and negative. Indeed the expansion gives the Rodrigues formula by the product rule. Integrating $d^n(e^{-x}x^{n+a_0-1})/dx^n$ against lower powers on $(0,\infty)$ gives zero by parts. With weight $e^{-x}x^{a_0-1}$, fewer than $n$ sign changes would contradict this orthogonality by testing the product of the linear factors at the changes of sign.
* [Kostov and Shapiro, Propositions 4, 5 and Theorem 6(ii)](#schurszego) show that the operation sends polynomials with all roots negative to ones with all roots negative and simple. A root forced by adding multiplicities and subtracting $n$ has multiplicity at most $n+1-n=1$. The other roots are simple by their theorem. Reversing coefficients before and after the operation preserves this property.
* Write $s_\ast=Mn+b_0$, $0\le b_0<M$. Group the factors of $(Nl)!$ by residue modulo $N$ and those of $s_\ast!/(s_\ast-Ml)!$ by residue modulo $M$. The first gives $N^{Nl}l!\prod_{h=1}^{N-1}(h/N) _ l$. Cancel $h=A$ against $(1/2) _ l$. The second gives $M^{Ml}\prod _ {h=1}^M(a _ h)  _  n/(a _ h)  _  {n-l}$ with $a_h=(b_0+h)/M$. Its $a_h=1$ contributes $n!/(n-l)!$. Thus $Z$ comes from $(1+X)^n$ by these operations, including at least one division, up to positive scalings.

This contradicts the required multiplicity. In particular the infinite family passing the first three tests cannot lift while keeping $a,p$ fixed.

## The fourth coefficient gives an exact differential

**[Q0060](../../cases/Q0060.md), Theorem 273.** There is no solution of (716)–(717) with the stated graph and $k\ge3$. It remains to handle $\beta\ne0$.

Put $q=\eta^{-2}$, with $t$ held independent of $\eta$. Use the branch

$$
s=\frac{\sqrt{1+\eta^2\tau}-\eta p/(2Y)}{\eta Y}.
$$

Write $\rho_2=r u_2$ and $\rho_3=r(u_3-\mathbf 1_{k=3}c_1t)$. Differentiation at fixed $\eta$ gives $\partial_t z=-cG^r/q_s$. In $z$ the coefficient at $\eta^{3-D}$ is rational in $t$ by parity of the square root powers. Consequently the coefficient in its derivative, divided by $-c/2$, must be a rational derivative. Expanding through the third correction to the leading term gives

$$
-\frac{L(L-1)(L+1)}6\frac{p^3}{a^{L+2}}
+L(L-1)\frac{p q_0}{a^{L+1}}
-(L-1)\rho_2\frac{p}{a^L}
+\frac{\rho_3}{a^{L-1}} .
\qquad\text{(756)}
$$

Let $C=[(\Theta a)^2/a] _ +$. Modulo derivatives one may replace $(\Theta a)f/a^{n+1}$ by $(\Theta+1)f/(n a^n)$ for $n>0$ by differentiating $tf/a^n$. Substitute $p=L\Theta a-a$ and $4q_0=L^2 C-2L\Theta a+a+\text{constant}$. Applying the replacement twice to the cubic term cancels the $\Theta^2 a$ terms of (756). The result, up to the nonzero factor $L^3(L-1)/12$, is $(3\Theta C-4\Theta^3a+E_0 a)/a^L$ with $\deg E _ 0\le\mathbf 1 _ {k=3}$. A primitive must have denominator dividing $a^{L-1}$ by squarefreeness. Thus

$$
3\Theta C-4\Theta^3a+E_0 a=aG_1'-(L-1)a'G_1 .
\qquad\text{(755)}
$$

Removing a multiple of $a^{L-1}$ from $G_1$ to avoid equal leading degrees gives $\deg G_1\le1+\mathbf 1_{k=3}$.

### Two equations of order three

The other equation is the symmetric square of (728). For the exact version of this operation see [Guttmann, Appendix A](#guttsquare). Here applying $\Theta$ preserves orders at infinity. Multiplying the error by $Y$ or $\Theta Y$ gives $O(1)$. Thus

$$
\begin{aligned}
C&=2\Theta^2a+2B\Theta a-4\nu a+O(1),\\
0&=\Theta^3a+3B\Theta^2a\\
&\quad+(2B^2+\Theta B-4\nu)\Theta a-4\nu B a+O(1).
\end{aligned}
$$

Insert the first line into (755), divide by two and subtract the second equation. This gives

$$
\begin{aligned}
\Delta a'+J_0 a&=O(t),\\
\Delta&=t^2\left(2\Theta B-2B^2-2\nu+\frac{(L-1)G_1}{2t}\right),\\
J_0&=t\left(4\nu B+(E_0-G_1')/2\right).
\end{aligned}
$$

Both coefficients are polynomials. Crucially $\Delta(0)=-2\beta^2\ne0$ and $e_0=\deg\Delta\le2+\mathbf 1_{k=3}<A$ since $A=3$ forces $k=D+1>3$.

For $u=\Theta Y/Y$ and $R=-tJ_0/(2\Delta)$, the two comparisons imply

$$
\begin{aligned}
\Theta u+u^2+Bu-\nu&=O(t^{-2A}),\\
u&=A+O(t^{-1}),\qquad u-R=O(t^{2-2A-e_0}).
\end{aligned}
$$

Hence $\Delta^2(\Theta R+R^2+BR-\nu)$ has order at most $\max(2e_0-2A,e_0+2-2A)<0$ in powers of $t$. It is polynomial since $R(0)=0$. It vanishes identically. A pole of $R/t$ away from zero must be simple with residue one, by comparing the derivative and square in this exact Riccati equation. At zero $R/t$ is regular. At infinity it is $A/t+O(t^{-2})$, so it needs $A$ finite poles. This contradicts $e_0<A$, completing the argument.

## Why the two small graph degrees are separate

The earlier comparison used $k\ge3$ to keep $t$ out of $\rho_2$. In the same ruled surface, the arguments in [Q0061](../../cases/Q0061.md) and [Q0062](../../cases/Q0062.md) treat the other two graph degrees. The following records the additional arguments used there.

### Quadratic graph

**[Q0061](../../cases/Q0061.md), Theorem 281.** In (716)–(717) there is no solution $q,z\in\mathbb C[t,s]$ with $G=s^2+u_0-c_1t$, $c_1\ne0$, $D=2r-1$, $r=A-2$, $A\ge4$. Set $\rho=r(u_0-c_1t)$. In (723) the top three coefficients of $G^r$ in $S$ are now $1,-(D+1)e,\binom{D+1}2 e^2+\rho$. Thus $p=L a'H-aH'$ as before with $H\ne0$ of degree at most one. Use

$$
\mathcal D=H\thinspace d/dt,\qquad \alpha=H',\qquad
a_j=\mathcal D^j a,\qquad C=[a_1^2/a]_+ .
$$

Equation (722) holds with $r u_2$ replaced by $\rho$. Its right side has degree $4A+1$, so after removal of the exceptional degree $(D+2)A$ we get $\deg G_0=2A+2$. As before $G_0=-2DL^2 a'H^2+a\psi$, now with $\deg\psi=2$. Substitution gives

$$
a\psi'-\tfrac D2 a'\psi
=DL^2(2a''H^2-C)+D(D+1)a\alpha^2+8\rho a+\kappa.
$$

Consequently, with $B=\Xi/H-\alpha$,

$$
\begin{aligned}
\Xi&=\frac{\psi}{4L^2},\qquad
\nu_0=\frac{\psi'-D(D+1)\alpha^2-8\rho}{4DL^2},\\
F&=H^2Y''+\Xi Y'-\nu_0Y
=(\mathcal D^2+B\mathcal D-\nu_0)Y=O(t^{-A}).
\end{aligned}
$$

The fourth comparison (756) uses $\rho_2=\rho,\rho_3=0$, since the top terms before translating $s$ are $s^{2L}+\rho s^{2L-2}$ and there are no odd powers. It takes no $t$-derivative of these coefficients. Modulo rational derivatives use $a_1 f/a^{n+1}\equiv(\mathcal D+\alpha)f/(n a^n)$ for $n>0$. Here are the three replacements in (756), with the common denominator $a^L$ removed **after** reduction.

$$
\begin{aligned}
p^3/a^{L+2}&\longmapsto
\frac{2L^2 a_3-3L\alpha a_2+L^2\alpha^2 a_1}{L+1}-\alpha^3a,\\
p q_0/a^{L+1}&\longmapsto
(L^2\mathcal D C-2L\alpha a_2+\alpha^2 a_1)/4,\\
-(L-1)\rho p/a^L&\longmapsto-(L\mathcal D\rho+\alpha\rho)a .
\end{aligned}
$$

The middle line uses $4q_0=L^2 C-2L\alpha a_1+\alpha^2a+\text{constant}$ from (717). The $a_2$ terms cancel. Replace $a_1/a^L$ by $\alpha/((L-1)a^{L-1})$ and divide by $L^3(L-1)/12$. The pole and degree argument of (755) gives

$$
\begin{aligned}
3\mathcal D C-4a_3+Ea&=aG_1'-(L-1)a'G_1,\qquad \deg G_1\le2,\\
E&=\frac{12}{L^3(L-1)}
\left(\frac{L\alpha^3}{12}-L\mathcal D\rho-\alpha\rho\right).
\end{aligned}
$$

Put $\epsilon=YF=O(1)$, $u=Y'/Y$. Differentiating $a=Y^2$ gives

$$
\begin{aligned}
C&=2a_2+2Ba_1-4\nu_0 a-4\epsilon+O(t^{-1}),\\
a_3+3Ba_2+(2B^2+\mathcal D B-4\nu_0)a_1
&-(4B\nu_0+2\mathcal D\nu_0)a\\
&=4B\epsilon+4Hu\epsilon+2\mathcal D\epsilon.
\end{aligned}
$$

Insert the first line in the equation for $G_1$, divide by two, subtract the identity for $a_3$ and multiply by $H$. This gives polynomials

$$
\begin{aligned}
\Delta&=H^2(2\mathcal D B-2B^2-2\nu_0)+(L-1)HG_1/2,\\
J&=H\left(4B\nu_0-4\mathcal D\nu_0+(E-G_1')/2\right),\\
\Delta a'+Ja&=H(-4B\epsilon-4Hu\epsilon+4\mathcal D\epsilon)+O(1)\\
&=-4\Xi\epsilon+O(t).
\end{aligned}
$$

In particular $\Delta=-2\Xi^2+O(t^3)$ has degree four and $J$ has degree at most three. For $R_0=-J/(2\Delta)$ this implies

$$
u-R_0=\frac{\epsilon}{\Xi a}+O(t^{-2A-3})=O(t^{-2A-2}).
$$

For $\mathcal R(v)=H^2(v'+v^2)+\Xi v-\nu_0$ one has $\mathcal R(u)=\epsilon/a$. The term $\Xi(u-R_0)$ cancels this error to order $O(t^{-2A-1})$, and the differentiated error and the difference of squares times $H^2$ are already of that order. Thus the polynomial $\Delta^2\mathcal R(R_0)=O(t^{7-2A})$ vanishes. The weaker bound $O(t^{8-2A})$ would leave $A=4$ open.

Away from the zeros of $H$ all poles are simple of residue one. At a zero $\xi$ of $H$, the denominator before cancellation equals $-2\Xi(\xi)^2$ up to a nonzero factor. A pole there requires $\Xi(\xi)=0$. Then $\Xi/H^2$ and $\nu_0/H^2$ have poles of order at most one and two, respectively. A pole of $R_0$ of higher than first order would make $R_0^2$ the unique most singular term after division by $H^2$. All poles are therefore simple. Since $R_0=A/t+O(t^{-2})$, their residues sum to $A$. If an exceptional pole occurs, at most three ordinary poles remain, so its residue is a positive integer. Partial fractions now give $R_0=S'/S$ for a polynomial $S$ of degree $A$. Now $(a/S^2)'=O(t^{-2A-2})$, so scaling $S$ to be monic gives $a-S^2=O(t^{-1})$. Hence $a=S^2$, contradicting squarefreeness.

The pole check matters even at high precision. For $A=4$, $R_0=4/t+1/t^2$ and $a=[t^8\exp(-2/t)]_+$ satisfy $a'/(2a)-R_0=O(t^{-10})$ and the residue sum. The double pole precludes a logarithmic derivative. This only tests the inference from residues and approximation.

### Linear graph

**[Q0062](../../cases/Q0062.md), Theorem 283.** Use the graph equation as the new coordinate $s$. Then $A=D+3$, $J_{t,s}(q,z)=c s^{D+1}$ and $\deg p=2A+1$, so (717) changes. A quadratic auxiliary polynomial now allows two exceptional poles. In the last case, after the local restrictions on the two residues, the comparison requires $a-Y_\ast^2=O(t^{-2})$ with $Y_\ast=t^{\lambda_0}(t-1)^{\lambda_1}S(t)$ at infinity. Here $S$ is a nonzero real polynomial, $\lambda_i>0$, $\lambda_0+\lambda_1$ is integral and neither $2\lambda_i$ is integral. The $t^{-1}$ coefficient of $Y_\ast^2$ is a nonzero constant times

$$
\int_0^1 x^{2\lambda_0}(1-x)^{2\lambda_1}S(x)^2\thinspace dx .
$$

Indeed for $S^2$ replaced by $t^j$, the two expressions have the same ratio $(2\lambda_0+j+1)/(2\lambda_0+2\lambda_1+j+2)$ when $j$ increases by one, and neither initial value is zero. Positivity contradicts the required vanishing.

Together these exclude $m=k$ under the full hypotheses above ([Q0062](../../cases/Q0062.md), Corollary 284). The [later calculation](elimination.md) uses a different expansion, for $m<k$ with two groups of roots.

## Sources

### BesselOld

H. L. Krall and Orrin Frink. [A New Class of Orthogonal Polynomials: The Bessel Polynomials](https://www.jstor.org/stable/1990516). Transactions of the American Mathematical Society 65 (1949), 100–115. [Text](https://zhanghanjun.weebly.com/uploads/9/5/0/0/9500832/a_new_class_of_orthogonal_polynomials_the_bessel_polynomials.pdf#page=3), (2), p. 101, and §11, pp. 107–108, especially the exceptions to the parameter range. [DOI](https://doi.org/10.1090/s0002-9947-1949-0028473-1).

### DLMFLag

NIST Digital Library of Mathematical Functions. [Explicit Representations](https://dlmf.nist.gov/18.5#E12), §18.5, (18.5.12), consulted 16 December 2026.

### SchurSzego

Vladimir Kostov and Boris Shapiro. [On Schur-Szegő composition of polynomials](https://arxiv.org/abs/math/0605377v1). Preprint, v1 (2006), pp. 1–2, Propositions 4 and 5, definition of A-roots and B-roots and Theorem 6(ii).

### GuttSquare

Anthony J. Guttmann. [Lattice Green functions in all dimensions](https://arxiv.org/abs/1004.1435v1). Preprint, arXiv v1 (2010), Appendix A, (52)–(53), p. 26, for the symmetric square of a scalar differential equation of order two.
