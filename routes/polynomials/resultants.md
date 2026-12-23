# What does a resultant measure?

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

A resultant of two level equations can count preimages of a plane map, while a resultant of two derivatives can detect failure of immersion in a moving coordinate. These uses require different parameters and boundary hypotheses. The second leads to an equality problem in [Q0024](../../cases/Q0024.md).

## Two parameters, one parameter, one slice

For complex polynomials $f,g$ of positive degree in each variable, assume that the leading coefficient in each variable is a nonzero constant. [Sakkalis, Theorem 1](#sakkalis) uses **independent** $u,v$ and the two resultants

$$
A(x,u,v)=\mathop{\mathrm{Res}}\nolimits_y(f-u,g-v),\qquad
B(y,u,v)=\mathop{\mathrm{Res}}\nolimits_x(f-u,g-v).
$$

The conditions $\deg_x A=0$, $\deg_y B=0$, algebraic dependence of $f,g$ and $J(f,g)\equiv0$ are equivalent. A common root of the specialized polynomials represents a point of the indicated level since leading coefficients survive specialization. Dropping this last property allows spurious factors. For $xy+1,xy+2$ the Jacobian vanishes identically, while the eliminated equations retain factors $x$ and $y$ respectively. In the opposite direction the linear resultants and inverse formula of §4, Lemma 2 and Proposition 1 assume bijectivity. This matters when the goal is to deduce bijectivity.

**A qualification to Theorem 2 on p. 478.** With $h$ irreducible in place of $g$, under the same positivity and leading coefficient assumptions, write

$$
p(y,u)=\mathop{\mathrm{Res}}\nolimits_x(f-u,h)=\sum_{j=0}^{\lambda} p_j(u)y^j,
\qquad q=\deg_x h.
$$

The conditions (i)–(iii) are equivalent. They say $\lambda=0$, $h\mid J(f,h)$ and $h\mid f-u_0$ for a unique $u_0$. Indeed on the smooth locus of $h=0$ the middle condition says that $f$ has zero differential along the curve, hence is constant in its function field in characteristic zero. Conversely divisibility gives the differential condition. The product over the $q$ roots of $h$ in $x$ then gives $p(y,u)=c(u-u_0)^q$ with $c\ne0$. If $\lambda=0$, the values of $f$ on the irreducible curve belong to the finite zero set of the nonzero polynomial $p_0$, so there is only one such value.

The printed (iv) only specifies **$p_0(u)$**. The proof gives (iii) $\Rightarrow$ (iv). The reverse implication fails as written. For the determinant convention on p. 474 take

$$
f=x+2y,\qquad h=x+y,\qquad
p(y,u)=u-y,\qquad p_0(u)=u.
$$

Here $q=1$ and (iv) holds, yet $\lambda=1$ and $J(f,h)=-1$. Requiring the power identity for the full $p$ restores equivalence. This check concerns that one statement. The final conjecture in §5 about a constant resultant at a fixed value and a zero of the Jacobian is a separate question.

## Three uses of leading coefficients

* [Magnus, §2](#magnus) works with **total** degrees $m,n\ge2$ and constant Jacobian, including zero. If $(m,n)=1$ the constant is zero and both polynomials are functions of the same affine linear polynomial. Write the homogeneous components as $f_i,\varphi_i$, with $m\ge n$. Formula (2) expresses the components $f_{m-\mu}$ by expanding fractional powers of the other polynomial through $\mu=m+n-3$. For $\mu\ge m$ in this range the left side is zero after translation. Coprimality first gives a common linear root $h$ of the top forms. If one of the lower components lacks the required power of $h$, Magnus constructs auxiliary coefficients $P_\mu$ of a fractional power. In (17)–(19) a block of consecutive coefficients in the indicated progression vanishes modulo $h$. Running the recurrence backwards gives the contradiction $h\mid P_0=1$. The [weighted formula](newton.md#leeli) changes the grading. A degree in one variable need not be the total degree.
* [Kuo and Parusiński, Theorem C and Lemma 3.1](#kuopar) organize the simple Puiseux roots of a product $fg$ by contact. The relevant roots to count are those of the Jacobian outside $fg=0$. On a segment with multiplicities $p,q$ from the two factors, increasing contact by $e$ changes the two orders by $(pe,qe)$. The determinant $\nu_f q-\nu_g p$ stays fixed. At a split, write these determinants as $\Delta_i$ for the directions $z_i$. For a split with some $\Delta_i\ne0$, their rational function $\sum_i\Delta_i/(z-z_i)$ has poles at the noncollinear directions. Denote its total numbers of finite zeros with multiplicities and poles by $m(B),n(B)$ for the split $B$. For a collinear direction $c$ use its zero multiplicity $m_B(c)$, zero if regular and nonvanishing. To count the polar roots above $c$ bounded by the cover in Definition 2.8, add to $m_B(c)$ the sum of $n(\bar B)-m(\bar B)$ over the first noncollinear splits in that cover. Their §5 explains why the contact tree can still miss the exact departure of a polar root. When the Jacobian is a monomial in the parameter, it has no roots in the other variable over the Puiseux field.
* [Chau, (2.5), (2.8), Definitions 2.2 and 3.4, Remark 3.5(iv)](../curves/fibers.md#chau99) separates branches at infinity for a Keller map into types according to the two orders and the survival of a parameter. A noninvertible map must have a dicritical expansion where both outputs remain finite and at least one limit varies. Compare the rational substitutions in [Peretz, Theorems 2.1 and 2.3](#peretzphantom). For Theorem 2.1 the degrees in the second variable must both equal the degree of the map. Generic linear changes at source and target arrange this. Only the substitution and polynomial extension are needed here.

The groups in [Q0021](../../cases/Q0021.md)–[Q0023](../../cases/Q0023.md) concern a **general level of the first component** for a pair with monomial determinant. They use both differences between roots and the way a root changes with the chosen level. The local argument below illustrates why that derivative is helpful.

## A sharpness problem for derivatives

In [Q0024](../../cases/Q0024.md), Theorem 86 the input consists of **polynomials** $p,q\in\mathbb C[t,Y]$ with degrees $B,D\ge2$ in $Y$, and

$$
J_{t,Y}(p,q)=ct^{L-1},\qquad c\ne0,\quad L\ge1,\qquad
\ell=[Y^B]p,\qquad H=\frac{\deg_t\ell}{B}>L.
$$

Put $r=H-L$, $N=[\mathbb C(t,Y):\mathbb C(p,q)]$. The project bound is

$$
k=\deg_t\mathop{\mathrm{Res}}\nolimits_Y(p_Y,q_Y)\le H(BD-1).
\qquad\text{(182)}
$$

Equality would give integers $H,r$ and a counterexample of geometric degree at most $N/r$. If $\ell$ is a monomial there is a direct reconstruction of degree $N/r$. Conversely any counterexample yields equality with $\ell=t^{HB}$, even with $L\ge2$. Thus the conjecture asks for **strict** inequality throughout this class. This is a reduction. Neither a sharp example nor a proof of strictness is known here.

### Where the degree is lost

Set $s=1/t$, $v(s)=1$ and use a Puiseux field at zero. Put

$$
\begin{aligned}
\psi&=-[Y^{B-1}]p/(B\ell),\qquad U=\ell^{-1/B},\\
(P,Q)(s,W)&=(p,q)(t,\psi+UW),\\
J_{s,W}(P,Q)&=-cs^{-L-1}U,\qquad v(J)=r-1.
\end{aligned}
$$

The first component is monic and centered in $W$. Scaling the variable in the resultant contributes exponent $(B-1)(D-1)$ and scaling the derivatives contributes $(D-1)+(B-1)$. Hence

$$
v\mathop{\mathrm{Res}}\nolimits_W(P_W,Q_W)=H(BD-1)-k.
$$

The valuation calculation in Lemma 87 proceeds as follows. For a transcendental $z$ take the roots $W_i$ of $P=z$. Group them by equal pairs

$$
w_i=v(\partial_z W_i),\qquad
\phi_i=[W_i]_{\lt w_i},\qquad I=(\phi_i,w_i).
$$

The truncation keeps terms of strictly smaller order. Write $n$ for the number of groups and $m_I$ for the size of $I$. The first coefficient depending on $z$ occurs at $w_i$ and is transcendental over $\mathbb C$. Thus after $W=\phi_I+s^{w_I}Z$ the first polynomial $P_I$ has regular coefficients. Otherwise a negative leading term would survive substitution. Its specialization $F_I$ is nonconstant. The simple roots of $F_I=z$ lift uniquely, giving exactly the group, so $\deg F_I=m_I$. Roots in different groups have contact strictly smaller than the two corresponding $w_i$.

Taking the minimum coefficient valuation of the product for $P-z$ in this coordinate gives

$$
0=\sum_j\min\lbrace w_i,v(W_i-W_j)\rbrace,\qquad v(0)=+\infty.
$$

Thus $w_i\ge0$, strictly if $n>1$. For $n=1$ we get $w_i=0$ and centering gives $\phi_i=0$. On each root

$$
\frac{d}{ds}Q(s,W_i)=-J_{s,W}(P,Q)\thinspace\partial_z W_i
$$

has order $r-1+w_i>-1$. Hence $Q(s,W_i)$ has no pole. The transcendental coefficient argument gives regularity of $Q_I$ as well.

In group $I$ the derivative $P_{I,Z}$ has $m_I-1$ bounded roots with multiplicity, by reduction to $F_I'$. Let $\nu_I$ be the sum of the orders of $Q_{I,Z}$ at those roots. It is nonnegative. The remaining $n-1$ roots $C_j$ of $P_W$ lie outside all these disjoint groups. There $P(s,C_j)$ has a pole of order $d_j>0$. Indeed, for the closest $W_i$ put $h=v(C_j-W_i)<w_i$. Replacing $w_i$ by $h$ in the sum above gives the order at $C_j$, strictly negative. A cancellation raising another contact above $h$ would contradict maximality.

Compute $\mathop{\mathrm{Res}}\nolimits _ W(P-z,P_W)$ from either side. The order at $W_i$ of $P_W$ is $-w_i$, while the bounded critical values minus $z$ have order zero. Therefore $\sum_jd_j=\sum_I m_I w_I$. At the other critical points $C_j$ we have $v(P_s)=-d_j-1$ by differentiation, so $v(Q_W)=r+d_j$ by the Jacobian equation. In a group, $Q _ W=s^{-w _ I}Q _ {I,Z}$. Adding the contributions gives

$$
\begin{aligned}
v\mathop{\mathrm{Res}}\nolimits_W(P_W,Q_W)
&=\sum_j(r+d_j)+\sum_I\big(\nu_I-(m_I-1)w_I\big)\\
&=(n-1)r+\sum_I(w_I+\nu_I).
\end{aligned}
\qquad\text{(184)}
$$

In particular the valuation is zero precisely when $P,Q$ are regular and their specialized $W$ derivatives are coprime. One direction uses $n=1$ and centering. For the other, $P_W$ has unit leading coefficient even when the degree of $Q_W$ drops. Integrality of $k=H(BD-1)$ now forces $B\mid\deg_t\ell$ since $\gcd(B,BD-1)=1$.

### Reconstruction when the leading coefficient is a monomial

Suppose $\ell=\kappa t^{HB}$ and equality holds. Then $U=\kappa^{-1/B}s^H$ and the two regular Laurent polynomials are polynomials. Write $P_0,Q_0$ for the specializations. Rotating $s$ by a root of $X^r=1$ preserves the determinant including the chain factor, and preserves $P_0,Q_0$. If the first difference is $s^j(R,S)$, comparing determinants in order $j-1$ gives

$$
R Q_0'-S P_0'=0.
$$

Coprimality forces $P_0'\mid R$, impossible for a nonzero $R$ of degree at most $B-2$. Then $S=0$ as well. Thus

$$
(P,Q)(s,W)=\mathcal F(s^r,W),\qquad
J(\mathcal F)=-c\thinspace\kappa^{-1/B}/r .
$$

Why must this map be noninvertible? In fact even for general $\ell$ under equality,

$$
\mathbb C(t)\cap\mathbb C(p,q)=\mathbb C.
\qquad\text{(188)}
$$

A ratio $A_1(p,q)/A_2(p,q)$ with coprime target polynomials can have common divisors after substitution only on $t=0$. Any such curve maps into the finite intersection $A_1=A_2=0$, so the Jacobian vanishes there. If the reduced ratio depends only on $t$, both original polynomials after substitution depend only on $t$. A nonconstant one would have a pole at infinity, impossible since one can set $W=0$ in the regular pair. An inverse for $\mathcal F$ would put $t^{-r}$ in this intersection. The field extension from $(s^r,W)$ to $(t,Y)$ has degree $r$, giving the claimed $N/r$.

For the reverse implication start with a counterexample $F$ with both components monic in $y$ after linear changes and scaling. A linear component would give a triangular inverse. Use a dicritical series as in [Chau, pp. 290–291 and 296](../curves/fibers.md#chau99) to get

$$
(p,q)(t,Y)=F(t^{-r},\Phi(t)+t^H Y)\in\mathbb C[t,Y]^2
$$

with $r>0$ and $\Phi$ Laurent polynomial. The absence of negative powers follows from finiteness of both components along the series, including its free parameter. The determinant is $-rJ(F)t^{H-r-1}$, so $H-r=L\ge1$. Replacing $t$ by $t^2$ doubles $H,r,L$ if needed. We have $\ell=t^{HB}$. The centering substitution recovers $F(s^r,\psi_F(s^r)+W)$, with $\psi_F$ the center of the first component in $y$. This is regular and its specialization is immersive because $F$ is Keller. Formula (184) gives equality. This proves the equivalence already in the monomial subclass.

### What changes when the leading coefficient has other zeros?

The regular series at infinity can now have poles or branching elsewhere. Here is the additional argument of [Q0024](../../cases/Q0024.md), using the branch criterion of [Q0017](../../cases/Q0017.md) as an input.

**Find a parameter.** Form the coefficient vector $a(t)$ of the centered pair and all its rotations $a_\zeta(t)$ induced by $W\mapsto\zeta W$ for $\zeta^B=1$. Include the leading one. The coefficients in $Z$ of $\prod_\zeta(1+Z\cdot a_\zeta(t))$ lie in $\mathbb C(t)$. By factorization they cannot all be constant since that would make the pair constant in $t$. They generate a field $\mathbb C(f(t))$ by Lüroth's theorem. Let $d=\deg f$ and take $f(\infty)$ finite.

**Compute its local degree.** The first nonconstant term of $a$ has order $r$ by the same comparison with $P_0',Q_0'$ as above. The rotations of the specialization are distinct since a symmetry would kill both derivatives at zero. The product still varies at order $r$, as seen by reducing its first variation modulo each initial linear factor. Thus the local degree of $f$ at infinity is at most $r$. Conversely a primitive $u(s)$ of $-cs^{-L-1}U$ vanishing at zero has order $r$. Write $u=\rho^r$ in a local coordinate $\rho$. All $r$ substitutions $\rho\mapsto\omega\rho$, $\omega^r=1$, preserve the determinant with its chain factor and hence the pair by the first difference argument. Hence the expansion of $f$ contains only powers of $\rho^r$. This gives local degree exactly $r$.

**Descend along the parameter.** For two points in a general fiber of $f$ the corresponding normalized pairs agree up to rotation. In the original variable the change has the form $Y'=\psi(t')+\lambda(Y-\psi(t))$. The determinant gives $(t')^{L-1}(dt'/dt)\lambda=t^{L-1}$. It follows that one may define a pair by the following identity.

$$
(R,S)(f(t),Z)=(p,q)\left(t,\psi(t)+\frac{f'(t)}{t^{L-1}}Z\right)
\qquad\text{(187)}
$$

The right side is constant along the general fiber coefficient by coefficient and descends to a rational pair, polynomial in $Z$, with Jacobian $c$ and geometric degree $N/d>1$ by (188).

**Use the branch criterion.** At a base point $\beta$, [Q0017](../../cases/Q0017.md) collects in $E_\beta$ the least indices of branches of $R=z$ for which $S$ is finite and unramified. The [index argument on the projective line](base.md#no-cover-works-at-every-point) applies here. Both fiber degrees are at least two and the Jacobian is a nonzero constant. In the notation there $E_\beta=A_\beta$, and [the function on the base](base.md#finite-values-of-a-function-on-the-base) has only one pole if no set is empty. Thus $T=\lbrace\beta:1\notin E_\beta\rbrace$ is nonempty and has size one if all $E_\beta$ are nonempty. One exceptional point suffices for reconstruction with degree factor one. Two suffice if one has an available index $e$, with degree factor $e$. For other base curves see [pairs over a coefficient curve](base.md).

**Count ramification.** At $f(\infty)$ index one works, since $f'/t^{L-1}$ has order $H$ at infinity in $t$ and the normalized leading coefficient is a unit. At any $t_0\ne0,\infty$ the local degree of $f$ belongs to $E_{f(t_0)}$. Substitute $Z=(y-t^{L-1}\psi)/f'$ in (187) to get the regular pair $(p,q)(t,t^{1-L}y)$, then apply the local criterion. An empty set is therefore possible only at $f(0)$ with total ramification. Each other exceptional value costs at least $d/2$ in ramification since all its indices are at least two. At most one fits in the remaining $d-1$. After subtracting $r-1$ at infinity, at most $d-r$ remains, so that value has at least $r$ distinct preimages and some index at most $d/r$. This yields a polynomial counterexample of degree at most $(N/d)(d/r)=N/r$.

Here and in the case studies, *degree* in such a product is the number of points over a general value. The argument needs the affine plane in (188), the two-variable derivative on a single level, and the global pole removal criterion. A comparison of the degrees of the leading terms by itself would miss all three.

## Sources

### Sakkalis

Takis Sakkalis. [On relations between Jacobians and resultants of polynomials in two variables](https://doi.org/10.1017/S0004972700015306). Bulletin of the Australian Mathematical Society 47 (1993), 473–481. §3, Theorems 1 and 2, Remark 1, pp. 475–478, §4, Lemma 2 and Proposition 1, pp. 479–480, §5 on p. 481. The fourth condition of Theorem 2 as printed is insufficient for the converse above.

### Magnus

Arne Magnus. [On polynomial solutions of a differential equation](https://doi.org/10.7146/math.scand.a-10443). Mathematica Scandinavica 3 (1955), 255–260. §2, theorem on p. 256, equations (2)–(5) and (17)–(19). Magnus attributes (2) to his earlier paper.

### KuoPar

Tzee-Char Kuo and Adam Parusiński. [Newton-Puiseux Roots of Jacobian Determinants](https://arxiv.org/abs/math/0211408v1). 2002 preprint. Introduction, p. 2 for the simple root assumption, §2, pp. 5–7, Definition 2.8 and Theorem C, Lemma 3.1 on pp. 8–9, §§4–5 for the count and its limitations.

### PeretzPhantom

Ronen Peretz. [Picard theorems for Keller mappings in dimension two and the phantom curve](https://arxiv.org/abs/1208.6108v3). 2013 preprint. §2, Theorems 2.1 and 2.3, Definition 2.4, Theorem 2.5 and Proposition 2.6, pp. 3–9. For the exponent in the determinant see also the [comparison with boundary ramification](../finite-maps/pullbacks.md#which-part-of-the-data-at-infinity).
