# Two radii for the inverse image of a disc

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

For a complex algebraic power series with an irreducible defining equation of degree greater than one, monic in the dependent variable, the radius of convergence equals the distance to **some** branch point. A nearer branch point can affect other sheets. See [Veneziano and Zannier, Corollary 1.2 and Remark 3.5](../arithmetic/radius.md#vzdisc), and their example on p. 2. For a completed general fiber of a Keller pair, the radius at which another point at infinity enters an inverse-disc component is at most the radius at which the component gains sheets. The first radius can be computed from a suitable local chart, while the second requires further information. Even an unramified point of the completed curve can be missing from the affine one.

## Two thresholds on a completed curve

Let $J(P,Q)=c\in\mathbb C^\times$ on the plane, let $C_p$ be the smooth completion of a general fiber $P=p$, and take a point $A$ at infinity where $Q$ is finite with local degree $e_A$. Let $U_R$ be the component through $A$ of $|Q-Q(A)|<R$ on $C_p$. Define

$$
\begin{aligned}
R_1&=\inf\lbrace R:U_R\text{ contains another point at infinity}\rbrace,\\
R_2&=\inf\lbrace R:\deg(Q\rvert_{U_R})>e_A\rbrace.
\end{aligned}
\qquad\text{(1353)}
$$

Until another point enters, this is a connected cyclic cover after puncturing at the central value, since $Q$ is unramified in the affine part. Hence $R_1\le R_2$. The degree test asks whether a loop avoiding branch values in the disc moves one of the $e_A$ sheets outside that group. The preimage component stays connected after removing finitely many points. These are the thresholds to compare with the [disc generators](transport.md) for a prescribed projection.

## What can be read from one chart?

For [Q0092](../../cases/Q0092.md) take a rectangular $P$ with exponents bounded by $(A_0,N)$, both positive, and corner coefficient one. Write $X,Y$ for the input coordinates. Take positive integers $r,e$, $k=r+e$, and

$$
\begin{aligned}
X&=u^{-r},\quad Y=a(u)+u^kv,\quad \deg a\lt k,\\
\gcd(r,k,\lbrace i:[u^i]a\ne0\rbrace)&=1,\qquad f=P(X,Y),\quad g=Q(X,Y),\\
f,g&\in\mathbb C[u,v],\qquad p(t)=f(0,t),\quad n=\deg p>0 .
\end{aligned}
\qquad\text{(1367)}
$$

For large general $t$, $u=0,v=t$ gives a point $A_t$ at infinity on $P=p(t)$. Make any required translation of $X$ to put the sole root of $[Y^N]P$ at zero **before** taking the chart. The gcd condition prevents a repeated parametrization. Indeed two parameters giving the same point near this branch must differ in $u$ by a root of unity of order dividing $r$ that preserves the terms of $a$ and the leading $t u^k$.

**Theorem 508, scale of the first threshold.** With $f_{ij}=[u^iv^j]f$,

$$
\sigma=\max_{\substack{i>0\\
f_{ij}\ne0}}\frac{j-n}{i},\qquad
R_1(A_t)\asymp |t|^{1-n-e\sigma}.
\qquad\text{(1369)}
$$

The exponent $\sigma$ is positive exactly when $n<N$. At $n=N$ it is zero when $[Y^N]P$ has at least two different roots and negative when the latter equals $X^{A_0}$ after translation. Here and below $\asymp$ allows fixed positive upper and lower factors.

**Mechanism.** Solve $f=p(t)$ near $v=t$. Then

$$
\left.\frac{dQ}{du}\right|_{P=p(t)}
=\frac{rc\thinspace u^{e-1}}{f_v},\qquad
w^e=\frac{e\thinspace p'(t)}{rc}\bigl(Q-Q(A_t)\bigr),\quad w=u+O(u^2).
$$

The latter is a disc coordinate below $R_1$. Balancing $u=t^{-\sigma}U$ and $v=tV$ keeps all terms of $t^{-n}f$ bounded and retains at least one positive power of $U$. Local inversion gives the lower bound. For the converse one supposes the rescaled inverse discs are unbounded in radius. Suitable rescaled input coordinates, with their poles removed, then have polynomial limits. In the three sign cases the terms on the limiting face and the Jacobian equation rule out those polynomial limits. This is a proof outline. A scalar estimate used in this step has an independent source.

**Lemma 509 and its source.** Suppose $h_j$ is holomorphic on $|W|<L_j$, $L_j\to\infty$, and solves a nonzero equation $D_j(W,h_j)=0$ of uniformly bounded total degree. If $h_j$ converges locally uniformly near zero, it converges on compact subsets of the plane to a polynomial. Indeed nonconstant $h_j$ take any value at most $p$ times counting multiplicity, where $p\ge1$ bounds $\deg_W D_j$. Choose an irreducible factor vanishing on the graph and specialize its second argument to the value in question. It cannot vanish identically after specialization and counts each preimage with at least its multiplicity. Apply [Biernacki, (7)](#biercoeff) to $h_j(L_j z)-h_j(0)$ with coefficients $a_{jk}=[W^k]h_j$ before rescaling. For $k>p$,

$$
|a_{jk}|L_j^k\le C(p)k^{2p-1}
\max_{1\le i\le p}|a_{ji}|L_j^i .
$$

The zero count in the original estimate is at most $p$. The first $p+1$ coefficients converge, and on each fixed disc the remaining tail is $O(1/L_j)$. This also handles constant functions.

## What can be read from a full resolution?

[Artal Bartolo, Cassou-Noguès and Maugendre, Theorem 1.3](#acmquot), compare two kinds of pairs for a dominant polynomial map with no common factor in $f-a,g-b$ for any constants $a,b$. Pairs are taken modulo positive rational scaling. The first pairs are edge normals for the total Newton polygon of the discriminant together with the nonproperness curve. The second are linking numbers attached to the diagram at infinity of the two zero fibers. In their notation $Q^\infty_{st}=Q_{st}$ when at least one sign is positive, with inclusion $Q^\infty_{st}\subseteq Q_{st}$ otherwise. The following calculation instead keeps the degree on a **specified connected component** of a disc preimage.

For [Q0093](../../cases/Q0093.md) resolve $P$ at infinity. On the tree of boundary curves put

$$
\begin{gathered}
m_E=\max(0,-\mathop{\mathrm{ord}}\nolimits_E P),\quad
b_E=1+\mathop{\mathrm{ord}}\nolimits_E(dx\wedge dy),\quad
\lambda_E=-b_E/m_E\quad(m_E>0). \\
\text{(1382)}
\end{gathered}
$$

Keep the connected pole tree and the horizontal curves $H$ where $P$ varies, each attached to its unique neighboring pole $E(H)$. A general fiber meets $H$ in $m_{E(H)}$ points. Give $H$ the label $-\infty$ if $Q$ is generically finite-valued there and $+\infty$ if it has a pole. Denote the former by $H_+$.

For $s$ distinct from the finite labels take a connected component $W$ of the subgraph with label below $s$. Let $h_W$ be the gcd of $m_E$ over vertices in or adjacent to $W$. For each edge directed out of $W$ put $g_{EF}=\gcd(m_E,m_F)$ and $\delta_{EF}=m_Eb_F-m_Fb_E$.

**Theorem 513.** The corresponding pieces of $C_p$ occur in $h_W$ connected copies. Per copy the number of points at infinity, the degree over the disc and the number of boundary circles are respectively

$$
\begin{aligned}
N_W&=\frac1{h_W}\sum_{H_+\in W}m_{E(H)},\\
D_W&=\frac1{h_W}\sum_{E\to F}|\delta_{EF}|,\qquad
B_W=\frac1{h_W}\sum_{E\to F}g_{EF}.
\end{aligned}
\qquad\text{(1383)}
$$

If $N_W>0$ and $A$ is one of these points, this describes $U_R$ for $R=C|p|^{s-1}$, with $C>0$ fixed and $|p|$ sufficiently large. A piece with $N_W=0$ has $D_W=B_W=1$.

At an edge choose parameters with $P=u^{-m}v^{-n}$ and $dx\wedge dy=u^b v^{b'}L\thinspace du/u\wedge dv/v$, $L(0,0)\ne0$. The Jacobian implies

$$
(mv\partial_v-nu\partial_u)Q=-c\thinspace u^{m+b}v^{n+b'}L.
\qquad\text{(1386)}
$$

The lowest monomial forces $mb'-nb\ne0$. With $g=\gcd(m,n)$ the resonant terms form a function of $u^{m/g}v^{n/g}$, constant on each local annulus of the fiber. The remaining leading term winds $|\delta_{EF}|/g$ times on each of the $g$ annuli. To pass from local degrees to (1383) one must also glue sheets across the tree and control shifts of the disc centers. Counting annuli alone omits both steps.

**Why the thresholds exist here.** The image of a plane Keller pair is constructible and misses at most finitely many points. Otherwise it would miss a dense open of a curve. The equation of that curve would pull back to a nonconstant polynomial whose zero curve maps into a finite set, contradicting quasi-finiteness. Thus for general $p$ every finite value of $Q$ is attained on the affine fiber. In particular $e_A<\deg(Q\rvert_{C_p})$. For a large enough disc the preimage is connected since it removes only small discs at the poles, so its degree eventually exceeds $e_A$. Since $R_1\le R_2$, both thresholds are finite.

**Corollary 514.** Following the component containing $A$ as $s$ increases, take $\alpha_1$ at the first transition to $N_W>1$ and $\alpha_2$ at the first transition to $D_W>e_A$. Then

$$
R_i(A)\asymp |p|^{\alpha_i-1},\qquad
0\ne\alpha_i\in\lbrace\lambda_E:m_E>0\rbrace,\qquad\alpha_1\le\alpha_2 .
\qquad\text{(1395)}
$$

Indeed each change must take place at a distance $|Q(B)-Q(A)|$ to another point at infinity, with a ramified point available for the second threshold. Such distances have only finitely many Puiseux exponents. There is no term of exponent $-1$ in $Q(B)$ along a horizontal where $Q$ is finite. There $P,Q$ are polynomial in the horizontal parameter and $Q\thinspace dP$ has zero residue at infinity. Moving $s$ just below and above each label identifies the exponents. Formula (1383) says nothing about a prescribed constant multiplier **at** a transition.

## One side of a rectangle

For [Q0094](../../cases/Q0094.md) take instead corner $x^Ay^B$ with $A>B>0$ and coefficient one. Let $T$ be the sum of positive growth exponents of the critical values of $y\mapsto P(x,y)$ at $x=\infty$, with multiplicity. The condition (V) that these values stay bounded is exactly $T=0$. Write $d=\gcd(A,B)$ and use **map degrees** $m_H=\deg(P\rvert_H)$ for the horizontal curves where $x$ has a pole. These are the neighboring pole orders of (1383). Let $e_H$ be the local degree of $Q$ at their general fiber points. Put

$$
c_0=\gcd(d,\lbrace m_H\rbrace),\quad
\ell=d/c_0,\qquad N=\sum_H m_H/c_0 .
$$

**Theorem 517 and Corollary 518.** The region $|1/x|\le\epsilon$ for small fixed $\epsilon$ on a large general fiber consists of $c_0$ components. Each has genus $g$, $\ell$ boundary circles and $N$ points at infinity. It has degree $B/c_0$ under $1/x$, and after moving the boundary circles it is a disc preimage component of degree $(A-B)/c_0$ under $Q$. Comparing the two ramification counts gives

$$
T=\sum_H m_H e_H-(A-B)=c_0(2g+N+\ell-2).
\qquad\text{(1403)}
$$

If $N=1$, there is only one possible ramification point in each such connected disc cover under $Q$. Puncturing at its value gives a cyclic cover, so $g=0$ and $\ell=1$. Conversely $T=0$ forces $N=\ell=1$ and $g=0$ in (1403). Thus (V) is equivalent to $N=1$, also to a single $H$ with $m_H\mid d$. Failure requires $T\ge d$, with equality exactly for $g=0,N=2$. The corresponding [rational family](onepole.md) explains why simple ramification and large monodromy alone need not force (V).

For comparison [Chau, §4.3, p. 305, (4.4)](fibers.md#chau99), counts punctures with degree on the entire general fiber. [Neumann and Norbury, §3, (6)](../polynomials/local.md#nnvan), sum over horizontal curves to compute the genus of the entire fiber. The decomposition into connected pieces on one side is important in (1403).

## Sources

### BierCoeff

M. Biernacki. [Sur les fonctions multivalentes d'ordre p](https://gallica.bnf.fr/ark:/12148/bpt6k3155r/f451.item). Comptes rendus hebdomadaires des séances de l'Académie des sciences 203 (24 August 1936), 449–451. Equation (7) on p. 451 and the footnote on multiplicity. [Volume scan](https://upload.wikimedia.org/wikisource/fr/7/75/Comptes_rendus_hebdomadaires_des_s%C3%A9ances_de_l%E2%80%99Acad%C3%A9mie_des_sciences,_tome_203,_1936.djvu).

### ACMQuot

Enrique Artal Bartolo, Philippe Cassou-Noguès and Hélène Maugendre. [Quotients jacobiens d'applications polynomiales](https://doi.org/10.5802/aif.1948). Annales de l'Institut Fourier 53 (2003), 399–428. [Definitions and Theorem 1.3](https://www.numdam.org/article/AIF_2003__53_2_399_0.pdf#page=2), pp. 399–402.
