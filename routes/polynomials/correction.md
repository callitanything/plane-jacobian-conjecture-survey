# When a formal correction exists

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

The [quintic correction](deformation.md#a-correction-of-degree-five) removes a factor from a Jacobian by solving for a new input. The existence criterion in [Q0085](../../cases/Q0085.md) reduces formal solvability to $J(S,T)=2S^2$ and $S^2\mid T(T-1)$. A cubic equation gives a solution, unique up to reparametrization. The reparametrization can have unbounded degree in the plane variables.

Fix an algebraically closed field $k$ of characteristic zero, $A=k[x,y]$, $K=k((t))$, $S,T\in A$ with $S$ nonconstant, an integer $e\ge1$ and $\tau=t^e$. Seek $P,Q\in A[[t]]$ satisfying

$$
\begin{aligned}
P_0&=S^2,\quad Q_0=S^3,\quad J(P,Q)=-\tau^3/8,\\
L&=16\lbrace P(P-3\tau/4)^2-Q^2\rbrace/\tau^3\in A[[t]],\quad L_0=T .
\end{aligned}
\qquad\text{(1217)}
$$

Here a subscript zero means specialization at $t=0$. A useful case is

$$
V=1+x^2y,\quad R=xV,\quad e=1,\quad S=R,\quad T=V^2 .
\qquad\text{(1218)}
$$

In this case (1217) is equivalent to [(1196)](deformation.md#a-correction-of-degree-five). Indeed write $r^2=P$, $r_0=S$ over $k(x,y)[[t]]$ and factor the difference of squares to get

$$
Q=r^3-\tfrac34\tau r-
\frac{\tau^3 L}{16(r^3-3\tau r/4+Q)} .
\qquad\text{(1219)}
$$

The denominator inside the parentheses starts at $2S^3$, and $V^2/R^3=1/(Rx^2)$. Conversely [(1196)](deformation.md#a-correction-of-degree-five) makes the numerator in the definition of $L$ divisible by $t^3$ with the required coefficient, already in $A[[t]]$. Thus [Theorem 434](deformation.md#two-lifts-at-every-precision) would give a counterexample from a solution of **uniformly bounded** degree in $x,y$ for (1218).

## The surface test

**Theorem 442.** A formal solution of (1217) exists if and only if

$$
J(S,T)=2S^2,\qquad S^2\mid T(T-1).
\qquad\text{(1220)}
$$

Equivalently, put $Z=T(T-1)/S^2$. The triple $(S,T,Z)$ must give a morphism from the plane to the smooth surface

$$
D=\lbrace s^2z=v(v-1)\rbrace,\qquad
\omega=\frac{ds\wedge dv}{2s^2}=\frac{ds\wedge dz}{2(2v-1)}
\qquad\text{(1221)}
$$

pulling $\omega$ back to $dx\wedge dy$. The two expressions have domains covering $D$ and show that $\omega$ is nowhere zero. Thus the map is étale. Its image need not have finite complement. For (1218) we have $Z=y(V+1)$, $J(R,V^2)=2R^2$, and the points with $s\ne0,v=0$ are missed. Compare the [étale surjection onto the same surface](../finite-maps/surfaces.md#prescribing-the-branching).

For two solutions with the **same** $S,T,e$ there is a unique formal change of inputs $U\in A[[t]]^2$ such that

$$
(P_2,Q_2)=(P_1,Q_1)\circ U,\qquad U_0=(x,y).
\qquad\text{(1222)}
$$

The indices one and two label solutions. This $U$ is invertible for composition and $J(U)=1$.

For example $S=x$, $T=2x^2y+x$ have $J(S,T)=2S^2$ and $S\mid T(T-1)$, yet $T(T-1)$ has order only one along $x=0$. No formal solution exists by the criterion.

**Comparison with simultaneous resolution.** [Wahl, pp. 43–44](#wahl), describes simultaneous resolution for deformations of normal rational surface singularities, including the double base change for an ordinary double point. In the family of surfaces with coordinates $(P,Q,L)$ and equation from (1217), the special fiber is $Q^2=P^3$ times the $L$ line. It is nonnormal, with $Q/P$ integral and missing in its ring. The comparison does not supply the criterion (1220). The uniqueness part uses the familiar [lifting property of étale charts](#etlift). Finding charts across $S=0$ is the main issue.

## Why the divisibility is necessary

The identity $J(P,L)=4Q$ gives the Jacobian equality in (1220) after specialization and cancellation. At a closed point $a$ of $S=0$, put $c=T(a)$ and work in $\mathcal O=k[[x-a_x,y-a_y,t]]$. The polynomial

$$
h(\xi,l)=\xi(\xi-3/4)^2-l/16
$$

always has a simple root at $l=c$, since its derivative in $\xi$ has two distinct roots. Lift one simple root $b(l)$ to $k[[l-c]]$ and complete the square in the remaining quadratic.

$$
h(\xi,l)=(\xi-b(l))\lbrace(\xi-b(l)+\gamma(l))^2-\lambda(l)\rbrace.
\qquad\text{(1223)}
$$

Here $\gamma(c)^2-\lambda(c)\ne0$. Substitute $l=L$, $\xi=P/\tau$ and clear $\tau^3$. The product equals $Q^2$. Modulo the first factor $P-\tau b(L)$ the second factor is $\tau^2$ times a unit. The first is prime to $t$ since its reduction $S^2$ is a nonzero series. By [unique factorization in a regular local ring](#ufd) and square roots of units in this complete ring, we obtain

$$
\begin{aligned}
X^2&=P-\tau b(L),\\
Y^2&=(X^2+\tau\gamma(L))^2-\tau^2\lambda(L),\\
X_0&=S,\quad Y_0=S^2,\quad XY=Q .
\end{aligned}
\qquad\text{(1224)}
$$

The reductions fix the signs. The series $Y+X^2+\tau\gamma(L)$ is prime to $t$. Factoring again puts $U_\ast=(Y-X^2-\tau\gamma(L))/\tau^2$ in $\mathcal O$ and gives

$$
\begin{aligned}
U_\ast(2X^2+2\tau\gamma(L)+\tau^2 U_\ast)&=-\lambda(L),\\
2S^2(U_\ast)_0&=-\lambda(T).
\end{aligned}
\qquad\text{(1225)}
$$

Thus $\lambda(c)=0$. A double root occurs only for $c=0,1$, by evaluating the cubic at $1/4,3/4$. At the double root differentiate (1223) in $l$ holding $\xi$ fixed. The left derivative is $-1/16$, forcing $\lambda'(c)\ne0$. Hence $S^2\mid T-c$ locally in the completion. By [faithful flatness](#completion) the divisibility descends to the local ring. At every closed point $S^2$ therefore divides $T(T-1)$ locally, giving (1220).

## Matching the inputs

Off $S=0$ use the pair $(P,L)$. Its Jacobian starts at $4S^3$. Solve uniquely order by order for the input change matching these two functions, with coefficients in $A[1/S]$. Then $Q^2$ and its chosen square root agree as well.

At each $a$ above choose the same factorization (1223) for both solutions. The pair $(X,U_\ast)$ has the same reduction for both by (1225). Moreover

$$
J(S,(U_\ast)_0)=-\lambda'(T)
$$

is a unit there, by differentiating (1225) and using (1220). Thus a change of inputs starting at the identity matches these local pairs in the completion. At each step its next coefficient solves a linear system with the same invertible matrix. This is the order-by-order form of the étale lifting argument.

Matching $(X,U_\ast)$ also matches $L$, since the first equation of (1225) has derivative $\lambda'(c)\ne0$ in $L$ at the closed point after bringing all terms to the left. Then (1224) and the definition of $U_\ast$ recover $P,Q$. Over the fraction field of $k[[x-a_x,y-a_y]]$ uniqueness away from $S=0$ identifies these coefficients with the original ones in $A[1/S]$. Their denominators therefore cancel in each completed local ring, and again by faithful flatness in each local ring. Hence they belong to $A$. The inverse exists recursively since $U_0$ is the identity. The Jacobian chain rule in (1222) gives $J(U)=1$.

## The cubic equation that suffices

On $D$ define

$$
p=s^2+\tau v+\tau^2 z/12,\qquad
q=s^3+\tfrac34\tau s(2v-1)+\tfrac12\tau^2sz .
\qquad\text{(1226)}
$$

Substituting $z=v(v-1)/s^2$ and differentiating on $D$ gives

$$
\begin{aligned}
16\lbrace p(p-3\tau/4)^2-q^2\rbrace&=\tau^3v+O(\tau^4),\\
dp\wedge dq&=-\tfrac18\tau^3(1+\tfrac23\tau z(2v-1))\omega .
\end{aligned}
\qquad\text{(1227)}
$$

The first line is a polynomial congruence and the second an exact equality. An [independent calculation](../../tools/check_cusp.py) reduces both modulo the surface equation. For the volume coefficient it doubles the Jacobian of $p,q,s^2z-v(v-1)$ in $s,v,z$. Given (1220), solve

$$
\begin{aligned}
\alpha+\tfrac29\tau(2T-1)Z\alpha^3&=1,\qquad \alpha_0=1,\\
s=S/\alpha,\qquad v=T,\qquad z&=Z\alpha^2.
\end{aligned}
\qquad\text{(1228)}
$$

This determines $\alpha$ uniquely in $A[[t]]$ and keeps the point on $D$. Use (1226) at this point to define the standard solution. To check the determinant take $w=1/s$, $c(v)=2\tau(2v-1)v(v-1)/9$. Off $S=0$,

$$
\frac1S=w+c(v)w^3,\qquad
\frac{dS\wedge dT}{2S^2}=-\tfrac12(1+3c(v)w^2)\thinspace dw\wedge dv .
\qquad\text{(1229)}
$$

The form on the left is $dx\wedge dy$. On the right $-\tfrac12dw\wedge dv$ is the pullback of $\omega$ and $3c(v)w^2$ supplies exactly the correction term in (1227). This proves the determinant identity everywhere since all coefficients lie in $A$. The remaining conditions follow from (1227) and specialization. This completes the proof.

The standard solution at (1218) is [genuinely cubic even after rational combinations of the outputs](../finite-maps/sextic.md). Uniqueness up to an input change leaves open how the degrees of **other** solutions grow.

## The Euler field also descends

One consequence for the same data (1218) is useful for comparing the solutions. Set $a^2=t$, $U=P/a^2$ and $W=Q/a^3$. Then $L=e(U,W)$ with $e$ now the [fixed cubic](../elliptic/elliptic.md), and $J(U,W)=-a/8$.

**Proposition 460 ([Q0086](../../cases/Q0086.md)).** There is a unique vector field $B$ in the two plane variables with coefficients in $A[[t]]$ such that $\mathcal D=a\partial_a+B$ kills $U,W$. It also kills $L$, and

$$
B_0=x\partial_x-2y\partial_y,\qquad
\mathop{\mathrm{div}}\nolimits B=-1 .
\qquad\text{(1277)}
$$

For the standard solution use weights $1,1,-2$ on $a,x,y$. The weights of $S,T,Z$ are $1,0,-2$. Thus $\alpha$ has weight zero by (1228), and $P,Q$ have weights two and three by (1226). This gives $B=B_0$. Conjugate the full derivation $\mathcal D$ by the input change of Theorem 442, which fixes $t$ and reduces to the identity. The nonzero determinant gives uniqueness. Taking the Lie derivative of $dU\wedge dW=(-a/8)\thinspace dx\wedge dy$ relative to $a$ gives the divergence. Finally solving $B(P)=2P-a\partial_a P$ and $B(Q)=3Q-a\partial_a Q$ has denominator $-a^6/8$. Hence a uniform bound on the spatial degrees of both $P,Q$ gives one on $B$. The converse does not follow from this argument.

## Sources

### Wahl

Jonathan M. Wahl. [Simultaneous resolution of rational singularities](https://www.numdam.org/item/CM_1979__38_1_43_0.pdf#page=3). Compositio Mathematica 38 (1979), 43–54, introduction, pp. 43–44. Used for the setting and the example attributed to Atiyah.

### EtLift

The Stacks Project Authors. [Theorem 41.15.1](https://stacks.math.columbia.edu/tag/025H). Tag 025H, accessed 16 December 2026. Maps to an étale scheme over a base lift uniquely across a closed subscheme of the base with the same underlying space.

### UFD

The Stacks Project Authors. [A regular local ring is a UFD](https://stacks.math.columbia.edu/tag/0AG0). Lemma 15.123.2, tag 0AG0, accessed 16 December 2026.

### Completion

The Stacks Project Authors. [Faithful flatness of completion](https://stacks.math.columbia.edu/tag/00MC). Lemma 10.97.3, tag 00MC, accessed 16 December 2026. Used for Noetherian local rings.
