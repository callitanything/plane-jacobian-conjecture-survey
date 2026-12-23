# Neighborhoods of the line at infinity and flatness

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Evidence](../../guides/README.md#how-to-weigh-the-evidence) · [Sources](#sources)

A Keller map of the plane is determined by its restriction to a neighborhood of the line at infinity. One can therefore replace the plane by an abstract surface that contains a rational curve of self-intersection one and ask which conclusions survive. Orevkov constructed noninjective immersions of such surfaces. One of them passes the numerical tests at infinity described below, but does not come from polynomials. The missing property is called flatness. This chapter explains how to recognize it and how it is related to extending a covering over the finite plane.

Work over $\mathbb C$. A **$(+1)$-pair** $(U,l)$ is a smooth connected analytic surface $U$ with a curve $l\cong\mathbb P^1$ of self-intersection one. Put $V=U\setminus l$. The pair is **flat** if some neighborhood of $l$ in $U$ is isomorphic to a neighborhood of a line in $\mathbb P^2$, with $l$ going to the line. This is a property of the germ along $l$. [Orevkov, Definition 0.1](boundary.md#orevinf), asks that all of $U$ embed in $\mathbb P^2$, and the two notions agree after shrinking $U$. A **meromorphic immersion** is a local biholomorphism $f=(P,Q):V\to\mathbb C^2$ whose components are meromorphic on $U$.

## The conjecture near the line at infinity

**([Orevkov 1990, introduction](boundary.md#orevexample), and [2001, p. 1](boundary.md#orevinf)).** A meromorphic immersion of a flat pair is, near $l$, the restriction of a Keller map. Hence JC(2) holds if and only if every meromorphic immersion of a flat pair is injective near $l$.

*Decisive step.* Identify a neighborhood of $l$ with the outside of a ball together with the line at infinity. By Hartogs, $P$ and $Q$ extend to entire functions. They have poles of finite order along $l$, so they are polynomials. Their Jacobian has no zero outside a ball. The zero set of a nonconstant polynomial is unbounded, so the Jacobian is constant. For the equivalence, note that a Keller map injective near infinity has a general fiber with one point and is an automorphism.

Flatness is used only to extend across the ball. The next statement says when it is automatic.

**Compact surfaces ([Falla Luza and Loray, Proposition 2.10](#fallaloray), from Hurtubise and Kamran).** Let $S$ be a smooth compact surface containing $l$ with $l^2=1$. Then there is a morphism $\sigma:S\to\mathbb P^2$ that is an isomorphism near $l$ and sends $l$ to a line. In particular the germ is flat.

*Decisive step.* One has $H^1(S,\mathcal O_S)=0$. So $l$ and two nearby deformations without a common point are zero sets of sections $F_0,F_1,F_2$ of one line bundle. The map $\sigma=(F_0:F_1:F_2)$ has degree $l^2=1$, and it contracts only curves disjoint from $l$. Conversely, a flat germ lies in $\mathbb P^2$. For germs, flat therefore means the same as contained in a smooth compact surface.

**Direct consequence.** If $S\setminus l$ is affine, it is $\mathbb C^2$. A curve contracted by $\sigma$ would be compact and contained in $S\setminus l$, which is impossible, so $S=\mathbb P^2$. Without affineness this fails for the plane blown up at a finite point.

## Gluing two charts

A germ of $(+1)$-pair is covered by two charts with coordinates $(x,y)$ and $(x_\infty,y_\infty)$, glued over $x\ne0$ by

$$
x_\infty=\frac1x+a(x,y),\qquad y_\infty=\frac yx+b(x,y),\qquad l=\lbrace y=0\rbrace .
$$

For $a=b=0$ this is a line in the plane.

**Normal form ([Falla Luza and Loray, Theorem 4.2, p. 14](#fallaloray), after Mishustin).** Coordinates can be chosen so that

$$
\begin{aligned}
a&=\sum a_{m,n}x^my^n,&& n\ge4,\quad 1-n\le m\le-3,\\
b&=\sum b_{m,n}x^my^n,&& n\ge3,\quad 1-n\le m\le-2 .
\end{aligned}
$$

With a fixed coordinate on $l$, the remaining freedom is a group of dimension four ([Corollary 4.5, p. 16](#fallaloray)). One of its parameters, $\gamma$, acts by

$$
b_{-2,3}\longmapsto b_{-2,3}-\gamma,\qquad
a_{-3,4}\longmapsto a_{-3,4}+2\gamma b_{-2,3}-\gamma^2 .
$$

So every germ has a normal form with $b_{-2,3}=0$.

**Reading off flatness (direct consequence).** Take any normal form with $b_{-2,3}=0$. The germ is flat if and only if $a=b=0$ in it. The flat germs form the orbit of $a=b=0$. This orbit is written out on [p. 15](#fallaloray) and depends on one number $c$, with $b_{-2,3}=-c$ and $a_{-3,4}=-c^2$. Its only member with $b_{-2,3}=0$ has $c=0$. The normalization is needed, since the members with $c\ne0$ are flat with a nonzero normal form.

### Functions with a simple pole

In the plane the functions $1/y$ and $x/y$ have a simple pole along the line. In general they are given only on the first chart. If both extend to functions $f_1,f_2$ near $l$ with a simple pole there and the same leading terms, then $(1:f_1:f_2)$ embeds a neighborhood of $l$ in $\mathbb P^2$. In the target coordinates it reads $1/f_1=y+\cdots$ and $f_2/f_1=x+\cdots$. So the germ is flat exactly when both extend.

On the second chart the leading terms are those of $x_\infty/y_\infty$ and $1/y_\infty$. The obstructions are the differences

$$
\begin{aligned}
\delta(1/y)&=\frac{x_\infty}{y_\infty}-\frac1y=\frac{ax}y-\frac{bx}{y^2}+\cdots,\\
\delta(x/y)&=\frac1{y_\infty}-\frac xy=-\frac{bx^2}{y^2}+\cdots,
\end{aligned}
$$

taken modulo sums of a function holomorphic on the first chart and one holomorphic on the second. The dots are of order at least two in $a,b$. To leading order in $y$, holomorphic functions on the first chart supply $x^my^j$ with $m\ge0$ and those on the second supply $m\le-j$. Matching corrections of lower order are constant on $l$. After subtracting the constant, their first nonzero terms would give a nonzero section of $\mathcal O_{\mathbb P^1}(-j)$ for some $j>0$, which is impossible. The monomials with $-j\lt m\lt0$ remain. If the lowest term in $y$ of such a difference contains one of them, no correction removes it.

**Project argument, checked.** If a normal form has $b_{-2,3}=0$ and $(a,b)\ne(0,0)$, then $\delta(1/y)$ or $\delta(x/y)$ is not removable, even by formal power series in $y$. Give the zero series order infinity. For the proof let $n_0$ be the lowest order in $y$ of $b$. Suppose first that a term $b_{m,n_0}x^my^{n_0}$ with $m\ne-2$ occurs. It appears in the lowest part of $\delta(x/y)$ as $x^{m+2}y^{n_0-2}$. Otherwise $b$ starts with $b_{-2,n_0}x^{-2}y^{n_0}$, $n_0\ge4$, or is zero. Then use $\delta(1/y)$, whose lowest order is the smaller of $n_a-1$ and $n_0-2$, with $n_a$ the lowest order of $a$. The terms from $a$ and from $m=-2$ are distinct monomials, and terms quadratic in $a,b$ start later. All these monomials lie in the remaining range. The omitted case $m=-2$, $n=3$ gives $x^{-1}y$, which is removable at order one.

### Other criteria

* **Pencils and fibrations.** The germ is flat if, for two points of $l$, the deformations of $l$ through each point lie in a pencil ([Falla Luza and Loray, Proposition 2.8, p. 7](#fallaloray)). It is also flat if it has three distinct fibrations transverse to $l$ ([Theorem 5.1, p. 17](#fallaloray), and [Falla Luza and Sad, p. 1](#fallasad)). The example below has exactly two.
* **The dual equation.** The curves near $l$ form a surface with coordinates $(X,Y)$. Those through a fixed point of $U$ are the graphs of solutions of $Y''=A+BY'+CY'^2+DY'^3$. This gives a one-to-one correspondence between germs of $(+1)$-pairs and germs of such equations, up to isomorphism ([Theorem 2.4, p. 5](#fallaloray), after Le Brun). The pair is flat exactly when the equation can be transformed to $Y''=0$. Liouville's criterion tests this by two explicit expressions $L_1,L_2$ in $A,B,C,D$, which must vanish identically ([Proposition 2.12, p. 8](#fallaloray)).

## The fourth root of a neighborhood of a conic

This example is due to [Falla Luza and Loray, §5.3 and Remark 5.12, pp. 19 and 21](#fallaloray). [Lvovski, Construction 5.3 and Proposition 5.4, p. 14](#lvovgerms), generalizes it to every positive self-intersection. We use it as a test throughout.

Let $\Delta$ be the diagonal of $\mathbb P^1\times\mathbb P^1$, so $\Delta^2=2$. Take the double cover of a neighborhood of $\Delta$ ramified along $\Delta$. The curve above $\Delta$ has self-intersection one. The quotient of $\mathbb P^1\times\mathbb P^1$ by exchanging the factors is $\mathbb P^2$, ramified along a conic $C$. Hence the pair is also a cyclic cover of degree four of a neighborhood of $C$, and $C^2=4$.

**The gluing map.** Let $s,t$ be the coordinates on the two factors and put $s=x+y^2$, $t=x-y^2$. Near infinity use $1/s$ and $1/t$ in the same way, with a constant factor in the choice of $y_\infty$. Then

$$
x_\infty=\frac12\Bigl(\frac1s+\frac1t\Bigr)=\frac{x}{x^2-y^4},\qquad
y_\infty^2=\frac12\Bigl(\frac1t-\frac1s\Bigr)=\frac{y^2}{x^2-y^4}.
$$

Expanding gives a normal form with $b_{-2,3}=0$,

$$
a=x^{-3}y^4+x^{-5}y^8+\cdots,\qquad
b=\tfrac12x^{-3}y^5+\tfrac38x^{-5}y^9+\cdots .
$$

Falla Luza and Loray use $s=x$, $t=x-y^2$ and obtain another normal form, with $a=0$, $b_{-2,3}=\tfrac12$ and $b_{-3,5}=\tfrac38$. The shift $\gamma=\tfrac12$ followed by rescaling $y$ leads to ours.

**It is not flat.** One proof is theirs. The two projections to $\mathbb P^1$ lift to fibrations transverse to $l$ that are tangent to each other along $l$. In $\mathbb P^2$ a fibration transverse to a line is a pencil of lines, and two pencils are tangent along the line through their base points, which is a common leaf. Here $l$ is not a leaf. The second proof reads the obstruction (project argument, checked),

$$
\frac{x_\infty}{y_\infty}-\frac1y=\tfrac12x^{-2}y^3+\cdots,\qquad
\frac1{y_\infty}-\frac xy=-\tfrac12x^{-1}y^3+\cdots .
$$

Both monomials satisfy $-3\lt m\lt0$, so neither function extends. The dual equation is $Y''=(XY'-Y)^3$ up to scaling ([Proposition 5.10, p. 20](#fallaloray)). Liouville's first expression for it is $36Y$, which confirms the conclusion.

**It has many functions.** The functions $1/(s-t)$ and $(s+t)/(s-t)$, equal to $1/(2y^2)$ and $x/y^2$, are meromorphic near $l$ and algebraically independent. So two independent meromorphic functions do not make a germ flat. For the fields that can occur see [Lvovski, Propositions 1.1 and 1.2](#lvovfields).

**Why the cover stops (direct consequence).** Let $T$ be a tubular neighborhood of $C$. Then $\pi_1(T\setminus C)=\mathbb Z/4$, since $C^2=4$ ([Lvovski, Lemma 5.1, p. 14](#lvovgerms)), whereas $\pi_1(\mathbb P^2\setminus C)=\mathbb Z/2$. The fourfold cover corresponds to the regular action of $\mathbb Z/4$. The element of order two becomes trivial in $\mathbb P^2\setminus C$ but moves all sheets. So the cover does not extend over $\mathbb P^2\setminus C$. Its quotient by this element is the double cover, which extends to $\mathbb P^1\times\mathbb P^1$. Compare [Remark 5.7, p. 19](#fallaloray).

## Immersions that are not injective

For one particular pair, [Orevkov's Proposition 0.1 of 1990](boundary.md#orevexample) gives a noninjective meromorphic immersion. It has topological degree $36$ ([Domrina and Orevkov, p. 2](boundary.md#domfirst)).

**The index ([Orevkov 2001, pp. 1–2 and Proposition 2.4, p. 9](boundary.md#orevinf)).** The index of an immersion is the degree of the Gauss map on the boundary of a tubular neighborhood of $l$, with reversed orientation. For every immersion of a flat pair it is one. The extended Keller map is a local diffeomorphism, so this degree is the same on all spheres around the origin. On small spheres the map is an embedding.

For an arbitrary pair, resolve $f$ by blowing up points of $l$. Let $D_i$ be the [dicritical curves](boundary.md#what-an-example-at-infinity-settles) and $n_i$ their ramification orders. Contract the curves mapping into the line at infinity to one point $\infty$, and every other connected curve in a fiber to a point. Let $\mu_x$ be the local degree at $x$. Then

$$
\mathrm{ind}=\mu_\infty-\sum_i\Bigl(n_i+\sum_{x\in D_i\setminus\lbrace\infty\rbrace}(\mu_x-n_i)\Bigr).
$$

For a Keller map $\mu_\infty=N$, and $\mathrm{ind}=1$ is the [count of lost sheets](boundary.md#comparing-totals-with-a-classical-calculation). The 1990 immersion has an index different from one, so its pair is not flat.

**Index one is not enough ([Orevkov 2001, Proposition 0.2 and §3](boundary.md#orevinf)).** A second construction, for another pair, has $N=21$ and one dicritical curve with $n=4$. Its image $D$ is parametrized by polynomials of degrees $60$ and $9$. The parametrization has eight singular branches, one of type $A_4$ and seven of type $A_2$, each with $\mu_x=6$. The formula gives $21-4-8\cdot(6-4)=1$. We call this *the immersion of index one*.

## What the numbers at infinity see

[Domrina and Orevkov, Theorem 0.2, p. 1](boundary.md#domfirst), exclude a four-sheeted Keller map with one dicritical component by listing possible boundary graphs. For a union of curves $C_i$ use the determinant $\det(-(C_i\cdot C_j)_{ij})$, as in [Orevkov 2001, p. 3](boundary.md#orevinf).

| Input | Statement | Source |
| --- | --- | --- |
| Blowups of a line | At the proper transform of $l$ all branches of the boundary graph have determinant one. At any other vertex at most one branch away from $l$ has another determinant. | [Orevkov 2001, 1.3, p. 5](boundary.md#orevinf) |
| Covering of curves | For a proper map of smooth surfaces and the full inverse image of a compact divisor, let $\widetilde D_1$ be the only noncontracted curve over $D_1$, of degree $m$ over it and ramification order $n$. For nonzero denominators divide the determinant without this curve by the one with it. The quotient for the source is $n/m$ times the quotient for the target. The denominators vanish simultaneously. | [Proposition 1.2, p. 4](boundary.md#orevinf) |
| Constant Jacobian | A dicritical curve has coefficient $n_i-1$ in the divisor of the pulled-back area form $dP\wedge dQ$. | [Proposition 2.2, p. 8](boundary.md#orevinf) |
| Image curve | For the image curve with one place at infinity in their minimal resolution, with neither partial degree of its equation dividing the other, the semigroup theorem of Abhyankar and Moh gives $\det L_a>1$ for the left branch at each node of the splice diagram. | [Domrina and Orevkov, condition (2d) and Proposition 2.1(b), pp. 6–7](boundary.md#domfirst) |

For the resulting bounds on $N$ see the [table of small degrees](boundary.md#geometric-degree-as-a-test-of-a-method). For one dicritical curve, two characteristic pairs at infinity and one boundary curve in the target with a single noncontracted preimage, [Orevkov 2001, p. 13](boundary.md#orevinf), reports a computer enumeration. There is no solution for $N\lt9$ and exactly one for $N=9$. A Keller map with these data would have component degrees $48$ and $64$. Orevkov states that this solution gives an immersion of a pair and does not give the construction there.

**What the tests detect (project argument, checked).** Consider the immersion of degree $21$. After four additional blowups in [Orevkov, §3.5, p. 20](boundary.md#orevinf), the graph in Fig. 16 contracts to a single $(+1)$-curve. The first row therefore applies. The resolved map is proper over a small neighborhood of the target boundary. Indeed, the compact frontier of a tube about its inverse image maps away from the boundary, so one can restrict to a smaller target neighborhood.

Apply the second row to the whole boundary at $L_1$. For the branch at $L_1$ containing $L_2$, take only the connected component over that branch containing $\widetilde L_2$, using the same compact frontier argument for this component. In Fig. 7 this accounts for $4\cdot2=8$ sheets. The other thirteen sheets would spoil uniqueness over $L_2$. The whole boundary has determinant $-1$ in the target and $-7$ in the source. The chosen branches both have determinant one. Cancelling the two minus signs in the first comparison gives the equalities in (14) on p. 13.

$$
\frac{20\cdot1}{7}=\frac{1}{21}\cdot3\cdot20,\qquad
\frac{3\cdot17\cdot2}{1}=\frac{2}{4}\cdot68\cdot3.
$$

The transverse order is $4$ by §§3.3.5 and 3.5, so the canonical coefficient is $4-1=3$. The pair at the dicritical vertex in Fig. 7 is reversed relative to its legend. In Fig. 5 with the data on p. 13, the left branches in the target have determinants $3$ and $112$. Figs. 7, 8 and 11 exchange the left and lower arms at the first node, placing $20$ on the left. Both drawings give left determinants greater than one.

The parametrization degrees $60,9$ give the two partial degrees of the image equation in reverse order after division by the generic degree of the parametrization. Neither divides the other. Thus the four tests and index one are compatible with a nonflat pair. [Domrina and Orevkov, p. 2](boundary.md#domfirst), point out the need for additional arguments in large degree.

## Why the immersion of index one is not flat

**([Orevkov 2001, Proposition 4.1, pp. 21–26](boundary.md#orevinf)).** No polynomial map realizes the immersion of index one. Hence its pair is not flat.

*Decisive step.* The boundary data force $\deg P=600$ and $\deg Q=90$ in (24). Here Fig. 17 assigns $60$ intersections with the dicritical curve to a general $P$-fiber and $9$ to a general $Q$-fiber. The prose just above the figure interchanges these counts. Normalize the coefficient of $x^{63}y^{27}$ in $Q$ to one. The successive applications of Lemma 4.2 on pp. 25–26 give $Q=\rho^3+c_2\rho^2+c_1\rho+c_0$ with $\rho$ as on p. 24. We keep the additive constant omitted on p. 26. Adding a constant preserves the polygon bounds and the marked coefficients.

**Checking the coefficient (project argument, checked).** Write $z=x^{-3}y^{-1}-1$ and $s=1+z$. In Fig. 22 the marked vertex $(-1,1)$ requires a nonzero coefficient of $x^{-1}z$ in $s^{27}Q(x,x^{-3}/s)$. We clear $s^{27}$ since $\deg_y Q=27$ in Fig. 21. This uses the exponent $9a$ with $a=3$ as in Lemma 4.2, where the denominator in Lemma 4.1(c) of the author's text has $6a$. The label $(-6,4)$ in Fig. 23 also requires a check. With the constants $\alpha_2,\alpha_3$ of §4.2, the formulas on p. 24 give

$$
\begin{aligned}
u&=x^{-1}s^{-1}-\alpha_2x-\alpha_3,\\
\tau&=xu-1=-z/s-\alpha_3x-\alpha_2x^2,\\
x^2\sigma&=u\tau^2-\alpha_3\tau+(\alpha_2+\alpha_3^2)x,\\
\rho&=\sigma^2\tau^3.
\end{aligned}
$$

Give $x,z$ weight one and $s$ weight zero at the origin. The lowest weights of $u,\tau,\sigma,\rho$ are at least $-1,1,-1,1$ respectively. In fact the coefficient of $x^{-6}$ in $s^9\rho$ is $-z^7$, giving $(-6,7)$. Thus each of $s^{27}\rho^j$ for $1\le j\le3$ has positive lowest weight. The remaining term $c_0s^{27}$ is independent of $x$. The required coefficient of weight zero vanishes.

The proposition concerns the specific immersion. The obstruction for a whole family of numerical data is stated separately in [Adachi, Corollary 1.5, p. 4](boundary.md#adapencil). It applies to [Orevkov maps](boundary.md#a-restricted-class-and-a-second-pencil) and includes the case $d_2=d_R=3$, giving $N=(2d_2+1)d_R=21$. A polynomial realization of the immersion is not assumed to be an Orevkov map.

[Adachi, Corollary 1.6, p. 5](boundary.md#adapencil), rules out such a realization using a pencil at infinity. This corollary assumes the weighted boundary and the intersections of a general $Q$-fiber specified in (In1) and (In2), §6.3, p. 47, from Orevkov's §4.1.

**A topological reason ([Orevkov, §4.3, p. 26](boundary.md#orevinf)).** Suppose $D$ can be deformed so that an $A_2$ point and a node merge into an $A_4$ point, as in $y^2=x^3(x-t)^2$ for $t\to0$. For small $t>0$ a disc with boundary on $D$ joins the two branches at the node. It lifts to the covering, where it would join two preimages that must be disjoint. Orevkov calls this "simple but not rigorous", since the existence of the deformation is not proved.

## Extending the covering over the finite plane

An older form of this question is in [Orevkov 1990, introduction](boundary.md#orevexample). Let $M$ be the boundary of a tubular neighborhood of $l$, a three-sphere. If the restriction of $f$ to $M$ extends to an immersion of the four-ball into $\mathbb C^2$, then one can lift the complex structure and glue. The result is a compact surface in which the complement of $l$ is homeomorphic to $\mathbb R^4$. By Ramanujam's theorem it is $\mathbb C^2$, and $f$ comes from a Keller map. The version below starts from the unramified covering.

Let $f$ be a meromorphic immersion of $(U,l)$. Consider four conditions, for a compact set $K\subset\mathbb C^2$, an algebraic curve $D\subset\mathbb C^2$, possibly empty, and an integer $N\ge1$.

* **(H1)** Every point of $\mathbb C^2\setminus(K\cup D)$ has exactly $N$ preimages in $V$, and the preimage in $V$ of a compact subset of $\mathbb C^2\setminus(K\cup D)$ is compact.
* **(H2)** If $v_n\in V$ and $f(v_n)$ converges to a point outside $D$, then $v_n$ has no limit point on $l$.
* **(H3)** There are $R_1>0$ and a neighborhood $U_0$ of $l$ with compact closure in $U$ such that $\lvert f(v)\rvert>R_1$ implies $v\in U_0$.
* **(Ext)** There are a connected covering $p^\circ:Y^\circ\to\mathbb C^2\setminus D$ of degree $N$ and an injective local homeomorphism $j:V\setminus f^{-1}(D)\to Y^\circ$ with $p^\circ\circ j=f$.

**Choosing the neighborhood (project argument, checked).** Conditions (H1)–(H3) can be arranged for the germ. Shrink to a tube whose closure is compact in the original surface. Resolve the meromorphic map to $\mathbb P^2$ near $l$. At least one component has a pole along $l$, since $dP\wedge dQ$ is nowhere zero off $l$ and its divisor near $l$ is $-3l$ by adjunction. The proper transform of $l$ therefore maps into the line at infinity. Include the finite parts of the images of the remaining exceptional curves in $D$, adding a line through each isolated image point if needed. The images are algebraic by compactness and Chow's theorem. This gives (H2).

Take $K$ to be a closed ball containing the image of the outer boundary of the tube in its interior. The inverse image in $V$ of a compact set outside $K\cup D$ is compact by the resolved closure, since no point above $l$ or on the outer boundary maps into that set. The image meets this exterior by unboundedness and openness. The exterior minus $D$ is connected, so the proper local biholomorphism over it is a finite covering of positive degree, as in (H1). A smaller tube gives (H3) by boundedness on the intervening compact region. This argument does not give (Ext).

**Keller maps satisfy them (direct consequence).** Let $F$ be a Keller map of degree $N$ with [nonproperness set](boundary.md) $D$. Let $U$ be the complement of a closed ball $B$ together with the line at infinity. Take $K=F(B)$. Outside $D$ the map $F$ is proper, hence a covering of degree $N$. This gives (H1) and (H2). For (H3) let $U_0$ be the complement of a larger closed ball and $R_1$ the maximum of $\lvert F\rvert$ on that ball. For (Ext) take $Y^\circ=\mathbb C^2\setminus F^{-1}(D)$ and the inclusion.

**Extension implies flatness (project argument, checked).** If one immersion of $(U,l)$ satisfies (H1)–(H3) and (Ext), the pair is flat.

*Decisive step.* By the theorem of Grauert and Remmert, $p^\circ$ extends to a finite map $p:Y\to\mathbb C^2$ with $Y$ normal. Over a local inverse chart of $f$, the section defined by $j$ off $D$ extends across $D$. Take the chart over a small ball. Each connected component of the normal finite preimage of the ball stays connected after removal of $p^{-1}(D)$. The section picks out one such component off $D$, so its closure is the entire component. It is open in $Y$ and maps isomorphically to the ball, since the map is finite and birational and the ball is normal. Two distinct inverse charts at points over the same value cannot give the same lift there, since their images would overlap off the branch curve. Thus $j$ extends to an open embedding of $V$. Let $E\subset Y$ be the set of limits of $j(v_n)$ for $v_n\to l$. By (H2) it lies over $D$. Glue

$$
S'=(Y\setminus E)\cup_VU .
$$

To see compactness, first consider a point of $Y$ far from the origin in the base. Approximate it by points off $p^{-1}(D)$. By (H1), (H3) and equality of the sheet counts these come from $U_0\setminus l$. A limit in $\overline U_0$ lies on $l$, giving a point of $E$, or in $V$, giving a point of $j(V)$. The set $E$ is closed by a diagonal sequence argument and misses $j(V)$ since $j$ is an embedding.

Every point $e\in E$ has a neighborhood $W$ in $Y$ with $W\setminus E\subset j(U_0\setminus l)$. Indeed $j(\partial U_0)$ is compact and misses $e$. Choose $W$ disjoint from it and, by normality, with $W\setminus p^{-1}(D)$ connected. This last set is dense in $W\setminus E$, so $W\setminus E$ is connected. By compactness of $\overline U_0$ the frontier of $j(U_0\setminus l)$ in $Y$ lies in $j(\partial U_0)\cup E$. Hence the intersection of $W\setminus E$ with $j(U_0\setminus l)$ is nonempty, open and closed. In the compact inverse image of the remaining closed ball remove all such neighborhoods of points of $E$. The residual compact set and $\overline U_0$ cover $S'$. The surface is Hausdorff because a sequence converging to a point of $l$ can have limits in $Y$ only on $E$, which was removed. After resolving singularities away from $l$, the statement on compact surfaces applies.

**The condition concerns the germ (project argument, checked).** The pair is flat if and only if some neighborhood of $l$ satisfies (H1)–(H3) and (Ext) with $f$. On a fixed $U$ the condition (Ext) can fail for a flat pair. For example, start with the identity outside a ball and glue to $U$ an extra sheet over a tube that crosses the ball, attached along the entire entering component of the overlap with the exterior and left free on the exiting component. Take $K$ to contain the ball and the free end. Here $N=1$, but the points over the free end have two preimages. So no injective $j$ exists.

**A condition on loops (project argument, checked).** For large $R$ put $A=\lbrace\lvert w\rvert>R\rbrace\setminus D$. By Zariski's theorem the complement of $D$ in a general line carries generators of $\pi_1(\mathbb C^2\setminus D)$. General lines far from the origin lie in $\lbrace\lvert w\rvert>R\rbrace$, so $\pi_1(A)\to\pi_1(\mathbb C^2\setminus D)$ is onto. Under (H1) the immersion is a covering over $A$. If (Ext) holds as well, loops in the kernel act trivially on its sheets. Trivial action gives a covering of the larger complement by descent of the monodromy action. One would still need a connected covering and an embedding over the rest of the punctured neighborhood. Whether trivial action on the kernel implies (Ext) near $l$ is open. For the conic, with another target, the analogous kernel has order two and moves all sheets.

### A covering of the finite plane with the wrong infinity

Let $X$ be a simply connected surface and $F:X\to\mathbb C^2$ an étale map of degree $d>1$ whose image has finite complement. Let $D$ be the image of the ramification of its normalization. Then $F_\ast\pi_1(X\setminus F^{-1}(D))$ has index $d$ in $\pi_1(\mathbb C^2\setminus D)$ and is generated by loops around smooth points of $D$. Conversely, such a subgroup defines such an $X$ ([Kulikov, §1, pp. 352–354](../finite-maps/surfaces.md#kulikovjac)). The surface $X$ need not be a plane, so this is not a reformulation of JC(2).

[Kulikov, §3, pp. 355–358](../finite-maps/surfaces.md#kulikovjac), finds an example of degree three. The curve $D$ is a quartic with three cusps, and the line at infinity meets it transversely in four points.

**Direct consequence.** This $X$ is not algebraically isomorphic to $\mathbb C^2$, since [three sheets are excluded for Keller maps](boundary.md#orevthree). It is affine, since the removed curve is Cartier on the smooth affine surface finite over $\mathbb C^2$ and its complement is affine locally over that surface. By the first section, no sequence of contractions confined to the boundary of a smooth compactification of $X$ can give a smooth surface with a single smooth rational boundary curve of self-intersection one.

**Comparison (project argument, checked).** The two examples meet different requirements for a counterexample.

| Object | Source boundary contracts to a single $(+1)$-curve | Global étale map supplied by the construction |
| --- | --- | --- |
| Immersion of index one | Yes, as a germ | Only a local immersion. There is no polynomial realization. |
| Kulikov's map of degree three | No | From a simply connected affine surface |
| Hypothetical noninvertible Keller map | Yes | From the affine plane |

After shrinking, the immersion of index one satisfies (H1)–(H3) by the [choice of neighborhood](#extending-the-covering-over-the-finite-plane). For these data (Ext) fails, since it would imply flatness.

## What an immersion imposes on the pair

**The area form (project argument, checked).** If a pair has a meromorphic immersion, then $K_U\cong\mathcal O_U(-3l)$. Indeed $dP\wedge dQ$ has no zeros or poles on $V$. Its order $k$ along $l$ satisfies $k=K_U\cdot l=-3$ by adjunction. In the two charts this means that

$$
\psi=\frac{y^3}{y_\infty^3}\thinspace\frac{\partial(x_\infty,y_\infty)}{\partial(x,y)}
$$

is a quotient of nowhere vanishing functions holomorphic on the two charts. The condition is necessary and does not imply flatness. For the conic example the form $ds\wedge dt/(s-t)^2$ equals $-dx\wedge dy/y^3$, and a direct calculation gives $\psi=-1$.

**First order (project argument, checked).** In normal form, the part of $\log(-\psi)$ linear in $a,b$ is removable if and only if

$$
\begin{aligned}
(n-2)\thinspace b_{m,n+1}&=(m+n)\thinspace a_{m,n}&&(n\ge4,\ 1-n\le m\le-3),\\
b_{-2,n+1}&=b_{-n,n+1}=0&&(n\ge3).
\end{aligned}
$$

To check this, note that $a_{m,n}x^my^n$ contributes $-(m+n)a_{m,n}x^{m+1}y^n$ and $b_{m,n}x^my^n$ contributes $(n-3)b_{m,n}x^{m+1}y^{n-1}$. The relations tie $b$ to $a$ but leave $a$ free. They are not exact conditions on all coefficients. In the conic example the pair $a_{-3,4}=1$, $b_{-3,5}=\tfrac12$ satisfies them. The pair $a_{-5,8}=1$, $b_{-5,9}=\tfrac38$ does not, and quadratic terms compensate.

### The algebraic part of an immersion

**Project argument, checked.** Let $\mathcal M$ be the field of germs of meromorphic functions along $l$. It contains $\mathbb C(P,Q)$. The following statements concern one immersion satisfying (H1)–(H3).

* **Degree.** $N'=[\mathcal M:\mathbb C(P,Q)]$ is finite and divides $N$. Let $h\in\mathcal M$ be defined on a neighborhood $U_1\subset U_0$ of $l$. By (H3) and compactness of the closure of $U_0$, all $N$ preimages of a point outside $D$ sufficiently far from the origin lie in $U_1$. Resolve the map near $l$ and restrict the target to a neighborhood of the line at infinity. The resulting map is proper after shrinking that neighborhood, since the boundary of a smaller tube in $U_1$ has bounded image. Locally on the target, the image of the polar divisor of $h$ is analytic of dimension at most one by the proper mapping theorem. A sufficiently high power of a nonzero holomorphic function vanishing on this image clears all poles after pullback, by compactness over a smaller closed neighborhood. The symmetric functions of the resulting holomorphic function on the sheets are locally bounded, so they extend across the line and the closure of $D$. Dividing out the corresponding powers gives meromorphic symmetric functions for $h$. By Levi's extension theorem they are rational. Thus each $h$ is algebraic of degree at most $N$. Any finite subextension is separable, so its degree is also at most $N$ by the primitive element theorem. A subextension of maximal degree must then be the entire field.

  Choose a primitive element of $\mathcal M$ with minimal polynomial $m$. The monic polynomial of degree $N$ formed from its values on the sheets has rational coefficients and every root satisfies $m$. It is therefore a power of $m$. In particular $N'$ divides $N$. The sheets giving the same meromorphic branch of this one element form a class of size $N/N'$ and agree for every other germ sufficiently near infinity on their common domain. The radius may depend on the germ.
* **Factorization.** Let $p':Y'\to\mathbb C^2$ be the normalization of the plane in $\mathcal M$. After shrinking $U$, $f=p'\circ\Phi$ with a local biholomorphism $\Phi:V\to Y'$. Here $p'$ is finite of degree $N'$ and unramified outside $D$. The surface $Y'$ is rational by [Lvovski, Proposition 1.1](#lvovfields), and it may be singular over $D$.
* **Flatness.** If the pair is flat, then $\mathcal M=\mathbb C(x,y)$ and $N'=N$. If $N'=N$, the pair is flat exactly when $\Phi$ is injective near $l$. We do not know whether $N'=N$ already implies flatness, even for $N=1$. The equality gives injectivity only over the far part of the target. Near a dicritical curve two points of $V$ could still have the same image under $\Phi$.

**The conic example has no immersion into the plane (project argument, checked).** Suppose $(P,Q)$ is a meromorphic immersion of this pair. [Falla Luza and Loray, p. 3](#fallaloray), state that all meromorphic functions near $l$ come from rational functions on $\mathbb P^1\times\mathbb P^1$. For $P$ this can be seen as follows. Let $\sigma$ be the involution of the double cover and put $k=P-P\circ\sigma$. Then $k^2$ descends to a neighborhood of $\Delta$, with a pole at most on $\Delta$. By [Lvovski, Lemma 3.6, p. 9](#lvovgerms), it is rational with no other poles. Suppose $k\ne0$. The cover is unramified off $\Delta$, and every curve meets $\Delta$. So $k^2$ has even order along every curve other than $\Delta$. The class $(1,1)$ of $\Delta$ in the Picard group $\mathbb Z^2$ is not divisible by two, so the order along $\Delta$ is even as well. Hence $k^2$ is the square of a rational function and $k\circ\sigma=k$. But $k\circ\sigma=-k$, a contradiction.

Thus $P$, and likewise $Q$, comes from a regular function on $S=(\mathbb P^1\times\mathbb P^1)\setminus\Delta$. The zero curve of the Jacobian of $(P,Q)$ relative to $\omega=ds\wedge dt/(s-t)^2$ would have to meet $\Delta$. There is no zero near $\Delta$, so $(P,Q)$ is étale on $S$. But [no étale map from this quadric to the plane exists](../finite-maps/surfaces.md#no-map-to-the-plane-for-exponent-one).

So the conic example tests the statements about neighborhoods and the area form. It cannot test statements about immersions into $\mathbb C^2$.

## Which statements could be empty?

| Statement | Existing test | If JC(2) is true |
| --- | --- | --- |
| Criteria for flatness, normal form | The conic example | Unaffected |
| Immersions of flat pairs come from Keller maps, index one | Automorphisms | Remain statements about automorphisms |
| Noninjective immersions, index formula, numerical inputs | Orevkov's two immersions | Unaffected, since their pairs are not flat |
| (H1)–(H3) and (Ext) for Keller maps, extension implies flatness | Automorphisms. Orevkov's nonflat pairs exclude (Ext) whenever (H1)–(H3) hold. | An immersion that stays noninjective after shrinking can never satisfy all four conditions |
| $N'=N$ for flat pairs | Automorphisms, with $N=1$ | Empty for $N>1$ |
| Kulikov's correspondence | His map of degree three | Empty for $X=\mathbb C^2$ |

## Open questions and pointers

For an immersion satisfying (H1)–(H3) on the same representative, the questions are whether trivial action on the kernel implies (Ext) near $l$ and whether $N'=N$ implies flatness. Condition (H3) does not follow from (H1) and (H2) on a fixed $U$, since a second sheet attached inside $K$ may run to infinity away from $l$. Take two copies of the exterior of the closed unit ball and add $l$ to the first alone. Join the copies by a bounded open tube crossing the ball. Glue one entire component of its overlap with the exterior to the first copy and the other to the second, using the identity in coordinates. The overlap components are relatively closed in the overlap, so the gluing is Hausdorff. With $D$ empty and $K$ a large closed ball, (H1) gives $N=2$, and (H2) holds. Shrinking to a tube about $l$ leaves just one sheet. For Orevkov's immersions we have not identified the covering for a specific choice of tube and $D$ or determined $N'$.

Neighborhoods of a rational curve with self-intersection $d$ correspond to $(+1)$-pairs with an automorphism of order $d$ fixing $l$ pointwise ([Falla Luza and Loray, Proposition 7.1, p. 28](#fallaloray)). For certain smooth connected $D$, a [surgery argument](../analysis/analytic.md#ntxsurg) excludes finite degree greater than one. For a noninvertible Keller map every component of $D$ is [singular](boundary.md#exceptional-fibers-of-one-coordinate).

## Sources

### FallaLoray

Maycol Falla Luza and Frank Loray. [Projective structures, neighborhoods of rational curves and Painlevé equations](https://arxiv.org/abs/1707.07868v4). arXiv version 4 (2021). Introduction, p. 3, for the functions of the example, Theorem 2.4, p. 5, Propositions 2.8, 2.10 and 2.12, pp. 7–8, Theorem 4.2, Proposition 4.4, Corollary 4.5 and (17), pp. 14–16, Theorem 5.1, p. 17, Proposition 5.5, Corollary 5.6, Remark 5.7 and (19), p. 19, Proposition 5.10, p. 20, Remark 5.12, p. 21, and Proposition 7.1, p. 28. The proof of Proposition 4.4 is in an extended version that we did not compare. The original papers behind the cited results were not compared either.

### FallaSad

Maycol Falla Luza and Paulo Sad. [Positive neighborhoods of rational curves](https://arxiv.org/abs/1602.07445v1). arXiv version 1 (2016). Theorem on p. 1.

### LvovGerms

Serge Lvovski. [On algebraic and non-algebraic neighborhoods of rational curves](https://arxiv.org/abs/2301.10447v3). arXiv version 3 (2024). Remark 1.1, p. 3, Propositions 3.1 and 3.3, pp. 7–8, Lemma 3.6, p. 9, Lemma 5.1, Construction 5.3 and Proposition 5.4, p. 14.

### LvovFields

Serge Lvovski. [On fields of meromorphic functions on neighborhoods of rational curves](https://arxiv.org/abs/2408.14061v3). arXiv version 3 (2025). Propositions 1.1 and 1.2, p. 1. They concern the functions on one connected surface.
