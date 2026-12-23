# Gradient maps and the number of variables

[Survey](../../README.md) · [Inversion and tensors](../README.md#inversion-and-tensors) · [Notation](../../guides/README.md) · [Sources](#sources) · [Check the five-variable example](../../tools/check_collision.py)

The Hessian conjecture in $m$ variables, written **HC($m$)** here, asks whether $\nabla h$ has a polynomial inverse whenever $h$ is a polynomial and $\det\mathop{\mathrm{Hess}}\nolimits h$ is a nonzero constant. Call such an $h$ a *Keller potential*. We work over $\mathbb C$ unless specified.

| Variables in the potential | What the evidence gives |
| --- | --- |
| Two or three | Invertibility by [de Bondt](#lowhess), even over a field of characteristic zero. This restricts the original map to be a gradient. |
| Four | Every plane Keller map gives a gradient problem in four variables. Two recent preprints also state a converse. We explain the step needed in that direction and the scope of our checks. |
| Five | [Meng and Yang](#mengyang) give a polynomial with a gradient collision. The construction uses a common coordinate of two preimages in three variables. |
| More than five | Add squares of new variables divided by two to the five-variable example. The old collision persists. |

One special case in four variables is settled by [de Bondt and van den Essen, Theorem 5.1](matrices.md#nilsym). If $h=\tfrac12 X^T X+f$ with $\mathop{\mathrm{Hess}}\nolimits f$ nilpotent, then $\nabla h$ is invertible. The nilpotence hypothesis requires $\det(I+t\mathop{\mathrm{Hess}}\nolimits f)=1$ identically in $t$. A Keller potential only imposes a constant determinant at $t=1$ in this decomposition. See [the Gram matrix reduction](matrices.md#why-the-rank-of-the-pairing-appears).

## Doubling and a test on one polynomial

Let $G$ be a polynomial self-map in $n$ variables, and let $b,v$ each have $n$ entries. Set

$$
\begin{aligned}
h(b,v)&=R(b)+v^T G(b),\\
\nabla h&=\big(\nabla R(b)+DG(b)^T v,\ G(b)\big),\\
\det\mathop{\mathrm{Hess}}\nolimits h&=(-1)^n(\det DG)^2.
\end{aligned}
$$

The bottom right block of the Hessian is zero. Exchanging the two column blocks proves the determinant formula. If $G$ is Keller, replacing $v$ by the first block of the gradient while retaining $b$ is an automorphism. Up to an exchange of target blocks, the remaining map is $G\times\mathrm{id}$. Thus invertibility of the gradient is equivalent to that of $G$. For the reverse implication from a stabilized inverse, evaluate its first block at zero in the extra coordinates.

This is the construction of [Meng, Proposition 1.4](#meng), with the extra summand $R$ as in [Tang, Lemma 1.2](#tang). In particular

$$
\mathrm{HC}(2n)\Longrightarrow\mathrm{JC}(n)
\Longrightarrow\mathrm{HC}(n).
$$

For a single potential $h(X)$ with $F=\nabla h$, the formal Legendre transform is the series

$$
h^\ast(p)=p^TX(p)-h(X(p)),\qquad F(X(p))=p
$$

at an image point where the Hessian is invertible. Differentiation cancels the two terms involving $DX(p)$ and gives $\nabla h^\ast=X(p)$. In characteristic zero a formal series with polynomial gradient is a polynomial. The inverse problem can therefore be tested using **one** polynomial in the source,

$$
g=X^TF-h,\qquad dg=\sum_i X_i\thinspace dF_i.
$$

For the derivations $\delta_i$ dual to $dF_i$ this gives $\delta_i g=X_i$. [Adamus and Hajto, Theorems 4.15 and 4.17](#legcrit) distinguish two uses of the identity.

* If the Hessian determinant is a nonzero **polynomial**, then $k(X)=k(F)(g)$. Indeed the derivations preserve $k(F)$ and hence its finite separable extension $k(F)(g)$ inside $k(X)$. Differentiate the minimal polynomial of $g$ and divide by its nonzero derivative. Thus all $X_i$ belong to that extension.
* If the determinant is a **unit**, invertibility is equivalent to $g\in k(F)$ and also to $g\in k[F]$. For instance rational membership gives a rational inverse. The coprimality argument for a [birational Keller map](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers) works in any dimension by quasi-finiteness.

There is also a finite derivative test. For a Keller potential of degree $d$ in $m$ variables, the condition in [their Theorem 4.7](#legcrit) is

$$
\delta^\alpha g=0\quad\text{for every }|\alpha|=(d-1)^{m-1}+2.
$$

These are polynomial identities, stronger than evaluations at one point. Composing locally with the inverse turns them into ordinary derivatives of $h^\ast$. Vanishing forces a polynomial. Conversely [the inverse degree bound](../foundations/scope.md#bcw) gives $\deg \nabla h^\ast\le(d-1)^{m-1}$ in the invertible case. In the doubling with $R=0$, $g=b^TDG(b)^Tv$. The single generator still contains the whole inverse problem.

## Losing exactly one variable

A direct computation in [Meng and Yang, Appendix A](#mengyang) explains why a double can sometimes be shortened. Suppose

$$
\Phi(t,w)=tA(w)+B(w),\qquad
g=\nabla A,\qquad M(s)=\mathop{\mathrm{Hess}}\nolimits_w(B+sA).
$$

Here $g$ is a vector. Suppose $\det\mathop{\mathrm{Hess}}\nolimits\Phi=c\ne0$ is constant and $\det M(s)=0$ identically. Expanding the bordered determinant gives $-g^T\mathop{\mathrm{adj}}\nolimits(M(s))g=c$. For constants $\lambda\ne0$ and $\mu$ put

$$
\psi=B+\frac{\lambda}{2}A^2+\mu A .
$$

Then $\mathop{\mathrm{Hess}}\nolimits\psi=M(\mu+\lambda A)+\lambda gg^T$. By multilinearity in the columns its determinant is $-\lambda c$. If $\nabla\Phi$ takes the same value at $(t_0,w_+)$ and $(t_0,w_-)$ then $A(w_+)=A(w_-)=A_0$. With $\mu=t_0-\lambda A_0$ the two gradients of $\psi$ agree. The shared $t_0$ and the vanishing minor play separate roles.

Take the [three-variable map](../foundations/scope.md#a-genuine-polynomial-collision-in-three-variables) $F(x,y,t)=F_0(x,y)+tF_1(x,y)$, where subscripts here mean coefficients of $t$. Let $v$ have three entries and set $A=v^TF_1$, $B=v^TF_0$, $w=(x,y,v)$. The minor vanishes since the three rows indexed by $v$ have support in just two columns. Doubling gives $c=-4$. Two preimages share $t_0=13/2$ and have $v=0$ in the lifted collision. Choose $\lambda=1$, $\mu=13/2$ and multiply the result by two. The resulting polynomial satisfies

$$
\begin{aligned}
\Psi&=A^2+13A+2B,\qquad
\det\mathop{\mathrm{Hess}}\nolimits\Psi=2^5\cdot4=128,\\
\nabla\Psi(\pm1,\mp3/2,0,0,0)&=(0,0,-1/2,0,0).
\end{aligned}
$$

[The exact expansion](../../tools/check_collision.py) verifies the determinant, the two images and the reported 42 terms of total degree at most 14, with equality attained. The third point of the original collision has $t=-1/4$. This elimination does not carry it along. A second elimination would need its own vanishing minor and a suitable pair of points.

## What is special about four variables?

There are three different second derivative conditions on a nonzero **constant** vector $v$.

| Condition on $h$ | Use |
| --- | --- |
| $(\mathop{\mathrm{Hess}}\nolimits h)v=0$ | Excluded for a Keller potential. It can hold for a leading part. |
| $D_v^2h$ is a nonzero constant | A quadratic variable can be eliminated by a partial Legendre transform. |
| $D_v^2h=0$ identically | After a linear change, $h=tA+B$ with $A,B$ independent of $t$. |

For the second row write $h=B(x)+y^T\Lambda(x)+y^TS(x)y/2$, where $S$ is symmetric. With $p=\Lambda+Sy$, elimination gives

$$
\begin{aligned}
\psi_p&=-B+\tfrac12(p-\Lambda)^TS^{-1}(p-\Lambda),\\
\nabla_x\psi_p&=-\nabla_x h,\qquad
\det\mathop{\mathrm{Hess}}\nolimits h=(-1)^n\det S\det\mathop{\mathrm{Hess}}\nolimits_x\psi_p,
\end{aligned}
$$

where $x$ has $n$ entries and the gradient on the right is evaluated **after** differentiation at fixed $y$. The Schur complement proves the determinant identity. If $\det S$ is merely a nonzero polynomial, the change is over $k(x)$. For a constant invertible $S$ the identities work on every fiber over $p$. Injectivity of each $\nabla_x\psi_p$ forces injectivity of $\nabla h$, since $p$ is already part of that gradient. In four variables one constant pivot leaves three variables, where [de Bondt, Theorem 2.1](#lowhess) applies. See [Adamus and Hajto, Lemma 2.7 and Proposition 4.6](#affdir).

For the **third row**, let $t=x_4$ and $\det\mathop{\mathrm{Hess}}\nolimits h=c\ne0$. Put

$$
\mathcal B(A)=(\nabla A)^T\mathop{\mathrm{adj}}\nolimits(\mathop{\mathrm{Hess}}\nolimits A)\nabla A.
$$

Use as inputs [Adamus and Hajto, Lemma 3.1 and Theorem 3.2](#affdir) on the vanishing of this expression in two and three variables. Their Theorem 4.1 proceeds as follows.

1. The coefficient of $t^2$ in the bordered determinant is $-\mathcal B(A)$ in three variables. It vanishes. Theorem 3.2 gives $A=A(x_1,x_2)$ after a linear change.
2. The coefficient of $t$ is now $-B_{33}\mathcal B(A)$, with $\mathcal B$ computed in two variables. If $B_{33}=0$, then $B=x_3C(x_1,x_2)+E(x_1,x_2)$. We recover the first construction with the **plane** map $(C,A)$.
3. Otherwise Lemma 3.1 makes $A=f(x_1)$ after another linear change. The determinant is $-(f')^2\det\mathop{\mathrm{Hess}}\nolimits_{x_2,x_3} B$. Both factors must be units. The last gradient coordinate recovers $x_1$, the two-variable gradient on this fiber recovers $x_2,x_3$, and the first coordinate recovers $t$.

Consequently the assertion restricted to potentials having an affine direction is already equivalent to JC(2). The restriction matters. A choice of an isotropic vector for a different quadratic form at each point would give no such decomposition.

### The recent converse claims

[Tang, Theorem 1.1](#tang) states that every four-variable Keller potential over $\mathbb C$ either has invertible gradient or is of the doubling form after a linear change. This is enough for JC(2) to imply HC(4). [Adamus and Hajto, Theorem 1.1 and Corollary 12.1](#affdir) state the stronger existence of an affine direction over an algebraically closed field, and separate out precisely the doublings with a noninjective plane map. Over an arbitrary field, their linear coordinates in this alternative can be over its algebraic closure. Their Remark 9.1 credits Tang for the dichotomy and the strategy of the weight analysis.

[Little](#leanhess) has deposited a Lean development of the equivalence, with a proof informed by Tang's preprint. The stated theorem concerns an algebraically closed field $K$ of characteristic zero. It says that JC(2) over $K$ is equivalent to HC(4) over $K$, both in the form with a two-sided polynomial inverse. Over any field of characteristic zero the displayed theorem `hc4_of_planarJC2` assumes planar injectivity and proves injectivity of polynomial gradients in four variables with Hessian determinant one. Neither conjecture is proved. The description says that external mathematical review is pending, and we built nothing. See [what a formal proof certifies](../../guides/README.md#claimed-proofs-and-formal-proofs).

The dimension issue appears already in [de Bondt, Theorem 2.2](#lowhess). In at most three variables one can arrange, by a linear change and positive weights, that the leading form still has nonzero Hessian determinant. For a **constant** nonzero determinant the weight of that determinant must then be zero. In his proof of Theorem 2.1 this forces a pattern of zero entries below the anti-diagonal for degree at least three. The reversed gradient becomes triangular with constant nonzero diagonal.

In four variables, if $E$ is the maximum weight for $h$ and $h_w$ the leading form, every term of the Hessian determinant has weight at most

$$
W=4E-2\sum_i w_i.
$$

Its part of weight $W$ is $\det\mathop{\mathrm{Hess}}\nolimits h_w$. Thus $W\ge0$. The leading determinant is zero for $W>0$ and equals $c$ for $W=0$. In [Adamus and Hajto, §10](#affdir), reaching $W=0$ with a nonzero nonnegative weight vector suffices. The difficult part is to control changes in the leading form before reaching such a weight, or to obtain a direction by another exit. At rank three, their Theorem 9.12 gives a translation direction of the **closure of the gradient image of the leading form**. This is a different object from a constant vector in the kernel of the leading Hessian or a common isotropic direction of the full polynomial.

We checked these determinant comparisons and followed the stated dependence of Proposition 11.5 on the rank cases and termination argument in §11. We have not verified all branches of §§9–11 or the corresponding analysis in Tang's §§2–4. The two preprints share methods. We use neither general converse as a premise elsewhere. Even granting both, one still has to rule out or construct a noninvertible plane map in the doubling case.

## Sources

### Meng

Guowu Meng. [Legendre Transform, Hessian Conjecture and Tree Formula](https://arxiv.org/abs/math-ph/0308035v2). Preprint v2 (2005), §1, equation (1), Proposition 1.4 on p. 3 and Theorem 1.5. The equivalence in the proposition quantifies over dimensions.

### LowHess

Michiel de Bondt. [Polynomials with constant Hessian determinants in dimension three](https://arxiv.org/abs/1203.6605v3). Preprint v3 (2015), pp. 5–8, Theorems 2.1 and 2.2 and the proof of Theorem 2.1.

### MengYang

Guowu Meng and Liang Yang. [A five-variable counterexample to the Hessian conjecture, and the low-dimensional status of the Jacobian and Hessian conjectures](https://arxiv.org/abs/2607.22198v2). 2026 preprint, arXiv v2 (marked Version 4), Proposition 2.3, equations (1)–(4), Theorem 6.1 and Appendix A, Lemmas A.1–A.2 and Proposition A.3.

### LegCrit

Elżbieta Adamus and Zbigniew Hajto. [The Legendre potential and invertibility criteria for gradient Keller maps](https://arxiv.org/abs/2610.36736v3). 2026 preprint, v3, Theorems 1.1–1.2, 4.7, 4.15 and 4.17 on pp. 2, 5 and 7–8.

### Tang

Qiyue Tang. [Equivalence of the Four-Variable Hessian and Planar Jacobian Conjectures](https://hexagonmath.org/2611.00156v2). Hexagon preprint v2, posted 6 November 2026. [text](https://hexagonmath.org/pdf/2611.00156v2), Theorem 1.1 and Lemma 1.2 on pp. 3–4, §5 on p. 30. The [disclosure](../../guides/README.md#preprint-disclosures) lists a mix of human and AI writing and human understanding of some parts.

### LeanHess

Jamie Little. [A Lean 4 Formalisation of the Equivalence of the Planar Jacobian Conjecture and the Four-Dimensional Hessian Conjecture](https://doi.org/10.5281/zenodo.24586295). Zenodo, version 1.0.0, 27 November 2026. The description and the README of the [repository](https://github.com/JamieLittle16/HessianConjecture4/tree/41d00c40464f77c7dea78854e40e3707866190e2) were read, with the statements `referenceJC2_iff_referenceHC4` and `hc4_of_planarJC2` as quoted there. The description says that the work had substantial AI assistance.

### AffDir

Elżbieta Adamus and Zbigniew Hajto. [Polynomial solutions of the Monge-Ampère equation in four variables: affine directions and the Legendre transform](https://arxiv.org/abs/2611.37416v1). 2026 preprint, v1, §§1–4, Remark 9.1, Theorems 9.4, 9.12 and 10.3, Lemmas 10.1 and 11.1, Proposition 11.5 and Corollary 12.1. See especially pp. 2–3, 8, 12–15, 37–39, 44–47 and 63–68.
