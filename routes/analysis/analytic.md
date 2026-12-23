# Global inversion from topology, flows and analysis

[Survey](../../README.md) · [Global analysis](../README.md#global-analysis) · [Notation](../../guides/README.md) · [Sources](#sources)

For a complex plane Keller map, a fiber of one component whose connected components are all simply connected already forces invertibility. A local inverse solves a differential equation. The difficult question is whether lifts remain defined and agree after continuation. One can ask for a section of a bundle, a global solution for every right hand side, or a norm inequality with equality. Each strategy uses a different space of functions or curves.

## Through a point or parallel to a line?

Let $F:\mathbb C^2\to\mathbb C^2$ be locally biholomorphic and $q$ a point of its image. There are two useful tests.

* **Lines through $q$.** Suppose every inverse image of a complex line through $q$ is connected and simply connected. Then $F^{-1}(q)$ is a singleton.
* **Parallel lines.** For a polynomial Keller map $(P,Q)$ it even suffices that **one fiber of $P$** have all its connected components simply connected. In this test the components need not initially be known to be connected to one another.

The first test is the geodesic argument of [Nollet and Xavier, Example 2.2](#nxlift) and [Xavier, Example 6](#xavsurvey). If two lifts $a,b$ existed, each inverse curve would join them by a unique geodesic for the induced metric. The curve is closed and complete, and its curvature is nonpositive since it is a complex curve in Euclidean space. The initial unit directions vary continuously with the line. Applying $DF(a)$ and normalizing gives a section of the Hopf map $S^3\to\mathbb P^1(\mathbb C)$. This is impossible already on second cohomology. For a different argument, Theorem 1.1 of the same paper uses conformal rigidity of domains in the sphere. Its Corollary 1.3 gives an algebraic criterion for an étale map, requiring connected rational pullbacks of **all** lines meeting the image.

A finite exceptional set in a pencil changes the conclusion. [Chen and Xavier, (1.1) and Theorem 2.1](#chenxav) give the bound

$$
\lvert F^{-1}(q)\rvert\le k
$$

if all but finitely many inverse lines through $q$ are connected and simply connected and each exception has at most $k$ components. Their metric hypothesis is a complete Kähler metric with negative holomorphic sectional curvature, available on Stein manifolds as explained on p. 2. The section on the punctured space of directions may now have indices at the missing points. The proof shows that exceeding the bound makes all those indices zero, which contradicts the degree of the tautological bundle. Compare the separate [algebraic pencil argument](../curves/fibers.md#chaupencil).

For the second test, [Braun, Dias and Venato-Santos, Proposition 1.8](#bdvtop) need only a polynomial submersion $P$. Each component of the chosen smooth affine fiber is then an affine line by the classification of smooth affine curves. Straighten one by the [embedding theorem](../curves/fibers.md#amline). The others are disjoint from it. The first coordinate in the straightened chart is a unit on each other line and hence is constant there. Thus the reduced fiber is a union of parallel lines. Its equation makes $P$ a polynomial in one coordinate, and absence of critical points forces degree one in that coordinate. For a Keller pair the remaining component is now linear in the other coordinate up to addition of a polynomial in the first.

In particular, the [Lê–Weber fibration condition](../curves/fibers.md#leweber) suffices. A locally trivial fibration over the contractible line has contractible fiber in this case. A submersion need not be locally trivial at infinity. For instance $P=x-x^2y$ has no critical points. The special fiber has a line and a punctured line, whereas the general fiber is a punctured line. The extra hypothesis that $P$ has a polynomial mate is substantial, as the [time form](../polynomials/exactness.md#bgrmates) illustrates.

There is a complementary test on the **target**. Let $D$ be a smooth connected hypersurface in $\mathbb C^n$, $n>1$, whose reduced defining polynomial gives a trivial fibration over a neighborhood of zero. If a local diffeomorphism from a simply connected manifold is a $d$-sheeted cover off $D$, then $d=1$ or $d$ is infinite by [Nollet, Taylor and Xavier, Theorem 1.1](#ntxsurg). In the polynomial Keller case, a full complement of sheets off such a $D$ suffices for invertibility. Their argument bounds a cut by the hypersurface and controls the topology of the complement by surgery. Smoothness and connectedness of the exceptional set alone are weaker assumptions.

## What surjectivity of an operator means

For $J(P,Q)=1$ put $D_P(h)=J(P,h)$ and let $\mathcal E$ be the space of entire functions on $\mathbb C^2$ with the topology of uniform convergence on compact sets. Compare

$$
1\in D_P(\mathbb C[x,y]),\qquad
\overline{D_P(\mathcal E)}=\mathcal E,\qquad
D_P(\mathcal E)=\mathcal E.
$$

The first holds by hypothesis. [Stein's closed image theorem](#steinclosed) identifies the last two under this polynomial Keller hypothesis. [Braun, Dias and Venato-Santos, p. 2](#bdvop) trace the density criterion to Stein in dimension two and to Krasiński and Spodzieja in higher dimension.

Choose a smooth connected general fiber $C$ of $P$, with nowhere vanishing [time form](../polynomials/exactness.md#the-form-that-measures-time) $\omega=dy/P_x=-dx/P_y$. On $C$ one has $dh=D_P(h)\omega$. Every period

$$
h\longmapsto \int_\gamma h\thinspace\omega,\qquad \gamma\subset C
$$

over a piecewise smooth closed loop is continuous on $\mathcal E$ and vanishes on the image. Density forces the vanishing of the periods of **every** polynomial multiple of $\omega$. These multiples give all regular differentials on $C$. By the [de Rham comparison for a smooth affine curve](../polynomials/exactness.md#bonnetcurve), $H^1(C,\mathbb C)=0$. The formula $2g+s-1$ for its dimension, where $s$ counts punctures, forces $C\simeq\mathbb A^1$. The second test above now applies. Conversely, in coordinates $P,Q$ the operator is $\partial_Q$ and every entire function has an entire primitive in $Q$. This argument needs the density of a linear space of functions. It does not follow from the single identity $D_P(Q)=1$. Compare the [polynomial image problem](../operators/moments.md#ewz).

**Changing to real variables.** For $G=(g_1,\ldots,g_n):\mathbb R^n\to\mathbb R^n$ set

$$
\Delta_i h=J(g_1,\ldots,g_{i-1},h,g_{i+1},\ldots,g_n).
$$

[Theorem 1.3 of Braun, Dias and Venato-Santos](#bdvop) makes bijectivity equivalent to surjectivity of $\Delta_i$ on $C^\infty(\mathbb R^n)$ for $n-1$ indices, for a smooth semialgebraic local diffeomorphism with $\mathop{\mathrm{codim}}\nolimits_{\mathbb R}S_G\ge2$. For polynomial maps the complex plane becomes $\mathbb R^4$ on splitting the variables. The [codimension condition](../curves/boundary.md#jelonek) is then automatic. One still needs three real operators. In their Lemma 2.2 a key test is whether compact arcs of integral curves with both endpoints in a fixed compact set stay in a common compact set. No whole trajectory may be trapped in a compact set either. This explains why local rectification alone gives too little.

## Two real dimensions

Let $(f,g):\mathbb R^2\to\mathbb R^2$ be $C^2$, normalized to take zero to zero, with $d=J(f,g)$ nowhere zero. Write $V_h=(h_y,-h_x)$ and $m=(f^2+g^2)/2$. [Sabatini, Theorem 2](#sabflow) proves injectivity if **one** of $V_f/d$, $V_g/d$, $V_m/d$ is complete. In the image coordinates these become translation or rotation fields. The assertion of completeness concerns their lifts for all real time. For the rotational field the proof extends the central region of the isochronous center to the whole plane. The commuting fields of Lemma 4 are only one ingredient.

[Braun, Jelonek and Michalska](#bjmspheres) give another test specific to the real plane. If the inverse images of all sufficiently large spheres under a nonconstant polynomial map $\mathbb R^2\to\mathbb R^m$ are connected, the map is proper. For a large regular radius, a connected inverse curve is a circle or a line. The first proof of Theorem 2.2 uses parity of Euler characteristics of algebraic fibers to exclude the line. Apply the parity statement to the squared norm and compare with a negative level. A circle separates by the Jordan theorem, and the polynomial map is unbounded on some line. The preimage of the smaller ball must therefore be bounded. Corollary 2.3 adds nonvanishing Jacobian for a plane diffeomorphism. The same preprint reports constant-Jacobian counterexamples to the sphere criterion in real dimensions at least three. The proof of that comparison includes computer algebra which we have not reproduced. In any case a complex plane has real dimension four.

### The smallest degree of a component

For a polynomial map $(p,q)$ of $\mathbb R^2$ with nowhere zero Jacobian, how small can $\deg p$ be if the map is not injective? [Braun, Fernandes, Gwoździewicz and Oréfice-Okamoto](#sharpreal) report the answer **seven** in a 2026 preprint. For $\deg p\le5$ they cite earlier papers. Their Corollary 5.2 settles degree six, and §6 gives an example of degree seven. The proof starts from a simple equivalence. Such a map is injective if and only if all fibers of $p$ are connected. On each connected fiber $q$ is strictly monotone along the orientation given by the nowhere zero tangent field $(-p_y,p_x)$, since its derivative is the Jacobian. Conversely an injective real polynomial self-map is surjective, as used in [§1.1](#sharpreal), and here a homeomorphism by local invertibility. Its inverse takes each vertical line onto a connected fiber.

The example can be checked directly. Put $m=1+x+x^2y$, $w=(1+xy)m$ and

$$
\begin{aligned}
p&=m\thinspace(1+y+2xy+x^2y^2),\\
m^2q&=2(12+31w)p^3+(-6-68w+5w^2+22w^3)p^2\\
&\quad+2(7+11w-28w^2+17w^3+w^4)wp\\
&\quad-(7-14w+7w^2+11w^4-10w^5)w^2 .
\end{aligned}
$$

The right side is divisible by $m^2$, since $m$ divides $p$ and $w$. We expanded the resulting polynomials exactly. Their degrees are $7$ and $29$, and

$$
\begin{aligned}
J(p,q)&=-2(M_1^2+6M_2^2),\qquad M_2=p(w^2-p),\\
mM_1&=-p+5p^2-6pw^2+4w^3-3w^4 .
\end{aligned}
$$

Lemma 6.2 of the preprint shows that $M_1$ and $M_2$ have no common real zero. On the curve $m=0$ one finds $p=0$ and $q=1/x^2$. Hence the points $(1,-2)$ and $(-1,0)$ both map to $(0,1)$.

[Pinchuk's map](../foundations/scope.md#a-real-local-diffeomorphism) has component degrees $10$ and $25$. In both examples the determinant varies with the point. A real map with **constant** determinant is a different matter, because its coefficients also define a complex Keller map. The theorem in degree six counts real branches at infinity. It gives no degree bound for complex pairs.

## A spectral condition in the real plane

A condition on eigenvalues does force injectivity for real plane maps. [Gutiérrez and Rabanal, statement (a)](#gutrab), prove the following for a differentiable map $X:\mathbb R^2\to\mathbb R^2$, with no assumption that the derivative is continuous. If for some $\varepsilon>0$ no matrix $DX(p)$ has an eigenvalue in $[0,\varepsilon)$, then $X$ is injective.

The result grew out of the **Markus–Yamabe problem**. Let $X$ be a $C^1$ vector field on $\mathbb R^n$ with $X(0)=0$, and suppose that every eigenvalue of every matrix $DX(p)$ has negative real part. Must every trajectory tend to the origin? In dimension two the answer is yes. According to [Żołądek, §5.2](../foundations/scope.md#zolsurvey), Olech reduced the question to injectivity, Meisters and Olech proved the polynomial case, and Fessler, Glutsyuk and Gutiérrez proved the $C^1$ case.

**What this says about Keller maps.** Suppose $F=(P,Q)$ has real coefficients and $J(P,Q)=1$. A real eigenvalue $\lambda$ of $DF$ is nonzero, and the other eigenvalue is $1/\lambda$. If $0\lt\lambda\lt\varepsilon\lt1$, the trace $P_x+Q_y=\lambda+1/\lambda$ exceeds $1/\varepsilon$. So $F$ is injective on $\mathbb R^2$ whenever the polynomial $P_x+Q_y$ is bounded above. The same test applies to $AF$ for each real matrix $A$ of determinant one. A noninjective real Keller map would violate it for every $A$. The hypothesis depends on the choice of $A$, while the Keller condition does not. The theorem also uses two **real** dimensions. A complex plane has four.

**Higher dimensions.** [Cima, van den Essen, Gasull, Hubbers and Mañosas, Theorem 1.1](#cimaess), give a polynomial counterexample to the stability question in every dimension $n\ge3$. For $n=3$ put $d=x_1+x_2x_3$ and

$$
X=(-x_1+x_3d^2,\ -x_2-d^2,\ -x_3).
$$

All eigenvalues of $DX$ equal $-1$, but $(18e^{t},-12e^{2t},e^{-t})$ is a trajectory that escapes to infinity. This field is still injective. The third component gives $x_3$. Adding $x_3$ times the second component to the first gives $-d$. Then the first two components give $x_1,x_2$. Stability therefore fails while injectivity survives.

The weaker question asks only for injectivity under the same condition on eigenvalues. An affirmative answer for polynomial fields in all dimensions would have implied the Jacobian conjecture in all dimensions, as recalled in §2 of the same paper. A [2026 preprint](#weakmy) uses the [example in three variables](../foundations/scope.md#a-genuine-polynomial-collision-in-three-variables) to build a polynomial field on $\mathbb R^{14}$ with all eigenvalues $-1$ and at least three distinct rational zeros. Its authors leave dimensions 3 to 13 open.

## A vanishing cycle with a specified center

Let $F=(u,v):\mathbb C^2\to\mathbb C^2$ be a polynomial map with $J(u,v)=1$ and $F(0,0)=(0,0)$. Then

$$
H=\tfrac12(u^2+v^2)=\tfrac12(u+iv)(u-iv)
$$

has an isochronous Morse center at the origin. In the local coordinates $u,v$ the associated system is linear. The singular points of the affine zero level are exactly the common zeros of $u$ and $v$ because the two differentials are independent.

Does the small vanishing circle around the center represent zero in the first homology of the smooth compactification of a nearby fiber? [Gavrilov, Theorem 4.1](#gaviso) answers yes for a good polynomial (all finite levels regular at infinity) having only simple (ADE) singularities, when the center is the only critical point on its level.

**A pole condition that fails.** [Dong, Theorem 1.2](#dongiso) proposed that for an isochronous Morse center it suffices to have a unique singular point on the affine critical level and no poles of zero residue at infinity on nearby levels. [Dong and Yang, Example 5.1 and the remark on p. 25](#dongyangiso) give a counterexample, including for the projective closure used in the earlier preprint.

Write $q=x(1+x)$, $d_\ast=9(1+x)^2-3x^2$, $P_-=2x^2+8x+9$ and $P_+=22x^2+28x+9$. Their Hamiltonian of degree twelve is

$$
H_\ast=(1+(1+x)P_- d_\ast y)^2+8((1+x)P_- qy)^2.
$$

The two factors of $H_\ast$ over $\mathbb C$ meet only at $(0,-1/81)$. Indeed, at an intersection $(1+x)P_-y\ne0$ and $q=0$. Each factor defines a smooth graph over an open set of the $x$-line. The point is a real isochronous Morse center of period $\pi/(18\sqrt2)$ by the integral on p. 24. Since $P_-P_+=d_\ast^2+8q^2$, for small $h\ne0$ the level $H_\ast=h$ is birational to a double cover of the $x$-line. Its equation and time form are

$$
w^2=hP_-P_+-8q^2,\qquad
\omega_h=\frac{dx}{2(1+x)P_-w}.
$$

Indeed, set $w=-d_\ast-(1+x)P_-^2P_+y$. Then $\partial_y H_\ast=-2(1+x)P_-w$, and on a dense open set $y=-(w+d_\ast)/((1+x)P_-^2P_+)$. On the smooth compact model $dx/w$ is holomorphic and nowhere zero. Thus $\omega_h$ has six poles, all simple, over $-1$ and the two roots of $P_-$. It is regular at the omitted point over each root of $P_+$ and at both points over $x=\infty$. On the normalization at $h=0$ the poles over $-1$ become double but still have nonzero residues.

For small positive $h$ there are two branch points near zero and two near $-1$. The center oval lifts the interval joining the first pair. Its complement is connected because a loop around either remaining branch point interchanges the sheets. Thus the oval is nonzero in the homology of this compact genus-one curve. It remains nonzero on the projective closure since identifying finitely many points induces an injection on first homology. At the second pair $x\to-1$ and $w\to0$ as $h\to0$, forcing $y$ to go to infinity. The earlier example of Cima, Mañosas and Villadelprat has other affine singularities on the critical level, as explained in [Dong and Yang, §5.1, p. 23](#dongyangiso).

**A test using monodromy.** By [Dong and Yang, Theorem 1.4](#dongyangiso), the vanishing cycle $\gamma$ of an isochronous Morse point becomes zero on compactification if some positive power of local monodromy on the first rational homology of the affine fiber acts by

$$
\alpha\longmapsto\alpha+c\langle\alpha,\gamma\rangle\gamma,\qquad c\in\mathbb Q^\times,
$$

where the pairing is intersection. By their [Corollary 1.5](#dongyangiso), the conclusion holds if the critical level is regular at infinity and every other affine singularity on it is isolated and analytically unibranch. Their Theorems 1.2 and 1.3 give criteria in terms of periods on a semistable model and the global monodromy orbit, respectively.

**Back to the Keller map.** Its Hamiltonian $H$ does satisfy the condition on the poles. On a smooth level $H=t\ne0$ the time form is the pullback of $-du/v$ up to the choice of orientation. On the conic let $a=u+iv$, so $u-iv=2t/a$. The form is $-i\thinspace da/a$. On each component the map to the conic extends to a map between smooth projective curves. In a local parameter $s$, write $a=s^j b(s)$ with $b$ a unit. Then

$$
\frac{da}{a}=j\thinspace\frac{ds}{s}+\frac{db}{b}.
$$

A pole therefore has nonzero residue. This argument permits a branch at infinity to approach an ordinary point of the affine conic. There is simply no pole on such a branch.

On each component of the normalized zero level, $v=\pm iu$ and the time form is $\pm i\thinspace du/u$. Local invertibility of $F$ makes $u$ nonconstant there. The same calculation of residues therefore applies at $t=0$.

**Where the choice of center matters.** [Gavrilov, Proposition 6.1](#gaviso) is stated as nonvanishing of the cycle for a noninjective map. In the proof on pp. 446–447 two distinct points over zero are joined first on $u+iv=0$ and then on $u-iv=0$. With connected inverse curves one can choose paths avoiding the other crossings, smooth the loop on a nearby level and intersect the vanishing cycle once. Locally write $X=u+iv$, $Y=u-iv$. For small $t>0$ the arc of $XY=2t$ in the positive real quadrant crosses the circle $X=\sqrt{2t}\thinspace e^{i\theta}$, $Y=\sqrt{2t}\thinspace e^{-i\theta}$ transversely.

For a hypothetical noninvertible polynomial Keller map one can arrange precisely this picture at a **general** target value. Choose the value outside $S_F$ so there are several preimages, also avoiding the finitely many exceptional levels of the two prescribed linear combinations. Translate source and target. This uses [primitivity of Keller components](../curves/fibers.md) and leaves a valid example of the intersection calculation. Its critical level has several singular points.

[Dong, Corollary 1.3](#dongiso) would imply that a **fixed** normalized Keller map with just one point over zero is invertible. Precomposing $F$ with $DF(0)^{-1}$ gives the identity linear part in Dong's (1.2) and preserves the singleton fiber at the origin. The proof on p. 17 invokes both the failed pole criterion and Gavrilov's Proposition 6.1. The two points over zero needed for the intersection argument are missing in this application. Translating to another fiber changes the Hamiltonian and the cycle. The degree-twelve example refutes the general criterion. It leaves the singleton-fiber implication for Keller maps undecided.

A distinct use of Hamiltonians in [Q0086](../../cases/Q0086.md) starts with a cubic having nodal levels at $0$ and $1$. Its periods vary and satisfy

$$
c(1-c)I''+(1-2c)I'-\frac5{36}I=0.
$$

Here the reconstruction tests include conditions at infinity and a count of sheets. They do not use the singleton-fiber implication.

## Measuring when sheets meet

Instead of following one lift, prescribe data on **all** points $p_i$ over $w\notin S_F$, with $J(F)=1$. Write $\Omega_R=F^{-1}(B(w,R))$, let $V_R$ be the volume of the ball and set

$$
I_R(v)=\inf\left\lbrace\int_{\Omega_R}|h|^2:
h\text{ holomorphic},\quad h(p_i)=v_i\right\rbrace.
$$

The concavity theorem of [Guan, Mi and Yuan](#gmy) and its equality consequence yield the following application in [Q0113, Proposition 680](../../cases/Q0113.md#multi-point-extension-and-analytic-approximation).

$$
I_R(v)\le V_R\sum_i|v_i|^2.
$$

Equality holds exactly when the prescribed values agree within each connected component of $\Omega_R$. For the mechanism fix one component of $\Omega_R$ throughout and use the weight $4\log(\Vert F-w\Vert/R)$, trivial gain and no additional weight. The domains are weakly pseudoconvex, with the exhaustion $\Vert z\Vert^2+(s^2-\Vert F(z)-w\Vert^2)^{-1}$ at radius $s$. At the interpolation points the multiplier ideal is the maximal ideal by integration in the two local coordinates $F-w$.

The minimum is concave in $s^4$. On small balls it is linear by disjoint inverse branches and the mean value property. Equality at $R$ forces linearity throughout. On each component with nonzero data Corollary 1.4 gives a common minimizer, which is constant on the small inverse balls and hence constant throughout that component. Zero data pose no issue. Conversely, for constant data on a component, average any interpolant over its sheets above the ball outside $S_F$. The resulting holomorphic average extends across the exceptional curve by local square integrability. The mean value inequality gives the lower bound attained by the constant interpolant.

A path between any two lifts has bounded image. Consequently for large enough radii differing values on these lifts force strict inequality. To deduce injectivity by this route would require a reason for equality to persist as soon as some of the sheets join. A related caution about trajectories is [Q0083](../../cases/Q0083.md). There a global holomorphic time coordinate with nonzero derivative on an escape leaf can still have several sheets.

## The converse strategy via approximation

[Xavier, §10 and problem xv of §11](#xavsurvey) suggests approximating an entire local biholomorphism by **polynomial Keller maps**. Take

$$
G(z,w)=(e^z,we^{-z}).
$$

Its determinant is one and $G(0,0)=G(2\pi i,0)=(1,0)$. Take two small disjoint closed balls around the two lifts on which local inverse branches are defined near their centers. On their boundaries the distance of $G$ from $(1,0)$ has a positive minimum. Any continuous perturbation smaller there has the same nonzero local degree at that value on each ball. Thus a **single** sufficiently good polynomial approximation with everywhere constant nonzero determinant would give a counterexample. Compact approximation by unrestricted polynomials is insufficient. [Q0113](../../cases/Q0113.md) spells out the nonlinear correction needed for the determinant, and [Q0119](../../cases/Q0119.md) illustrates why high-order agreement along a chosen curve leaves room for a critical curve elsewhere.

The [dynamics of a single polynomial map](escape.md) gives another way to count coincidences. On high escaping leaves equality of times detects equality after some iterate. A [sum over the time fiber](timesums.md) shows why cancellation for a class of decaying rational functions is already decided by the first iterate.

For a pointwise disc theorem and a separate finite-cover criterion, see [lifting a coordinate disc](corner.md).

## Sources

### NXLift

Scott Nollet and Frederico Xavier. [Holomorphic injectivity and the Hopf map](https://arxiv.org/abs/math/0501196v1). Preprint, v1 (2005), Theorem 1.1 and Corollary 1.3 on p. 2, Fact 2.1 and Example 2.2 on pp. 3–4.

### ChenXav

Xiaoyang Chen and Frederico Xavier. [Finiteness of prescribed fibers of local biholomorphisms: a geometric approach](https://arxiv.org/abs/1409.4148v1). Preprint, v1 (2014), Theorem 1.1 and (1.1) on p. 1, the metric and index discussion on pp. 2–3, and Theorem 2.1 on p. 4.

### XavSurvey

Frederico Xavier. [Geometric and topological aspects of the passage from local to global invertibility](https://doi.org/10.1007/s40863-024-00482-z). São Paulo Journal of Mathematical Sciences 19 (2025), Article 10. §3, Example 6 and Theorem 3.1, §10 and §11, problem xv. Read the conjectures with the later [change in dimension three](../foundations/scope.md#afp) in mind.

### BDVTop

Francisco Braun, Luis Renato Gonçalves Dias and Jean Venato-Santos. [On Topological Approaches to the Jacobian Conjecture in ℂⁿ](https://arxiv.org/abs/1807.03782v1). Preprint, v1 (2018), Theorems 1.2 and 1.5 on pp. 2–3, Proposition 1.8 on p. 3, proof on p. 7. The second test uses the proposition about one fiber.

### NTXSurg

Scott Nollet, Laurence R. Taylor and Frederico Xavier. [Birationality of étale maps via surgery](https://arxiv.org/abs/0705.0524v2). Preprint, v2 (2007), Theorem 1.1, Corollaries 1.2–1.3, Remark 1.4 and discussion on pp. 2–4. The PDF title uses “maps” where the arXiv record uses “morphisms”.

### SteinClosed

Yosef Stein. [Linear differential operators related to the Jacobian Conjecture have a closed image](https://doi.org/10.1007/BF02796150). Journal d'Analyse Mathématique 54 (1990), 237–245. The publisher's abstract gives the full statement used here, including the space and the operator. The proof was unavailable.

### BDVOp

Francisco Braun, Luis Renato Gonçalves Dias and Jean Venato-Santos. [Surjectivity of linear operators and semialgebraic global diffeomorphisms](https://arxiv.org/abs/2110.01051v1). Preprint, v1 (2021), (1), historical discussion and Theorem 1.3 on p. 2, Lemmas 2.1–2.2 on p. 4, proof on p. 6. For the higher-dimensional density result their reference [17] is a secondary attribution.

### SabFlow

M. Sabatini. [Commutativity of flows and injectivity of nonsingular mappings](https://doi.org/10.4064/ap76-1-16). Annales Polonici Mathematici 76 (2001), conventions on p. 161, Lemmas 4–5 and Theorem 2, pp. 164–166.

### SharpReal

Francisco Braun, Filipe Fernandes, Janusz Gwoździewicz and Bruna Oréfice-Okamoto. [A sharp degree bound in the real Jacobian conjecture](https://arxiv.org/abs/2605.12302v2). Preprint, version 2 of 24 May 2026. Introduction, §1 and §6, pp. 1–3 and 27–29, Lemmas 6.1–6.4 and Corollary 6.5. The proof in §§2–5 for degree six was not checked.

### GutRab

Carlos Gutiérrez and Roland Rabanal. [The Markus-Yamabe Conjecture for Differentiable vector fields of R²](https://arxiv.org/abs/math/0311386v2). Version 2 of 13 August 2004. Statements (a) and (b) in the abstract on p. 1. The proof was not read.

### CimaEss

Anna Cima, Arno van den Essen, Armengol Gasull, Engelbert Hubbers and Francesc Mañosas. [A polynomial counterexample to the Markus-Yamabe Conjecture](https://www.cs.ru.nl/E.Hubbers/pubs/yamabe.pdf). Author's copy, pp. 1–4, Theorem 1.1 and §2. Published in Advances in Mathematics 131 (1997).

### WeakMY

Álvaro Castañeda, Gerardo Honorato and Francisco Valenzuela-Henríquez. [The weak Markus-Yamabe conjecture fails in dimension 14](https://arxiv.org/abs/2608.05392v1). Preprint, version 1 of 5 August 2026. Introduction and Lemmas 2.2–2.3, pp. 1–3. The construction in §§4–5 was not checked.

### BJMSpheres

Francisco Braun, Zbigniew Jelonek and Maria Michalska. [Global invertibility of polynomial mappings and connectedness of preimages of large spheres](https://arxiv.org/abs/2610.33875v2). Preprint, v2 (October 2026), Lemma 1.1, p. 2, Theorem 2.2 and Corollary 2.3, p. 3, and Theorem 2.8, starting on p. 6. The parity result is quoted there from real algebraic geometry.

### GavIso

Lubomir Gavrilov. [Isochronicity of plane polynomial Hamiltonian systems](https://www.math.univ-toulouse.fr/~gavrilov/publications/20.pdf). Nonlinearity 10 (1997), 433–448, Definition 4, p. 436, Theorem 4.1, pp. 441–442, and Proposition 6.1 including its proof, pp. 446–447.

### DongIso

Guangfeng Dong. [Topological properties on isochronous centers of polynomial Hamiltonian differential systems](https://arxiv.org/abs/2104.12988v8). Preprint, v8 (2023), equations (1.2)–(1.3), Theorem 1.2 and Corollary 1.3, pp. 2–3, proofs on pp. 16–17. For the counterexample to Theorem 1.2 see Dong and Yang, Example 5.1.

### DongYangIso

Guangfeng Dong and Jiazhong Yang. [Isochronous Hamiltonian centers, boundary cycles, and the monodromy of a polynomial pencil](https://arxiv.org/abs/2612.20379v1). Preprint, v1 (13 December 2026), introduction, pp. 1–2, Theorems 1.2–1.4 and Corollary 1.5, pp. 3–5, §5.1, Example 5.1 and the following remark, pp. 23–25. We checked the example and cite the general criteria as stated.

### GMY

Qi’an Guan, Zhitong Mi and Zheng Yuan. [Concavity property of minimal L² integrals with Lebesgue measurable gain II](https://arxiv.org/abs/2211.00473v2). Preprint, v2 (2024), §1.1, condition (A), Definition 1.1, (1.1), Theorem 1.2 and Corollary 1.4 on pp. 2–3. The common minimizer in the corollary requires a positive finite minimum at some level.
