# Order four at infinity and the first even power

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

For the cubic and family of coordinate changes below, one can move all critical points off the affine chart. Yet no resulting polynomial in the family admits a polynomial mate with nonzero constant Jacobian. The proof tracks one more term of the Jacobian of the change of coordinates. In the opposite direction a particular elliptic intermediate curve would **force** almost the same determinant. A degree descent excludes the case of two poles when the rotation has order four.

## Prior examples and which points are counted

* [Friedland, Proposition (2.9)](../polynomials/exactness.md#fri99) attributes $f(x,y)=xy^2+x^2+y$ to Deligne. Every fiber is irreducible, the regular fiber is a twice punctured elliptic curve, and monodromy on first homology is not semisimple. The polynomial $-f(-u,v)$ is exactly (531) with $B=0,C=1$. Friedland's Theorem (2.11) concerns the implications of an unramified noninjective polynomial on the regular fibers outside finitely many levels. The changes below allow reducible fibers.
* For a different family, [Artal Bartolo, Cassou-Noguès and Luengo Velasco](#aclexamples) refer to an unpublished 1985 manuscript by Briançon. Their example has general genus one, computed on p. 14. They describe varying parameters to increase the contribution at infinity on special fibers. [Cassou-Noguès, §3](models.md#rationalchange) starts with $v^2w+a_1v+A_1vw+A_2w+A_3w^2+t$ with $a_1 A_3\ne0$ and arranges critical points on a line or a parabola. Setting $w=u$, $A_1=t=0$, $a_1=-C$, $A_2=-B$ and $A_3=-1$ gives the starting cubic here for $C\ne0$. Proposition 198 below uses $C=0$.
* [Drużkowski, part 2](../arithmetic/arithmetic.md#druzgeometry) uses at most two **branches at infinity of the input fibers** for infinitely many values of the component. Two **poles of $z$ on an intermediate curve**, as in (541), need not account for all punctures of an input fiber. A puncture may map to finite $z$, and a pole may have several points above it.
* [Heitmann, §3](../polynomials/exactness.md#heit) studies exact differentials at **three** poles in a genus-one computation. The hypothesis about every fiber in [his corrected Theorem 2.5](../polynomials/exactness.md#heitcorr) is also important when using exactness to test a construction.

## Two assertions about the same cubic

**[Q0049](../../cases/Q0049.md), Theorem 196.** Let $P,Q\in\mathbb C[x,y]$. Assume

$$
\begin{aligned}
z=P,\quad q=Q,\qquad &J_{x,y}(P,Q)\in\mathbb C^\times,\quad
\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y),\\
\gamma=\deg Q/\deg P&=e/d,\qquad 2\le e\lt d,\quad \gcd(e,d)=1 .
\end{aligned}
\qquad\text{(530)}
$$

If the smooth projective curve $C'$ of $M/\mathbb C(q)$ has genus one, then $e=h=2$, where $h$ is the [rotation order of [Proposition 112](../curves/differentials.md#how-many-poles-and-which-angles)](differentials.md#how-many-poles-and-which-angles). Theorem 196 allows two outer components. The two rows of [(523)](discs.md#which-orders-remain) had assumed connectedness.

Now drop (530). Take independent $u,v$ over $\mathbb C$, constants $B,C$, a polynomial $p_0$ possibly zero, and a monic $A$ of degree $f\ge1$. Put

$$
\begin{aligned}
q&=uv^2-Cv-u^2-Bu,\quad \xi=v-p_0(u),\\
X&=1/\xi,\qquad S=u\xi^2-C\xi,\qquad Z=\xi A(S).
\end{aligned}
\qquad\text{(531)}
$$

At each step use the current $u,\xi,X,S,Z,A,C$. For $i=1,\ldots,s$ with $s\ge1$, choose $P_i(0)=0$ with $L_i=\deg P_i\ge1$ and **$f L_i\ge2$**. Set

$$
\begin{aligned}
S_i&=S-P_i(Z),\quad C_i=C+P_i'(0)A(0),\\
X_i&=A(S_i)/Z,\quad u_i=C_i X_i+S_i X_i^2,\quad \eta_i=1/X_i .
\end{aligned}
\qquad\text{(532)}
$$

If $i<s$, choose a nonzero polynomial $p_i$ (a nonzero constant is allowed) and reset

$$
\begin{aligned}
w_i&=\eta_i-p_i(u_i),\\
(u,\xi,A,C)&\gets(u_i,w_i,A(T+C_i p_i(0)),C_i).
\end{aligned}
\qquad\text{(533)}
$$

Here $T$ denotes the argument of $A$. Recompute $X,S,Z$ after every reset. Finally put

$$
U=u_s,\quad V=\eta_s,\quad Q(U,V)=q(u,v),\quad
\Gamma=J_{u,v}(U,V)=\prod_{i=1}^s X_i/X ,
\qquad\text{(534)}
$$

where $u,v$ in the determinant are the original variables, and the denominator in each factor is the $X$ just before that step. These are the birational changes [(396)](descent.md#two-changes-that-preserve-the-problem)–[(398)](descent.md#poles-in-the-two-charts).

**Theorem 197.** The function $Q$ is polynomial. It has no polynomial mate $P$ with $J_{U,V}(P,Q)=1$.

**Proposition 198.** Nevertheless $Q$ can have no critical points and have general genus one. Take $s=2$, $B=C=0$, $p_0=0$, $A(S)=S-\alpha$ for $\alpha\ne0$. Any odd $L_1,L_2\ge3$ and any even $\deg p_1\ge4$ can be realized with suitable coefficients.

## Interpolating away the critical points

The function $q$ is regular on the original plane and on the chart $XZ=A(S)$. Indeed $u=CX+SX^2$ and $u\xi=C+SX$ give

$$
q=S+(C+2SX)p_0(u)+u p_0(u)^2-u^2-Bu .
\qquad\text{(535)}
$$

[The two chart calculations](descent.md#poles-in-the-two-charts) preserve regularity in both charts through (532) and (533), also for $f=1$. This proves the polynomiality assertion of Theorem 197.

For Proposition 198 the second chart is a plane $S=\alpha+XZ$. Glue along $\xi\ne0$ and $X\ne0$. The change (532) on the second plane sends $X$ to $X-P_i(Z)/Z$ with $Z$ fixed, and both directions extend across $\xi=0$ on the first plane. The reset (533) is an isomorphism on the first plane. Choose $p_i(0)=0$. On the second plane near $X_i=0$ it has

$$
\begin{aligned}
X'&=X_i/(1-X_i p_i(u_i)),\\
S'&=S_i-(C_i+2S_iX_i)p_i(u_i)+u_i p_i(u_i)^2 .
\end{aligned}
$$

Here $S'-S_i$ is divisible by $X_i$ and $Z'=(S'-\alpha)/X'$ is regular. The same holds for the inverse, so we can account for every critical point in the union of the two charts.

Initially $q=uv^2-u^2$ has just the origin as a plane critical point. On the second plane $q=S-X^4 S^2$ has only $Z=0$ as a critical point on $X=0$. Take $P_1(Z)=\ell Z+\beta Z^{L_1}$ with $\ell\beta\ne0$. After the first step the two points have coordinates $(u_1,\eta_1)$ equal to

$$
(-\alpha\ell^2,0),\qquad(2\alpha\ell^2,-1/\ell).
$$

For the first, restrict to $u=0$ and use $Z=-\alpha v$, $X_1=1/v-\ell+O(v^2)$. For the second, $X_1=-\ell$. The first coordinates are distinct and nonzero.

Choose the values of $w=\eta_1-p_1(u_1)$ at the two points. Write $T'=u_1w^2-C_1 w$ and $Y'=w(T'-\alpha)$. Require $w,Y'\ne0$ and the two $Y'$ distinct. This is possible since $Y'$ is a nonconstant polynomial in $w$ at each point. Interpolate $p_1$, also imposing $p_1(0)=0$. Interpolate $P_2$ with $P_2(0)=0$ and $P_2(Y')=T'-\alpha$ at both points. In each interpolation add a multiple of a polynomial vanishing at the three specified arguments to obtain the required degree. Both critical points now lie on $X_2=0$, outside the final affine plane. Finally the general curve has model $(uv)^2=u^3+qu$, smooth of genus one for general $q$. Its function field is unchanged.

## The missing even term

**Lemma 199.** Here are the two possible right sides. For the second one take a further nonzero $p_s$ and put $w_s=\eta_s-p_s(u_s)$.

$$
R=\Gamma\qquad\text{or}\qquad R=\Gamma w_s .
\qquad\text{(536)}
$$

Then $U,\Gamma,\Gamma V,R$ are nonzero polynomials in the initial $u,v$. Neither right side permits a solution of

$$
J_{u,v}(z,q)=R,\qquad z\in\mathbb C[u,u^{-1},v] .
\qquad\text{(537)}
$$

For polynomiality let $D_0$ denote the current determinant with respect to the initial plane, and put $b=D_0\xi$. Initially $D_0=1$. The conditions that $u,D_0,b,S,Z$ be polynomial with $\gcd(D_0,b)=1$ persist. Indeed in (532)

$$
D_{\rm new}=bX_i=D_0+b\frac{A(S_i)-A(S)}{Z},\qquad b_{\rm new}=b .
$$

The expansions at $b=0$ in [(397)](descent.md#two-changes-that-preserve-the-problem) make $u_i$ regular there. In (533) subtract $D_0 p_i(u_i)$ from $b$ with the current determinant unchanged. For regularity of the new $Z$ at each factor of $D_0$ use $X=D_0/b$, $D_0\mid A(S)$, $u=CX+SX^2$ and $S_{\rm new}=S-Cp_i(0)+O(X)$, together with the shift in the argument of $A$. These are the same calculations as for [(395)](descent.md#two-changes-that-preserve-the-problem), independent of $G,z$. They give the stated polynomials, including the second endpoint in (536).

### Keep the variables of the first step

Use the **initial** $u,v,\xi,X,S,Z,A,C$ again. Write $L=L_1$ and $\ell=[Z^L]P_1$. The expression $R/\xi$ is rational in $S_1,Z$. Substitute $S_1=y Z^L$, treating $y$ as independent. Write $k_i=\deg p_i$ for each reset, including the final one when used. Starting at the last step put

$$
\begin{aligned}
J_s&=0\quad\text{or}\quad k_s\quad\text{respectively},\\
t_i&=fL_i-1+((2f+1)L_i-2)J_i\quad (1\le i\le s),\\
J_{i-1}&=k_{i-1}+(f+(2f+1)k_{i-1})t_i\quad(2\le i\le s),\\
F&=f+(2f+1)J_1,\qquad t=t_1=LF-(2J_1+1).
\end{aligned}
\qquad\text{(538)}
$$

Both $t,F$ are positive. At $Z=\infty$ for some $b_\ast\ne0$ we have

$$
R/\xi=Z^t\big(b_\ast y^F+O(Z^{-1})\big).
\qquad\text{(539)}
$$

The coefficients in the expansion in $1/Z$ are regular near $y=-\ell$. Indeed the first leading terms of $X_1,u_1$ are

$$
y^f Z^{fL-1},\qquad y^{2f+1}Z^{(2f+1)L-2}.
$$

Both exponents of $Z$ are positive. Given positive degrees for $u_i,X_i$, $w_i$ leads with a nonzero multiple of the leading term of $u_i^{k_i}$, even for $k_i=0$. When there is a next step, the new $S,Z$ lead with multiples of the leading terms of $u_i^{1+2k_i},u_i^{f+(2f+1)k_i}$. Thus $P_{i+1}(Z)$ dominates $S$ by $fL_{i+1}\ge2$. The next $X_{i+1},u_{i+1}$ lead with powers $fL_{i+1}-1,(2f+1)L_{i+1}-2$ of the new $Z$, up to constants. In $X_1\prod_{i=2}^s(w_{i-1}X_i)$, with the optional last factor $w_s$, this gives the leading term of $X_1u_1^{J_1}$ times a nonzero constant. Every inverted denominator has leading coefficient a nonzero multiple of an integral power of $y$. This proves the regularity assertion.

### When the first parity test passes

Give $u,v$ weights $2,1$. Write $a=\deg_{2,1}\xi$, $w=\deg_{2,1} Z=a+f(2+2a)$. Then $Lw>2+2a=\deg_{2,1} S$. Return to $y=-P_1(Z)/Z^L+S/Z^L$ in (539). The leading term of $R$ is a multiple of that of $\xi Z^t$. If $p_0$ is nonconstant, this is a single power of $u$ up to scale. In the coordinate $Y=v-C/(2u)$ it is impossible by [the linear functional following (528)](discs.md#an-independent-construction-on-a-cubic), which permits negative powers of $u$.

Thus $p_0=c$ is constant, $w=4f+1$ and $Lw\ge9$. Taylor expansion at $y=-\ell$ gives

$$
\begin{aligned}
R&=\xi Z^t\left(b_0+\sum_{j=1}^{L-1}b_j Z^{-j}+b'S Z^{-L}+E\right),\\
\deg_{2,1} E&\le-Lw,\quad b_0=b_\ast(-\ell)^F,\quad b'=b_\ast F(-\ell)^{F-1}.
\end{aligned}
\qquad\text{(540)}
$$

Indeed $S/Z^L$ has weight $4-Lw$. Its square and its product with $1/Z$ have weight at most $-Lw$. All terms free of $S$ need only be kept through order $L-1$ in $1/Z$. This compares the weights of rational functions by a finite expansion.

The relative error after $b_0$ has weight at most $-\min(w,Lw-4)\le-5$. The argument of [(528)–(529)](discs.md#an-independent-construction-on-a-cubic) through the parity test works for $f=1$ too, with no evaluation at a critical point. It forces $c=C=0$ and $t$ even. By (538) this requires $L$ odd.

Now $Y=\xi=v$, $S=uv^2$ and $Z=vA(S)$. Under $v\mapsto-v$, $S$ is fixed and $Z$ changes sign. If some odd $j<L$ has $b_j\ne0$, take the first. Its term is even in $v$ and has a single leading monomial. It precedes the term involving $S$ since $jw<Lw-4$. Other terms are odd or lower in weight. This contradicts [(528)](discs.md#an-independent-construction-on-a-cubic). If there is no such $j$, the first even term is $b'vS Z^{t-L}$ with $b'\ne0$. It too has a single leading monomial, above the error in weight. Even in the possible case $f=1,J_1=0,t-L=-1$ the leading term of $vS/Z=S/(S-\alpha)$ for $A(S)=S-\alpha$ is one. This proves Lemma 199.

**End of Theorem 197.** A mate would give a rational solution $z=P(U,V)$ with $R=\Gamma$. Its poles are confined to $\Gamma=0$, since $\Gamma V$ is polynomial. On each polar divisor $q$ is constant, as differentiation transverse to it at fixed $q$ would otherwise increase pole order. The discriminant of $q-\lambda$ as a quadratic in $u$ is $(v^2-B)^2-4(Cv+\lambda)$. It is a square only for $C=\lambda=0$, by matching the linear and constant coefficients of a monic quadratic square root. The leading form $u(v^2-u)$ cannot divide the leading monomial of $\Gamma$ from (539). In the reducible case the factor $v^2-u-B$ is excluded in the same way. Thus poles can occur only at $u=0$ and (537) is impossible.

For Proposition 198, $t_2=L_2-1$ is even, and $J_1,t$ are both even. Moreover $\Gamma$ vanishes at the initial critical point since $X_2=0$ and $w_1\ne0$. So the conditions in [(527)](discs.md#an-independent-construction-on-a-cubic) alone would not exclude this construction. The term with coefficient $b'$ in (540) is essential when the preceding even terms are absent.

## From the rotation to a second plane

We now return to (530) and genus one. [Theorem 190](discs.md#which-orders-remain) gives $e=2$. Two outer components already give $h=2$ by [Proposition 112](../curves/differentials.md#how-many-poles-and-which-angles). With one outer component and $h=4$, [(523)](discs.md#which-orders-remain) gives

$$
(z)_{\infty,C'}=D p_1+T p_2,\qquad D=2d=(4f+1)T,\quad
f\ge1,\quad\gamma=4/D .
\qquad\text{(541)}
$$

Here $T$ is the order $2t$ in [(523)](discs.md#which-orders-remain). In particular $d$ is odd. We show that (541) leads to one of the two right sides in (536).

**Lemma 200.** After an affine change of $q$, $M=\mathbb C(u,v)$, and there is a presentation with $p_0=0$ and $A$ monic of degree $f$ as follows.

$$
\begin{aligned}
q&=uv^2-Cv-u^2-Bu,\quad X=1/v,\\
S&=uv^2-Cv,\qquad Z=vA(S),\\
z,q&\in\mathbb C[u,v]\cap\mathbb C[X,S,Z],\\
G&=J_{u,v}(z,q),\quad H=1/G,\quad b=Hv,\\
u,H,b,S,Z&\in\mathbb C[x,y],\quad \gcd(H,b)=1,\\
J_{x,y}(u,v)&=jH,\qquad j=J_{x,y}(z,q)\in\mathbb C^\times .
\end{aligned}
\qquad\text{(542)}
$$

Moreover $G$ has a pole of order $D+1$ at $p_1$.

**Two functions.** For $i=2,3$ the step $i/D$ is strictly below $\gamma$, and rounding down $(i/D)(z) _ \infty$ gives $i p_1$. By [restriction (317)](../curves/restriction.md#what-is-being-extended) and Riemann–Roch there are input polynomials $u\in A _ {2/D}$ and $Y\in A_{3/D}$ of those exact pole orders. Their leading coefficients at $p_1$ and their values at $p_2$ are constant by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion). The degree two of $u$ and the odd pole order of $Y$ give $M=\mathbb C(q,u,Y)$.

As in [the one-pole calculation](single.md#a-cubic-equation-and-a-nonzero-coefficient), expand $Y^2$ in $1,u,Y,u^2,uY,u^3$. At pole order $i$ the coefficient has degree at most $(6-i)/4$ in $q$, by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion) as the remainder stays in $A_{6/D}$. In particular the coefficients of terms involving $Y$ are constants. Complete the square, translate $u$ to vanish at $p_2$ and normalize the cubic coefficient. The value at $p_2$ fixes the constant term, giving

$$
Y^2=u^3+Bu^2+(\lambda q+\delta)u+\epsilon^2,\qquad Y(p_2)=\epsilon .
\qquad\text{(543)}
$$

The general cubic has simple roots by genus one. Also $\lambda\ne0$, since otherwise a rational map from the input plane would dominate a fixed elliptic curve. Its restriction to a line where the map varies would extend to a nonconstant map from $\mathbb P^1$, impossible by Riemann–Hurwitz.

Replace $q$ by $\lambda q+\delta$ and take $C=2\epsilon$ and $v=(Y+\epsilon)/u$. This gives the cubic in (542) and the two rational generators. On the general curve $v$ has simple poles at $p_1,p_2$ alone. For $\epsilon\ne0$ at the other point $u=0,Y=-\epsilon$ use $v=(u^2+Bu+q)/(Y-\epsilon)$. For $\epsilon=0$ the orders of vanishing of $u,Y$ at $p_2$ are two and one.

**Four regularity checks.** Use [Theorems 110 and 113](../curves/differentials.md#recovering-an-exact-degree-from-a-period) with $q$ first. The ratio $d/2$ is nonintegral. Comparing leading coefficients at $p_1$ fixes a constant scaling of the nonzero polynomial $H$ so that

$$
\frac{du}{2Y}=H\thinspace dz=h_i(s,q)\thinspace ds,\qquad
s=z^{-1/a_i},\quad (a_1,a_2)=(D,T).
\qquad\text{(544)}
$$

By [(260)](../curves/differentials.md#recovering-an-exact-degree-from-a-period) the degrees in $q$ of $h_i(0,q)$ are $0,f$ respectively. Since $q_v=2Y$ this gives $HG=1$, $J_{x,y}(u,v)=jH$ and the stated pole order of $G$.

1. **At the second pole.** Make $h_2(0,q)$ monic to obtain $A(q)$. Near every finite $q$ and $s=0$, $h_2$ is $A(q)$ times a unit, by verticality of its zeros. Differentiating at fixed $q$ gives $\partial_s X=h_2(1-(2u+B)X^2)$ with $X(0,q)=0$. As in [(511)](single.md#two-denominators-and-a-second-comparison), solve the holomorphic differential equation with parameters. The derivative is divisible by $A(q)$ and the quotient at $s=0$ is a unit. Hence

$$
X=s A(q)\cdot\text{a holomorphic unit}.
\qquad\text{(545)}
$$

2. **On the model plane.** A finite pole of $z$ would give a sequence in the common open set with $u,v$ bounded, $|z|\to\infty$, and $q$ convergent after passing to a subsequence. In the [charts (308)](../curves/restriction.md#recovering-growth-from-either-expansion), $u$ diverges at $p_1$ by [(310)](../curves/restriction.md#recovering-growth-from-either-expansion), and $v$ diverges at $p_2$ by (545). Hence $z\in\mathbb C[u,v]$.
3. **On the input plane.** As in [the calculation at (393)](descent.md#three-poles-and-multiple-roots), each vertical component on the normalization over the $z$-sphere reaches a pole by finiteness. At $p_1$, $s^2u$ is a unit and $s^3Y$ is regular, so $v$ has no vertical pole there. At $p_2$ its pole along a component at $q=\alpha$ has order the multiplicity of $\alpha$ in $A$. This is the order of $H$ by (544). There are no horizontal poles in the affine part. The input divisors have these same orders since the nonzero constant determinant precludes contraction and ramification at their generic points. Wherever $v$ is regular, $G$ is regular, hence $H$ a unit. Thus $b=Hv$ is polynomial and coprime to $H$. Also $S=q+u^2+Bu$ is polynomial, $H\mid u$ by $u=CX+SX^2$ and $X=H/b$, and $H\mid A(q)$ by the orders just computed. Hence $H\mid A(S)$, making $Z$ polynomial too.
4. **On the surface.** Write $z$ as a Laurent polynomial in $X$ over $\mathbb C[S]$. Near (545), $w=X/A(q)$ is $s$ times a unit, and $S=q+O(X)$ gives $A(S)=A(q)(1+O(w))$. Thus $w'=X/A(S),S$ are local coordinates. For $i>0$ the coefficient of $w'^{-i}$ in $z=s^{-T}$ is regular at every finite $S$. It is the old coefficient of $X^{-i}$ divided by $A(S)^i$. This proves $z\in\mathbb C[X,S,Z]$. For $q$ use (535).

## The endpoint when the surface equation is linear

**Lemma 201.** Under (542), some sequence (531)–(534) makes the original $G$ proportional to one of (536).

First $q_u=v^2-2u-B$ and $q_v=2uv-C$, so

$$
G((v^2-B)/2,v)=z_u((v^2-B)/2,v)(v^3-Bv-C).
\qquad\text{(546)}
$$

Thus $G$ is neither a nonzero constant nor a nonzero multiple of $v-c$. Begin with $\xi=v$ and update the data as in [(395)](descent.md#two-changes-that-preserve-the-problem). For $f\ge2$, [Theorem 169](descent.md#two-changes-that-preserve-the-problem) there allows us to make $H$ constant. It requires neither irreducibility of $G$ nor the three poles of [(389)](descent.md#three-poles-and-multiple-roots).

For $f=1$ the changes still preserve [(395)](descent.md#two-changes-that-preserve-the-problem). Stop when **either $H$ or $b=H\xi$ becomes constant**. We cannot use the argument from [(399)](descent.md#poles-in-the-two-charts) to discard the latter possibility.

If neither has become constant, first use [(396)](descent.md#two-changes-that-preserve-the-problem) to arrange $\deg\xi=-a<0$ on the input. Indeed [the first comparison (401)](descent.md#lowering-the-degree-of-the-first-coordinate) uses $m=\deg_\xi G$, $D_0=\deg_u[\xi^m]G$ and gives $D_0\ge t_0$, $m\le2D_0+t_0+1$. Thus $m\le4D_0$ when $D_0>0$ and $m=1$ otherwise. The same contradiction from [(400)](descent.md#the-degree-estimates) applies.

If still continuing, put $h_0=\deg b>0$. [The second comparison (402)–(404)](descent.md#choosing-the-second-shear) now has $n_0=\deg S\ge h_0+2$ and $r_0=\deg Z=n_0-a>0$. We still have $\xi\nmid G$ since $G/\xi=1/b$ would otherwise be regular off $H=0$, contradicting coprimality. Use $L_\ast,s_\ast,D_\ast$ for the quantities called $L,s_\ast,D_\ast$ in [(403)](descent.md#choosing-the-second-shear). In particular $1\le L_\ast\le2s_\ast+1$.

Reduce $n_0/r_0=A_1/B_1>1$. If $B_1\ge2$ then

$$
\begin{aligned}
L_\ast B_1&>A_1(D_\ast-\lfloor D_\ast/B_1\rfloor)\\
&\ge A_1(L_\ast+s_\ast)(1-1/B_1).
\end{aligned}
$$

Consequently $(A_1-B_1)(B_1-1)<B_1$ and $A_1=B_1+1$. Substitution gives $s_\ast A_1(B_1-1)<L_\ast\le2s_\ast+1$. Since $A_1(B_1-1)\ge3$, this forces $s_\ast=0,L_\ast=1$, but the middle expression is then at least $A_1$. Thus $n_0/r_0$ is an integer at least two. Without agreement of the initial terms, [(400)](descent.md#the-degree-estimates) gives $L_\ast r_0-h_0\ge D_\ast n_0\ge L_\ast n_0$, impossible. Subtracting the matching power of $Z$ in [(397)](descent.md#two-changes-that-preserve-the-problem) lowers $\deg S$ and then $\deg u$ by the same argument following [(404)](descent.md#choosing-the-second-shear). Descent of this positive integer ends at one of the two stopping conditions.

Combine consecutive changes of type [(396)](descent.md#two-changes-that-preserve-the-problem) into one translation. Consecutive changes [(397)](descent.md#two-changes-that-preserve-the-problem) subtract a single polynomial of the same $Z$. The degrees of the successive monomials strictly decrease with $\deg S$, so the first degree is preserved and $fL_i\ge2$. The intervening translations are nonzero since they lower the degree of the second coordinate. The initial translation gives $p_0$ in (531), with the corresponding shift of $A$.

At least one change [(397)](descent.md#two-changes-that-preserve-the-problem) must occur. Otherwise $H$ has not changed and constant $b$ makes $G$ proportional to $v-p_0(u)$. For nonconstant $p_0$ the leading even part in $Y$ is a single power of $u$, impossible by [(528)](discs.md#an-independent-construction-on-a-cubic). Constant $p_0$ contradicts (546).

Each (532) multiplies $H$ by $X_i/X$ and keeps $b$ unchanged. At a constant $H$ endpoint the original $H$ times $\Gamma$ is constant. A constant $b$ endpoint requires a final translation, and the original $H$ times $\Gamma w_s$ is then constant. This proves Lemma 201.

Together Lemmas 200 and 201 give a polynomial solution of (537) after scaling $z$. Lemma 199 forbids it. This excludes order four and proves Theorem 196. The proof does not exclude arbitrary rational mates in Theorem 197 or treat sequences allowing $f=L_i=1$.

## Sources

### ACLexamples

E. Artal Bartolo, P. Cassou-Noguès and I. Luengo Velasco. [Exemples de polynômes dont toutes les fibres sont lisses et irréductibles](https://www.numdam.org/item/CIF_1993__S24__11_0/). Cours de l'institut Fourier S24 (1993), 11–23. [Scanned text](https://www.numdam.org/item/CIF_1993__S24__11_0.pdf#page=2), p. 11 for the attribution, p. 14 for the genus and pp. 15–16 for the strategy and its limitation.
