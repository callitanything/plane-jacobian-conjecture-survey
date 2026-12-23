# Can a local inverse be continued rationally along lines?

[Survey](../../README.md) · [Global analysis](../README.md#global-analysis) · [Notation](../../guides/README.md) · [Sources](#sources)

[Charbonnel, version 1 of 9 December 2026](#charlines), claims JC(2) in Theorems 1.3 and 10.4. A lifted line in three variables contradicts the general rationality assertion in Proposition 1.1(i). A square root gives different traces on the two sides of a cut, contradicting Proposition 3.2. The second issue affects the proposed proof of Proposition 8.10 and hence the plane argument. Both tests leave JC(2) open. The author withdrew the preprint on 19 December 2026, stating that Proposition 3.2 is not true.

## Straight lines in the target

For an étale polynomial map $\Phi:\mathbb C^n\to\mathbb C^n$, fix a target vector $v$ and an initial point $p$. The vector field is

$$
X_v(q)=(D\Phi(q))^{-1}v.
$$

The integral curve $\gamma$ with $\gamma(0)=p$ satisfies

$$
\Phi(\gamma(t))=\Phi(p)+tv.
$$

Conversely, a continuous lift is locally the composition of the line with a holomorphic inverse. Differentiating the equality on a real open interval then gives the differential equation. See p. 1 and Definition 4.1 and Lemma 4.2 on p. 9. Proposition 1.1(i) asserts that the maximal integral curve has a rational extension to $\mathbb C$ for all $v,p$, in arbitrary dimension.

### Test in three variables

Use the [three-dimensional example](../foundations/scope.md#a-genuine-polynomial-collision-in-three-variables) recorded in the [Archive of Formal Proofs](../foundations/scope.md#afp). For clarity, its components in coordinates $x,y,z$ with $c=1+xy$ are

$$
\begin{aligned}
\Phi_1&=c^3z+y^2c(4+3xy),\\
\Phi_2&=y+3xc^2z+3xy^2(4+3xy),\\
\Phi_3&=2x-3x^2y-x^3z .
\end{aligned}
$$

Its Jacobian determinant is the constant $-2$, as one can also verify by [exact expansion](../../tools/check_collision.py). Put

$$
p=(1,-3/2,13/2),\qquad v=(1/4,0,0).
$$

Near $t=0$ take $s=\sqrt{1-t}$ with $s(0)=1$. Set

$$
\gamma(t)=\left(\frac1s,-\frac{3s}{2},\frac{13s^2}{2}\right).
$$

Then $xy=-3/2$, $c=-1/2$ and $4+3xy=-1/2$. The three substitutions give

$$
\begin{aligned}
\Phi_1(\gamma(t))&=(-13+9)s^2/16,\\
\Phi_2(\gamma(t))&=(-12+39-27)s/8,\\
\Phi_3(\gamma(t))&=(4+9-13)/(2s).
\end{aligned}
$$

[The same script](../../tools/check_collision.py) collects the Laurent coefficients in $s$ exactly. Thus the image is $((t-1)/4,0,0)$. This is the required integral curve germ by local uniqueness. A rational extension would give $R(t)\in\mathbb C(t)$ with $R(t)^2=(1-t)^{-1}$, since this equality holds on an interval about zero. The pole of the right side at $t=1$ has odd order. This contradicts Proposition 1.1(i) as stated. Restricting the proposition to $n=2$ would require a separate proof.

## Two traces at a cut

On pp. 6–7 the paper considers the unit disk $\mathbb D$ cut along the nonpositive imaginary axis, with

$$
O=\mathbb D\setminus\lbrace-it:0\le t<1\rbrace,
\qquad O_\ast=\lbrace z\in O:\Re z<0,\ \Im z<0\rbrace.
$$

Proposition 3.2 assumes a semialgebraic holomorphic function on $O$ with two continuous one-sided limits along the open cut. It further assumes that its restriction to $O_\ast$ extends holomorphically to an open subset of $\mathbb D$ containing the open cut. The claimed equality of the two traces fails.

Take $h(z)=\sqrt{-iz}$ with the principal square root. Its graph is specified on $O$ by $w^2=-iz$, $\Re w>0$, hence it is semialgebraic. On $O_\ast$, the number $-iz$ lies in the upper half-plane. Using the argument of $-iz$ in $(0,2\pi)$ therefore agrees with $h$ there and extends this restriction to the disk cut along the **nonnegative** imaginary axis. This open set contains the entire required segment. For $0<t<1$, as $z=x+iu$ tends to $-it$, the value $-iz=u-ix$ tends to $-t$ from below if $x>0$ and from above if $x<0$. Thus for arbitrary approaches within the indicated half-planes,

$$
\lim_{\substack{z\to-it\\
\Re z>0}} h(z)=-i\sqrt t,\qquad
\lim_{\substack{z\to-it\\
\Re z<0}} h(z)= i\sqrt t .
$$

Both traces are continuous. Their difference comes from choosing different determinations of the square root. Extending one side gives no reason for the new values to coincide with those already chosen on the other side.

## Where this affects the plane argument

* In §8.2, Proposition 8.7 allows the continuation from a neighboring sector to match a branch with index $i$. Corollary 8.8, pp. 18–19, needs $i=0$. The proof invokes the extension argument in §3 at the endpoint of an interval on a ray. The two-trace test invalidates this general justification.
* Lemma 8.9 uses that corollary to enlarge a domain of single-valued extension. Proposition 8.10 uses the resulting single-valued section on the line with a finite set of points removed to obtain rationality. The three-dimensional example tests the necessity of controlling this passage, even for a line lifted through an actual polynomial Keller map.
* Theorem 10.4, p. 23, uses Proposition 8.10 for lines in the two coordinate directions through varying initial points. It then uses Proposition 10.3 to pass from separate rationality to a rational inverse on an open set. The issue identified here precedes that last step. The checks leave open the possibility of additional constraints on plane lifts.

## Sources

### CharLines

Jean-Yves Charbonnel. [Integral curves and Étale polynomial endomorphisms](https://arxiv.org/abs/2612.15156v1). Version 1 submitted 9 December 2026, PDF dated 10 December. See pp. 1–2, Proposition 1.1 and Theorem 1.3, pp. 6–9, Proposition 3.2, p. 9, Definition 4.1 and Lemma 4.2, pp. 17–20, Propositions 8.7 and 8.10, Corollary 8.8 and Lemma 8.9, and pp. 22–23, Proposition 10.3 and Theorem 10.4. [Version 2](https://arxiv.org/abs/2612.15156v2) of 19 December 2026 withdraws the paper with the comment “Proposition 3.2 is not true so that Proposition 8.6 is wrong”. We do not use the claimed solution.
