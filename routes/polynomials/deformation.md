# The first pole that can survive specialization

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

When a polynomial $R$ admits a rational solution to $J(R,S)=1$, a pole on one component of a reducible fiber can obstruct a [polynomial solution](exactness.md#what-periods-can-detect). The order of a pole in the **deformation parameter** gives a sharp test for deforming a composite $h(R)$. Suppose $R$ is nonconstant and primitive and $P,Q$ satisfy the [formal Jacobian hypotheses](#why-two-orders-still-give-a-polynomial) of [Q0084](../../cases/Q0084.md). A pole of order at most two in $Q$ forces a polynomial mate for $R$. Order three allows a formal deformation with collisions.

For comparison, [Krasiński, Theorem B](#krasmatrix), gives a matrix test over $\mathbb C$ for a fixed first component monic of $y$-degree and total degree $m\ge2$, with reduced fibers and positive $y$-degree of its $x$ derivative. The test asks for a mate of $y$-degree at most $m$. Here we start with a solution and allow the degree of its coefficients to grow. The special fiber may even be nonreduced.

Let $k$ be algebraically closed of characteristic zero, $K=k((t))$, and use $J$ for the determinant in $x,y$. The difference between

$$
k[[t]][x,y]\ \subset\ k[x,y][[t]]
\qquad\text{(1190)}
$$

is a **uniform** bound on the degrees of all coefficients in $t$. On the right the reductions modulo every $t^n$ are polynomial. The example below lives on the right and gives a [closed bidisc collision](../arithmetic/bidisc.md). Either uniform polynomiality in (1196) or the [alternative hypotheses of Proposition 437](../finite-maps/intersection.md#when-one-polynomial-would-suffice) would give a polynomial counterexample. Both remain open.

## Why two orders still give a polynomial

**Lemma 430 and Proposition 431.** Suppose $R\in k[x,y]$ is nonconstant and primitive, so $k(R)$ is relatively algebraically closed in $k(x,y)$. Let

$$
P\in k[x,y][[t]],\quad P_0=h(R),\quad
Q\in k[x,y] ((t)),\quad J(P,Q)=1
$$

with $h\in k[T]$ nonconstant. Subscripts denote coefficients in $t$. Then $J(R,S)=1$ has a solution in $k[x,y,1/h'(R)]$. It has a polynomial solution if $h$ is linear **or** the pole of $Q$ in $t$ has order at most two.

**Clearing negative powers.** Put $a=h'$. If $J(R,F)=0$ then algebraic dependence in characteristic zero and primitivity give $F\in k(R)$. In $A=k[x,y,1/a(R)]$ this means $F\in k[R,1/a(R)]$, since a reduced denominator vanishing at a finite value forces a pole above it. Solve $h(U)=P$ in $A[[t]]$ starting with $U_0=R$, using the unit $a(R)$. If $Q$ starts at $t^{-j}$ with $j>0$, its leading coefficient commutes with $R$ under the Jacobian. Write it as $q(R)$ and subtract $t^{-j}q(U)$. This preserves the Jacobian since $a(U)$ is a unit. Repeat until regular, then take $S=a(R)Q^{\rm reg}_0$. For linear $h$ this already gives a polynomial. For pole order at most one the direct identity, allowing $q=0$, is

$$
1=J(R,a(R)Q_0-q'(R)P_1),\qquad Q_{-1}=q(R).
\qquad\text{(1191)}
$$

**Order two.** Write $Q_{-2}=q(R)$ with $q$ polynomial and $b=q'/a$. The subtractions now have coefficients $q(U)$ and $f(U)$ at orders $-2$ and $-1$, with $f$ rational. Suppress evaluation of one-variable functions at $R$. Use $aU_1=P_1$ and $aU_2=P_2-a'U_1^2/2$ to obtain

$$
\begin{aligned}
Q_{-1}&=bP_1+f,\\
S&=aQ_0-q'P_2-\tfrac12 b'P_1^2-f'P_1,\qquad J(R,S)=1.
\end{aligned}
\qquad\text{(1192)}
$$

The only possible finite poles of $f$ are poles of $b$. At one of order $m$ of $b$, say $c$, the identity $P_1-\rho=Q_{-1}/b$ with $\rho=-f/b$ shows that $\rho$ is regular there. Moreover $P_1-\rho$ vanishes along **each** irreducible factor of $R-c$ to at least $m$ times its multiplicity. Now

$$
\begin{aligned}
\tfrac12 b'P_1^2+f'P_1
&=\tfrac12 b'(P_1-\rho)^2-b\rho'(P_1-\rho)\\
&\quad+\tfrac12 b'\rho^2+f'\rho .
\end{aligned}
$$

The first line is regular since $2m\ge m+1$. The second has a principal part depending only on $R$. Add this principal part to $S$ for every such $c$. The result has no finite divisorial pole and still has Jacobian one with $R$, as required.

## Making the third coefficient different on two components

Take $u=x^2y$, $V=1+u$ and $R=xV$. It is primitive since $k(x,y)=k(R,x)$, and has no critical points. Its rational mate $1/(2x^2)$ cannot be made polynomial. Any correction would belong to $k(R)$ and would need a pole over $R=0$ to cancel the pole at $x=0$. This would introduce one on $V=0$.

**Lemma 432.** Set

$$
\begin{aligned}
p&=R^2+tV+t^2y(2V-1)/6,\\
q&=R^3+\tfrac34 tR(2V-1)\\
&\quad+\tfrac18 t^2xy(4u^2+6u+5)+\tfrac14t^3xy^2 .
\end{aligned}
\qquad\text{(1193)}
$$

Take $s^2=p$ with $s_0=R$ over $k(x,y)[[t]]$. Then

$$
q-s^3+\tfrac34 ts=-\frac{t^3}{32Rx^2}+O(t^4).
\qquad\text{(1194)}
$$

The exact Jacobian is $J(p,q)=-t^3D/8$ with

$$
D=1+\frac{ty}{6}(32u^3+44u^2-18u+5)
-\frac{t^2y^2}{3}(4u-1).
\qquad\text{(1195)}
$$

**Derivation.** With $p=R^2+tA+t^2B$, the coefficients of orders two and three of $s^3-3ts/4$ are respectively

$$
\tfrac32 RB+\frac{3(A^2-A)}{8R},\qquad
\frac{3(2A-1)B}{8R}+\frac{3A^2-2A^3}{32R^3}.
$$

Choose $A=V$, equal to one on $x=0$ and zero on $V=0$. This makes $A^2-A$ divisible by $R$. At order three use $3V^2-2V^3=V^2-2R^2y$. Subtract $V^2/(32R^3)=1/(32Rx^2)$ and use $B=y(2V-1)/6$. The remaining expression is $y((2V-1)^2-1)/(16R)=xy^2/4$. The terms of orders zero and one give those in (1193) directly. This proves (1194). Now $J(R^2,-1/(32Rx^2))=-1/8$ gives order three of the Jacobian. Orders four and five are $J(p_1,q_3)+J(p_2,q_2)$ and $J(p_2,q_3)$, giving (1195) by expansion. The [exact check](../../tools/check_cusp.py) includes both computations.

## A correction of degree five

**Theorem 433.** The right side of (1190) admits a pair satisfying

$$
\begin{aligned}
P_0=R^2,\quad Q_0=R^3,\quad J(P,Q)&=-t^3/8,\\
Q-P^{3/2}+\tfrac34 tP^{1/2}&=-\frac{t^3}{32Rx^2}+O(t^4),
\end{aligned}
\qquad\text{(1196)}
$$

where $(P^{1/2})_0=R$. In the following construction both components generate the same extension of degree five over $K(x,y)$. Thus normalizing to Jacobian one by replacing $Q$ with $-8t^{-3}Q$ attains pole order three, while $R$ has no polynomial mate.

Integrate (1195) in the second variable and invert at the identity.

$$
\begin{aligned}
H(x,z)&=\int_0^zD(x,v)\thinspace dv,\qquad H(x,Y)=y,\quad Y_0=y,\\
(P,Q)&=(p(x,Y),q(x,Y)).
\end{aligned}
\qquad\text{(1197)}
$$

Since $H(x,z)\equiv z\bmod t$, this gives unique polynomial coefficients successively. The chain rule with $Y_y=D(x,Y)^{-1}$ gives the required determinant. Substitution leaves the third coefficient of (1194) unchanged.

The leading coefficient in $z$ of the quintic $H$ is $16tx^6/15$. The polynomial $H(x,Z)-y$ is irreducible over $K(x)[Z,y]$ since the quotient is $K(x)[Z]$, and is primitive in $Z$ over $K(x)[y]$. Thus $Y$ has degree five. The second-variable degrees of $p,q$ are two and three, so neither value lies in the base by linear independence of $1,Y,\ldots,Y^4$. Since five is prime either generates the extension.

## Two lifts at every precision

**Theorem 434.** Every pair in $k[x,y][[t]]^2$ satisfying (1196) identifies two points $a(t),b(t)\in k[[t]]^2$ with

$$
a(0)=(1,0),\quad b(0)=(-1,-2).
\qquad\text{(1198)}
$$

Indeed $R=1$ at both centers. All coefficients of the chosen square root are regular there. Define

$$
Z=t^{-3}(Q-P^{3/2}+3tP^{1/2}/4),\qquad
(P_0,Z_0)=(R^2,-1/(32Rx^2)).
\qquad\text{(1199)}
$$

Then $J(P,Z)=-1/8$. Solve $(P,Z)=(1,-1/32)$ formally from either center, since the Jacobian is invertible. The root is one on both solutions, so $Q=1-3t/4-t^3/32$ at both. The centers distinguish the two lifts at every precision.

Were (1196) realized on the left of (1190), $(P,-8t^{-3}Q)$ would be polynomial over $K$ with a collision. The finitely generated field of its coefficients and the two input points embeds into $\mathbb C$. The quintic construction fails this requirement. Even [rational changes of the outputs](../finite-maps/intersection.md) cannot supply one nonconstant polynomial in the inputs. A [different correction of degree three](correction.md) gives the same initial data.

## Sources

### KrasMatrix

T. Krasiński. [Matrix identities connected with the jacobian conjecture](https://arxiv.org/abs/alg-geom/9401004v1). Version 1 (1994), main assumptions, p. 1, Theorem B, pp. 4–5. Compare Theorem A, p. 2, for the coordinate question.
