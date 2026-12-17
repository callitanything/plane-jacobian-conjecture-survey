# Kernels, slices and the plinth ideal

[Survey](../../README.md) · [Operators and moments](../README.md#operators-and-moments) · [Notation](../../guides/README.md) · [Sources](#sources)

A first integral is a nonconstant polynomial killed by a derivation. A slice is a polynomial sent to $1$. A rational slice is allowed to have poles. Three questions that look similar have different answers in the plane.

| Question | What the answer measures |
| --- | --- |
| Which polynomials are first integrals? | The kernel. One generator suffices if the derivation is nonzero and has a first integral. |
| Which elements of the kernel are derivatives? | The plinth ideal. It can be proper and nonzero even for a vector field with no zeros. |
| Does every polynomial eventually differentiate to zero? | Local nilpotence. For one of the coordinate derivations of a Keller map this would give the inverse. |

## The extra variable in the kernel conjecture

Let $f_1,\ldots,f_n$ be a Keller tuple over a field $k$ of characteristic zero. Inverting the Jacobian matrix gives polynomial derivations $\delta_i$ with $\delta_i(f_j)=\delta_{ij}$. See also the [induced Weyl algebra endomorphism](operators.md). The kernel conjecture $\mathrm{KC}(n)$ asserts that $\ker\delta_n=k[f_1,\ldots,f_{n-1}]$. As [Kimura and Okuda, p. 352](#kimuraokuda) explain,

$$
\mathrm{JC}(n+1)\Longrightarrow\mathrm{KC}(n+1)
\Longrightarrow\mathrm{JC}(n).
$$

The first arrow differentiates in polynomial coordinates. For the second, adjoin $f_{n+1}=x_{n+1}$ to an arbitrary Keller tuple in $n$ variables. Now $\delta_{n+1}=\partial_{x_{n+1}}$ has kernel $k[x_1,\ldots,x_n]$. The conjecture identifies this with $k[f_1,\ldots,f_n]$.

**What is known from leading monomials?** Fix a monomial order. If the exponent vectors of the first $t$ leading monomials are linearly independent over $\mathbb Q$, [Theorem 5.3 and Corollary 5.4](#kimuraokuda) give

$$
\bigcap_{i>t}\ker\delta_i=k[f_1,\ldots,f_t].
$$

The proof retains a nonzero minor of the exponent matrix at large primes. To preserve *nonmembership* in the subalgebra under specialization, it also retains the coefficients needed for a Gröbner basis elimination. In the remainder modulo the relations $y_i-f_i(x)$ for $i\le t$, a term involving some original variable $x_j$ must keep its nonzero coefficient. Higher derivatives survive the reduction. Ordinary first derivatives alone would lose information on $p$-th powers in characteristic $p$. Compare the [change of characteristic](../arithmetic/modular.md) and the [lifting problem](../arithmetic/lifting.md).

For $t=1$ the independence is automatic. In particular $\mathrm{KC}(2)$ follows. Applying the second arrow to a **plane** map would require $t=2$ in three variables. Even the automorphism $(x,y+x^2,z)$ fails the independence test in a degree order, where the first two exponent vectors are proportional. The adjoined variable does nothing to those vectors.

## The plinth ideal of a plane Hamiltonian

Write $A=\mathbb C[x,y]$. For a nonzero family of derivations on the plane, [Nowicki and Nagata, Theorem 2.8](#nowickinagata) describe the common kernel as $\mathbb C[T]$, allowing the case of constants alone. For $D_P=J(P,-)$ with $P$ having no critical points, we can identify the generator **without assuming any mate**.

Indeed, for $h\in\ker D_P$ we have $dh=g\thinspace dP$ in the function field. Coprimality of $P_x,P_y$ gives $g\in A$. For nonconstant $h$, comparison of degrees gives $\deg g=\deg h-\deg P<\deg h$. Differentiating the identity gives $dg\wedge dP=0$. Inductively $g$ is a polynomial in $P$. Integrating it in the one variable $P$ proves $\ker D_P=\mathbb C[P]$. This argument only needs coprime partial derivatives. For $P=x^2$ the kernel is $\mathbb C[x]$, strictly larger than $\mathbb C[P]$.

For any derivation $D$, its **plinth ideal** is $D(A)\cap\ker D$, an ideal in $\ker D$ by the product rule. See [Kuroda, §9](#kurodaplinth). For $D_P$ this ideal is also the annihilator of $[1]$ in the $\mathbb C[P]$-module $A/D_P(A)$. Thus [Q0028, Theorem 103](../polynomials/exactness.md#a-comparison-with-independently-prescribed-genus-and-pole-order) computes the full ideal for the family constructed there

$$
D_P(A)\cap\ker D_P=P^d\mathbb C[P].
$$

For comparison $P=x$ has the whole kernel as its plinth ideal. In the displayed family the exponent $d\ge2$ and the positive genus of the generic fiber vary independently. If $D_P(a)=P^d$, then $a/P^d$ is a rational slice. A polynomial slice would put $1$ in this proper ideal.

**Compare the locally nilpotent case.** By the plane classification recalled in [Barkatou, El Houari and El Kahoui, Theorem 2.4](#bekplinth), a nonzero locally nilpotent derivation has the form $h(f)\partial_g$ in polynomial coordinates $f,g$. Its plinth ideal is $h(f)\mathbb C[f]$. A nonconstant $h$ forces zeros of the vector field. In [Q0028](../../cases/Q0028.md) the vector field has no zeros and the plinth ideal is proper, so this classification cannot produce the example.

**What if there is a polynomial slice?** If $D_P Q=1$, the polynomials killed by some power are exactly

$$
\bigcup_{j\ge1}\ker D_P^j=\mathbb C[P,Q].
$$

For $D_P^{m+1}a=0$ subtract $Q^mD_P^m(a)/m!$ from $a$. The remainder is killed by $D_P^m$ and the coefficient of $Q^m$ belongs to the kernel just computed. The reverse inclusion follows by differentiation. Hence for this Keller pair invertibility is equivalent to local nilpotence of $D_P$. A slice alone gives a rule for subtraction once a terminating power is known.

## Lie derivatives of the area form

There is a related test on a **single** element. In [Q0122](../../cases/Q0122.md), [Theorem 909](moments.md#comparison-with-the-project), the operator acts on the coefficient of a two-form. Here is the argument with the kernel theorem as input.

Let $X=V\partial_x-U\partial_y$ be a polynomial vector field on the complex plane with a polynomial slice $Q$. Write $\omega=U\thinspace dx+V\thinspace dy$ and

$$
D(h)=X(h)+h\thinspace\mathop{\mathrm{div}}\nolimits X,\qquad
\mathcal N(D)=\bigcup_{j\ge1}\ker D^j.
$$

Then $dQ\wedge\omega=dx\wedge dy$ and $d(h\omega)=D(h)\thinspace dx\wedge dy$. In general $D$ need not be a derivation. If $X$ has no polynomial first integral, then $\mathcal N(D)=0$. Otherwise take a generator $T$ of $\ker X$ as above and set $\Delta=J(Q,T)$. Then

$$
\ker D=\Delta\mathbb C[T],\qquad
\mathcal N(D)=\Delta\mathbb C[Q,T].
$$

**Proof.** The equation $D(h)=0$ is equivalent to $h\omega=dR$ for a polynomial $R$, since closed polynomial one-forms on the plane are exact. In the basis $dQ,\omega$ one has

$$
dR=X(R)\thinspace dQ+J(Q,R)\thinspace\omega.
$$

Consequently $\ker D=J(Q,\ker X)$ as vector spaces. In the absence of first integrals $D$ is injective. In the other case $\Delta\ne0$ because $dT=\Delta\omega$ and $T$ is nonconstant. Every polynomial in $T$ has a polynomial primitive in $T$, proving the formula for the kernel. The same subtraction as for $D_P$ works because $D(Qh)=h+QD(h)$. Conversely $D(\Delta f)=\Delta X(f)$, proving the formula for the union.

Thus **some iterate of $D$ kills $1$ if and only if $\mathop{\mathrm{div}}\nolimits X=0$**. For the forward implication, $1\in\mathcal N(D)$ forces $\Delta$ to be a unit, and $D(\Delta)=0$. For the reverse implication use $D(1)=\mathop{\mathrm{div}}\nolimits X$.

When $T$ exists, even a nontrivial linear relation with constant coefficients among the iterates $D^i(1)$, $i\ge0$, suffices. Their span is then finite dimensional and invariant under $D$. For an eigenvector $h$ with eigenvalue $\lambda\ne0$ one would have $X(h/\Delta)=\lambda h/\Delta$. As $\Delta\ne0$, the extension $L=\mathbb C(x,y)$ of $K=\mathbb C(Q,T)$ is finite separable. On $K$ the derivation $X$ differentiates in $Q$ with $T$ fixed. Taking the norm $N$ of $h/\Delta$ gives

$$
\frac{\partial_Q N}{N}=[L:K]\lambda .
$$

Indeed the extended derivation commutes with the embeddings into a normal closure. The logarithmic derivative of a nonzero rational function of $Q$ vanishes at $Q=\infty$. This excludes every nonzero eigenvalue, so the operator on the span is nilpotent.

**Tests of the hypotheses.**

* With $X=x^2\partial_x-3xy\partial_y$ one has $D(1)=-x$ and $D^2(1)=0$. The vector field vanishes at the origin, precluding a slice.
* Add $\partial_z$ to this vector field on three-space. The slice $z$ exists and the two displayed iterates stay the same. In both examples $x^3y$ is a first integral. The plane proof used exactness of a closed **one**-form to obtain a function $R$.
* For $X=\partial_x+y\partial_y$ the slice is $x$ and $D(1)=1$. There is a linear relation but no polynomial first integral. Indeed the coefficient of $y^i$ in an invariant must solve $g_i'+i g_i=0$.

A condition on the orbit of the area form is distinct from the [surjectivity problem for a derivation on all polynomials](moments.md). Even with zero divergence one still has to show local nilpotence to use the inversion test above.

## Sources

### KimuraOkuda

Shun-ichi Kimura and Shun-ichiro Okuda. [Positive characteristic approach to Weak Kernel Conjecture](https://www.math.sci.hiroshima-u.ac.jp/hmj/v35.3/351-370.pdf). Hiroshima Mathematical Journal 35 (2005), 351–370. Introduction, p. 352, Definition 2.12 and Theorem 2.13, p. 358, Remark 5.2, Theorem 5.3, Corollary 5.4 and the specialization argument, pp. 368–370.

### NowickiNagata

Andrzej Nowicki and Masayoshi Nagata. [Rings of constants for k-derivations in k&#91;x₁, …, xₙ&#93;](https://doi.org/10.1215/kjm/1250520561). Journal of Mathematics of Kyoto University 28 (1988), 111–118. [Theorem 2.8, p. 113](https://scispace.com/pdf/rings-of-constants-for-k-derivations-in-k-x-1-ldots-x-n-2uva446ik2.pdf#page=3). Theorem 2.6 concerns finite generation. The one-generator statement used here is Theorem 2.8.

### KurodaPlinth

Shigeru Kuroda. [Wildness of polynomial automorphisms: Applications of the Shestakov-Umirbaev theory and its generalization](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B24/pdf/B24_005.pdf#page=15). RIMS Kôkyûroku Bessatsu B24 (2011), 103–120. Section 9, p. 117, the definition before Lemma 9.2. Local nilpotence enters the subsequent assertions.

### BEKPlinth

Moulay A. Barkatou, Hassan El Houari and M'hammed El Kahoui. [Triangulable locally nilpotent derivations in dimension three](https://arxiv.org/abs/0705.2492v1). Preprint, v1 (2007), Theorem 2.4, p. 3 and §2.4, p. 4. Compare Example 6.1, p. 12 for a computation in three variables.
