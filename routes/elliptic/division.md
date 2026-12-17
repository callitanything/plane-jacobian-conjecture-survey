# Which integer multiples occur on the elliptic fibers?

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

For a dominant complex polynomial pair with connected general fiber in the stated cubic pencil, the induced homology image is either the full lattice or twice that lattice. The second case occurs and forces the Jacobian to vanish somewhere. For an elliptic curve, multiplication by $m$ sends every point of order dividing $m$ to the origin. The classical division polynomial has divisor $[m]^\ast(O)-m^2(O)$ as recalled by [Stange, (1.1)](#stangediv). In a plane polynomial map a denominator can disappear after substitution. Which divisions can be hidden in this way?

Use the same elliptic pencil as in [the four-point argument](chebyshev.md),

$$
\begin{gathered}
f(U)=U(U-3/4)^2,\qquad e=16(f(U)-W^2),\qquad
E_c:\ W^2=f(U)-c/16 . \\
\text{(1315)}
\end{gathered}
$$

Include the origin $O$ at infinity. The symbol $[m]$ on the plane denotes the rational map preserving $c$ induced by multiplication by $m$ on the smooth fibers. Let $F=(P,Q)$ be **any dominant complex polynomial pair** for which $H=e(F)$ has connected general fiber. Write $C_c$ for its smooth completion and $\phi_c:C_c\to E_c$ for the induced map.

**Theorem 481 ([Q0088](../../cases/Q0088.md)).** For general $c$,

$$
\phi_{c\ast} H_1(C_c,\mathbb Z)=kH_1(E_c,\mathbb Z),
\qquad k\in\lbrace1,2\rbrace.
\qquad\text{(1316)}
$$

The case $k=2$ occurs precisely when there is a polynomial pair $\psi=(R,S)$ with

$$
F=[2]\psi,\qquad S\mid 3(R-1/4)(R-3/4).
\qquad\text{(1317)}
$$

Then $H$ or $H-1$ has a repeated factor, and $J(F)$ has a zero. An example below shows that this case occurs. In particular, isolated critical points of $H$ suffice for $k=1$. This controls homology of completed fibers. [Theorem 477](chebyshev.md) controls the fundamental group of affine fibers under the Keller hypothesis.

## Divisibility of an image lattice

**Lemma 482.** The image lattice has the form $kL$ for $L=H_1(E_c,\mathbb Z)$ and some $k\ge1$. For $m\ge2$, divisibility $m\mid k$ is equivalent to the existence of a rational $\psi$ with $F=[m]\psi$. Any such $\psi$ is polynomial.

Resolve the pencil, its boundary and the map to the cubic family. On a cofinite base $B$ omitting zero and one we have locally trivial families of both affine and completed fibers, by the argument for [Lemma 480](chebyshev.md#back-to-the-affine-fiber). Dominance gives nonconstant $\phi_c$. Transfer away from branch values puts the degree times every class in the image, so it has finite index. Use the basis of [vanishing cycles](recovery.md#the-second-integer-comes-from-the-other-node) on $E_c$. The two actions are

$$
T_i\alpha_i=\alpha_i,\qquad
T_i\alpha_{1-i}=\alpha_{1-i}\pm\alpha_i,\qquad i=0,1 .
\qquad\text{(1318)}
$$

The image is stable under both. Subtract a vector $(a,b)$ from its transforms to obtain $(b,0),(0,a)$ up to sign and then the same vectors on the opposite axes. The gcd of all coordinates gives $k$.

Assume $m\mid k$. Over $X=H^{-1}B$ take the finite étale cover

$$
\lbrace(x,Z):x\in X,\ Z\in E_{H(x)},\ [m]Z=F(x)\rbrace
\longrightarrow X .
\qquad\text{(1319)}
$$

Here $x$ is a point of the plane. Multiplication on the proper smooth family is finite étale since on each torus it has finite kernel and differential $m$. Choosing a lift identifies a fiber of (1319) with $A=L/mL$. A loop in one $H$-fiber acts by translation by its image class modulo $m$, hence trivially. The bundle sequence and connectedness give an action through $\pi_1(B)$. Differences transform as torsion points, so on a free system of meridians we have

$$
z\longmapsto T_i z+v_i,\qquad z\in A .
\qquad\text{(1320)}
$$

Choose the two paths of (1318) with detours at any extra excluded points. At these extra points $T_i=1$.

## From local fixed points to one common choice

For each finite omitted value $i$ we claim $v_i\in(T_i-1)A$. This is the local condition in the language of parabolic cocycles, compare [Dettweiler and Wewers, Lemma 1.2](#dwpara), and [Doran and Kostiuk, §2.1](#dkpara). Here we prove the condition directly with finite coefficients at the **finite** punctures. We need no condition at infinity.

Write $H-i$ as a product of irreducible factors with multiplicities $a_j$, up to a constant. A small transverse circle at a general point of the $j$-th factor goes $a_j$ times around $i$ in the base. Lift the chosen approach path and join within a connected fiber to match the base meridian.

Consider the action on lifts by $[m]$ in the **target**. At a smooth point of the special fiber a small meridian fixes some letter. Indeed transport the transverse disc along the smooth locus of the fiber, which is connected, to the section $O$. This section supplies a lift. Hence on $A/(T_i-1)A$ the action is trivial. Even if the chosen point maps to a node, in local coordinates $e-i=rs$ the complement group is generated by the two branch meridians. Both have linear part $T_i$ along the chosen path. Each fixes some letter by the smooth-point argument. They may choose different letters and still both act trivially on the quotient.

Pulling back, $a_j v_i=0$ in this quotient for every $j$. Their multiplicities have gcd one since a proper power for $H-i$ would disconnect the general fiber. This proves the claim.

Thus at extra values $v_i=0$. At zero and one the image $(T_i-1)A$ is the axis generated by $\alpha_i$. Each equation $(1-T_i)z=v_i$ prescribes just the opposite coordinate with coefficient $\pm1$. They have a simultaneous solution. It gives a one-sheeted component of (1319). The component is algebraic since a smooth irreducible complex variety is analytically connected. A degree-one finite étale cover is an isomorphism, giving $\psi$. Conversely restriction to a general completed fiber multiplies the image in homology by $m$, proving necessity.

**No denominators.** Since $e(\psi)=H$ is polynomial, properness of the projective cubic family extends $\psi$ over each prime divisor of the plane at its generic point. Any pole would specialize to $O$. Multiplication is regular near $O$ even at the nodal fibers. Indeed the line joining two points near $O$ in one fiber varies regularly through the tangent case by divided differences in a local parameter. At $O$ the tangent has triple contact. Dividing the cubic on the line by the two known linear factors gives the remaining point regularly near $O$. Reflection and iteration give the assertion. Thus a pole would specialize $F$ to $O$, impossible for a polynomial pair. This proves Lemma 482. For comparison [Hitching, Proposition 5](#hitchhalf), excludes halving a particular section arising from a multisection diagram.

## Why higher torsion cannot be omitted

**Lemma 483.** For $m\ge3$ the closure $D_m$ in the plane of the points of exact order $m$ on smooth fibers is irreducible. Its completed normalization has at least two points over $c=\infty$.

The two transvections in (1318) generate $\mathrm{SL}_2(\mathbb Z)$ by the Euclidean algorithm. They act transitively on the elements of order $m$ in $A$. Indeed lift one to integers $(a,b)$ with $\gcd(a,b,m)=1$ and $b\ne0$. For primes dividing $b$ but not $m$, avoid the corresponding residues by adding a multiple of $m$ to $a$. The resulting primitive vector belongs to an integral basis. This proves connectedness of the finite étale cover of exact-order points, hence irreducibility.

Set $c=t^{-6}$, $U=1/2+t^{-2}X$, $W=t^{-3}Y$. Then

$$
16Y^2=16X^3-3t^4 X+t^6/2-1 .
\qquad\text{(1321)}
$$

At $t=0$ this is a smooth elliptic curve. Thus the sixth power of local monodromy at infinity fixes every torsion point. Just $(\pm1,b)$ for all $b$ modulo $m$ and $(0,1)$ give $2m+1>6$ points of exact order $m$. Their set cannot fit in one orbit. Distinct orbits correspond to distinct points above infinity on the completed normalization. Compare [Bartsch, Lemma 3.2](#barttors), which concerns disjointness from the zero section at prime order.

A dominant polynomial plane map must hit a general point of $D_m$. Otherwise such missed points would be nonproper values by density of the image. By [Jelonek, Theorem 15](../curves/boundary.md#jelonek), $D_m$ would be a component of that set. By [Jelonek and Lasoń, Theorem 3.2](../curves/boundary.md#jelason), a nonconstant polynomial curve would dominate this component. A surjection from the completed parameter line to the completed normalization would then have to hit both points over infinity using the single pole location of the polynomial $c$ on the line.

If $k\ge3$, take $F=[k]\psi$ by Lemma 482. The dominant polynomial pair $\psi$ hits a point of exact order $k$ on a smooth fiber. At such a point $[k]$ is a morphism to the projective family and gives $O$. This contradicts regular affine $F$.

## Doubling and its cost

For $k=2$ the tangent line formula gives

$$
a=\frac{f'(R)}{2S},\qquad
P=a^2+\tfrac32-2R,\qquad Q=a(R-P)-S .
\qquad\text{(1322)}
$$

Thus $a^2$ is polynomial, hence so is $a$ by integral closedness. This gives (1317). Conversely the divisibility makes (1322) polynomial and the factorization forces $k=2$.

Along any prime of the nonconstant $S$, the value of $R$ equals $1/4$ or $3/4$. At either value $f'$ vanishes. Thus $H=16(f(R)-S^2)$ equals one or zero modulo the square of this prime. Both coordinates $R,S$ are constant along the prime, so $J(R,S)$ vanishes there. Moreover

$$
J(P,Q)=2 J(R,S).
\qquad\text{(1323)}
$$

Indeed $dU\wedge dW=de\wedge dU/(32W)$, and multiplication preserves $e$ and multiplies the fiber differential by the integer.

Take $R=1/4+xy$, $S=x$. This birational pair satisfies (1317). A general fiber of $H$ is isomorphic to the cubic with $O$ and $W=0$ removed since $x\ne0$ there. The polynomial pair (1322) has geometric degree four, determinant $-2x$ and $k=2$. Thus both possibilities in (1316) occur, the identity giving $k=1$.

## Sources

### StangeDiv

Katherine E. Stange. [Division polynomials for arbitrary isogenies](https://arxiv.org/abs/2503.15428v3). Version 3 (17 April 2026), introduction, (1.1), p. 1.

### DWPara

Michael Dettweiler and Stefan Wewers. [Variation of local systems and parabolic cohomology](https://arxiv.org/abs/math/0310139v2). Version 2 (5 January 2004), Lemma 1.2, p. 5. The condition in this lemma is imposed at all punctures.

### DKPara

Charles Doran and Jordan Kostiuk. [Geometric Variations of Local Systems and Elliptic Surfaces](https://arxiv.org/abs/1911.00402v1). Version 1 (2019), §2.1, pp. 3–4, the condition on parabolic cocycles on p. 4 and the attribution to Dettweiler and Wewers.

### HitchHalf

George H. Hitching. [Quartic equations and 2-division on elliptic curves](https://arxiv.org/abs/0706.4379v1). Version 1, posted in 2007, §7, diagram (13), p. 11 and Proposition 5, p. 12. The PDF title page bears the date 30 October 2018.

### BartTors

Finn Bartsch. [New examples of geometrically special varieties: K3 surfaces, Enriques surfaces, and algebraic groups](https://arxiv.org/abs/2502.09400v1). Version 1 (2025), Lemma 3.2, p. 9, for a minimal Jacobian elliptic fibration.
