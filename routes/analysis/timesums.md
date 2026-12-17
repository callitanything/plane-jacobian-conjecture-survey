# Sums over a time fiber

[Survey](../../README.md) · [Global analysis](../README.md#global-analysis) · [Notation](../../guides/README.md) · [Sources](#sources)

Three uses of the word *trace* lead to different questions.

* In the Abel transform one sums forms over intersections with moving curves. In [Weimann, §3.2 and Theorem 4.1](#toricabel), the generic intersection is finite. Under the toric concavity and chart hypotheses, rational dependence of the trace on the constant coefficients characterizes algebraic extension of the hypersurface and rational extension of a top form nonzero on each component.
* A weighted sum of compositions may define a nuclear operator. In [Bandtlow and Jenkinson, §2.6, Proposition 2.10 and Theorem 4.2](#ruelle), all images together have relatively compact closure in the domain and the supremum norms of the weights are summable. The trace of an operator power uses **fixed points** of words.
* For the [time map on an escaping leaf](escape.md#high-leaves-and-eventual-coincidences), a fiber can be countably infinite. Among rational functions with denominator leading term $y^a$ and numerator of smaller degree, which sum to zero over every such fiber? [Q0084](../../cases/Q0084.md) reduces the test to the **field trace** for a single polynomial map, and finds a class where every pole of the sum is explicit.

## Can iteration create cancellation?

Use the [coordinates and map](escape.md#choosing-the-map-to-iterate) $G$ of [(1179)–(1180)](escape.md#choosing-the-map-to-iterate). Write $G_\ast f$ for the trace of multiplication by $f$ over the target function field. Over general $v$ it is $\sum_{Gu=v} f(u)$ without division by the degree $N$.

**Theorem 438.** Fix $f=M/S$ rational on the complex plane of two variables, with $\deg M<a$ and leading homogeneous part $S_a=y^a$. On **each** leaf $L$ of sufficiently large height, with any origin of time, the sum

$$
\mathcal T_L f(\xi)=\sum_{\substack{u\in L\\
W(u)=\xi}}f(u)
\qquad\text{(1203)}
$$

converges absolutely outside a closed discrete set and defines a meromorphic function. The following are equivalent.

1. The sum is holomorphic throughout the time plane.
2. It is identically zero.
3. $G_\ast f=0$ in the rational function field.

The decay assumption matters even for an automorphism. With $N=1$ and $f=1$, the sum is the constant one by [Theorem 426](escape.md#high-leaves-and-eventual-coincidences).

**Convergence.** All ends of $S=0$ have direction $q=[1:0:0]$. At infinity outside $V$, $|y|\ge c_0\Vert u\Vert$ for some $c_0>0$, so $f=O(1/\Vert u\Vert)$. The set $L\cap V$ is bounded because $g$ is fixed there. By [Corollary 429](escape.md#what-needs-both-plane-coordinates), the absolute sum over $\Vert u\Vert>2^j$ for large $j$ is bounded uniformly in $\xi$ by

$$
C\sum_{i\ge j}(1+i)^{\log N/\log k}2^{-i}.
\qquad\text{(1204)}
$$

Use the decomposition over any bounded open disc from [Theorem 426](escape.md#high-leaves-and-eventual-coincidences). At an added point of the finite completion the plane norm tends to infinity. Otherwise a subsequence would converge in the leaf by properness of $(W,u)$. The finite part before completion is open and closed over the disc, so its limit could not be an added point. Thus $f$ extends by zero there. The finite sum is meromorphic by summing Laurent expansions over the roots of each local power map. Of the other discs only finitely many visit a fixed bounded region in the plane over a compact set of times, again by properness. Apply (1204) to the rest. Density of $L$ in a real three-dimensional level precludes $S|_L\equiv0$. Zeros of this restriction have bounded plane coordinates, so their times form a closed discrete set.

**One step.** The image of $S=0$ is closed since $G$ takes its ends to infinity. At $v$ off that image, take a sequence of general values tending to $v$. Each actual preimage gives a local inverse. The remaining preimages escape to infinity, eventually outside $V$ because a distant point in $V$ has distant image. Their contributions tend to zero. Hence $h=G_\ast f$ is locally bounded off the image and

$$
h(v)=\sum_{Gu=v} f(u)
\qquad\text{(1205)}
$$

holds there even at nonproper values. As $v$ tends to infinity outside $V$, every preimage tends to infinity outside $V$. Thus $h$ decays in an open set of directions. If polynomial it must vanish. Otherwise all ends of its pole divisor lie in $T$, the invariant region of injectivity in [Lemma 423](escape.md#choosing-the-map-to-iterate). After cancellation and rescaling the denominator again has leading part a power of $y$, and the decay forces the numerator to have smaller degree.

**Passing to the next leaf.** Let $p\in L$, let $L'$ contain $Gp$ and set times to zero at these two points. Then $G^{-1}L'=L$ and $G$ maps $L$ onto $L'$. Indeed there are no omitted values at these heights. Each point of $L'$ eventually belongs to the chart disc of the corresponding iterate of $Gp$. All its preimages lie on $L$ by connectedness in [Lemma 424](escape.md#why-a-single-disc-sees-the-whole-cover). The opposite inclusion and $W'\circ G=A W$ follow from the time formula. Absolute convergence and (1205) give, first off all candidate poles,

$$
\mathcal T_L f(\xi)=\mathcal T_{L'}h(A\xi).
\qquad\text{(1206)}
$$

**A pole persists.** Suppose $h\ne0$. On a chosen end of its pole divisor, $z$ has a pole and takes every sufficiently large value transversely. Every high leaf $L'$ contains some full $D(c)$ at its height. Indeed take a point whose iterate belongs to a chart disc, take a corresponding root of its $z$ coordinate back in $V$ and use forward invariance and [Lemma 424](escape.md#why-a-single-disc-sees-the-whole-cover). The intersection of this disc with the chosen end avoids other components and numerator zeros sufficiently far out. Hence $h|_{L'}$ has a pole. For large enough height every such pole lies in $T$, since $g$ is bounded on compact sets. Equal times give eventual coincidence and $G$ is injective on $T$. Thus distinct poles have different times, and the remaining sum is regular at each of them by the convergence argument. This proves $1\Rightarrow3$. Equation (1206) gives $3\Rightarrow2$, and $2\Rightarrow1$ is immediate.

## One line determines the sum

**Proposition 439.** Fix $c\in\mathbb C$, take the height sufficiently large and choose $p\in D(b)\subset L$ with $W(p)=0$. For each $\eta$ in the union of the groups $\mu_{d^n}$ of $d^n$-th roots of unity put

$$
u_\eta(c)=D(\eta b)\cap\lbrace y=c\rbrace,\qquad
\xi_\eta(c)=W(u_\eta(c)).
$$

Each intersection is a single point moving holomorphically with $c$ locally. With $b,L,W$ fixed,

$$
\mathcal T_L\left(\frac1{y-c}\right)(\xi)
=\sum_\eta\frac{\xi_\eta'(c)}{\xi-\xi_\eta(c)} .
\qquad\text{(1207)}
$$

The poles are simple and distinct. The series converges locally normally off them. In particular there is no undetermined entire summand.

On $y=c$, $z\sim x$ has a simple pole at infinity. All intersections with a sufficiently high leaf are in $V$. They are precisely the stated points by the full inverse image description of $L_n$ and $z\circ G=z^d$. On $D(\eta b)$ time differs from $w$ by a constant. Thus the residues are $\xi_\eta'(c)\ne0$ by local inversion. They are bounded for fixed $b,c$, using coordinates $(z,y)$ on a compact neighborhood over $|z|=|b|$ near this line.

The restriction of $G$ to the line is generically one-to-one. It factors finitely through the normalization of its image, a rational affine curve with one point at infinity, hence an affine line. A polynomial to this line has degree one because its composite has nonvanishing derivative. The images of distinct sufficiently distant points are therefore distinct, and lie in $T$. They remain distinct under iteration. This proves the assertion about poles by [Theorem 426](escape.md#high-leaves-and-eventual-coincidences).

Let $F_n$ be the finite sum on $L_n$ completed over $\Delta_n$ as in [Theorem 425](escape.md#time-on-the-leaf). Its poles are precisely those with $\eta^{d^n}=1$. For all large $n$ these lie in $|\xi|<3r_n/4$ by [(1187)](escape.md#time-on-the-leaf), since their iterates have $|w|<\varepsilon |b_n|^2/4$ and $w_n/b_n^2\to0$. Conversely, if $j\ge2$ is the first index with $\eta^{d^j}=1$ then $\xi_\eta\notin\Delta_{j-2}$. Otherwise $Y_{j-1}(\xi_\eta)$ in [Theorem 426](escape.md#high-leaves-and-eventual-coincidences) and $G^{j-1}u_\eta$ would both lie in $T$ with the same image. Equality would force $\eta^{d^{j-1}}=1$. Since at most $d^j$ terms appear at stage $j$, [(1187)](escape.md#time-on-the-leaf) and the residue bound give normal convergence.

On $|\xi|=r_n$, the coordinate of $G^nu$ satisfies $|w|>\varepsilon|b_n|^2/4$ for large $n$, so $G^{n-1}u\notin V$. For $m<m'<d$ the estimate

$$
\log^+\Vert Gv\Vert\le m'\log^+\Vert v\Vert+C,\qquad Gv\notin V
$$

applies for the first $n-1$ steps. Compare with $g(G^{n-1}u)=d^{n-1}g(u)$ and $g\le\log^+\Vert\cdot\Vert+O(1)$. It follows that $\log\Vert u\Vert\ge C_1(d/m')^{n-1}$ with $C_1>0$ for large $n$. Added points contribute zero. Thus on this circle

$$
\sup|F_n|=O\left(N^n e^{-C_1(d/m')^{n-1}}\right).
$$

The sum of the corresponding principal parts is $O(d^n/r_n)$ there. The difference is holomorphic inside, so the maximum principle makes it tend to zero on compact sets. Exhaustion of the leaf and (1204) now give (1207).

## Sources

### ToricAbel

Martin Weimann. [Concavity, Abel-transform and the Abel-inverse theorem in smooth complete toric varieties](https://arxiv.org/abs/0705.0247v2). Version 2 (2009), §3.2, pp. 18–19, Theorem 4.1 and Remark 4.2, p. 21. The selected chart must satisfy condition $(\ast)$ on the elementary simplex.

### Ruelle

Oscar F. Bandtlow and Oliver Jenkinson. [On the Ruelle eigenvalue sequence](https://doi.org/10.1017/S0143385708000059). Ergodic Theory and Dynamical Systems 28 (2008), 1701–1711. [Author manuscript](https://webspace.maths.qmul.ac.uk/o.m.jenkinson/ruelle2.pdf), §2.2 and §§2.6–2.10, pp. 2–4, (3), Proposition 2.10, and Theorem 4.2, (10), pp. 6–7.
